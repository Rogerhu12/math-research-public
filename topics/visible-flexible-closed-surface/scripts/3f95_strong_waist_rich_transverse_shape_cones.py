"""Modify the actual R436 position across its two flat/curved joins while keeping its cooriented inner collars.

Both supports cross the true meridian chart seam. Every position evaluation uses the
actual complete R436 overlay and its separately frozen material metric.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.linalg import cho_factor,cho_solve

spec=importlib.util.spec_from_file_location('cones',Path(__file__).with_name('3f95_strong_waist_rich_cauchy_return_cones.py'))
Q=importlib.util.module_from_spec(spec);spec.loader.exec_module(Q)
F=Q.F;P=F.P;C=F.C


class Parent:
    def __init__(self,position,reference,overlay,start_radius,width):
        self.previous=P.R.Family(position,reference,overlay)
        self.original=self.previous.original;self.m=self.previous.m
        self.arc=self.original.field[0].arc
        self.width={0:width,5:width}
        self.bands={0:SimpleNamespace(g=SimpleNamespace(dx=-1)),5:SimpleNamespace(g=SimpleNamespace(dx=1))}
        self.edge={0:self.arc.edges[1]+self.m.rf-start_radius,5:self.arc.edges[5]-self.m.rf+start_radius}
        if not self.previous.base.cap<=start_radius<self.m.rf or width<=self.m.rf-start_radius:
            raise ValueError('support must start above the paid cap and cross the seam')
        self.identity=dict(original=self.previous.physical,metric=self.original.metric_id,
           start=float(start_radius).hex(),width=float(width).hex(),source=C.F.sha(Path(__file__)))
        self.physical=hashlib.sha256(json.dumps(self.identity,sort_keys=True).encode()).hexdigest()
    def native_derivatives(self,j,x):
        z=self.original._data(j,x);speed=np.hypot(z[4],z[5])
        return speed,(z[4]*z[8]+z[5]*z[9])/speed
    def six(self,j,x,u,h=0.):return self.previous.six(j,x,u,h)


class Field(F.Field):
    def __init__(self,parent,basis,c):
        super().__init__(parent,basis,c);self.ids=(0,5)
    def factors(self,j,x):
        p=self.parent;k=0 if j<3 else 5
        sig=-1 if j<3 else 1;L=p.width[k]
        s=sig*(p.arc.length(j,x)-p.edge[k])/L
        sp,acc=p.native_derivatives(j,x)
        q=np.clip(s,0,1);b,b1,b2=(self.basis.spline(q,d) for d in range(3))
        active=((s>0)&(s<1))[:,None]
        return k,(active*b,active*b1*(sig*sp/L)[:,None],active*(b2*(sp/L)[:,None]**2+b1*(sig*acc/L)[:,None]))


def main():
    p=argparse.ArgumentParser()
    for name in ('position','reference','overlay','out'):p.add_argument(name,type=Path)
    p.add_argument('--start',type=float,default=1.071);p.add_argument('--width',type=float,default=.28)
    p.add_argument('--spans',type=int,default=30);p.add_argument('--modes',type=int,default=9)
    p.add_argument('--rad',type=int,default=115);p.add_argument('--angles',type=int,default=73)
    p.add_argument('--steps',type=int,default=10);p.add_argument('--weight',type=float,default=.018)
    p.add_argument('--merit',type=float,default=.035);p.add_argument('--smooth',type=float,default=.0005)
    p.add_argument('--warm',type=Path)
    o=p.parse_args();o.out.mkdir(parents=True,exist_ok=True)
    parent=Parent(o.position,o.reference,o.overlay,o.start,o.width);basis=F.Basis(o.spans,o.modes)
    coef=np.zeros((2,)+basis.shape)
    if o.warm:
        with np.load(o.warm,allow_pickle=False) as z:
            if str(z['base'])!=parent.physical:raise ValueError('different physical parent')
            coef=z['c'].copy()
            if coef.shape!=(2,)+basis.shape:raise ValueError('different position space')
    f=Field(parent,basis,coef);count=0
    for i,j in enumerate(f.ids):
        grids=[Q.Sector(f,j,o.rad,o.angles,.263,0.),Q.Sector(f,j,o.rad+12,o.angles+10,.747,.411),
               Q.Sector(f,j,o.rad+25,o.angles+18,.533,np.pi/3)]
        c=coef[i]
        for step in range(o.steps):
            before=np.stack([g.scores(c) for g in grids]);p0=max(before[:,0])
            def merit(v):return max(v[:,0])+o.merit*(max(v[:,2])+max(v[:,3]))
            H=np.zeros((c.size,c.size));b=np.zeros(c.size)
            for g in grids[:2]:
                g.build(c,H,b,1,p0,.08,o.smooth)
                g.cone(c,o.weight,H,b)
            D=np.sqrt(np.maximum(H.diagonal(),1e-20))
            H/=D[:,None]*D[None,:];H.flat[::len(D)+1]+=1e-10
            delta=(cho_solve(cho_factor(H,check_finite=False),b/D,check_finite=False)/D).reshape(c.shape)
            accepted=False
            for a in (1,.7,.5,.32,.2,.12,.07,.04,.02,.01,.005):
                trial=c+a*delta;score=np.stack([g.scores(trial) for g in grids])
                if merit(score)<merit(before)-1e-11 and max(score[:,1])<=2.695:
                    c[:]=trial;count+=1;accepted=True
                    path=o.out/'field.npz';np.savez(path,c=coef,base=parent.physical,name=parent.identity['original'],
                        metric=parent.original.metric_id,start=o.start,width=o.width,spans=o.spans,modes=o.modes)
                    print(json.dumps(dict(ring=j,step=step,alpha=a,before=before.tolist(),after=score.tolist(),
                        coefficient=hashlib.sha256(coef.tobytes()).hexdigest(),archive=C.F.sha(path))),flush=True);break
            if not accepted:
                print(json.dumps(dict(ring=j,rejected_step=step,before=before.tolist())),flush=True);break
    print(json.dumps(dict(stage='independent-complete-geometry',base=parent.physical,accepted=count,
        coefficient=hashlib.sha256(coef.tobytes()).hexdigest(),rows=C.observe(f,o.rad+30,o.angles+44,9))),flush=True)


if __name__=='__main__':main()
