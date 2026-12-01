"""Lower bound on one unaltered radial station and a translation/reflection-invariant equator witness."""
import argparse
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
sp=importlib.util.spec_from_file_location('gram',Path(__file__).with_name('3f95_short_waist_equator_front_gram_cover.py'))
G=importlib.util.module_from_spec(sp);sp.loader.exec_module(G)
W=G.load('3f95_short_waist_material_rigid_witness')


def witness(c):
    # Six exact angles; opposite registrations at three material labels may rotate.
    w=W.Box(1)*Q(1,2);d=W.sqrtbox(W.Box(3))*Q(1,2)
    cs=[W.Box(1),w,-w,W.Box(-1),-w,w];ss=[W.Box(0),d,d,W.Box(0),-d,-d]
    sets=[]
    for shift in (0,1):
        points=[]
        for j in (0,2,4):
            z=[]
            for axis in range(3):
                v=W.Box(Q(float(c[0,axis].real)))
                for k in range(1,len(c)):
                    i=(k*(j-shift))%6
                    v+=2*(W.Box(Q(float(c[k,axis].real)))*cs[i]-W.Box(Q(float(c[k,axis].imag)))*ss[i])
                z.append(v)
            points.append(z)
        sets.append(W.sqrtbox(W.variance(points)))
    lower=max(sets[0].l-sets[1].h,sets[1].l-sets[0].h)
    return str(lower),float(np.nextafter(float(lower),-np.inf))


def main(o):
    with np.load(o.front,allow_pickle=False) as f:v=Q(f['v'][0]);co=f['coef']
    if G.digest(o.front)!=o.expected:raise ValueError('archive')
    root=G.S.F.Bound();e,g,_,_=G.target(root,v,v)
    K=co.shape[2]-1
    bank=G.Nodes(o.angles,K)
    U=bank.eval(G.pack(co[0,0]),1);V=bank.eval(G.pack(co[0,1]),0)
    items=[G.dot(V,V)/e-1,G.dot(V,U)/(e*g).sqrt(),G.dot(U,U)/g-1]
    val,j,k=max((float(x),j,k) for j,interval in enumerate(items)
                for k,x in enumerate(np.maximum(interval.l,-interval.h)))
    out=dict(archive=o.expected,v=str(v),lower=val,component=['E','F','G'][j],node=k,angles=o.angles,
        equator_material=witness(co[-1,0]),source=G.digest(__file__))
    o.out.write_text(json.dumps(out)+'\n');print(json.dumps(out))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('front',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--expected',required=True);p.add_argument('--angles',type=int,default=1536);main(p.parse_args())
