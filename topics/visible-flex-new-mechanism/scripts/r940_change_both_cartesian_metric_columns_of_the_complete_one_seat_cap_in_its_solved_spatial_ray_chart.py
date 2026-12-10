"""Physically change the complete Cartesian cap on a globally inverted spatial ray atlas."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.special import comb
from r940_globally_bracket_the_homogeneous_support_inverse_of_the_smaller_reflected_one_seat_cap import (
    Curve,Mouth,ConvexJoin,TAU,dot,step,stepd,frame,unit,target,invert,cKDTree)
from r940_invert_actual_spatial_rays_on_the_compact_smooth_maximum_cap_and_measure_the_complete_registered_metric import per

def target_jets(r,sv,uu,alpha):
    # Differentiate the same two explicitly positive scalar maps used in target().
    ref=TAU*np.arange(2048)/2048;X=unit(r.X(ref));phi=np.unwrap(np.arctan2(X[:,1],X[:,0]))
    off=phi[0];p=per(ref,phi-off-ref);th=per(phi-off,np.arccos(np.clip(X[:,2],-1,1)))
    P=.88*np.min(th(phi-off));s=sv[:,None];u=uu[None,:]
    def switch(start,w):
        t=np.clip((s-start)/w,0,1)
        return step(t),stepd(t)/w,13860*t**4*(1-t)**4*(1-2*t)/w**2
    k,ks,kss=switch(.08,alpha);h,hs,hss=switch(.04,.96)
    v=u+k*p(u);vs=ks*p(u);vu=1+k*p(u,1)
    vss=kss*p(u);vsu=ks*p(u,1);vuu=k*p(u,2)
    T=th(v);T1=th(v,1);T2=th(v,2);theta=P*s+h*(T-P)
    ts=P+hs*(T-P)+h*T1*vs;tu=h*T1*vu
    tss=hss*(T-P)+2*hs*T1*vs+h*(T2*vs*vs+T1*vss)
    tsu=hs*T1*vu+h*(T2*vs*vu+T1*vsu);tuu=h*(T2*vu*vu+T1*vuu)
    cb,sb=np.cos(theta),np.sin(theta);cp,sp=np.cos(v+off),np.sin(v+off)
    n=np.stack([sb*cp,sb*sp,cb],-1);E=np.stack([-sp,cp,0*cp],-1);V=np.stack([cb*cp,cb*sp,-sb],-1)
    j=lambda vi,ti:E*(sb*vi)[...,None]+V*ti[...,None]
    def two(vi,vj,ti,tj,vij,tij):
        return j(vij,tij)-n*(ti*tj+sb**2*vi*vj)[...,None]-V*(sb*cb*vi*vj)[...,None]+E*(cb*(ti*vj+tj*vi))[...,None]
    return np.array([n,j(vs,ts),j(vu,tu),two(vs,vs,ts,ts,vss,tss),two(vs,vu,ts,tu,vsu,tsu),two(vu,vu,tu,tu,vuu,tuu)])

def base(r,sv,u,alpha,x,N,Q):
    a=target_jets(r,sv,u,alpha);d,ds,du=a[:3]
    den=dot(d,N);rho=dot(x,N)/den
    p=np.arctan2(N[:,:,1],N[:,:,0])-r.phase;b=np.arcsin(np.clip(N[:,:,2],-1,1));_,E,M=frame(p,b,r.phase)
    rs=-rho*dot(N,ds)/den;ru=-rho*dot(N,du)/den
    xs=rs[:,:,None]*d+rho[:,:,None]*ds;xu=ru[:,:,None]*d+rho[:,:,None]*du
    A,B,C=np.moveaxis(Q,-1,0);det=A*C-B*B
    def two(ri,rj,di,dj,xi,xj,dij):
        e,f=dot(xi,E),dot(xi,M);g,h=dot(xj,E),dot(xj,M)
        ii=(C*e*g-B*(e*h+f*g)+A*f*h)/det
        rij=(-ii-ri*dot(N,dj)-rj*dot(N,di)-rho*dot(N,dij))/den
        return rij[:,:,None]*d+ri[:,:,None]*dj+rj[:,:,None]*di+rho[:,:,None]*dij
    return np.stack([x,xs,xu,two(rs,rs,ds,ds,xs,xs,a[3]),two(rs,ru,ds,du,xs,xu,a[4]),two(ru,ru,du,du,xu,xu,a[5])])

def basis(sv,u,degree,modes):
    from numpy.polynomial import Polynomial as Poly
    x=Poly([0.,1.]);z=x*x
    bank=[[] for j in range(6)]
    for k in range(modes+1):
        for j in range(degree+1):
            rad=x**k*comb(degree,j)*z**j*(1-z)**(degree-j+3)
            # Divide by an actual function bound solely for numerical conditioning.
            rad/=max(abs(rad(np.linspace(0,1,201))))
            rr,rrs,rrss=(rad.deriv(i)(sv)[:,None] for i in range(3))
            for phase in ([0] if not k else [0,np.pi/2]):
                c=np.cos(k*u-phase)[None,:];v=-k*np.sin(k*u-phase)[None,:]
                for t,val in zip(bank,[rr*c,rrs*c,rr*v,rrss*c,rrs*v,-k*k*rr*c]):t.append(val)
    return np.array([np.stack(x,axis=-1) for x in bank])

def fields(j):
    X,A,B,AA,AB,BB=j;w=np.cross(A,B);det=np.linalg.norm(w,axis=-1)
    N=w/det[:,:,None];G=np.stack([dot(A,A),dot(A,B),dot(B,B)],-1)
    II=np.stack([-dot(AA,N),-dot(AB,N),-dot(BB,N)],-1)
    return N,G,II,det

def full(w):
    a,b,c=np.moveaxis(w,-1,0)
    return np.stack([a,b,b,c],-1).reshape(w.shape[:-1]+(2,2))

def generalized(S,G):
    C=np.linalg.inv(np.linalg.cholesky(full(G)))
    vals,V=np.linalg.eigh(C@full(S)@C.swapaxes(-1,-2))
    return vals,C.swapaxes(-1,-2)@V

def measure(j,r):
    N,G,II,area=fields(j);H=G.mean(axis=1)[:,None,:]
    gv,gu=generalized(G,H);kv,ku=generalized(II,G)
    P=dot((j[0]-r*N)*[1,1,.025],N)
    d=2*np.linalg.norm(j[0],axis=2)
    a=dict(gram=float(np.max(abs(gv-1))),rms=float(np.sqrt(np.mean((gv-1)**2))),focal=float(np.max(abs(kv))*r),
           center_diameter=float(d.max()),flow=float(P.min()),positive_fraction=float(np.mean(kv[...,0]>0)),area_density_min=float(area.min()))
    return a,(N,G,II,H,gv,gu,kv,ku,P,d)

def pick(z,n):
    z=np.asarray(z);n=min(n,z.size);flat=z.ravel();return np.unravel_index(np.argpartition(-flat,n-1)[:n],z.shape)

def proposal(j,b,s,r,rho,dmax,flowmin,trust):
    st,info=measure(j,r);N,G,II,H,ev,U,kv,K,P,d=info
    p=b.shape[-1];rows=[];bounds=[]
    def emit(diff,baseline,ep=0.):
        diff=diff.reshape(len(diff),-1);rows.extend(np.column_stack([diff,np.full(len(diff),ep)]));bounds.extend(np.ravel(baseline))
    # The target derivative is the complete angular mean of the actual physical Gram derivative.
    A,B=j[1:3];bs,bu=b[1:3]
    DG=np.stack([2*bs[:,:,:,None]*A[:,:,None],bs[:,:,:,None]*B[:,:,None]+bu[:,:,:,None]*A[:,:,None],2*bu[:,:,:,None]*B[:,:,None]],axis=2)
    DH=DG.mean(axis=1)
    for m,sign in [(0,-1),(1,1)]:
        ii,jj=pick(sign*(ev[:,:,m]-1),125)
        a,c=U[ii,jj,:,m].T
        w=np.stack([a*a,2*a*c,c*c],axis=-1)
        diff=np.einsum('ij,ijpk->ipk',w,DG[ii,jj]-ev[ii,jj,m,None,None,None]*DH[ii])
        emit(sign*diff,-sign*(ev[ii,jj,m]-1),-1)
    def normals(ii,jj):
        A1=A[ii,jj];B1=B[ii,jj];N1=N[ii,jj];Ginv=np.linalg.inv(full(G[ii,jj]))
        # dN/dcoeff_{p,k}=-(A,B)G^{-1}(b_s,b_u)^T N_k.
        J=np.stack([A1,B1],-1)@Ginv
        V=J[:,:,0,None]*bs[ii,jj,None,:]+J[:,:,1,None]*bu[ii,jj,None,:]
        return -np.einsum('iap,ik->iapk',V,N1)
    for m,sign in [(0,-1),(1,1)]:
        ii,jj=pick(sign*kv[:,:,m],160);dn=normals(ii,jj);N1=N[ii,jj]
        a,c=K[ii,jj,:,m].T;w=np.stack([a*a,2*a*c,c*c],axis=-1)
        J2=np.stack([h[ii,jj] for h in j[3:]],axis=1);B2=np.stack([h[ii,jj] for h in b[3:]],axis=1)
        DS=-np.einsum('itp,ik->itpk',B2,N1)-np.einsum('ita,iapk->itpk',J2,dn)
        diff=np.einsum('it,itpk->ipk',w,DS-kv[ii,jj,m,None,None,None]*DG[ii,jj])
        emit(r*sign*diff,rho-sign*r*kv[ii,jj,m])
    ii,jj=pick(-P,95);dn=normals(ii,jj);W=np.array([1,1,.025]);N1=N[ii,jj];X=j[0,ii,jj]
    dp=b[0,ii,jj,:,None]*(N1*W)[:,None]+np.einsum('ij,ijpk->ipk',(X-2*r*N1)*W,dn)
    emit(-dp,P[ii,jj]-flowmin)
    ii,jj=pick(d,115);X=j[0,ii,jj];dd=2*b[0,ii,jj,:,None]*unit(X)[:,None]
    emit(dd,dmax-d[ii,jj])
    v=np.r_[np.zeros(3*p),1.]
    sol=linprog(v,A_ub=np.array(rows),b_ub=np.array(bounds),bounds=[(-trust,trust)]*(3*p)+[(0,None)],method='highs')
    return (sol.x[:-1].reshape(p,3) if sol.success else None),sol.message

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    fs=[]
    for f,sha in cfg['members']:
        path=next(Path(sys.argv[3]).rglob(f));assert hashlib.sha256(path.read_bytes()).hexdigest()==sha;fs.append(np.load(path))
    raw,cap,atlas=fs;uu=TAU*np.arange(len(raw['k']))/len(raw['k'])
    curve=Curve(raw,float(cap['radius']));x,n,t,v,_,_,_,np_=curve.data(uu);sp=np.linalg.norm(curve.f(uu,1)[:,:3],axis=1)
    rr=dict(raw);rr.update(X=x,N=n,T=t,V=v,k=dot(np_,t)/sp,m=dot(np_,v)/sp);rim=Mouth(rr)
    def prep(s,u,X,N,Q):
        j=base(rim,s,u,float(atlas['alpha']),X,N,Q);b=basis(s,u,cfg['degree'],cfg['modes']);return j,b
    if np.max(atlas['ray_error'])>1e-7:raise ValueError("unresolved source ray")
    s,u=atlas['s'],atlas['u'];j0,b=prep(s,u,atlas['position'],atlas['N'],atlas['radius_tensor'])
    if np.max(abs(j0[1:3].transpose(1,2,0,3)-atlas['world_columns']))>2e-7:raise ValueError("source first jets disagree")
    c=np.zeros((b.shape[-1],3));r=cfg['radius'];hist=[];j=j0.copy();tr=cfg['trust'];initial=measure(j,r)[0]
    for it in range(cfg['iterations']):
        old=measure(j,r)[0];dc,msg=proposal(j,b,s,r,cfg['focal_goal'],cfg['diameter'],cfg['flow'],tr)
        if dc is None:hist.append(dict(reason=msg));break
        accepted=False
        for frac in [1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125]:
            ct=c+frac*dc;jt=j0+np.einsum('tsup,pk->tsuk',b,ct);z=measure(jt,r)[0]
            if z['gram']+1e-8<old['gram'] and z['focal']<1 and z['flow']>cfg['flow'] and z['center_diameter']<cfg['diameter']:
                c=ct;j=jt;accepted=True;hist.append(dict(frac=frac,**z));break
        if not accepted:
            tr*=.23;hist.append(dict(reduce_trust=tr))
            if tr<2e-6:break
    # An independent ray mesh on the same physical reference, followed by the exact new Cartesian displacement.
    sv=np.r_[.003,np.linspace(.011,.974,cfg['check_rows']),.985,.993,.998]
    uz=(np.arange(cfg['check_angles'])+.113)*TAU/cfg['check_angles'];d=target(rim,sv,uz,float(atlas['alpha']))[0]
    shape=ConvexJoin(rim,curve,json.loads(str(cap['parameters'])),7,4);X=[];N=[];Q=[];ee=[]
    ref=cap['position'].reshape(-1,3);tre=cKDTree(unit(ref));wn=cap['normals'].reshape(-1,3)
    for dd in np.array_split(d.reshape(-1,3),cfg['batches']):
        x,n,q,e=invert(shape,cap['coefficients'],tre,wn,dd);X.extend(x);N.extend(n);Q.extend(q);ee.extend(e)
    X,N,Q=(np.array(a).reshape(d.shape) for a in (X,N,Q));ji,bi=prep(sv,uz,X,N,Q)
    valid=measure(ji+np.einsum('tsup,pk->tsuk',bi,c),r)[0]
    f=out/'actual-regular-cartesian-displacement-of-the-whole-small-single-seat-cap.npz'
    np.savez_compressed(f,coefficients=c,alpha=atlas['alpha'],chart_source=cfg['members'][2][1],degree=cfg['degree'],modes=cfg['modes'])
    fullres=dict(start=initial,working=measure(j,r)[0],independent=valid,independent_ray_residual=max(ee),history=hist,member=hashlib.sha256(f.read_bytes()).hexdigest())
    (out/'whole-small-cap-physical-directions-and-independent-gram-and-reach-conditions.json').write_text(json.dumps(fullres))
    print(json.dumps(dict(start=initial,working=fullres['working'],independent=valid,independent_ray_residual=max(ee),accepted=sum('frac' in h for h in hist),member=fullres['member'])),flush=True)
if __name__=='__main__':main()
