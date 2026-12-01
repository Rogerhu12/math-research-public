"""Write and certify the actual R448 projected positions with their static material marks."""
import argparse
from fractions import Fraction as Q
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np

def load(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

M=load('3f95_short_waist_d2_prefix_meshes')
C=load('3f95_short_waist_d2_finite_cooriented_cover')
I=load('3f95_short_waist_mesh_embedding')
TAG='736d84bf8cd9d4679b2e3e9ed3578bb2f7092cc30c7fd5e282f2e4b5de34009f'
BARE='eb1ff18fea74ce1119f4d206075c265b37d94b89e521fde164b8ab8188f49b0d'

def projected(j,t,upper,p):
    if j==4:w=1.;F=0.
    else:
        v=Q(1)-t if j==3 else t
        extent=Q(11,20) if j==3 else Q(27,50)
        if v>=extent:return p
        d=Q(9,200);x=v/extent;w=float((1-x)**3*(1+3*x+6*x*x))
        if v<d:
            a=v/d;F=float(d*d*a**5*(1-a+2*a*a/7))
        else:F=float(v*v-d*v+2*d*d/7)
    z=(1 if upper else -1)*(1.196-1.25*F+.012*(p[:,0]**2+p[:,1]**2-1.05**2))
    a=p.copy();a[:,2]=z if j==4 else p[:,2]+w*(z-p[:,2])
    return a

def emit(band,graph,out):
    opts=SimpleNamespace(patch=graph,band=band,expected_entity=TAG,expected=BARE,expected_band=M.Parent.BAND)
    xs,ys,_,tag=C.read_graph(opts)
    # Proof and mesh readers load separate interval classes. Preserve every
    # established endpoint while adopting the mesh reader's arithmetic type.
    ys=[[M.I(row.l,row.h) for row in chart] for chart in ys]
    original=M.C.P.packet(band,M.Parent.BAND)
    frames=M.meshes(xs,ys,original,out,projected,'R448','R448-cooriented-graph')
    for f in frames:
        rec=I.verify(out/f['file'])
        if rec['sha256']!=f['sha256']:raise ValueError('actual projected STL changed during verification')
        print(json.dumps(dict(stage='R448-actual-embedded-ASCII-mesh',entity=tag,frame=f,integer=rec)),flush=True)
    (out/'frame-receipts.json').write_text(json.dumps(frames,indent=2)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('band','graph','out'):p.add_argument(n,type=Path)
    o=p.parse_args();emit(o.band,o.graph,o.out)
