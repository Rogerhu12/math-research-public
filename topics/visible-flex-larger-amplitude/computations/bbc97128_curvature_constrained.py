"""Constrain both principal curvatures in a whole Cartesian metric step."""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import osqp
from scipy import sparse

from bbc97128_material_orbits import scan
from bbc97128_weak_cylindrical import CurvedRaw,check
from bbc97128_weak_free_cap import FreeCap
from bbc97128_weak_orbit_pool import sha
from bbc97128_whole_metric_directions import rows

def ring_forms(model,t,x,frozen=None,values_only=False):
    b,ids=model.ring(float(t),model.settings)
    values=b.fields(x[ids])[0]
    keep=np.arange(model.nu//4+1)
    X,S,V,SS,SV,VV=values[:,:,keep]
    n=np.cross(S.T,V.T).T
    area=np.linalg.norm(n,axis=0)
    n/=area
    dot=lambda p,q:np.sum(p*q,axis=0)
    def der(slot,w):
        return np.column_stack([w[c,:,None]*b.b[c][slot,keep] for c in range(3)])
    def combine(cols,fa,fb,fc):
        return fa[:,None]*cols[0]+fb[:,None]*cols[1]+fc[:,None]*cols[2]
    def push(y):
        return sparse.csr_matrix(y)@model.T[ids,:]
    E=dot(S,S);F=dot(S,V);G=dot(V,V)
    a=1/np.sqrt(E);c=np.sqrt(E)/area;h=-F/E*c
    frame=[(a*a,0*a,0*a),(a*h,a*c,0*a),(h*h,2*h*c,c*c)]
    if frozen is not None:frame=frozen
    z=[dot(n,Y) for Y in (SS,SV,VV)]
    if values_only:
        form=lambda entries:np.column_stack([sum(w*q for w,q in zip(ws,entries)) for ws in frame])
        return dict(g=form((E,F,G)),II=form(z),support=-dot(X,n),radius=np.linalg.norm(X,axis=0)),frame
    g0=[der(1,2*S),der(1,V)+der(2,S),der(2,2*V)]
    b0=[]
    for Y,q,slot in zip((SS,SV,VV),z,(3,4,5)):
        p=(Y-n*q)/area
        b0.append(der(1,np.cross(V.T,p.T).T)+der(2,np.cross(p.T,S.T).T)+der(slot,n))
    C=np.column_stack([sum(w*q for w,q in zip(weights,z)) for weights in frame])
    dG=[push(combine(g0,*w)) for w in frame]
    dB=[push(combine(b0,*w)) for w in frame]
    support=-dot(X,n);radius=np.linalg.norm(X,axis=0)
    p=(X+n*support)/area
    ds=-der(0,n)-der(1,np.cross(V.T,p.T).T)-der(2,np.cross(p.T,S.T).T)
    return C,dG,dB,support,push(ds),radius,push(der(0,X/radius))

def forms(model,z,raw):
    oldnu,oldu=model.nu,model.u
    model.nu=8*model.k
    model.u=np.arange(model.nu)*2*np.pi/model.nu
    t=np.unique(np.r_[model.grid,np.linspace(0,.18,2*model.j+1)])
    x=model.xp+model.T@z
    data=[ring_forms(model,loc,x) for loc in t]
    model.nu,model.u=oldnu,oldu
    stack=lambda j:sparse.vstack([d[j] for d in data],format='csr')
    C=np.vstack([d[0] for d in data])
    dG=[sparse.vstack([d[1][k] for d in data],format='csr') for k in range(3)]
    dB=[sparse.vstack([d[2][k] for d in data],format='csr') for k in range(3)]
    support=np.concatenate([d[3] for d in data]);rad=np.concatenate([d[5] for d in data])
    ds,dr=stack(4),stack(6)
    p=model.poff+model.prow@x
    pos,norm,_=raw.endcap.polar(p,np.linspace(0,raw.rho,13),np.linspace(0,np.pi/2,2*raw.k+1))
    pos=pos.reshape(3,-1);norm=norm.reshape(3,-1);dist=np.linalg.norm(pos,axis=0)
    dp=sparse.csr_matrix((model.T.T@model.prow)[None,:])
    ds=sparse.vstack((ds,sparse.csr_matrix(norm[0,:,None])@dp),format='csr')
    dr=sparse.vstack((dr,sparse.csr_matrix((pos[0]/dist)[:,None])@dp),format='csr')
    return C,dG,dB,np.r_[support,(pos*norm).sum(0)],ds,np.r_[rad,dist],dr

def derivative_check(model,z,raw):
    if model.rings is not None:raise RuntimeError('geometry grid requires uncached world rings')
    rng=np.random.default_rng(7128);dz=rng.standard_normal(len(z))
    dz*=.003/np.max(abs(model.T@dz))
    x=model.xp+model.T@z;dx=model.T@dz
    oldnu,oldu=model.nu,model.u
    model.nu=8*model.k;model.u=np.arange(model.nu)*2*np.pi/model.nu
    ep=3.e-5;report=[]
    try:
        for t in [0.,1.25/model.j,.487,1-.387*raw.endcap.width/model.l,1.]:
            _,fixed=ring_forms(model,t,x,values_only=True)
            C,dG,dB,sup,ds,rad,dr=ring_forms(model,t,x)
            pred=dict(g=np.column_stack([a@dz for a in dG]),II=np.column_stack([a@dz for a in dB]),
                      support=ds@dz,radius=dr@dz)
            plus=ring_forms(model,t,x+ep*dx,frozen=fixed,values_only=True)[0]
            minus=ring_forms(model,t,x-ep*dx,frozen=fixed,values_only=True)[0]
            error={}
            for key,p in pred.items():
                fd=(plus[key]-minus[key])/(2*ep);norm=max(.005,np.max(abs(p)),np.max(abs(fd)))
                error[key]=[float(np.max(abs(p-fd))),float(np.max(abs(p-fd))/norm),float(np.max(abs(p)))]
            report.append(dict(t=t,errors=error))
    finally:
        model.nu,model.u=oldnu,oldu
    p=model.poff+model.prow@x;dp=float(model.prow@dx)
    capr=np.linspace(0,raw.rho,13);capu=np.linspace(0,np.pi/2,2*raw.k+1)
    def cap_vals(h):
        v,n,_=raw.endcap.polar(p+h*dp,capr,capu)
        return (v*n).sum(0),np.linalg.norm(v,axis=0),v,n
    s0,r0,xx,nn=cap_vals(0.);sp,rp,_,_=cap_vals(ep);sm,rm,_,_=cap_vals(-ep)
    drad=xx[0]/r0*dp;dsup=nn[0]*dp
    cap_err=dict(support=float(np.max(abs((sp-sm)/(2*ep)-dsup))),radius=float(np.max(abs((rp-rm)/(2*ep)-drad))))
    worst=max(row['errors'][key][1] for row in report for key in row['errors'])
    print(json.dumps(dict(stage='physical_jacobian_validation',rng=7128,epsilon=ep,geometry_nu=8*model.k,
                            metric_nu=model.nu,stream_no_cache=model.rings is None,station_rows=report,
                            cap_pole_direction=dp,cap_error_abs=cap_err,worst_scaled_error=worst)),flush=True)
    if worst>2.e-5 or max(cap_err.values())>1.e-7:raise RuntimeError('physical curvature Jacobian failed')

def gap_row(model,z):
    xy=model.apos+np.einsum('tcn,n->tc',model.amap,z)
    d=np.column_stack([abs(xy[:,0])-abs(xy[:,1]),abs(xy[:,2])-abs(xy[:,3])])
    norms=np.linalg.norm(d,axis=1);i=norms.argmax();a,b=d[i]/norms[i]
    row=(np.array([a,-a,b,-b])*np.sign(xy[i]))@model.amap[i]
    return norms[i],sparse.csr_matrix(row[None,:])

def matrix_values(v):
    return np.stack([v[:,0],v[:,1],v[:,1],v[:,2]],axis=1).reshape(-1,2,2)

def convex_step(model,z,raw,geom,args):
    v=np.r_[z,model.encode()]
    J,r=rows(model,v);J=J[:,:-3].tocsr()
    C,dG,dB,sup,ds,rad,dr=forms(model,z,raw)
    Dref=geom['D_sample'];Dlim=Dref*(1+args.diameter_allow)
    kstar=args.curvature/Dlim;starget=min(.1001*Dlim,sup.min()+args.support_rise*Dref)
    gap,dgap=gap_row(model,z)
    w=np.sqrt(1+(r/args.metric_scale)**2)
    J=sparse.diags(w,format='csr')@J;r=r*w
    mag=np.maximum(np.sqrt(np.asarray(J.multiply(J).sum(0)).ravel()),.001*np.sqrt(len(r)))
    scale=1/mag;sc=sparse.diags(scale,format='csr');A=J@sc
    H=sparse.triu(A.T@A+args.damp**2*sparse.eye(len(z)),format='csc')
    gradient=A.T@r
    rowblocks=[sc,-sc,-dgap@sc]
    rhs=[np.full(len(z),args.trust*Dref),np.full(len(z),args.trust*Dref),np.array([gap-.20001*Dlim])]
    cache=set();y=np.zeros(len(z))
    scalar=[('support',-ds,sup-starget),('radius',dr,Dlim/2-rad)]
    block=[]
    for sign in (-1,1):
        base=sign*C.copy();base[:,0]+=kstar;base[:,2]+=kstar
        block.append((sign,base,[(kstar*g+sign*b).tocsr() for g,b in zip(dG,dB)]))
    worst=None;status=None
    for it in range(args.exchange):
        lp=osqp.OSQP()
        lp.setup(P=H,q=gradient,A=sparse.vstack(rowblocks,format='csc'),l=None,u=np.concatenate(rhs),
                 verbose=False,eps_rel=2e-6,eps_abs=2e-6,max_iter=12000,polishing=False)
        lp.warm_start(x=y)
        ans=lp.solve();status=ans.info.status
        if ans.info.status_val not in (1,2,7) or ans.x is None:
            print(json.dumps(dict(stage='qp',iteration=it,status=status,rows=sum(map(len,rhs)))),flush=True)
            return None
        y=ans.x;dz=scale*y;added=0;worst={}
        for name,M,lim in scalar:
            diff=M@dz-lim;worst[name]=float(diff.max())
            ix=[int(i) for i in np.argsort(diff)[::-1][:100] if diff[i]>2e-5 and (name,int(i)) not in cache]
            if ix:
                cache.update((name,i) for i in ix);rowblocks.append(M[ix]@sc);rhs.append(lim[ix]);added+=len(ix)
        for sign,base,diff in block:
            pert=base+np.column_stack([m@dz for m in diff])
            vals,vec=np.linalg.eigh(matrix_values(pert))
            worst[str(sign)]=float(-min(vals[:,0]))
            ix=[];weights=[]
            for i in np.argsort(vals[:,0])[:120]:
                if vals[i,0]>=-2e-4:break
                va=vec[i,:,0];key=(sign,int(i),round(float(np.arctan2(va[1],va[0])%np.pi),4))
                if key in cache:continue
                cache.add(key);ix.append(int(i));weights.append([va[0]**2,2*va[0]*va[1],va[1]**2])
            if ix:
                wt=np.array(weights)
                mat=sum(sparse.diags(wt[:,k])@diff[k][ix] for k in range(3))
                rowblocks.append(-mat@sc);rhs.append((wt*base[ix]).sum(1));added+=len(ix)
        print(json.dumps(dict(stage='exchange',iteration=it,status=status,rows=sum(map(len,rhs)),new=added,
                              max_linearized_violation=worst)),flush=True)
        if not added:break
    print(json.dumps(dict(stage='prediction',status=status,initial_weighted_rms=float(np.mean(r*r)**.5),
                          predicted_weighted_rms=float(np.mean((r+A@y)**2)**.5),kstar=kstar,
                          support_floor=starget,Dlim=Dlim,linearized_violation=worst)),flush=True)
    return scale*y

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('source');a.add_argument('out')
    a.add_argument('--source-sha',required=True);a.add_argument('--exchange',type=int,default=12)
    a.add_argument('--steps',type=int,default=3);a.add_argument('--check-only',action='store_true')
    for key,default in [('damp',.01),('trust',.005),('curvature',9.975),('diameter-allow',.0005),('support-rise',0.),('metric-scale',.003)]:
        a.add_argument('--'+key,type=float,default=default)
    args=a.parse_args()
    if sha(args.source)!=args.source_sha:raise ValueError('wrong complete source')
    out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
    raw=CurvedRaw(args.source)
    model=FreeCap(raw,SimpleNamespace(k=raw.k,j=raw.j,orbits=96,dsamp=85,usamp=32,ratio=.2,weight=0.),
        dict(stream=True,peak=0.,arc=True,rel=True,exactk=True,cw=0.,rw=0.,kr=3.84,rb=1.28,gauge=0.,
             arc_fair=0.,ball_weight=0.,mirror_ball=.255,support=.255,support_weight=0.,collar_points=20))
    z=model.initial(raw);nu=max(192,8*raw.k)
    if args.check_only:
        derivative_check(model,z,raw);return
    def audit(f):return check(f,8,nu)
    def summary(g):
        return dict(gram=g['arc_spectral'],delta=g['delta8_over_Dsample'],kD=g['kappa_times_D'],
                    supportD=g['support_sample']/g['D_sample'],D=g['D_sample'])
    def score(g):
        return (g['arc_spectral']+1.5*max(0,.2-g['delta8_over_Dsample'])+
                .15*max(0.,g['kappa_times_D']-9.9995))
    chosen=Path(args.source);geom=audit(chosen)
    print(json.dumps(dict(stage='source',summary=summary(geom),sha=sha(chosen))),flush=True)
    for it in range(args.steps):
        direction=convex_step(model,z,raw,geom,args)
        if direction is None:break
        best=score(geom);record=None;trials=[]
        for alpha in (.08,.2,.4,.65,1.):
            trial=out/'trial.tmp';zz=z+alpha*direction
            model.write(np.r_[zz,model.encode()],trial);g=audit(trial)
            trials.append(dict(alpha=alpha,**summary(g)))
            if score(g)<best-1e-8 and g['support_sample']/g['D_sample']>=geom['support_sample']/geom['D_sample']-.00045:
                best=score(g);record=(alpha,zz,g,trial.read_bytes())
        print(json.dumps(dict(stage='nonlinear',iteration=it,trials=trials,accepted=record[0] if record else None)),flush=True)
        (out/'trial.tmp').unlink(missing_ok=True)
        if record is None:break
        alpha,z,geom,data=record
        chosen=out/f'step{it+1}.json';chosen.write_bytes(data)
    dense=check(chosen,11,max(232,10*raw.k));pair=check(chosen,3,max(88,4*raw.k),True)
    print(json.dumps(dict(stage='independent',chosen=chosen.name,sha=sha(chosen),whole=dense,
        material=scan(chosen,145,nu),finite_pair_radius=pair['two_point_radius_sample'])),flush=True)
if __name__=='__main__':main()
