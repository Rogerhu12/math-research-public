"""A common quadrature for radial metric moments and their full physical derivatives."""
from functools import lru_cache
import argparse
import numpy as np
from scipy.special import roots_legendre
from two_cuff_fifth import FifthShell

@lru_cache(maxsize=16)
def quadrature(order):
    # Normalized angle u/pi; the compact outer source has breaks 1/3,2/3,
    # and its high derivatives concentrate just inside their support.
    cut=[0,1/6,1/3]
    cut.extend(.5+a/6 for a in (-.96,-.90,-.78,-.55,0,.55,.78,.90,.96))
    cut.extend((2/3,5/6,1))
    pt,w=roots_legendre(order)
    nodes=[];weights=[]
    for l,h in zip(cut,cut[1:]):
        nodes.extend(np.pi*(l+(pt+1)*(h-l)/2))
        weights.extend(w*(h-l)/2)
    return np.array(nodes),np.array(weights)

def moments(cls,layout,y,x,length,width,b,order=14,jac=False,chunk=32):
    u,weight=quadrature(order)
    totals=[np.zeros((len(y),1)) for _ in range(5)]
    deriv=[np.zeros((len(y),1,len(x))) for _ in range(5)] if jac else None
    for first in range(0,len(u),chunk):
        sl=slice(first,first+chunk)
        model=cls(*layout,y,u[sl],length,width,b)
        _,v,w,vv,vw,ww=model.fields(x)
        dot=lambda l,r:np.sum(l*r,axis=2)
        weighted=lambda q:np.einsum('yu...,u->y...',q,weight[sl],optimize=True)[:,None]
        vals=(dot(v,v),dot(w,w),2*dot(v,vv),2*dot(w,vw),2*(dot(vw,vw)-dot(ww,vv)))
        for dst,val in zip(totals,vals):dst+=weighted(val)
        if jac:
            _,dv,dw,dvv,dvw,dww=model.J
            ex=lambda a:a[...,None]
            vals=(2*dot(ex(v),dv),2*dot(ex(w),dw),2*(dot(ex(v),dvv)+dot(ex(vv),dv)),
                2*(dot(ex(w),dvw)+dot(ex(vw),dw)),2*(2*dot(ex(vw),dvw)-dot(ex(ww),dvv)-dot(ex(vv),dww)))
            for dst,val in zip(deriv,vals):dst+=weighted(val)
    return totals,deriv

def curv(mom):
    e,g,ep,gp,gpp=mom[0]
    return -gpp/(2*e*g)+gp*gp/(4*e*g*g)+ep*gp/(4*e*e*g)

def audit(path):
    raw=np.load(path);keys=raw['keys'];x=raw['coeff'];j,m=keys[:,:2].max(0);layout=(int(j+1),int(m))
    length=float(raw['length']);width=float(raw['width']);b=float(raw['b'])
    previous=None
    for order in (8,12,20,32):
        combined=[]
        for y in np.array_split((np.arange(37)+.41)/37,6):
            mo=moments(FifthShell,layout,y,x,length,width,b,order)
            combined.append(np.concatenate([np.column_stack([v[:,0] for v in mo[0]]),curv(mo)],axis=1))
        combined=np.concatenate(combined)
        if previous is not None:print('order',order,'moment and curvature max deltas',np.max(abs(combined-previous),axis=0).tolist(),flush=True)
        previous=combined

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('path');audit(a.parse_args().path)
