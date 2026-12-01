"""Six-jet adapter for the common Cauchy bands on an optional previously fitted complete position."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
p=importlib.util.spec_from_file_location('cover',Path(__file__).with_name('3f95_strong_waist_rich_complete_cauchy_bands.py'))
C=importlib.util.module_from_spec(p);p.loader.exec_module(C)
p=importlib.util.spec_from_file_location('rot',Path(__file__).with_name('3f95_strong_waist_rich_revolution_family.py'))
R=importlib.util.module_from_spec(p);p.loader.exec_module(R)

class Base:
    def __init__(self,f):
        self.f=f;self.original=f.original
        # Each active moving boundary and every angular derivative of its first two radial jets
        # has degree at most this maximum (the clamped axisymmetric portions have degree 1).
        high=max((f.s,f.original.field[0]),key=lambda x: max(x.ks))
        self.field=(high,None,f.physical)
        self.field_id=f.physical
    def jets(self,j,x,u,h=0.):return self.f.jets(j,x,u,h)
    def __getattr__(self,key):return getattr(self.original,key)


class Family(C.Family):
    def __init__(self,position,reference,folder,modes,inward,outward,inner_return,outer_return,overlay=None):
        super().__init__(position,reference,folder,modes,inward,outward,inner_return,outer_return)
        self.original=self.native
        if overlay is not None:
            self.actual=R.Family(position,reference,overlay)
            self.native=Base(self.actual)
        self.m=self.native.m
        self.inputs.update(overlay=None if overlay is None else C.F.sha(overlay),
            native_physical=self.native.field_id,adapter_sha=C.F.sha(Path(__file__)))
        self.identity=self.inputs
        self.physical=hashlib.sha256(json.dumps(self.identity,sort_keys=True).encode()).hexdigest()


def seams(f):
    u=np.array([.041,.318,.872,1.482,2.843,3.96,5.617])
    maxima=np.zeros(6)
    for h in [0.,.327,np.pi/3,1.271,2.041]:
        for j in range(6):
            jets=[]
            for chart,x in ((j,1.),((j+1)%6,0.)):
                a=f.six(chart,[x],u,h)[:,0]
                speed,acc=f.native_derivatives(chart,np.array([x]))
                a[3]=a[3]/speed[0]**2-a[1]*acc[0]/speed[0]**3
                a[1]/=speed[0];a[4]/=speed[0]
                jets.append(a)
            maxima=np.maximum(maxima,np.max(abs(jets[0]-jets[1]),axis=(1,2)))
    if max(maxima)>5e-8:raise ArithmeticError(('signed arc seam',maxima.tolist()))
    return maxima.tolist()


def derivative_check(f):
    u=np.array([.243,1.795,3.123])
    e=3e-6;h=.308
    errors=np.zeros(5)
    for j in range(6):
        xx=np.array([.013,.273,.689,.982])
        y=f.six(j,xx,u,h)
        xl=f.six(j,xx-e,u,h);xr=f.six(j,xx+e,u,h)
        ul=f.six(j,xx,u-e,h);ur=f.six(j,xx,u+e,h)
        vals=((xr[0]-xl[0])/(2*e),(ur[0]-ul[0])/(2*e),(xr[1]-xl[1])/(2*e),
              (ur[1]-ul[1])/(2*e),(ur[2]-ul[2])/(2*e))
        errors=np.maximum(errors,np.array([np.max(abs(z-w)) for z,w in zip(vals,y[1:])]))
    if max(errors)>3e-5:raise ArithmeticError(('actual position finite differences',errors.tolist()))
    return errors.tolist()


def main():
    p=argparse.ArgumentParser()
    for n in ('position','reference','folder'):p.add_argument(n,type=Path)
    p.add_argument('--overlay',type=Path)
    p.add_argument('--modes',type=int,default=36);p.add_argument('--inward',type=float,default=.03)
    p.add_argument('--outward',type=float,default=.025);p.add_argument('--widths',type=float,nargs='+',default=[.15,.4,.30,.6,.45,.8])
    p.add_argument('--rad',type=int,default=43);p.add_argument('--angles',type=int,default=117);p.add_argument('--phases',type=int,default=5)
    p.add_argument('--check',action='store_true')
    o=p.parse_args()
    for a,b in zip(o.widths[::2],o.widths[1::2],strict=True):
        f=Family(o.position,o.reference,o.folder,o.modes,o.inward,o.outward,a,b,o.overlay)
        rows=C.observe(f,o.rad,o.angles,o.phases)
        out=dict(family=f.physical,inputs=f.identity,rows=rows)
        if o.check:out.update(seams=seams(f),position_differences=derivative_check(f))
        print(json.dumps(out),flush=True)

if __name__=='__main__':main()
