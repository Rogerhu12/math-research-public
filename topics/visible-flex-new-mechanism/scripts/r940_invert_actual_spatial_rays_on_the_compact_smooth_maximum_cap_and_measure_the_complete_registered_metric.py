"""Invert actual convex-cap spatial rays and price the resulting three material metric coefficients."""
from pathlib import Path
import json,sys,hashlib
import numpy as np
from scipy.spatial import cKDTree
from r940_use_a_compact_convex_maximum_and_a_translated_rolling_support_to_close_the_single_seat_positive_cap import Curve,Mouth,ConvexJoin,TAU,dot,step,stepd
from r940_fit_one_physical_support_and_both_radial_frame_columns_on_a_complete_beta_positive_cap import per

def unit(x):return x/np.maximum(np.linalg.norm(x,axis=-1,keepdims=True),1e-100)
def evaluate(shape,coef,p,b):
    ox=[];oq=[];c=np.r_[1.,coef]
    for i in range(0,len(p),220):
        px=p[i:i+220];bx=b[i:i+220]
        if np.max(abs(coef))==0:x,q=shape.anchors(px,bx)
        else:
            x,q,*_=shape.design(px,bx);x=x@c;q=q@c
        ox.append(x);oq.append(q)
    return np.vstack(ox),np.vstack(oq)

def frame(p,b,phase):
    cb,sb=np.cos(b),np.sin(b);cp,sp=np.cos(p+phase),np.sin(p+phase);zero=np.zeros_like(cb)
    return np.stack([cb*cp,cb*sp,sb],-1),np.stack([-sp,cp,zero],-1),np.stack([-sb*cp,-sb*sp,cb],-1)

def target(r,s,u,alpha):
    v=np.arange(2048)*TAU/2048
    x=r.X(v);dr=unit(x);phi=np.unwrap(np.arctan2(dr[:,1],dr[:,0]));phase=phi[0]
    gap=np.min(np.diff(phi))
    if gap<=0:raise ValueError(("folded physical ray rim",gap))
    ph=per(v,phi-phase-v)
    th=per(phi-phase,np.arccos(np.clip(dr[:,2],-1,1)))
    polar=.88*np.min(th(phi-phase));s=s[:,None];u=u[None,:]
    k=step((s-.08)/alpha);ks=stepd((s-.08)/alpha)/alpha
    v=u+k*ph(u);vu=1+k*ph(u,1);vs=ks*ph(u)
    xi=step((s-.04)/.96);xis=stepd((s-.04)/.96)/.96
    theta=polar*s+xi*(th(v)-polar)
    dt=polar+xis*(th(v)-polar)+xi*th(v,1)*vs;du=xi*th(v,1)*vu
    phi=v+phase;co=np.cos(phi);si=np.sin(phi);st=np.sin(theta);ct=np.cos(theta)
    d=np.stack([st*co,st*si,ct],-1);E=np.stack([-si,co,np.zeros_like(co)],-1);V=np.stack([ct*co,ct*si,-st],-1)
    ds=st[:,:,None]*vs[:,:,None]*E+dt[:,:,None]*V
    da=st[:,:,None]*vu[:,:,None]*E+du[:,:,None]*V
    return d,ds,da,float(vu.min()),float(np.min(polar+xis*(th(v)-polar)))

def invert(shape,coef,tree,sampled_normals,d):
    r=shape.r;_,ix=tree.query(d);ni=sampled_normals[ix];p=np.arctan2(ni[:,1],ni[:,0])-r.phase
    b=np.arcsin(np.clip(ni[:,2],-1,1));val=[];qkeep=[]
    for it in range(27):
        x,q=evaluate(shape,coef,p,b);n,P,M=frame(p,b,r.phase);den=dot(d,n)
        rad=dot(x,n)/np.maximum(den,.01);res=rad[:,None]*d-x;err=np.linalg.norm(res,axis=1)
        if err.max()<3e-9:break
        # Solve Q times the normal correction equals the tangential residual. An objective line search is unnecessary for isolated converged rays.
        A=q[:,0];B=q[:,1];C=q[:,2];det=A*C-B*B
        if det.min()<=0:raise ValueError(("nonpositive true shape at a ray query",float(det.min())))
        e=dot(res,P);f=dot(res,M);v=(C*e-B*f)/det;w=(A*f-B*e)/det
        rate=np.minimum(1.,(.07 if it<8 else .025)/np.maximum(1e-100,np.hypot(v,w)))
        if it>=12:rate*=.65
        rate=np.where(err>5e-10,rate,0.);old=unit(x);best=dot(old,d)
        step_ok=rate==0
        pn=p.copy();bn=b.copy()
        for ls in range(9):
            ix=np.flatnonzero(~step_ok)
            if not len(ix):break
            dn=v[ix,None]*P[ix]+w[ix,None]*M[ix];trial=unit(n[ix]+rate[ix,None]*dn)
            np0=np.arctan2(trial[:,1],trial[:,0])-r.phase;nb=np.arcsin(np.clip(trial[:,2],-1,1))
            nb=np.minimum(np.maximum(nb,r.lat(np0)+4e-14),np.pi/2-1e-8)
            test,qt=evaluate(shape,coef,np0,nb)
            # Compare Euclidean angular residuals to avoid subtracting dot products near exact coincidence.
            good=np.linalg.norm(unit(test)-d[ix],axis=1)<np.linalg.norm(old[ix]-d[ix],axis=1)
            pn[ix[good]]=np0[good];bn[ix[good]]=nb[good];step_ok[ix[good]]=True;rate[ix[~good]]*=.5
        p=pn;b=bn
    x,q=evaluate(shape,coef,p,b);n=frame(p,b,r.phase)[0]
    return x,n,q,np.linalg.norm(unit(x)-d,axis=1)


def finite_diam(points):
    # Exact for this sampled point cloud up to floating arithmetic. A box upper bounds all its point pairs.
    from scipy.spatial import cKDTree
    pts=np.vstack([points,points*[1,1,-1]])
    root=cKDTree(pts,leafsize=14).tree
    nodes=[]
    def build(t):
        i=len(nodes);nodes.append(None);ix=t.indices
        if t.split_dim<0:
            a=pts[ix].min(axis=0);b=pts[ix].max(axis=0);nodes[i]=(a,b,ix,None)
        else:
            l=build(t.lesser);r=build(t.greater);a=np.minimum(nodes[l][0],nodes[r][0]);b=np.maximum(nodes[l][1],nodes[r][1])
            nodes[i]=(a,b,None,(l,r))
        return i
    build(root);directions=np.vstack([np.eye(3),-np.eye(3),unit(np.random.default_rng(5231).normal(size=(72,3)))])
    lower=0.
    for d in directions:
        x=pts[np.argmax(pts@d)]
        for t in range(6):
            gap=np.sum((pts-x)**2,axis=1);j=int(np.argmax(gap));lower=max(lower,float(gap[j]));x=pts[j]
    active=[(0,0)];checks=0
    while active:
        j,k=active.pop();l0,h0,a,c=nodes[j];l1,h1,b,e=nodes[k];checks+=1
        dist=np.maximum(abs(l0-h1),abs(h0-l1))
        if dist@dist<=lower:continue
        if c is None and e is None:
            lower=max(lower,float(np.max(np.sum((pts[a,None,:]-pts[b[None,:],:])**2,axis=2))))
        elif j==k:
            active.extend([(c[0],c[0]),(c[0],c[1]),(c[1],c[1])])
        elif e is None or (c is not None and np.max(h0-l0)>=np.max(h1-l1)):
            active.extend([(c[0],k),(c[1],k)])
        else:active.extend([(j,e[0]),(j,e[1])])
    return [float(np.sqrt(lower)),checks]

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    files=[]
    for name,sha in cfg['members']:
        f=next(Path(sys.argv[3]).rglob(name))
        if hashlib.sha256(f.read_bytes()).hexdigest()!=sha:raise ValueError('unexpected member')
        files.append(np.load(f))
    raw,cap=files;u0=np.arange(len(raw['k']))*TAU/len(raw['k']);cr=Curve(raw,cfg['radius']);X,N,T,V,_,_,_,Np=cr.data(u0)
    speed=np.linalg.norm(cr.f(u0,1)[:,:3],axis=1);z=dict(raw);z.update(X=X,N=N,T=T,V=V,k=dot(Np,T)/speed,m=dot(Np,V)/speed)
    r=Mouth(z);coef=cap['coefficients'];shape=ConvexJoin(r,cr,json.loads(str(cap['parameters'])),cfg['radial'],cfg['modes'])
    warm=cap['position'].reshape(-1,3);wn=cap['normals'].reshape(-1,3);tree=cKDTree(unit(warm));reports=[]
    cap_diameter=finite_diam(np.vstack([warm,raw['X']]))
    for alpha in cfg['alphas']:
        sv=np.r_[.015,np.linspace(.035,.97,cfg['rows']),.983,.992];u=(np.arange(cfg['angles'])+.37)*TAU/cfg['angles']
        d,ds,du,ang_floor,lat_floor=target(r,sv,u,alpha)
        allx=[];alln=[];allq=[];err=[]
        for D in np.array_split(d.reshape(-1,3),cfg['batches']):
            x,n,q,e=invert(shape,coef,tree,wn,D);allx.extend(x);alln.extend(n);allq.extend(q);err.extend(e)
        x,n,q=[np.asarray(v).reshape(*d.shape[:2],3) for v in [allx,alln,allq]];e=np.asarray(err).reshape(d.shape[:2])
        sup=dot(n,x);den=dot(n,d);ray=sup/den
        dx=lambda dd:ray[:,:,None]*(dd-(dot(n,dd)/den)[:,:,None]*d)
        v=np.stack([dx(ds),dx(du)],axis=-2);G=v@v.swapaxes(-1,-2);H=G.mean(axis=1)
        C=np.linalg.inv(np.linalg.cholesky(H))[:,None];w=np.linalg.eigvalsh(C@G@C.swapaxes(-1,-2))
        hi=float(abs(w-1).max());rad=(q[:,:,0]+q[:,:,2]-np.hypot(q[:,:,0]-q[:,:,2],2*q[:,:,1]))/2
        row=dict(alpha=alpha,maximum_ray_residual=float(e.max()),unresolved_rays=int(np.sum(e>1e-7)),jacobian_factors=[ang_floor,lat_floor],
                 radial_normal_dot=float(den.min()),actual_gram_peak=hi,gram_rms=float(np.sqrt(np.mean((w-1)**2))),radius_min=float(rad.min()),
                 rolling_flow=float(dot((x-.296*n)*[1,1,.025],n).min()),double_radius=float(2*np.linalg.norm(x,axis=2).max()))
        reports.append(row)
        if len(reports)==1 or hi<min(z['actual_gram_peak'] for z in reports[:-1]):
            dest=out/'actual-ray-inverted-one-seat-rolling-cap-and-physical-gram.npz'
            np.savez_compressed(dest,s=sv,u=u,position=x,N=n,directions=d,world_columns=v,induced_metric=G,angular_mean=H,
                    radius_tensor=q,ray_error=e,alpha=alpha)
    (out/'true-spatial-ray-inverses-of-the-one-seat-rolling-cap.json').write_text(json.dumps(reports))
    print(json.dumps(dict(reflected_cap_and_rim_finite_diameter=cap_diameter,reports=reports,member=hashlib.sha256(dest.read_bytes()).hexdigest())),flush=True)
if __name__=='__main__':main()
