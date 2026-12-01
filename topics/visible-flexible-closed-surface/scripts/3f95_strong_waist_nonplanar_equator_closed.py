"""Join a time spline of nonplanar equatorial Cauchy fronts to the registered exterior."""
import argparse
import json
from functools import lru_cache
from importlib import import_module
from pathlib import Path

import numpy as np
from scipy.interpolate import BPoly, CubicSpline

F=import_module('3f95_strong_waist_nonplanar_equator_front')
P=F.P


def rotate(q,h):
    x,y,z=np.moveaxis(q,-1,0)
    return np.stack((np.cos(h)*x-np.sin(h)*y,np.sin(h)*x+np.cos(h)*y,z),axis=-1)


class Family:
    def __init__(self,cauchy,folder,degree,nt,full):
        self.base=cauchy.base
        self.original,self.m,self.rb=self.base.original,self.base.m,self.base.rb
        self.flat,self.rf,self.width,self.bs=self.base.flat,self.base.rf,self.base.width,self.base.bs
        self.gamma=cauchy.gamma[5]
        self.k=np.arange(degree+1)
        self.full=full
        self.times=np.linspace(0,np.pi/3,nt)
        self.spline={}
        ids=[]
        for j in (0,5):
            rows=[]
            for i,h in enumerate(self.times):
                path=folder/f'position-{degree}-{j}-{i}-{nt}.npz'
                with np.load(path,allow_pickle=False) as z:
                    if (str(z['parent'])!=cauchy.physical or str(z['g'])!=self.original.metric_id
                        or int(z['side'])!=j or int(z['degree'])!=degree or abs(float(z['h'])-h)>3e-15
                        or str(z['source'])!=P.C.D.C.sha(F.__file__)):
                        raise ValueError('unrelated front')
                    c=z['c'].copy()
                    if not rows and j==0:
                        self.v=z['v'].copy()
                    if not np.array_equal(self.v,z['v']) or c.shape!=(len(self.v),3,degree+1,3):
                        raise ValueError('inconsistent native meridian knots')
                    rows.append(rotate(c,-h)*np.exp(1j*self.k*h)[None,None,:,None])
                ids.append(P.C.D.C.sha(path))
            self.spline[j]=CubicSpline(self.times,np.stack(rows))
        self.end=float(self.v[0])
        if not self.end<full<1.:raise ValueError('invalid transition')
        self.identity=dict(parent=self.base.physical,cauchy=cauchy.physical,g=self.original.metric_id,
                           sources=[P.C.D.C.sha(__file__),P.C.D.C.sha(F.__file__)],archives=ids,
                           time_samples=nt,degree=degree,plateau=float(full).hex(),
                           time='not-a-knot cubic in common rotating Cartesian frame',
                           equator='one signed intrinsic meridian two-jet from lower wall')
        self.physical=P.C.D.S.identity(self.identity)

    @lru_cache(maxsize=8)
    def curves(self,h):
        if not 0.<=h<=np.pi/3+1.e-15:raise ValueError('outside time interval')
        data={j:rotate(s(h),h)*np.exp(-1j*self.k*h)[None,None,:,None] for j,s in self.spline.items()}
        # Use one literal seam. In the native v variables V_up=-V_lo.
        # Both native connections have the same Γ^v_vv. Their common
        # arclength acceleration is (A-Γ V)/E and never uses a rounded seam gap.
        p,v,a=data[5][-1]
        data[0][-1]=np.stack((p,-v,a-2*self.gamma*v))
        return {j:BPoly.from_derivatives(self.v,arr) for j,arr in data.items()}

    def six(self,j,x,u,h=0.):
        x,u=np.atleast_1d(x),np.atleast_1d(u)
        z=self.base.six(j,x,u,h)
        if j not in (0,5):return z
        sign=1. if j==5 else -1.
        v=x if j==5 else 1-x
        ids=np.flatnonzero(v>self.end)
        if len(ids)==0:return z
        curve=self.curves(float(h))[j]
        y=F.physical_six(curve,v[ids],u)
        y[[1,4]]*=sign
        gap=self.full-self.end
        t=np.clip((v[ids]-self.end)/gap,0.,1.)
        w=t**3*(10+t*(-15+6*t))
        wx=sign*30*t*t*(1-t)**2/gap
        wxx=60*t*(1-t)*(1-2*t)/gap**2
        z[:,ids]+=P.C.D.S.multiply(y-z[:,ids],np.stack((w,wx,wxx)))
        return z


def observe(f,nr,nu,nt):
    u=2*np.pi*(np.arange(nu)+.347)/nu
    vs=np.unique(np.r_[f.v,(f.v[1:]+f.v[:-1])*.5,np.linspace(f.end,1.,nr),f.full])
    maxima=np.zeros((2,2,2));seam=np.zeros(6);worst=[None,None]
    for h in np.linspace(0,np.pi/3,nt):
        joint=[]
        for j in (0,5):
            x=1-vs if j==0 else vs
            g,_,_=f.original.geometry(j,x,u)
            for n,body in enumerate((f.base,f)):
                z=body.six(j,x,u,h);a,b=P.C.M.S.O.measure(z,g)
                for t,mask in enumerate((vs>=f.full,vs>=f.end)):
                    q=[float(a[mask].max()),float(abs(b[mask]).max())]
                    if n and t and q[0]>=maxima[n,t,0]:
                        ix=np.unravel_index(a.argmax(),a.shape);worst[0]=[j,float(vs[ix[0]]),float(u[ix[1]]),float(h)]
                    maxima[n,t]=np.maximum(maxima[n,t],q)
                if n:
                    zz=z[:,-1].copy()
                    gamma=f.gamma if j==5 else -f.gamma
                    metric=f.original.geometry(j,np.array([float(j==5)]),u[:1])[0][0,0,0,0]
                    zz[3]=(zz[3]-gamma*zz[1])/metric;zz[[1,4]]/=np.sqrt(metric)
                    joint.append(zz)
        seam=np.maximum(seam,abs(joint[0]-joint[1]).max(axis=(1,2)))
    return dict(physical=f.physical,target=f.original.metric_id,parent=f.base.physical,
        nodes=len(f.times),degree=int(f.k[-1]),radii=[f.end,f.full,1.],grid=[len(vs),nu,nt],
        parent_plateau_and_transition=maxima[0].tolist(),child_plateau_and_transition=maxima[1].tolist(),
        seam=seam.tolist(),worst=worst[0],material=P.C.D.W.material(*P.C.D.W.witnesses(f)))


def load_family(field,exterior,first,second,folder,degree=96,nt=9,full=.973):
    c=P.load_family(field,exterior,first,second,width=.08)
    return Family(c,Path(folder),degree,nt,full)


if __name__=='__main__':
    a=argparse.ArgumentParser()
    for key in ('field','exterior','first','second','folder'):
        a.add_argument(key,type=Path)
    a.add_argument('--degree',type=int,default=96)
    a.add_argument('--times',type=int,default=9)
    a.add_argument('--full',type=float,nargs='+',default=[.973])
    a.add_argument('--grid',type=int,nargs=3,default=[36,73,17])
    o=a.parse_args()
    c=P.load_family(o.field,o.exterior,o.first,o.second,.08)
    for f in o.full:
        print(json.dumps(observe(Family(c,o.folder,o.degree,o.times,f),*o.grid)),flush=True)
