"""Floating full-symbol input for the 357-dimensional terminal design."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import numpy as np

from material_terminal_design import Meridian, Stream, grid
from r508_material_scalar import Scalar


class FullSymbols:
    def __init__(self, area, times, count, points):
        self.area=area
        self.t=times
        self.count=count
        self.points=points
        self.scalar=Scalar(area/'meta.json',area/'jets.bin')
        with tempfile.TemporaryDirectory() as folder:
            folder=Path(folder)
            (folder/'times').write_text(json.dumps(times.tolist()))
            script=Path(__file__).with_name('material_terminal_geometry.mjs')
            subprocess.run(['node',script,area/'meta.json',folder/'times',folder/'metric'],check=True)
            self.metric=np.array(json.loads((folder/'metric').read_text()))
        phi=np.arange(points)*(2*np.pi/points)
        z=np.exp(1j*phi)
        y=np.angle((z-.43)/(1-.43*z))
        j=np.arange(97)[:,None]
        self.co=np.cos(j*y)
        self.dy=-j*np.sin(j*y)
        self.dyy=-j*j*self.co
        self.J=3*(1+.43**2+2*.43*np.cos(y))/(1-.43**2)
        self.JJ=-6*.43*np.sin(y)*self.J/(1-.43**2)
        self.hs=np.cos(np.arange(25)[:,None]*phi)

    def calculate(self,i):
        t=self.t[i]; s=self.scalar
        k=min(np.searchsorted(s.times,t,side='right')-1,len(s.times)-2)
        z=t-s.times[k]
        v0,p0,h,qs=s.data(k)
        x=z/h.c
        vp=p0.c.copy();vv=v0.c+z*p0.c;q=qs[-1].c.copy()
        for n,row in enumerate(qs):
            vp+=z*row.c*x**n/(n+1)
            vv+=z*z*row.c*x**n/((n+1)*(n+2))
        for row in reversed(qs[:-1]): q=q*x+row.c
        L=6.-5.05
        x=np.clip((t-5.05)/L,0.,1.)
        for a,coef in ((s.ca.c,(0,0,0,1,-3,3,-1)),(s.cb.c,(0,0,0,-1,5,-9,7,-2))):
            first=L*sum(c*x**(n+1)/(n+1) for n,c in enumerate(coef))
            second=L*L*sum(c*x**(n+2)/((n+1)*(n+2)) for n,c in enumerate(coef))
            vp+=first*a;vv+=(second+max(t-6.,0.)*first)*a
            if 5.05<t<6.:q+=sum(c*x**n for n,c in enumerate(coef))*a
        U,K,w,c,g,kw,*hs=self.metric[i]
        v=vv@self.co;p=vp@self.co;a=(vv@self.dy)*self.J
        X=(q@self.co-U*p)/(w*w)-1
        C=((vv@self.dyy)*self.J**2+(vv@self.dy)*self.JJ+U*p)/(w*w)-1
        M=((vp@self.dy)*self.J-U*a)/(w*w); W=2*v-(p*p+a*a)/(w*w); r=np.sqrt(W); f=1/(r*W)
        vec=np.array([C*f,-M*f,X*f,2*K*f,-1/r,-2*f*(w*w*(X+C)+2*K*v),-(p*C-a*M)*f,w*w*r*kw*np.tanh(hs@self.hs)/v**2])
        ft=np.fft.rfft(vec,axis=1)[:,:self.count]/self.points
        vals=ft.real.copy();vals[1]=-ft.imag[1]
        return vals,c,g

    def value(self,t):
        i=np.searchsorted(self.t,t)
        if i==len(self.t) or self.t[i]!=t: raise ValueError('changed quadrature')
        return self.calculate(i)


def quad_times(left,right):
    q=np.sqrt(3/5)
    pts=[]
    for p in (left,right):
        for l,r in zip(p,p[1:]):
            l,r=min(l,r),max(l,r)
            pts.extend(l+(r-l)*x for x in (.5-.5*q,.5,.5+.5*q))
    return np.unique(pts)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('area',type=Path)
    parser.add_argument('--m',type=int,default=354);parser.add_argument('--spacing',type=float,required=True)
    parser.add_argument('--outer',type=float,required=True);parser.add_argument('--points',type=int,default=4096)
    parser.add_argument('--matrix',type=Path);parser.add_argument('--check',action='store_true');args=parser.parse_args()
    stream=Stream(args.area);L,R=grid(stream,args.spacing,args.outer)
    times=quad_times(L,R)
    if args.check: times=times[::max(1,len(times)//79)]
    full=FullSymbols(args.area,times,2*args.m+1,args.points)
    if args.check:
        errors=np.zeros(8);excess=errors.copy();tail=errors.copy()
        for i,t in enumerate(times):
            val,c,g=full.calculate(i);ref,cc,gg=stream.value(t)
            diff=np.abs(val[:,:97]-ref)
            rad=stream.coeff[int(stream.clock[np.searchsorted(stream.clock[:,0],t,side='right')-1,2]),:,:,3]
            errors=np.maximum(errors,diff.max(axis=1));excess=np.maximum(excess,(diff-rad).max(axis=1))
            tail=np.maximum(tail,np.abs(val[:,97:]).sum(axis=1))
        print(json.dumps(dict(samples=len(times),maximumDesignDifference=errors.tolist(),excess=excess.tolist(),tailL1=tail.tolist())))
    else:
        obj=Meridian(args.m);obj.element=obj.quadratic_element
        result=obj.close(obj.half(full,L,False),obj.half(full,R,True))
        if args.matrix: np.save(args.matrix,obj.terminal)
        print(json.dumps(dict(m=args.m,left=len(L)-1,right=len(R)-1,symbols=full.count,points=args.points,**result)))