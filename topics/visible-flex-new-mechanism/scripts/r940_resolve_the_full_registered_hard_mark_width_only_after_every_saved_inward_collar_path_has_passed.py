"""Re-use archived poses and sizes, then check the stronger true material paths before any mark fit."""
import json
import math
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
import closed as old
import inclined as new


def fit(X,Y,w):
    a=w@X;b=w@Y
    u,sv,vh=np.linalg.svd(((X-a)*w[:,None]).T@(Y-b))
    Q=u@vh;shift=b-a@Q
    d=np.sum((X@Q+shift-Y)**2,axis=1)
    return float(w@d),d,Q,shift


def actual_rings(body,L,Lh,pose,nr,nu):
    # Under these fixed cap poses each complete hard piece moves rigidly.
    # The top and bottom flat plates are contained in their outer circles.
    # On either straight cylinder a convex norm takes its maximum at an end.
    c=body.cfg;az=2*np.pi*np.arange(nu)/nu
    co=np.cos(az);si=np.sin(az);t=np.linspace(0,1,nr)
    A,B=body.full.curve(t);rad=c['shell_radius']+c['outer_roll']*A
    S=np.stack(np.broadcast_arrays(c['shell_offset']+rad[:,None]*co,
                  rad[:,None]*si,-c['outer_roll']*B[:,None]),axis=-1).reshape(-1,3)
    q=body.nose;an,bn=q.curve(t);a=body.rad;xe=c['bend']*q.curve(1.)[1]
    z=body.zv+L+xe;ax=xe+np.r_[0.,Lh+c['nose']*an];rr=np.r_[a,a-c['nose']*bn]
    def cap(phase,yaw,dz):
        P=np.stack(np.broadcast_arrays(ax[:,None],rr[:,None]*np.sin(az+phase),
                   z+dz-rr[:,None]*np.cos(az+phase)),axis=-1)
        return new.spin(P,yaw).reshape(-1,3)
    XX=np.vstack([S,cap(0.,0.,0.)])
    YY=np.vstack([S,cap(pose['phase'],pose['yaw'],pose['dz'])])
    # Displacement norm changes by at most twice the source covering radius.
    # Numerical quadrature is not counted as a directed certificate.
    norm_cover=2*max(c['outer_roll']*body.full.length/(2*(nr-1))
                     +(c['shell_radius']+c['outer_roll']*body.full.length/2)*np.pi/nu,
                     c['nose']*q.length/(2*(nr-1))+a*np.pi/nu)
    return XX,YY,float(norm_cover)


def maximize(X,Y,Du,n,folder):
    # Envelope theorem gives per-point squared errors as a supergradient
    # for the concave weighted best-fit objective over all O(3) and shifts.
    weights=np.ones(len(X))/len(X);value,d,Q,b=fit(X,Y,weights)
    seed=np.unique(np.r_[np.argmax(d),np.argmax(X,axis=0),np.argmin(X,axis=0),
                         np.argmax(Y,axis=0),np.argmin(Y,axis=0),
                         np.linspace(0,len(X)-1,16).astype(int)])
    ids=seed.copy();w=np.ones(len(ids))/len(ids);history=[];lower=0.;best=None
    upper=1e50;uq=Q;ub=b
    for it in range(65):
        xx=X[ids];yy=Y[ids]
        def fun(v):
            f,r,_,_=fit(xx,yy,v);return -f/100.,-r/100.
        sol=minimize(fun,w,method='SLSQP',jac=True,bounds=[(0.,1.)]*len(ids),
                 constraints=[dict(type='eq',fun=lambda v:v.sum()-1.,jac=lambda v:np.ones_like(v))],
                 options=dict(maxiter=220,ftol=3e-13))
        w=np.maximum(0.,sol.x);w/=w.sum()
        val,_,Q,b=fit(xx,yy,w);val=math.sqrt(max(val,0.))
        d=np.linalg.norm(X@Q+b-Y,axis=1);top=float(d.max())
        history.append([it,len(ids),val,top,float(sol.success)])
        if val>lower:
            lower=val;best=(ids.copy(),w.copy())
        if top<upper:upper=top;uq=Q.copy();ub=b.copy()
        if lower>.3*Du+.004 or upper-lower<.0003:break
        active=np.flatnonzero(w>1e-9);add=[]
        for j in np.argpartition(d,-16)[-16:][np.argsort(-d[np.argpartition(d,-16)[-16:]])]:
            if j not in ids[active] and j not in add:add.append(int(j))
            if len(add)==4:break
        if not add:break
        ids=np.r_[ids[active],add].astype(int);w=np.r_[w[active],np.zeros(len(add))];w/=w.sum()
    ii,ww=best
    np.savez_compressed(folder/f'full-hard-marks-{n}.npz',initial=X,terminal=Y,active=ii,weights=ww,
                       Q=uq,shift=ub,iteration=history)
    return lower,upper,len(ii),uq,ub


def path_gate(body,L,Lh,pose):
    # Use the same 48 exact original bearings and true lengths as the
    # initial screen, including all 48x48 possible narrow-circle arcs.
    u=2*np.pi*np.arange(48)/48;q=body.nose;c=body.cfg
    x=c['bend']*q.curve(1.)[1];H=body.zv+L+x
    tc=np.r_[0.,.24,.48,.72,.9,1.];aa,bb=q.curve(tc)
    ax=x+np.r_[0.,Lh+c['nose']*aa];rad=np.r_[body.rad,body.rad-c['nose']*bb]
    cs=np.cos(u+pose['phase']);ss=np.sin(u+pose['phase'])
    points=new.spin(np.stack(np.broadcast_arrays(ax[:,None],rad[:,None]*ss,H+pose['dz']-rad[:,None]*cs),axis=-1),pose['yaw'])
    entry=np.c_[body.r0*np.cos(u),body.r0*np.sin(u),np.zeros(48)]
    angle=np.abs(np.angle(np.exp(1j*(u[:,None]-u[None,:]))))
    U=((body.r0-body.r1)*math.hypot(1.,body.collar['q'])+c['flare']*body.flare.length+L+
       c['bend']*q.length-body.rad*np.pi/2*np.cos(u)[None,None,:]+body.rad*angle[:,None,:]
       +np.r_[0.,Lh+c['nose']*q.length*tc][None,:,None])
    D=np.linalg.norm(points[None,:,:,:]-entry[:,None,None,:],axis=-1)
    gap=D-1.00000101*U;i=np.unravel_index(np.argmax(gap),gap.shape)
    return dict(excess=float(gap[i]),initial_path=float(U[i]),terminal_chord=float(D[i]),indices=[int(k) for k in i])


def complete_pencils(body,accepted,cfg,folder):
    if not accepted:return []
    allm=np.arange(2,max(cfg['orders'])+1);rad=body.rad;q=body.nose
    cap=old.regular_cap(allm,rad,body.nscale,q,cfg['pole_cut'])
    cap2=old.regular_cap(allm,rad,body.nscale,q,cfg['pole_cut']/2)
    U,qend,_=old.natural(allm,True,cfg['tail_layers']+2)
    r0,r1,fz,A,C,_=old.entrance(allm,U,qend,rad,body.cfg['flare'])
    out=[];Rc=body.cfg['bend']
    for M in cfg['orders']:
        m=allm[allm<=M];n=len(m);edges,back=old.turn_back(m,rad,Rc,q,cfg['slabs'])
        for Lh in sorted(set(p['horizontal'] for p in accepted)):
            left,stations,scale=old.upper_space(m,rad,Rc,q,edges,back,cap2[:,:n],Lh)
            cs,ev,R0,R1=old.pencil(m,rad,A[:n],C[:n],left)
            for p in accepted:
                if p['horizontal']!=Lh:continue
                L=p['length'];vals=np.linalg.svd(R0+L*R1,compute_uv=False)
                row=dict(order=M,horizontal=Lh,actual_length=L,actual_min_singular=float(vals[-1]),
                        cap_repeat=float(np.max(np.abs(cap[0,:n]*cap2[1,:n]-cap[1,:n]*cap2[0,:n]))),
                        nearby_roots=[float(v.real) for v in ev if np.isfinite(v) and abs(v.imag)<1e-7 and 0<v.real<5])
                print('ORIGINAL_FIXED_REFERENCE_BVP',json.dumps(row),flush=True);out.append(row)
            np.savez_compressed(folder/f'original-polar-pencil-{M}-{Lh}.npz',modes=m,R0=R0,R1=R1,
                           lower_A=A[:n],lower_C=C[:n],upper=left,cap=cap2[:,:n],ev=ev,edges=edges)
            for i,cc in enumerate(cs):
                # Root fields are saved with their actual length. A changed
                # length changes g and needs its own new geometric gate.
                z=old.recover(cc,m,rad,Rc,q,edges,back,stations,scale,Lh,rad)
                np.savez_compressed(folder/f'candidate-polar-fields-{M}-{Lh}-{i}.npz',**z,
                              initial_natural=U[:n],modes=m,edges=edges)
    return out


def run(cfg,oldp,shellp,out):
    out.mkdir(exist_ok=True,parents=True)
    c=cfg['shape'];c['initial_angles']=[np.pi/2];c['terminal_angles']=[np.pi/2]
    ref=new.Sphere(c,new.collar())
    rect=json.loads(next(oldp.rglob('geometry-1.json')).read_text());pool=[]
    for lh,rows in rect['screens'].items():
        for r in rows:
            if r and 'best_mark_room' in r and r['max_initial_path_excess']<0 and r['haus']>0:
                pool.append(dict(horizontal=float(lh),**r))
    chosen=sorted(pool,key=lambda r:-r['best_mark_room'])[:cfg['max_poses']]
    raw=json.loads(next(shellp.rglob('hardware.json')).read_text())
    first=sorted(raw['records'],key=lambda v:v['Dupper'])[:5]
    print('REUSED_INCLINED_SIZE',json.dumps(first),flush=True)
    results=[];accepted=[]
    for i,p in enumerate(chosen):
        L=p['length'];lh=p['horizontal']
        path=path_gate(ref,L,lh,p);row=dict(pose=p,path=path)
        if path['excess']<0:
            X,Y,cover=actual_rings(ref,L,lh,p,53,144)
            lo,hi,count,Q,b=maximize(X,Y,p['Dupper'],i,out)
            # Independent azimuth and meridian sampling of this one
            # explicit rigid map, covering the entire curved hard set.
            X1,Y1,c1=actual_rings(ref,L,lh,p,181,600)
            explicit=float(np.max(np.linalg.norm(X1@Q+b-Y1,axis=1))+c1)
            row.update(lower=lo,finite_upper=hi,explicit_hard_upper=explicit,needed=.3*p['Dupper'],
                       active=count,working_marks=len(X),held_marks=len(X1))
            if lo>.3*p['Dupper']:accepted.append(p)
        print('REUSED_TRUE_PATH_THEN_MARK',json.dumps(row),flush=True)
        results.append(row)
        (out/'marks.json').write_text(json.dumps(results,indent=1)+'\n')
    pencils=complete_pencils(ref,accepted,cfg,out)
    (out/'complete.json').write_text(json.dumps(dict(accepted=accepted,pencils=pencils,
                       best_inclined_sizes=first),indent=1)+'\n')


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]),Path(sys.argv[4]))
