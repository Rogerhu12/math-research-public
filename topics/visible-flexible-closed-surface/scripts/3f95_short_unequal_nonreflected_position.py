"""A non-reflected turning field on the full exact-transverse unequal-packet position."""
import argparse
import hashlib
import importlib.util
import inspect
import json
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('transverse',HERE/'3f95_short_unequal_transverse_jets.py')
base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)


def rebind(fn,pairs,extra):
    src=inspect.getsource(fn)
    for a,b in pairs:
        if src.count(a)!=1:raise ValueError(('source hook',a))
        src=src.replace(a,b)
    env=dict(vars(base),**extra)
    import textwrap
    exec(compile(textwrap.dedent(src),str(__file__),'exec'),env)
    return env[fn.__name__]


def bump(z):
    c=z.clip(-1.,1.)
    area=c-c**3+3*c**5/5-c**7/7+16/35
    return np.where(z<=-1,0,np.where(z>=1,32/35,area)),np.where(abs(z)<=1,(1-c*c)**3,0.)


def turning(R,t):
    c=R.seed.cosines(t)[R.num]
    u=abs(R.all_y)/R.seed.WIDTH
    h=1/4000;wide=1/800
    z,p=bump((u-96/97)/h);zz,pp=bump((u-19965/20000)/wide)
    k=1/(.476*.985)
    H=-k*h*(z-zz)*(R.num==0);Hd=-k*(p-(h/wide)*pp)*(R.num==0)
    delta=.2+.8*np.cos(t)**2-np.cos(t)
    phase=R.p*c+delta*H;dy=R.dp*c+delta*Hd/R.seed.WIDTH
    return (phase*np.sign(R.all_y))[None,:],dy[None,:]


class Rule(base.Rule):
    phase=rebind(base.Rule.phase,[
        ('s=self.seed;a=self.a;v=(self.p*np.sign(self.all_y)*s.cosines(t)[self.num])[None,:]','s=self.seed;a=self.a;v,vy=TURN(self,t)'),
        ('        vy=(self.dp*s.cosines(t)[self.num])[None,:]','')],{'TURN':turning})

    def __init__(self,seed,x,y,order):
        # Both smooth compact turning pulses are separate exact integration cells.
        h=1/4000;d=1/800
        extra=np.array([u+l for u,ka in [(96/97,h),(19965/20000,d)] for l in (-ka,0.,ka)])*seed.WIDTH
        import copy
        from types import SimpleNamespace
        data=SimpleNamespace(**vars(seed));data.Y_KNOTS=np.unique(np.r_[seed.Y_KNOTS,extra,-extra])
        super().__init__(data,x,y,order)


class Surface(base.Surface):
    evaluate=rebind(base.Surface.evaluate,[],dict(Rule=Rule))


fixture=rebind(base.fixture,[('-.009431,0,.0047','-.009431,0,.0047,.0096'),("h=8e-8","h=3e-8")],dict(Surface=Surface))
observe=rebind(base.observe,[('seed.FLAT,seed.FLAT+seed.LENGTH*np.arange(9)/8','seed.FLAT,.252,seed.FLAT+seed.LENGTH*np.arange(9)/8'),('4*seed.WIDTH,ny),seed.H_CENTER','4*seed.WIDTH,ny),.0096,seed.H_CENTER')],dict(Rule=Rule,Surface=Surface))


def orientation(n):
    raw=Surface(16).s
    x=.252;y=.0096
    R=Rule(raw,[x],[y],16);g=R.target();values=[];native=[]
    for t in np.linspace(0,np.pi,n):
        j,_=R.phase(t,g)
        orig=raw._one(np.array([x]),np.array([y]),t,16)
        for field,out in ((j,values),(orig,native)):
            P,V,U,A,B,D=[k[0,0] for k in field]
            nn=np.cross(V,U);nn=nn/np.linalg.norm(nn)
            out.append(float(D@nn/(U@U)))
    return dict(point=[x,y],phases=n,new_range=[min(values),max(values)],new_ends=[values[0],values[-1]],native_ends=[native[0],native[-1]])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--fixture',action='store_true');p.add_argument('--sample',type=int,nargs=3);args=p.parse_args()
    if args.fixture:print(json.dumps(fixture()),flush=True);print(json.dumps(orientation(65)),flush=True)
    if args.sample:print(json.dumps(observe(*args.sample)),flush=True)
