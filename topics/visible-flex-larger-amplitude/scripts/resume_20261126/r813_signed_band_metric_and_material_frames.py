#!/usr/bin/env python3
"""Full signed cap-to-cap geometry of both R813 inputs, with the real two-jets and Euclidean frame."""
from functools import lru_cache
import numpy as np
from scipy.optimize import brentq
from r742_tilted_disk_two_jets import J
from r808_balanced_two_caps_and_whole_graph import material
from r810_preloaded_central_and_full_sewing import initial_jets,guide_at

R=material.B+material.L0
W=material.B+material.T

def dot(x,y):return np.sum(x*y,axis=-1)

def full_jets(s,w,o,pre,guide=None):
    s,w=np.broadcast_arrays(np.asarray(s,float),np.asarray(w,float));shape=s.shape;s=s.ravel();w=w.ravel();out=np.empty((len(s),6,3))
    for sign in (-1,0,1):
        use=(w < -material.B) if sign<0 else ((w>material.B) if sign else (abs(w)<=material.B))
        ix=np.flatnonzero(use);ch=('roll0+' if sign>0 else 'roll0-') if sign else 'center'
        for k in range(0,len(ix),512):
            sl=ix[k:k+512];x=s[sl];t=sign*w[sl]-material.B if sign else w[sl]
            native=('round+' if sign>0 else 'round-') if sign else 'center'
            z=initial_jets(ch,x,t,o,pre) if guide is None else guide.field(native,x,t)
            if sign<0:z=z*np.array([1,1,-1,1,-1,1])[None,:,None]
            out[sl]=z
    return out.reshape(shape+(6,3))

def frame(F):
    t=F[...,1,:];v=F[...,2,:];a=np.linalg.norm(t,axis=-1);e=t/a[...,None];b=dot(e,v)
    f=v-b[...,None]*e;c=np.linalg.norm(f,axis=-1);f=f/c[...,None]
    U=np.stack((e,f,np.cross(e,f)),axis=-1)
    return a,b,c,U

def ortho(h,a,b,c):
    ss,sw,ww=np.moveaxis(h,-1,0);return np.stack((ss/a**2,(sw-b*ss/a)/(a*c),(ww-2*b/a*sw+(b/a)**2*ss)/c**2),axis=-1)

def coordinate(h,a,b,c):
    l,m,n=np.moveaxis(h,-1,0)
    return np.stack((a*a*l,a*(b*l+c*m),b*b*l+2*b*c*m+c*c*n),axis=-1)

def second(F):
    a,b,c,U=frame(F);return ortho(np.einsum('...ij,...j->...i',F[...,3:,:],U[...,2]),a,b,c)

def stress(b):
    return np.stack((b[...,2],-np.sqrt(2)*b[...,1],b[...,0]),axis=-1)

def curv_from_stress(sigma):
    return np.stack((sigma[...,2],-sigma[...,1]/np.sqrt(2),sigma[...,0]),axis=-1)

def axes(o,ns,nw):
    P=4*material.quarter(o);Q=P/4
    def xx(s):
        (x,nx),_=material.section(J(np.asarray(s)),o);return float(x.v+material.end(o)[1]*nx.v)
    edges=np.array([[brentq(lambda s:xx(s)-x,0,2*Q) for x in (.30,.55)],
                    [brentq(lambda s:xx(s)-x,2*Q,P) for x in (.55,.30)]])
    # A common central section and both true clock junctions occur in the physical grid.
    raw=np.sort(np.r_[np.linspace(0.,P,ns+1),edges.ravel()])
    sn=raw[np.r_[True,np.diff(raw)>2e-10]];sn[-1]=P
    wc=np.linspace(-material.B,material.B,nw+1);wu=material.B+np.linspace(0,material.L0,nw+1)
    wn=np.unique(np.r_[-wu,wc,wu]);return sn,wn,edges

@lru_cache(maxsize=24)
def cap_clock_rays(o,pre):
    knots={0.,1.18}
    for start,span in ((0.,.08),(.08,.25),(.38,.25),(.63,.25),(.93,.25)):
        knots.update(start+span*np.array([0.,.01,.99,1.]))
    if pre:knots.update(.345+.03*np.array([0.,.01,.99,1.]))
    q=np.asarray(sorted(knots));xs=np.unique(np.r_[1.18-q,q-1.18])
    Q=material.quarter(o);d=material.mer(J(np.asarray(material.L0)),o)[1].v
    def f(s):
        (x,nx),_=material.section(J(np.asarray(s)),o);return float(x.v+d*nx.v)
    return np.asarray(sorted([brentq(lambda s:f(s)-x,left,right)
        for x in xs for left,right in ((0,2*Q),(2*Q,4*Q))]))

def radial_breaks():
    e=material.E
    z=material.B+np.array([0,.25*e,.5*e,e,material.L0-e,material.L0-.5*e,material.L0-.25*e,material.L0])
    return np.r_[-z,z]

def quad_axis(test,extra=()):
    raw=np.sort(np.r_[test,np.asarray(extra,float)]);b=raw[np.r_[True,np.diff(raw)>2.e-12]];lo=b[:-1];hi=b[1:]
    a=np.array([.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)])
    q=(lo[:,None]+(hi-lo)[:,None]*a).ravel();wt=np.repeat((hi-lo)/2,2)
    cell=np.clip(np.searchsorted(test,q)-1,0,len(test)-2);step=test[cell+1]-test[cell]
    return q,wt,cell,(q-test[cell])/step,step

def weights(w):
    out=[(np.ones_like(w),np.zeros_like(w))]
    for lo,hi in ((-R,-material.B),(-material.B,material.B),(material.B,R)):
        t=(w-lo)/(hi-lo);v=np.clip(3*t-1,0,1);select=(t>1/3)&(t<2/3)
        y=np.where(select,64*v**3*(1-v)**3,0.)
        dy=np.where(select,576*v**2*(1-v)**2*(1-2*v)/(hi-lo),0.)
        out.append((y,dy))
    return out

@lru_cache(maxsize=640)
def lip_flux(guide,s,order,pre):
    """The two prescribed real .006 lips on this material ray, in the cap curvature frame."""
    x,wt=material.rule(order);dw=material.T-material.L0;v=R+dw*(x+1)/2;total=0.
    for sign in (-1,1):
        F=full_jets(s+np.zeros_like(v),sign*v,order,pre,guide);a,b,c,U=frame(F)
        D=second(F);G=b*b+c*c
        # Tangent in material w direction and conormal toward material s.
        mix=(b*c*(D[...,0]-D[...,2])+(c*c-b*b)*D[...,1])/G
        total+=dw/2*np.sum(wt*mix*np.sqrt(G))
    return float(total)
