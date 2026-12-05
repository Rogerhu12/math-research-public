"""Compact support changes of the actual two-jets near several distinct moving curvature peaks."""
import numpy as np
from scipy.optimize import linprog
from scipy import sparse
import r939_clip_the_actual_five_moving_bridges_to_their_polar_ball_and_reclose_both_physical_mirrors_and_the_annular_area_at_true_bearing as geo

PER=2*np.pi

def fold(a):return np.arccos(np.clip(np.cos(2*a),-1,1))/2

def one(z,u,site):
    zc,uc,rz,ra,expo1,expo2=site;J=geo.Jet
    def mon(x,k):
        if k==0:return x*0+1.
        if k==1:return x
        return x*x*.5
    def kernel(x):
        positive=np.maximum(0.,1-x.a[0]**2)
        return x.chain(positive**4,-8*x.a[0]*positive**3,48*x.a[0]**2*positive**2-8*positive**3)
    dz=J(z-zc,1.);base=kernel(dz/rz)*mon(dz,expo1)
    # The absolute angular width is smaller than the distance to either mirror. Four images preserve both complete paths.
    A=J(u*0)
    for sign in (1.,-1.):
        for off in (0.,np.pi):
            delta=(u-sign*uc-off+np.pi)%PER-np.pi
            y=J(sign*delta,0.,sign)
            A=A+kernel(y/ra)*mon(y,expo2)
    V=base*A;h,hz,hu,hzz,hzu,huu=V.a
    return np.stack((h,hz,hzz,hu,hzu,h+huu))

def summed(z,u,sites,co):
    a=np.zeros((6,len(z)))
    for b,c in zip(sites,co):
        if c:
            keep=(abs(z-b[0])<b[2]) & (abs(fold(u)-b[1])<b[3])
            if keep.any():a[:,keep]+=c*one(z[keep],u[keep],b)
    return a

def spatial_rows(w,z,u,me):
    H=w.support(z,u)
    return H+geo.mirror_change(z,u,w.p.lo,w.p.hi,me)

def grid(w,op,layout):
    from r939_choose_two_physical_area_directions_inside_both_support_curvature_pencils_and_integrate_the_actual_annular_area_until_the_mirror_preserving_root_closes import model
    grid=model.old.compare.angular_grid(w,*layout);sites=np.array(op['parent_peaks'][int(round(4*w.p.t))])
    z,phi=np.meshgrid(np.linspace(-.03,.03,11),np.linspace(-.067,.067,11),indexing='ij')
    Z=np.clip((sites[:,0,None]+z.ravel()).ravel(),w.p.lo,w.p.hi)
    return np.r_[grid[0],Z],np.r_[grid[1],(sites[:,1,None]+phi.ravel()).ravel()%PER]

def work(w,me,level,op,layout,maximum):
    p=w.p;z,u=grid(w,op,layout);U=fold(u);H=spatial_rows(w,z,u,me);g=geo.physical(H,z,u,p,level)
    score=abs(g['K']).max(axis=1);rank=np.argsort(-score);centers=[]
    for j in rank:
        if not p.lo+.013<z[j]<p.hi-.013:continue
        if not .027<U[j]<np.pi/2-.027:continue
        if any(((z[j]-a)/.045)**2+((U[j]-b)/.105)**2<1 for a,b in centers):continue
        centers.append([float(z[j]),float(U[j])])
        if len(centers)>=maximum:break
    sites=[]
    for a,b in centers:
        for wr,wa in ((.053,.142),(.111,.241)):
            dz=min(wr,.94*min(a-p.lo,p.hi-a));du=min(wa,.94*min(b,np.pi/2-b))
            for m,n in ((2,0),(1,1),(0,2)):
                sites.append((a,b,dz,du,m,n))
    samples=np.arange(len(z));relevant=score>min(2.56,score.max()-.14)
    relevant|=(samples%13==0)
    ids=samples[relevant];keys=np.stack((np.round(z[ids]/.0045),np.round(U[ids]/.008)),axis=1)
    _,first=np.unique(keys,axis=0,return_index=True);idx=ids[first]
    zz=z[idx];aa=u[idx];terms=[];direct=[]
    for v in sites:
        d=one(zz,aa,v);eps=2e-4
        plus=geo.physical(H[:,idx]+eps*d,zz,aa,p,level)['K'];minus=geo.physical(H[:,idx]-eps*d,zz,aa,p,level)['K']
        terms.append((plus-minus)/(2*eps));direct.append(d[5])
    nv=len(sites);K=g['K'][idx].ravel();D=np.stack(terms,axis=-1).reshape(-1,nv)
    upper=[];constants=[]
    def put(A,rhs,eta):
        upper.append(sparse.csr_matrix(np.c_[A,eta*np.ones(len(rhs))]));constants.extend(rhs)
    put(D,-K,-1.);put(-D,K,-1.)
    put(-np.stack(direct,axis=1),H[5,idx]-.195,0.)
    opt=linprog(np.r_[np.zeros(nv),1.],A_ub=sparse.vstack(upper),b_ub=constants,
                bounds=[(-.13,.13)]*nv+[(0,10.)],method='highs')
    if not opt.success:raise ValueError(opt.message)
    co=opt.x[:-1];change=summed(z,u,sites,co);summary=[]
    baseline=np.max(score);best=(baseline,0.)
    for t in (1.,.65,.32,.15,.055):
        try:
            f=geo.physical(H+t*change,z,u,p,level)
            peak=np.max(abs(f['K']));ok=f['horizontal'].min()>0.
            summary.append(dict(rate=t,peak=peak,min_horizontal=f['horizontal'].min(),min_rho=np.min(H[5]+t*change[5])))
            if ok:best=min(best,(float(peak),t))
        except ValueError as e:summary.append(dict(rate=t,error=str(e)))
    return sites,best[1]*co,dict(base=baseline,selected=best,linear=opt.fun,cells=len(idx),sites=centers,trials=summary)
