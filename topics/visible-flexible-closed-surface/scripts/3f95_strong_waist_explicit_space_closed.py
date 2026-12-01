"""A six-chart return of the explicit nonplanar space equator to a registered outer body."""
import argparse
from importlib import import_module
from pathlib import Path
import json

import numpy as np
from scipy.interpolate import CubicSpline

T=import_module('3f95_strong_waist_explicit_space_front')
D=import_module('3f95_strong_waist_nonplanar_equator_difference')
W=D.W


class Family(D.Family):
    def __init__(self,base,folder,degree,nt,full):
        self.cauchy=T.Curve(base);self.base=base
        self.gamma=self.cauchy.gamma[5]
        self.original,self.m,self.rb=base.original,base.m,base.rb
        self.flat,self.rf,self.width,self.bs=base.flat,base.rf,base.width,base.bs
        self.times=np.linspace(0.,np.pi/3,nt)
        self.full=float(full);self.k=np.arange(degree+1)
        count=max(96,3*(degree+1));u=2*np.pi*np.arange(count)/count
        self.spline={};ids=[]
        for j in (0,5):
            delta=[]
            for i,h in enumerate(self.times):
                path=Path(folder)/f'position-{degree}-{j}-{i}-{nt}.npz'
                with np.load(path,allow_pickle=False) as z:
                    if (str(z['parent'])!=self.cauchy.physical or str(z['g'])!=base.original.metric_id
                        or str(z['source'])!=T.P.C.D.C.sha(T.__file__) or int(z['side'])!=j
                        or int(z['degree'])!=degree or abs(float(z['h'])-h)>3e-15
                        or str(z['front_source'])!=T.P.C.D.C.sha(T.F.__file__)):
                        raise ValueError('unrelated finite front')
                    if j==0 and i==0:self.v=z['v'].copy()
                    if not np.array_equal(self.v,z['v']):raise ValueError('inconsistent knots')
                    c=z['c'].copy()
                x=1-self.v if j==0 else self.v
                jets=self.cauchy.six(j,x,u,h)[[0,1,3]]
                if j==0:jets[1]*=-1
                b=np.fft.rfft(jets,axis=2)[:,:,:degree+1].transpose(1,0,2,3)/count
                b=W.rotate(c-b,-h)*np.exp(1j*self.k*h)[None,None,:,None]
                b[-1]=0.
                delta.append(b);ids.append(T.P.C.D.C.sha(path))
            self.spline[j]=CubicSpline(self.times,np.stack(delta))
        self.end=float(self.v[0])
        if not self.end<full<1.:raise ValueError('invalid return support')
        self.identity=dict(g=base.original.metric_id,parent=base.physical,space_curve=self.cauchy.physical,
                           source=T.P.C.D.C.sha(__file__),difference_source=T.P.C.D.C.sha(D.__file__),
                           archives=ids,plateau=float(full).hex(),time='corotating cubic of complete Cauchy corrections')
        self.physical=T.P.C.D.S.identity(self.identity)


def load_family(folder,degree=64,nt=5,full=.95,exterior=None):
    return Family(T.M.Family(Path(exterior) if exterior else None),Path(folder),degree,nt,full)


def whole(f,grid):
    nr,nu,nt=grid;u=2*np.pi*(np.arange(nu)+.319)/nu
    peaks=[[-1.,None] for i in range(2)]
    baseline=[0.,0.];branches=[np.inf,-np.inf]
    for j in range(6):
        x=np.unique(np.r_[np.linspace(0,1,nr),(.37+np.arange(nr-1))/(nr-1),.045,.979])
        if j in (0,5):
            rim=np.r_[f.v,(f.v[1:]+f.v[:-1])*.5,f.full]
            x=np.unique(np.r_[x,1-rim if j==0 else rim])
        for begin in range(0,len(x),8):
            v=x[begin:begin+8];g,_,kg=f.original.geometry(j,v,u)
            for t,h in enumerate(np.linspace(0.,np.pi/3,nt)):
                for active,b in enumerate((f.base,f)):
                    q,k=T.P.C.M.S.O.measure(b.six(j,v,u,float(h)),g)
                    if not active:
                        baseline=np.maximum(baseline,[q.max(),abs(k).max()])
                        continue
                    if t==0:sig=np.where(k.sum(axis=-1)>=0,1.,-1.)
                    dr=np.where(sig>0,k[...,0],-k[...,1])
                    mask=kg>1e-10
                    if mask.any():
                        branches[0]=min(branches[0],float(dr[mask].min()))
                        branches[1]=max(branches[1],float((kg/2.7-dr)[mask].max()))
                    for i,m in enumerate((q,abs(k).max(axis=-1))):
                        a=np.unravel_index(m.argmax(),m.shape)
                        if m[a]>peaks[i][0]:
                            peaks[i]=[float(m[a]),[j,float(v[a[0]]),float(u[a[1]]),float(h)]]
    return dict(g=f.original.metric_id,parent=f.base.physical,physical=f.physical,
                baseline=baseline.tolist(),gram=peaks[0],principal=peaks[1],positive_target_branches=branches,grid=grid)


if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('folder',type=Path);a.add_argument('--degree',type=int,default=64)
    a.add_argument('--times',type=int,default=5);a.add_argument('--full',type=float,nargs='+',default=[.94])
    a.add_argument('--exterior',type=Path);a.add_argument('--grid',type=int,nargs=3,default=[27,53,11])
    a.add_argument('--whole',action='store_true')
    o=a.parse_args()
    for full in o.full:
        f=load_family(o.folder,o.degree,o.times,full,o.exterior)
        data=W.observe(f,*o.grid)
        if o.whole:data['six_charts']=whole(f,o.grid)
        print(json.dumps(data),flush=True)
