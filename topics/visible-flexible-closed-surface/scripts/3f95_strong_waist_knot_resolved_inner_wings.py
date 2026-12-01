"""Knot-resolved spatial and Chebyshev-time finite positions at the moving inner annulus."""
import argparse
import importlib.util
import json
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import brentq

def load(name):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod)
    return mod

I=load('3f95_strong_waist_inner_cauchy_refine')
D,R,C,S=I.D,I.R,I.C,I.S

def native_knots(parent,end):
    a,lin,quad,hold,width=parent.base.identity['limits']['inner']
    radial={hold,hold+width}
    for d in (a,lin,quad):radial.update((d/2,1.5*d))
    vals=[0.,end,.045]
    for d in sorted(radial):
        if d<1-D.metric(end)[0]:
            vals.append(brentq(lambda v:1-D.metric(v)[0]-d,0.,end,xtol=5e-15))
    return np.unique(vals)

def nodes(parent,end,cells):
    anchors=native_knots(parent,end)
    out=[]
    for lo,hi in zip(anchors,anchors[1:]):
        slices=max(3,int(np.ceil(cells*(hi-lo)/end)))
        out.extend(np.linspace(lo,hi,slices+1))
    return np.unique(out)

def build(parent,path,end,cells,mode,angles,nt):
    v=nodes(parent,end,cells)
    h=(1-np.cos(np.arange(nt)*np.pi/(nt-1)))*np.pi/6
    row=[D.codazzi_phase(parent,hh,v,angles,mode) for hh in h]
    np.savez_compressed(path,c=row,v=v,h=h,source=C.sha(__file__),ode_source=C.sha(D.__file__),
                        parent=parent.physical,g=parent.original.metric_id)
    print(json.dumps(dict(stage='knot-resolved-Cauchy-position',physical_parent=parent.physical,
                          archive=C.sha(path),source=C.sha(__file__),ode_source=C.sha(D.__file__),
                          cells=len(v)-1,modes=mode,angles=angles,phases=nt,cut=end,
                          additional_analytic_breaks=native_knots(parent,end).tolist())),flush=True)

class Family(D.Family):
    def __init__(self,parent,path,end):
        self.base=parent;self.original=parent.original;self.m=parent.m;self.rb=parent.rb
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        with np.load(path,allow_pickle=False) as z:
            if (str(z['parent'])!=parent.physical or str(z['g'])!=self.original.metric_id
                  or str(z['source'])!=C.sha(__file__) or str(z['ode_source'])!=C.sha(D.__file__)):
                raise ValueError('different physical or metric input')
            self.c=z['c'];self.nodes=z['v'];self.h=z['h']
        self.cut=float(end)
        if self.cut>self.nodes[-1]:raise ValueError('cut beyond actual radial field')
        self.freq=np.arange(self.c.shape[-2])
        self.identity=dict(parent=parent.identity,archive=C.sha(path),cut=self.cut.hex(),source=C.sha(__file__),
                           g=self.original.metric_id,field='actual quintic Cartesian positions, exact circular Fourier derivative and Lobatto-time interpolation')
        self.physical=S.identity(self.identity)

    @lru_cache(maxsize=8)
    def spl(self,t):
        j=np.argmin(abs(self.h-t))
        if abs(self.h[j]-t)<1e-14:row=self.c[j]
        else:
            w=(-1.)**np.arange(len(self.h));w[[0,-1]]*=.5
            w/=t-self.h;row=np.tensordot(w/w.sum(),self.c,axes=(0,0))
        return BPoly.from_derivatives(self.nodes,row)

if __name__=='__main__':
    a=argparse.ArgumentParser()
    for k in ('exterior','opening','out'):a.add_argument(k,type=Path)
    opt=a.parse_args();opt.out.mkdir(parents=True,exist_ok=True)
    par=R.load_family(opt.exterior,opt.opening)
    for cells,m,n,nt in ((80,192,768,9),(160,320,1280,13),(240,448,1792,17)):
        path=opt.out/f'physical-{cells}-{m}-{nt}.npz'
        build(par,path,.15,cells,m,n,nt)
        fam=Family(par,path,.15)
        for grid in ((94,281,25),(111,349,29)):
            score=I.inspect(fam,grid)
            score.pop('at_exact_time_nodes')  # The old observer assumed uniform time nodes.
            print(json.dumps(dict(stage='actual-analytic-knots-inner-wing',physical=fam.physical,archive=C.sha(path),
                                  cells=cells,modes=m,ntime=nt,**score)),flush=True)
        fam.spl.cache_clear()
