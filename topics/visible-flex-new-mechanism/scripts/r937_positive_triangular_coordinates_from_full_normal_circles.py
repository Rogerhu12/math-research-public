"""Fit two compact, globally positive material maps to the measured interior normal circles."""
from fractions import Fraction as Q
import numpy as np
from scipy.interpolate import BSpline
from r937_positive_meridian_arclength_maps_on_the_actual_material_labels import Meridian,angular


class NormalMap:
    """An increasing radial fibre map followed by an increasing angular fibre map."""
    def __init__(self,left,right,knots,rc,ac):
        self.radial=Meridian(left,right,knots,rc)
        self.left,self.right,self.span=left,right,right-left
        self.knots,self.rc,self.ac=np.array(knots),np.array(rc),np.array(ac)
        self.sp=BSpline(self.knots,np.pad(ac,((4,4),(0,0))),3,extrapolate=False)
        k=self.radial.freq
        self.angular_floor=min([Q(1)]+[1-sum(int(j)*abs(Q.from_float(float(v))) for j,v in zip(k,row,strict=True))
                                         for row in self.ac])
        if self.angular_floor<=0 or not np.isfinite(self.ac).all():
            raise ValueError('angular derivative controls did not certify a positive periodic map')
        self.floor=self.angular_floor*self.radial.floor

    def at(self,t,p):
        z,J,H=self.radial.at(t,p);r,a=z.T
        A=np.broadcast_to(np.eye(2),(len(r),2,2)).copy()
        B=np.zeros((len(r),2,2,2));use=(r>self.left)&(r<self.right)
        if np.any(use):
            x=(r[use]-self.left)/self.span
            rows=[self.sp(x,nu=k)/self.span**k for k in range(3)]
            trig=[angular(a[use],self.radial.freq,self.radial.sine,k) for k in range(3)]
            d=lambda i,j:np.einsum('ni,ni->n',rows[i],trig[j])
            z[use,1]+=d(0,0);A[use,1,0]=d(1,0);A[use,1,1]+=d(0,1)
            B[use,1,0,0]=d(2,0);B[use,1,0,1]=B[use,1,1,0]=d(1,1);B[use,1,1,1]=d(0,2)
        return z,A@J,np.einsum('nij,njkl->nikl',A,H)+np.einsum('nijk,njl,nkm->nilm',B,J,J)


class Chain:
    def __init__(self,inner,outer):
        self.inner,self.outer=inner,outer;self.left=inner.left;self.right=inner.right
        self.span=inner.span;self.floor=inner.floor*outer.floor
    def at(self,t,p):
        x,A,B=self.inner.at(t,p);y,J,H=self.outer.at(*x.T)
        return y,J@A,np.einsum('nij,njkl->nikl',J,B)+np.einsum('nijk,njl,nkm->nilm',H,A,A)


def undo_radial(parent,t,p):
    if not parent.moving:return t.copy()
    lo=np.full(t.shape,parent.left);hi=np.full(t.shape,parent.right)
    use=(t>parent.left)&(t<parent.right)
    for _ in range(48):
        mid=(lo+hi)/2
        a=parent.at(mid,p)[0][:,0].reshape(t.shape)
        lo,hi=np.where(a<t,mid,lo),np.where(a>=t,mid,hi)
    return np.where(use,(lo+hi)/2,t)


def fit_normal(nodes,labels,raw_to_old,parent,right,modes):
    left=nodes[0];span=right-left
    if len(nodes)<6 or span<.002:raise ValueError('normal grid too short for a clamped map')
    a=np.broadcast_to(nodes[:,None],labels.shape);p=labels.copy()
    # Match the image of the rays in the existing parent registration, including
    # a retained positive radial warp when present. Angular lifts are real.
    r=undo_radial(parent,*raw_to_old.reshape(-1,2).T).reshape(p.shape)
    theta=raw_to_old[:,:,1]
    width=nodes[-1]-left
    # The shooting data remain unchanged near the lower collar. A compact
    # transition switches off the proposed map at the independent outer rim.
    x=np.clip((a-left)/width,0,1)
    w=np.clip((1-x)/.35,0,1);w=w**3*(10-15*w+6*w*w)
    term_r=w*(r-a)/span;term_phi=w*((theta-p+np.pi)%(2*np.pi)-np.pi)
    t0=np.linspace(nodes[-1],right,13)[1:]
    aa,pp=np.meshgrid(t0,2*np.pi*np.arange(labels.shape[1])/labels.shape[1],indexing='ij')
    a=np.r_[a.ravel(),aa.ravel()];p=np.r_[p.ravel(),pp.ravel()]
    b=np.r_[term_r.ravel(),np.zeros(aa.size)]
    c=np.r_[term_phi.ravel(),np.zeros(aa.size)]
    knots=np.r_[[0.]*3,np.unique(np.r_[0.,1.,np.linspace(0,1,15),.003,.01,.024,.043,.068,.105,.153,.22,.32,.64,.76,.91,.97]),[1.]*3]
    K=BSpline(knots,np.eye(len(knots)-4)[:,4:-4],3,extrapolate=False)
    f=np.r_[0,np.repeat(np.arange(1,modes+1),2)];sin=np.r_[False,np.tile([False,True],modes)]
    def regress(t,value):
        rr=K(np.clip((t-left)/span,0,1));tt=angular(p,f,sin,0)
        A=(rr[:,:,None]*tt[:,None,:]).reshape(len(value),-1)
        co=np.linalg.lstsq(A,value,rcond=1.e-7)[0]
        return co.reshape(rr.shape[1],len(f)),A@co
    rc,dr=regress(a,b)
    ac,da=regress(a+span*dr,c)
    return knots,rc,ac,dict(radial_rms=float(np.linalg.norm(dr-b)/np.sqrt(len(b))),
                            angle_rms=float(np.linalg.norm(da-c)/np.sqrt(len(c))),target_radius=float(nodes[-1]))
