"""Enclose genuine rigid-pose controls, close perturbed isometric bands, and measure complete Whitney carriers."""
import ast
import json
import sys
from fractions import Fraction
from itertools import combinations
from pathlib import Path

import gudhi
import numpy as np
from flint import arb, arb_mat, ctx
from scipy.integrate import cumulative_simpson, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, least_squares
from scipy.spatial.transform import Rotation

KS=(1,3,5,7)

def exact(s):
    f=Fraction(str(s))
    return arb(f.numerator)/f.denominator

def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def prepared(w,directed):
    A,B,c,e,f,g,*angles=w
    sin=lambda x:x.sin() if directed else np.sin(x)
    cos=lambda x:x.cos() if directed else np.cos(x)
    out=[]
    for i,(k,x,y) in enumerate(zip(KS,(A,A*c,A*e,0),(-B*(3*c+5*e*f),B,B*f,B*g))):
        phase,theta=(angles[i-1],angles[i+2]) if i else (0,0)
        ca,sa=(cos(theta),sin(theta)) if i else (1,0)
        out.append((k,phase,ca*x,sa*x,-sa*y,ca*y))
    return out

def field(pre,scale,xi,directed):
    horiz=[[0,0] for _ in range(4)]
    for k,ph,xc,yc,xs,ys in pre:
        a=k*xi+ph
        co,si=(a.cos(),a.sin()) if directed else (np.cos(a),np.sin(a))
        for i,(c,s) in enumerate(((co,si),(-si,co),(-co,-si),(si,-co))):
            mult=k**i*scale
            horiz[i][0]+=mult*(xc*c+xs*s)
            horiz[i][1]+=mult*(yc*c+ys*s)
    d,p,h,j=horiz
    rt=lambda x:x.sqrt() if directed else np.sqrt(x)
    d.append(rt(1-dot(d,d)))
    p.append(-dot(d[:2],p)/d[2])
    h.append(-(dot(p,p)+dot(d[:2],h))/d[2])
    j.append(-(3*dot(p,h)+dot(d[:2],j))/d[2])
    return d,p,h,j

def state(w,L):
    grid=np.linspace(0,2*np.pi,6145)
    pre=prepared(w,False)
    def length(l):
        p=field(pre,l,grid,False)[1]
        return np.trapezoid(np.sqrt(dot(p,p)),grid)
    sample=field(pre,.01,grid,False)[0]
    large=.009999999/np.max(np.hypot(sample[0],sample[1]))
    lam=brentq(lambda l:length(l)-L,.01,large,xtol=8e-15)
    d,p,h,j=map(lambda a:np.array(a).T,field(pre,lam,grid,False))
    speed=np.linalg.norm(p,axis=1)
    v=cumulative_simpson(speed,x=grid,initial=0)
    a=cumulative_simpson(np.cross(d,p),x=grid,axis=0,initial=0)
    e=p/speed[:,None];f=np.cross(d,e)
    k=np.einsum('ij,ij->i',np.cross(d,p),h)/speed**3
    # The analytic director/ruling period vanishes by the mode conditions.
    # Before periodic interpolation, retain the actual quadrature endpoint error.
    error=float(np.linalg.norm(a[-1]-a[0]));length_error=float(v[-1]-L)
    v*=L/v[-1]
    fields=np.column_stack((a,d,e,f,k))
    fields[-1]=fields[0]
    return CubicSpline(v,fields,bc_type='periodic'),v,error,length_error,lam

def interval_rank(w,ref,cfg):
    target=exact(cfg['period'])
    n=cfg['N'];step=2*arb.pi()/n;pre=prepared(w,True)
    def band(a):
        u=abs(a).upper()
        return (-u).union(u)
    def length(l):
        M=E=arb(0)
        for i in range(cfg['quad']):
            dx=2*arb.pi()/cfg['quad']
            x=dx*(i+arb(1)/2)
            d,p,h,j=field(pre,l,x,True)
            M+=dot(p,p).sqrt()
            x=(dx*i).union(dx*(i+1));d,p,h,j=field(pre,l,x,True)
            v=dot(p,p).sqrt()
            E+=abs((dot(h,h)+dot(p,j))/v-dot(p,h)**2/v**3).upper()
        return dx*M+band(dx**3*E/24)
    center=exact(ref['scale'])
    for width in ['.00007','.0002','.0006','.0015']:
        a=center-exact(width);b=center+exact(width)
        lo=length(a);hi=length(b)
        if lo<target and hi>target:break
    else:raise ValueError('directed root missed')
    full=a.union(b);wanted=set(ref['sites']);located={};prefix=[arb(0)]*3;speed_lower=[]
    for i in range(n):
        x=i*step
        if i in wanted:
            d=field(pre,full,x,True)[0]
            located[i]=list(d)+list(cross(prefix,d))
        dm,pm,_,_=field(pre,full,x+step/2,True)
        d,p,h,j=field(pre,full,x.union(x+step),True)
        speed_lower.append(dot(p,p).sqrt().lower())
        second=[q+r for q,r in zip(cross(p,h),cross(d,j))]
        prefix=[y+step*z+band(step**3*b/24) for y,z,b in zip(prefix,cross(dm,pm),second)]
    rows=[located[i] for i in ref['sites']]
    M=arb_mat(rows)
    inverse=np.linalg.inv(np.array([[float(x.mid()) for x in row] for row in rows]))
    Q=arb_mat([[arb(int(np.rint(value*2**24)))/2**24 for value in row] for row in inverse])
    conditioned=Q*M
    residual=max(sum(abs(conditioned[i,k]-(i==k)).upper() for k in range(6)) for i in range(6))
    det=conditioned.det()/Q.det()
    if not abs(det)>0 and not residual<1:
        raise ValueError('six-line determinant and inverse bound undecided '+str(det)+' '+str(residual))
    # Enclose the actual unit-integral bumps rather than their center points.
    # Each v-derivative has magnitude <=1 for d and <=1+L for C cross d.
    half=exact('.00001')
    J=arb_mat([[rows[j][i]+band(half*(1 if i<3 else 1+target)) for j in range(6)] for i in range(6)])
    P=Q.transpose();prod=P*J
    rho=max(sum(abs(prod[i,k]-(i==k)).upper() for k in range(6)) for i in range(6))
    if not rho<1:raise ValueError('narrow integrated-bump regularity undecided '+str(rho))
    bound=6*max(sum(abs(P[i,k]).upper() for k in range(6)) for i in range(6))/(1-rho)
    C=(9+16*target**2).sqrt()
    b=1/(8*bound*C);u=b/(4*bound*(1+4*target**2).sqrt())
    # Every control bump sits at least this arclength from the next site or seam.
    ordered=sorted(set(ref['sites']))
    # Lower bound on spherical arclength from a fixed difference in material angle.
    # Sum lower speed enclosures over all complete native cells of each gap.
    edges=[0]+ordered+[n];arcgaps=[]
    for i,j in zip(edges,edges[1:]):
        length_lower=arb(0)
        for ix in range(i,j):
            length_lower+=speed_lower[ix]*step.lower()
        arcgaps.append(length_lower)
    if not all(x>2*half for x in arcgaps):raise ValueError('control bump overlap undecided')
    return dict(scale=str(full),lo=str(lo),hi=str(hi),det=str(det),inverse_residual=str(residual),
                bump_half_width=str(half),disjoint_arclength_lower=str(min(arcgaps)),bump_left_inverse_residual=str(rho),
                integrated_inverse_2_to_1_upper=str(bound.upper()),correction_ball_radius=str(b.lower()),
                extra_control_l1_positive_window=str(u.lower()),rows=[[str(x) for x in a] for a in rows],closure_box=[str(x) for x in prefix])

def primitive_values(v,centers,bw):
    x=(v-centers)/bw
    # Unit-integral C^3 bump with compact support in v.
    return 315/(256*bw)*np.maximum(1-x*x,0.)**4

def shoot(base,L,centers,bw,kick,extra):
    b=base(0.);Q0=b[3:12].reshape((3,3)).T
    state0=np.r_[Q0.ravel(),b[:3]]
    def integrate(c,variation=False,dense=False):
        start=np.r_[state0,np.zeros(36)] if variation else state0
        def rhs(v,s):
            Q=s[:9].reshape(3,3);C=s[9:12];O=primitive_values(v,centers,bw)
            k=base(v)[12]+kick*primitive_values(v,np.asarray([extra]),bw)[0]+O@c
            d,e,f=Q.T
            dQ=np.column_stack((e,-d+k*f,-k*e))
            head=np.r_[dQ.ravel(),f]
            if not variation:return head
            line=np.r_[d,np.cross(C,d)]
            return np.r_[head,np.outer(line,O).ravel()]
        return solve_ivp(rhs,(0,L),start,method='DOP853',rtol=1.e-10,atol=4.e-12,max_step=bw/3,dense_output=dense)
    hist=[];c=np.zeros(6)
    for it in range(11):
        result=integrate(c,True);s=result.y[:,-1];Q=s[:9].reshape(3,3);C=s[9:12]
        A=s[12:].reshape(6,6)
        # Left spatial error of a pose relative to the true initial frame.
        rot=Rotation.from_matrix(Q@Q0.T).as_rotvec()
        res=np.r_[rot,C-(Q@Q0.T)@b[:3]]
        hist.append(dict(error=float(np.linalg.norm(res)),least=float(np.linalg.svd(A,compute_uv=False)[-1])))
        if hist[-1]['error']<2.e-8:break
        delta=np.linalg.solve(A,-res)
        c+=delta
    solved=hist[-1]['error']<2.e-8
    z=integrate(c,dense=True).sol(np.linspace(0,L,385)).T
    q=z[:,:9].reshape(-1,3,3)
    grid=np.linspace(0,L,385)
    kg=base(grid)[:,12]+kick*primitive_values(grid[:,None],np.asarray([extra]),bw)[:,0]+primitive_values(grid[:,None],centers,bw)@c
    return dict(kick=kick,bump_centers=centers.tolist(),extra=extra,width=bw,c=c.tolist(),iterations=hist,closed=solved),z[:,9:12],q,kg

def read_band(gamma,Q,k,w):
    d,e,f=Q.transpose(2,0,1)
    radii=np.asarray([-w,0.,w]);a=radii[None,:,None]
    X=gamma[:,None,:]+a*d[:,None,:];N=(-e[:,None,:]+a*f[:,None,:])/np.sqrt(1+a*a)
    pos=X.reshape(-1,3);norm=N.reshape(-1,3)
    inv=(np.sqrt(k*k+4)+abs(k))/2
    val=float(np.max(inv));diam=0.;splus=sminus=0.;opp=np.inf
    for i in range(0,len(pos),48):
        dr=pos[i:i+48,None,:]-pos[None,:,:]
        dn=norm[i:i+48,None,:]-norm[None,:,:]
        sn=norm[i:i+48,None,:]+norm[None,:,:]
        dd=np.sum(dr*dr,axis=2);use=dd>1.e-14
        raw=2*abs(np.einsum('ijk,ik->ij',dr,norm[i:i+48]))/np.maximum(dd,1e-15)
        val=max(val,float(np.max(np.where(use,raw,0))))
        nn=np.sum(dn*dn,axis=2);c=np.sum(dr*dn,axis=2);p=abs(np.sum(dr*sn,axis=2))
        den=p+np.sqrt(p*p+nn*dd)
        opp=min(opp,float(np.min(np.divide(dd,den,out=np.full_like(dd,np.inf),where=use&(den>1e-15)))))
        g=64-nn;root=np.sqrt(c*c+g*dd)
        splus=max(splus,float(np.max((c+root)/g)));sminus=max(sminus,float(np.max((-c+root)/g)))
        diam=max(diam,float(np.max(dd)))
    return dict(diameter=float(np.sqrt(diam)),max_curvature=float(np.max(inv)),radius=min(1/val,opp),inward_radius_necessary=[splus,sminus]),X,N

def jsonable(value):
    if isinstance(value,(np.integer,np.floating,np.bool_)):return value.item()
    if isinstance(value,np.ndarray):return value.tolist()
    raise TypeError(str(type(value)))

def skin_class(path):
    # Use the original project's filtration kernel verbatim without invoking its helix-specific CLI.
    body=ast.parse(Path(path).read_text())
    body.body=[node for node in body.body if getattr(node,'name',None) in ('all_faces','Mixed')]
    ns=dict(np=np,gudhi=gudhi,combinations=combinations)
    exec(compile(body,str(path),'exec'),ns)
    return ns['Mixed']

def run(cfg,out):
    out.mkdir(exist_ok=True,parents=True)
    ctx.prec=140
    L=float(cfg['period']);w=float(cfg['width'])
    old=skin_class('scripts/torsion_helix_whitney_global_skin.py')
    report=dict(frames=[],shoots=[],skins=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2,default=jsonable)+'\n')
    save();anchors={}
    for j,ref in enumerate(cfg['frames']):
        time=exact(ref['t'])
        pars=[(1-time)*exact(a)+time*exact(b)+4*time*(1-time)*exact(c) for a,b,c in zip(cfg['base'],cfg['terminal'],cfg['mid'])]
        cert=interval_rank(pars,ref,cfg)
        rec=dict(t=ref['t'],directed=cert)
        report['frames'].append(rec);save()
        print('DIRECTED_FULL_SIX_BUMP_INVERSE',j,cert['det'],cert['integrated_inverse_2_to_1_upper'],cert['extra_control_l1_positive_window'],flush=True)
        savepars=[float(x.mid()) for x in pars]
        spline,v,rawerr,Lerr,lam=state(savepars,L);anchors[j]=(spline,v)
        f=spline(np.linspace(0,L,240,endpoint=False))
        Q=f[:,3:12].reshape(-1,3,3).transpose(0,2,1)
        measured,X,N=read_band(f[:,:3],Q,f[:,12],w)
        rec.update(scale=lam,raw_error=rawerr,length_error=Lerr,band=measured)
        np.savez_compressed(out/f'band-{j}.npz',X=X,N=N,frames=f,initial_parameters=savepars,scale=lam)
        save();print('DIRECTED_TRUE_SIX_GENERATORS',j,cert['det'],measured,flush=True)
        vlist=[];nlist=[];labels=[]
        for nr,r in enumerate(cfg['center_radii']):
            nodes=L*(np.arange(cfg['headings'])+((nr-2)*.2718281828459)%1)/cfg['headings']
            ff=spline(nodes)
            vlist.append(ff[:,:3]+r*ff[:,3:6])
            nlist.append((-ff[:,6:9]+r*ff[:,9:12])/np.hypot(1,r))
            labels.extend(zip(nodes,np.full_like(nodes,r)))
        points=np.concatenate(vlist);normal=np.concatenate(nlist)
        for radius in cfg['radius']:
            centers=points+radius*normal
            model=old(centers);result=model.level(radius,.5)
            result.update(t=ref['t'],radius=radius,diameter=np.sqrt(np.max(np.sum((centers[:,None,:]-centers[None,:,:])**2,axis=2)))+2*radius)
            report['skins'].append(result)
            np.savez_compressed(out/f'whole-skin-{j}-{radius}.npz',points=points,normals=normal,centers=centers,parameters=np.asarray(labels),A=model.A,B=model.B,M=model.M)
            save();print('COMPLETE_NEW_WHITNEY_BODY',ref['t'],radius,result['diameter'],result['skin_radius_bound'],result['betti'],flush=True)
    idx=cfg['bend_anchor_index'];spline,v=anchors[idx]
    centers=v[np.asarray(cfg['frames'][idx]['sites'])*(len(v)-1)//cfg['site_den']]
    centers.sort()
    separation=min(np.diff(centers).min(),centers.min(),L-centers.max())
    bw=min(.05,separation*.55)
    extra=(centers[np.argmax(np.diff(centers))]+centers[np.argmax(np.diff(centers))+1])/2
    for j,kick in enumerate(cfg['new_kicks']):
        status,g,Q,k=shoot(spline,L,centers,bw,kick,extra)
        measured,X,N=read_band(g[:-1],Q[:-1],k[:-1],w)
        status['physical']=measured
        report['shoots'].append(status)
        np.savez_compressed(out/f'restored-new-nonsymmetric-band-{j}.npz',X=X,N=N,gamma=g,frame=Q,curvature=k)
        save();print('WHOLE_ANNULUS_END_FRAME_AND_POSITION',json.dumps(status,default=jsonable),flush=True)

if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
