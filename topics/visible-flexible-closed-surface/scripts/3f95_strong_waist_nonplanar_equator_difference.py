"""Interpolate physical Cauchy displacements about the moving binormal data.

The actual curve and both of its prescribed meridian jets remain analytic
functions of phase. All interpolated displacements vanish to order two there.
"""
import argparse
from importlib import import_module
from pathlib import Path
import json

import numpy as np
from scipy.interpolate import CubicSpline

W=import_module('3f95_strong_waist_nonplanar_equator_closed')
P=W.P


class Family(W.Family):
    def __init__(self,cauchy,folder,degree,nt,full,angular_nodes=None):
        super().__init__(cauchy,folder,degree,nt,full)
        self.cauchy=cauchy
        count=max(3*(degree+1),96) if angular_nodes is None else angular_nodes
        if count<=2*degree:raise ValueError('projection mesh')
        u=2*np.pi*np.arange(count)/count
        for j in (0,5):
            x=1-self.v if j==0 else self.v
            ds=1 if j==5 else -1
            old=self.spline[j]
            delta=[]
            for h in self.times:
                z=np.concatenate([cauchy.six(j,x[t:t+2],u,float(h))[[0,1,3]]
                                  for t in range(0,len(x),2)],axis=1)
                z[1]*=ds
                c=np.fft.rfft(z,axis=2)[:,:,:degree+1].transpose(1,0,2,3)/count
                b=old(h)-W.rotate(c,-h)*np.exp(1j*self.k*h)[None,None,:,None]
                b[-1]=0.
                delta.append(b)
            self.spline[j]=CubicSpline(self.times,np.stack(delta))
        self.identity=dict(self.identity,method='project displacement relative to exact moving binormal jets',
                           difference_source=P.C.D.C.sha(__file__),angular_projection=count)
        self.physical=P.C.D.S.identity(self.identity)

    def six(self,j,x,u,h=0.):
        x,u=np.atleast_1d(x),np.atleast_1d(u)
        if len(x)>3:
            return np.concatenate([self.six(j,x[t:t+3],u,h) for t in range(0,len(x),3)],axis=1)
        z=self.base.six(j,x,u,h)
        if j not in (0,5):return z
        ds=1. if j==5 else -1.
        v=x if j==5 else 1-x
        ids=np.flatnonzero(v>self.end)
        if not len(ids):return z
        y=W.F.physical_six(self.curves(float(h))[j],v[ids],u)
        y[[1,4]]*=ds
        # The endpoint Bezier control and its two neighboring controls are zero.
        # Use that prescribed Hermite jet directly at the endpoint.
        y[:,v[ids]==1.]=0.
        y+=self.cauchy.six(j,x[ids],u,h)
        gap=self.full-self.end
        t=np.clip((v[ids]-self.end)/gap,0.,1.)
        w=t**3*(10+t*(-15+6*t))
        wx=ds*30*t*t*(1-t)**2/gap
        wxx=60*t*(1-t)*(1-2*t)/gap**2
        z[:,ids]+=P.C.D.S.multiply(y-z[:,ids],np.stack((w,wx,wxx)))
        return z


def load_family(field,exterior,first,second,folder,degree=96,nt=9,full=.973):
    c=P.load_family(field,exterior,first,second,width=.08)
    return Family(c,Path(folder),degree,nt,full)


if __name__=='__main__':
    a=argparse.ArgumentParser()
    for key in ('field','exterior','first','second','folder'):a.add_argument(key,type=Path)
    a.add_argument('--full',type=float,nargs='+',default=[.973])
    a.add_argument('--degree',type=int,default=96);a.add_argument('--times',type=int,default=9)
    a.add_argument('--grid',type=int,nargs=3,default=[30,73,19])
    o=a.parse_args()
    c=P.load_family(o.field,o.exterior,o.first,o.second,.08)
    for full in o.full:
        f=Family(c,o.folder,o.degree,o.times,full)
        print(json.dumps(W.observe(f,*o.grid)),flush=True)
