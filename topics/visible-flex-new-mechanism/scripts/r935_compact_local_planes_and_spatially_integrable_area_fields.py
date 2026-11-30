"""Compact planar variations at different fixed heights on the two independently embedded annuli."""
from types import SimpleNamespace
from numpy.polynomial import Polynomial
import numpy as np

from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import Basis

JETS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def periodic(d):
    return (d+np.pi)%(2*np.pi)-np.pi


class Patch:
    def __init__(self,y,p,wy,wp,degree):
        if not 0<y-wy<y+wy<1 or not 0<wp<np.pi:raise ValueError('invalid open chart around a material point')
        self.desc=[float(y),float(p),float(wy),float(wp),int(degree)]
        self.size=(degree+1)**2
        gate=Polynomial([1.,0.,-1.])**3
        self.polys=[[ (gate*Polynomial([0.]*j+[1.])).deriv(k) for j in range(degree+1)] for k in range(3)]
    def matrices(self,y,p):
        y,p=np.broadcast_arrays(y,p);a,b,wy,wp,_=self.desc
        u=(y.ravel()-a)/wy;v=periodic(p.ravel()-b)/wp
        inside=(abs(u)<1)&(abs(v)<1)
        u=np.clip(u,-1.,1.);v=np.clip(v,-1.,1.)
        r=[np.column_stack([z(u) for z in pol])/wy**k for k,pol in enumerate(self.polys)]
        t=[np.column_stack([z(v) for z in pol])/wp**k for k,pol in enumerate(self.polys)]
        return [(r[i][:,:,None]*t[j][:,None,:]).reshape(len(u),-1)*inside[:,None] for i,j in JETS]
    def nodes(self,order):
        a,b,wy,wp,_=self.desc;s,w=np.polynomial.legendre.leggauss(order)
        y,p=np.meshgrid(a+wy*s,b+wp*s,indexing='ij')
        return y.ravel(),p.ravel(),(wy*wp*w[:,None]*w[None,:]).ravel()


class Atlas:
    def __init__(self,breaks,n,patches):
        self.bulk=Basis(breaks,n);self.patches=[Patch(*p) for p in patches]
        self.offset=np.cumsum([self.bulk.raw.size]+[p.size for p in self.patches],dtype=int)
        self.raw=SimpleNamespace(size=int(self.offset[-1]));self.count=3*self.raw.size
        self.name=['registered Cartesian spline and compact variable planar patches',self.bulk.name,[p.desc for p in self.patches]]
    def jet(self,y,p,q):
        y,p=np.broadcast_arrays(y,p);q=np.asarray(q)
        out=self.bulk.jet(y,p,q[:self.offset[0]]) if np.any(q[:self.offset[0]]) else np.zeros((*y.shape,6,3))
        for j,h in enumerate(self.patches):
            sub=q[self.offset[j]:self.offset[j+1]]
            if np.any(sub):out+=np.stack([m@sub for m in h.matrices(y,p)],axis=1).reshape(out.shape)
        return out


def normalized(Z):
    return Z/np.linalg.norm(Z,axis=-1,keepdims=True)


def geometry(W,y,p):
    r,_,_,m,_=W.base.radial_data(y)
    X=W.orbit(y,p,0.)['six'].reshape(-1,6,3)
    T=X[:,1:3]/np.stack((m,r),axis=1)[:,:,None]
    return T,m,r


def locate(W,samples,count,fixed,width):
    y,p=np.meshgrid(*samples,indexing='ij');y=y.ravel();p=p.ravel()
    T,_,_=geometry(W,y,p);ev=np.linalg.eigvalsh(T@T.swapaxes(1,2))
    score=np.max(abs(ev-1.),axis=1)
    sites=[];wy,wp=width
    for i in np.argsort(-score,kind='stable'):
        if not 0<y[i]-wy<y[i]+wy<fixed:continue
        if any(((y[i]-a)/wy)**2+(periodic(p[i]-b)/wp)**2<1.35 for a,b in sites):continue
        sites.append([float(y[i]),float(p[i])])
        if len(sites)>=count:break
    return sites


def planar_field(W,patch,orders,angle_weight,bend_weight,trust):
    sample=[]
    for n in orders:
        y,p,w=patch.nodes(n);T,m,r=geometry(W,y,p)
        sample.append((T,m,r,w,patch.matrices(y,p)))
    a,b,_,_,_=patch.desc;T0,_,_=geometry(W,np.array([a]),np.array([b]))
    t=normalized(T0[0,1]);normal=normalized(np.cross(T0[0,0],T0[0,1]));t2=normalized(np.cross(normal,t))
    tested=[]
    for offset in (np.zeros(3),.45*t,-.45*t,.45*t2,-.45*t2,.28*(t+t2),-.28*(t-t2)):
        u=normalized(normal+offset);j=np.argmin(abs(u));v=normalized(np.cross(np.eye(3)[j],u));plane=np.stack((v,np.cross(u,v)),axis=1)
        worst=0.;diag=[]
        for T,m,r,w,_ in sample:
            h=T@u;k=np.eye(2)[None]-h[:,:,None]*h[:,None,:];small=float(np.min(np.linalg.eigvalsh(k)))
            if small<=.025:break
            P=T@plane;sg=np.linalg.det(P)
            true=float(w@(m*r*sg));desired=float(w@(m*r*np.sqrt(np.linalg.det(k))))
            if np.min(sg)<=0 or desired<=0:break
            diag.append([small,true,desired]);worst=max(worst,abs(true/desired-1.))
        if len(diag)==len(sample):tested.append((worst,u,plane,diag))
    if not tested:return None,dict(reason='no positive sampled fixed-height chart',patch=patch.desc)
    _,u,plane,diag=min(tested,key=lambda d:d[0]);A=[];rhs=[];cost=[];ncoef=patch.size
    for T,m,r,w,B in sample:
        h=T@u;Linv=np.linalg.inv(np.linalg.cholesky(np.eye(2)[None]-h[:,:,None]*h[:,None,:]))
        P=Linv@(T@plane);V=Linv@np.stack((B[1]/m[:,None],B[2]/r[:,None]),axis=1)
        karea=np.sqrt(1.-np.sum(h*h,axis=1));wg=w*m*r*karea;ww=np.sqrt(wg/wg.sum()/len(sample))
        v0,v1=V[:,0],V[:,1]
        def add(C,Z,weight=1.):
            A.append(ww[:,None]*weight*C);rhs.append(ww*weight*Z)
        add(np.c_[v0,-v1],-P[:,0,0]+P[:,1,1]);add(np.c_[v1,v0],-P[:,1,0]-P[:,0,1])
        a=P[:,0,0]+P[:,1,1];b=P[:,0,1]-P[:,1,0];d=np.hypot(a,b)
        if np.min(d)<=0:raise ArithmeticError('singular local oriented polar factor')
        a=a/d;b=b/d;zero=np.zeros_like(v0)
        add(np.c_[v0,zero],a-P[:,0,0],angle_weight);add(np.c_[zero,v0],b-P[:,0,1],angle_weight)
        add(np.c_[v1,zero],-b-P[:,1,0],angle_weight);add(np.c_[zero,v1],a-P[:,1,1],angle_weight)
        for B2,den in ((B[3],m*m),(B[4],m*r),(B[5],r*r)):
            H=B2/den[:,None];add(np.c_[H,zero],np.zeros(len(m)),bend_weight);add(np.c_[zero,H],np.zeros(len(m)),bend_weight)
        cost.append(float(wg@((P[:,0,0]-P[:,1,1])**2+(P[:,1,0]+P[:,0,1])**2)))
    A=np.concatenate(A);rhs=np.concatenate(rhs)
    aug=np.vstack((A,.0001*np.eye(2*ncoef)));v=np.linalg.lstsq(aug,np.r_[rhs,np.zeros(2*ncoef)],rcond=1.e-10)[0]
    coeff=np.column_stack(np.split(v,2))@plane.T
    scale=min(1.,trust/max(1.e-15,float(np.linalg.norm(coeff,axis=1).max())))
    coeff*=scale
    stats=dict(patch=patch.desc,axis=u.tolist(),positive_axis_choices=len(tested),signed_projected_and_required_areas=diag,
        anti_conformal_energies=cost,linear_cost_before=float(rhs@rhs),linear_cost_after=float(np.sum((scale*(A@v)-rhs)**2)),
        height_drift=float(np.max(abs(coeff@u))),coefficient_scale=scale,continuous_certificate=False)
    return coeff,stats
