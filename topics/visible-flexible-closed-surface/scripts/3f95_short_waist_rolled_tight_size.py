"""Independent diameter budget for the whole rolled surface with a literal two-band displacement."""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


G=module('3f95_short_waist_rolled_band_cover')
S,U,T,I,rat=G.S,G.U,G.T,G.I,G.rat


def run(o):
    with np.load(o.field,allow_pickle=False) as f:
        c=f['c'];ks=f['ks'];n=int(f['spans'])
        assert str(f['physics'])==G.E.expected and str(f['target'])=='R395-original-angular-mean-and-original-inner-marks'
        assert str(f['radial'])=='clamped-two-bands' and int(f['equator_multiplicity'])==3
    assert G.sha(o.seed)==G.E.expected and np.isfinite(c).all() and np.array_equal(ks,np.arange(1,len(ks)+1))
    data=c.reshape(2,n+1,1+2*len(ks),3)
    bands=[G.Band(z,n,ks,G.NativeArc(outer,32768)) for z,outer in zip(data,(True,False))]
    identity=dict(field=hashlib.sha256(c.tobytes()).hexdigest(),archive=G.sha(o.field),seed=G.sha(o.seed),
                  goal=str(o.goal),sources=[G.sha(m.__file__) for m in (G,G.T,U,G.E,U.B,S)]+[G.sha(__file__)])
    prev=json.loads(o.prior.read_text()) if o.prior else None
    if prev:assert prev['ident']==identity and prev['ang']<=o.angles
    if prev and not prev['unresolved']:raise ValueError('complete prior')
    paid=prev['paid_norm2_upper'] if prev else 0.
    cap=rat(o.goal**2/4)
    A=G.angles(o.angles,ks);state={};original=U.radial_root;seen=[]
    def radial(cells,kind,root,early):
        v,native=original(cells,kind,root,early);assert len(cells)==1
        a,b=cells[0]
        if kind=='flat' and a>=U.cut and b<=(U.rb-1)*Q(25,3):return v,native
        outer=kind=='outer' or (kind=='flat' and a>=(U.rb-1)*Q(25,3))
        seen.append((kind,a,b))
        band=bands[int(not outer)];state['Y']=[]
        for upper in (True,False):
            ft=band.factors(kind,upper,(a,b),native,outer)
            x,y,z=T.jets(ft,A,position=True)[0]
            state['Y'].append((x,y,z if upper else -z))
        return v,native
    def measure(base,ori):
        nonlocal paid
        lim=max(float(np.max(S.norm2(U.add(base[0],p)).h)) for p in state['Y'])
        ok=lim<float(cap.l)
        if ok:paid=max(paid,lim)
        return [1 if ok else -1,1.,0.,1.]
    U.radial_root=radial;U.features=measure
    out=U.run(o.seed,o.rad,o.angles,o.prior)
    if prev:
        want=[(k,z,w) for k,x,y in prev['unresolved'] for z,w in ((Q(x),(Q(x)+Q(y))/2),((Q(x)+Q(y))/2,Q(y)))]
        assert seen==want
    tested=sum((z-y for _,y,z in seen),Q(0))
    old=Q(prev['paid_width']) if prev else Q(0)
    assert old+tested==Q(13,5)
    unpaid=sum((Q(z)-Q(y) for _,y,z in out['unresolved']),Q(0))
    assert 0<=unpaid<=tested
    out.update(ident=identity,paid_norm2_upper=paid,paid_width=str(old+tested-unpaid),complete=not out['unresolved'])
    o.out.write_text(json.dumps(out)+'\n')
    print(json.dumps(dict(rows=len(seen),remaining=len(out['unresolved']),paid=out['paid_width'],norm2=paid)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('seed',type=Path);p.add_argument('field',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--goal',type=Q,default=Q(369,100));p.add_argument('--rad',type=int,default=192)
    p.add_argument('--angles',type=int,default=384);p.add_argument('--prior',type=Path);run(p.parse_args())
