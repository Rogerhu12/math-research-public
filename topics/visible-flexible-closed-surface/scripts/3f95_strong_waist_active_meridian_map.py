"""Construct an increasing finite material map for a closed b11c return."""
import argparse
import json
from fractions import Fraction
from functools import lru_cache
from importlib import import_module
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline

P=import_module('3f95_strong_waist_cauchy_protected_seam_solve')
S=P.S
sha=S.P.C.D.C.sha
edges=(550,595,640,685,730,770,807,840,866,886,902,914,926,938,950,960,967,973)
knots=(edges[0],)*5+edges+(edges[-1],)*5


def smoother(v):
    v=np.clip(v,0,1)
    return v**3*(10+v*(-15+6*v))


def radial(v,k=0):
    return BSpline(np.array(knots)/1000,np.eye(len(knots)-6)[:,3:-3],5)(v,k)


def lower(c):
    # All coefficients are literal dyadics. The derivative of each
    # clamped quintic is a convex combination of quartic derivative controls.
    lo=Fraction(1)
    for row in c.reshape(-1,*c.shape[-2:]):
        row=np.pad(row,((3,3),(0,0)))
        for i in range(len(row)-1):
            width=knots[i+6]-knots[i+1]
            d=[(Fraction.from_float(float(z))-Fraction.from_float(float(y)))*5000/width
               for y,z in zip(row[i],row[i+1])]
            lo=min(lo,1+d[0]-sum(map(abs,d[1:])))
    return lo


def fit(f,j,h,nr,nu,m):
    if 2*m+1>=nu:raise ValueError('insufficient azimuthal samples')
    v=np.unique(np.r_[np.linspace(.550,.973,nr),np.asarray(edges)/1000])
    x=1-v if j==0 else v;u=h+2*np.pi*np.arange(nu)/nu
    V=np.concatenate([f.six(j,y,u,h)[1] for y in np.array_split(x,(len(x)+2)//3)])
    speed=np.linalg.norm(V,axis=-1)
    target=np.sqrt(f.original.geometry(j,x,u)[0][...,0,0])
    gate=(smoother((v-.559)/.081)*smoother((.969-v)/.024))[:,None]
    def primitive(y):
        return np.vstack((np.zeros((1,nu)),np.cumsum(np.diff(v)[:,None]*(y[:-1]+y[1:])/2,axis=0)))
    L=primitive(speed)
    ratio=primitive(gate*speed)[-1]/primitive(gate*target)[-1]
    Q=primitive((1-gate)*speed+gate*target*ratio)
    if abs(Q[-1]-L[-1]).max()>1e-12:raise ArithmeticError('different lengths')
    w=np.column_stack([np.interp(Q[:,i],L[:,i],v) for i in range(nu)])
    a=np.linalg.lstsq(radial(v),w-v[:,None],rcond=None)[0]
    modes=np.fft.rfft(a,axis=1)/nu
    c=np.column_stack((modes[:,0].real,2*modes[:,1:m+1].real,-2*modes[:,1:m+1].imag))
    return c,dict(original_E=float(abs((speed/target)**2-1).max()),
                  interior_normalized_E=float(abs(ratio**2-1).max()),motion=float(abs(w-v[:,None]).max()))


class Family:
    def __init__(self,parent,path):
        self.parent=parent
        self.m,self.original=parent.m,parent.original
        with np.load(path,allow_pickle=False) as z:
            if (str(z['parent'])!=parent.physical or str(z['metric'])!=self.original.metric_id or
                    str(z['source'])!=sha(__file__)):raise ValueError('different closed return or source')
            self.c=z['c'];self.time=z['time'];self.modes=int(z['modes'])
        if self.c.shape!=(2,len(self.time),len(knots)-12,2*self.modes+1):raise ValueError('invalid map')
        if min(np.diff(self.time))<=0:raise ValueError('invalid time knots')
        self.derivative_lower=lower(self.c)
        if self.derivative_lower<=0:raise ValueError('increasing map unverified')
        self.identity=dict(parent=parent.identity,metric=self.original.metric_id,archive=sha(path),source=sha(__file__))
        self.physical=S.P.C.D.S.identity(self.identity)

    @lru_cache(maxsize=28)
    def coeff(self,j,h):
        i=int(np.clip(np.searchsorted(self.time,h,side='right')-1,0,len(self.time)-2))
        a=smoother((h-self.time[i])/(self.time[i+1]-self.time[i]))
        c=self.c[int(j==5)]
        return (1-a)*c[i]+a*c[i+1]

    def transform(self,j,v,u,h):
        c=self.coeff(j,float(h))
        A=[S.azimuth(u-h,self.modes,k) for k in range(3)]
        B=[radial(v,k) for k in range(3)]
        d,dv,du,dvv,dvu,duu=[B[k]@c@A[l].T for k,l in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        s=-1 if j==0 else 1
        return (1-v[:,None]-d if j==0 else v[:,None]+d),1+dv,s*du,s*dvv,dvu,s*duu

    def six(self,j,x,u,h=0.):
        x,u=np.atleast_1d(x),np.atleast_1d(u)
        if j not in (0,5):return self.parent.six(j,x,u,h)
        v=1-x if j==0 else x
        inside=(v>.550)&(v<.973)
        if not inside.any():return self.parent.six(j,x,u,h)
        out=np.empty((6,len(x),len(u),3))
        if (~inside).any():out[:,~inside]=self.parent.six(j,x[~inside],u,h)
        X,dx,du,dxx,dxu,duu=self.transform(j,v[inside],u,h)
        for i,t in enumerate(u):
            p,V,U,A,B,D=self.parent.six(j,X[:,i],np.array([t]),h)[:,:,0]
            a,b,c,d,e=(q[:,i,None] for q in (dx,du,dxx,dxu,duu))
            out[:,inside,i]=np.stack((p,V*a,U+V*b,A*a*a+V*c,B*a+A*a*b+V*d,D+2*B*b+A*b*b+V*e))
        return out


def load_family(field,exterior,tensor,refined,front,narrow,protected,chart):
    return Family(P.Single.load_family(field,exterior,tensor,refined,front,narrow,protected),chart)


def solve(o):
    parent=P.Single.load_family(*o.inputs)
    time=np.linspace(0,np.pi/3,o.times);rows=[]
    pieces=Path(str(o.output)+'.pieces');pieces.mkdir(exist_ok=True,parents=True)
    for j in (0,5):
        cs=[]
        for i,h in enumerate(time):
            ident=json.dumps([sha(__file__),parent.physical,o.times,o.radial,o.angles,o.modes,j,i])
            path=pieces/f'chart-{j}-phase-{i}.npz'
            if path.exists():
                with np.load(path) as z:
                    if str(z['identity'])!=ident:raise ValueError('different partial fit')
                    c=z['c']
            else:
                c,report=fit(parent,j,h,o.radial,o.angles,o.modes)
                tmp=path.with_suffix('.part.npz');np.savez_compressed(tmp,c=c,identity=ident);tmp.replace(path)
                print(json.dumps(dict(chart=j,time=i,**report)),flush=True)
            cs.append(c)
        rows.append(cs)
    c=np.array(rows);factor=1.
    while lower(c*factor)<=Fraction(1,10):factor*=.5
    np.savez_compressed(o.output,c=c*factor,time=time,modes=o.modes,source=sha(__file__),parent=parent.physical,
                        metric=parent.original.metric_id)
    child=Family(parent,o.output)
    print(json.dumps(dict(physical=child.physical,parent=parent.physical,archive=sha(o.output),
                          damping=factor,derivative_lower=str(child.derivative_lower))),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);p.add_argument('inputs',type=Path,nargs=7)
    p.add_argument('--times',type=int,default=9);p.add_argument('--modes',type=int,default=13)
    p.add_argument('--radial',type=int,default=121);p.add_argument('--angles',type=int,default=67)
    solve(p.parse_args())
