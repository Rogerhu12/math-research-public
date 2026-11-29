"""Fit an actual positive determinant-constrained target to the complete angular samples of the registered surface."""
import numpy as np
from r885_complete_named_scientific_operands import aid,sha,raw
from r930_registered_cartesian_surface_and_full_orbit import metric
from r933_two_positive_area_inverses_and_physical_pullback import fixed_tensor


def error(u,v,d,x,y):
    if y<=0:return np.inf
    z=np.hypot(u-x,v-y)/(2*np.sqrt(v*y))
    k=(z+np.hypot(z,1.))**2
    return float(np.max(np.maximum(d*k-1.,1.-d/k)))


def disks(u,v,d,eta):
    k=(1+eta)/d
    if eta<1:k=np.minimum(k,d/(1-eta))
    if np.any(k<1):return None
    c=np.stack((u,.5*v*(k+1./k)),axis=-1)
    r=.5*v*(k-1./k)
    return c,r


def witness(c,r,previous):
    # A nonempty intersection either contains one disk's center, or has an
    # exposed vertex at the intersection of two circle boundaries.
    tol=16*np.finfo(float).eps*max(1.,np.max(abs(c)),np.max(r))
    def ok(x):return np.isfinite(x).all() and x[1]>0 and np.all(np.hypot(c[:,0]-x[0],c[:,1]-x[1])<=r+tol)
    for z in (previous,*c):
        if ok(z):return z
    for j,(a,ra) in enumerate(zip(c,r,strict=True)):
        h=c[j+1:]-a;dist=np.hypot(h[:,0],h[:,1]);rb=r[j+1:]
        active=(dist>0)&(dist<=ra+rb+tol)&(dist>=np.abs(ra-rb)-tol)
        for i in np.flatnonzero(active):
            v=h[i]/dist[i]
            t=(dist[i]+(ra-rb[i])*(ra+rb[i])/dist[i])/2
            if abs(t)>ra+tol:continue
            b=np.sqrt(max(0.,(ra-t)*(ra+t)))*np.array([-v[1],v[0]])
            p=a+t*v
            if ok(p+b):return p+b
            if ok(p-b):return p-b
    return None


def minimax(g,m,u0,v0):
    G=g[:,1,1];F=g[:,0,1];mu=np.sqrt(np.linalg.det(g))
    if not np.isfinite(g).all() or not np.isfinite(mu).all() or min(m,v0,mu.min(),G.min())<=0:
        raise ArithmeticError('degenerate true angular material')
    # Translation and common dilation preserve the half-plane invariant.
    u=(F/G-u0)/v0;v=(mu/G)/v0;d=mu/m
    best=np.array([0.,1.]);hi=error(u,v,d,*best);old=hi;lo=max(0.,float(np.max(abs(d-1.))))
    for _ in range(35):
        if hi-lo<=max(2.e-13,2.e-12*hi):break
        mid=(lo+hi)/2;D=disks(u,v,d,mid)
        if D is None:lo=mid;continue
        z=witness(*D,best)
        if z is None:lo=mid;continue
        actual=error(u,v,d,*z)
        if actual<hi:hi=actual;best=z
        if actual>mid+max(2.e-13,2.e-12*mid):lo=mid
    return dict(delta_u=float(v0*best[0]),ratio_v=float(best[1]),verified_finite_error=hi,
                angular_average_error=old,bisection_lower_estimate=lo,strict_lower_bound_certified=False)


def choose(W,knots,angles,active=(0.,1.)):
    a,b=map(float,active)
    if not 0<=a<b<=1:raise ValueError('invalid active metric interval')
    t=np.unique(np.r_[np.asarray(knots,float),a,b]);p=np.asarray(angles,float)
    if t.ndim!=1 or t[0]!=0 or t[-1]!=1 or np.any(np.diff(t)<=0) or len(p)<3:
        raise ValueError('invalid full material fit')
    def compute():
        base=W.reference(t);g=metric(W.orbit(t[:,None],p[None,:],0.)['six'])
        u0=base['F']/base['G'];v0=base['m']/base['G']
        res=[minimax(h,m,u,v) for h,m,u,v in zip(g,base['m'],u0,v0,strict=True)]
        du=[r['delta_u'] for r in res];rv=[r['ratio_v'] for r in res]
        for j,y in enumerate(t):
            if y<=a or y>=b:du[j]=0.;rv[j]=1.
        return dict(knots=t.tolist(),du=du,v_ratio=rv,angles=p.tolist(),measured=res,
                    target_source=W.desc,hard_order=4,active=[a,b],source_identity=sha(raw(W.desc)))
    return W.book.unit('finite_registered_fixed_area_hyperbolic_disk_intersections_for_material_selection',
                       [W.tag(),aid(t),aid(p),a,b],compute)


def evaluate(data,t,base):
    knots=np.asarray(data['knots'],float);pos=np.clip(np.searchsorted(knots,t,side='right')-1,0,len(knots)-2)
    z=(np.asarray(t)-knots[pos])/(knots[pos+1]-knots[pos]);b=z**5*(126+z*(-420+z*(540+z*(-315+70*z))))
    def interp(a):
        v=np.asarray(a)
        return v[pos]+(v[pos+1]-v[pos])*b
    w=interp(data['v_ratio']);d=interp(data['du'])
    if np.min(w)<=0 or not np.isfinite(np.r_[w.ravel(),d.ravel()]).all():raise ArithmeticError('invalid target ratio')
    G=base['G']/w;F=G*(base['F']/base['G']+d);m=base['m']
    return dict(G=G,F=F,m=m,M=fixed_tensor(G,F,m),angles=base['angles'],weights=base['weights'],
                underlying=base['source_tag'],choice='fixed positive determinant minimax radial tensor')


class FrozenTarget:
    def __init__(self,W,data):
        if W.frozen is not None or data['source_identity']!=sha(raw(W.desc)):
            raise ValueError('the material must keep its exact chosen source')
        self.world=W;self.data=data;self.desc=dict(W.desc,material_disk_selection=data)
    def __getattr__(self,name):return getattr(self.world,name)
    def tag(self):return self.world.tag()+['common_positive_area_disk_target',sha(raw(self.data))]
    def reference(self,y):
        t=np.asarray(y,float)
        return self.book.unit('fixed_full_annular_tensor_reconstructed_after_disk_selection',
            [self.tag(),aid(t)],lambda:evaluate(self.data,t,self.world.reference(t)))
