"""Create a newly quantized physical descendant of fb1b from the selected one-step position direction."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np

def load(path):
    spec=importlib.util.spec_from_file_location('frozen_position_model',path)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

def lattice(values,bits):
    # Round dyadic ties to even and canonicalize both zero bit patterns.
    a=np.ldexp(np.rint(np.ldexp(values,bits)),-bits)
    a[a==0]=0.
    return a

def build(frozen,graph,band,out):
    m=load(frozen)
    if m.dg((graph/'graph.json').read_bytes())!=m.OLD or m.dg((graph/'pva.f64le').read_bytes())!=m.BARE:
        raise ValueError('the registered fb1b parent is required')
    F=m.Waist(graph,band,6,8);A=m.Grid(F,44,84,.383,.271)
    zero=np.zeros((F.nb,F.nc));base=A.gram(zero)
    before=.006*A.step(zero,base['gram'],30,3e-5);controls=lattice(before,32)
    raw=F.raw.copy();index=0
    for chart,knots in enumerate(F.xs):
        for t in knots:
            native=F.radial(chart,t)@controls
            for d,bits in enumerate((40,36,32)):
                inc=lattice(native[d],bits)
                for i,(axis,k) in enumerate(F.channels):
                    raw[index,axis,d,k]+=inc[i]
            index+=1
    delta=controls.astype('<f8').tobytes();pva=raw.astype('<f8').tobytes()
    h=json.loads((graph/'identity.json').read_text())
    original=json.loads((graph/'graph.json').read_text())
    sha=m.dg(pva);cs=m.dg(delta)
    h.update(source_controls=cs,sha256=sha)
    # Identity records the actual deterministic definition, not the pre-rounding platform trial.
    original.update(parent=m.OLD,underlying_table=sha,position_increment=cs,
                    native_lattices=dict(degree=5,group=6,mode=8,control_bits=32,pva_bits=[40,36,32],
                                         frozen_model=m.dg(frozen.read_bytes()),source=m.dg(Path(__file__).read_bytes())))
    metadata=(json.dumps(original,separators=(',',':'))+'\n').encode()
    out.mkdir(parents=True,exist_ok=True);(out/'pva.f64le').write_bytes(pva);(out/'delta.f64le').write_bytes(delta)
    (out/'identity.json').write_text(json.dumps(h,separators=(',',':'))+'\n');(out/'graph.json').write_bytes(metadata)
    return dict(entity=m.dg(metadata),bare=sha,delta=cs,ancestor=m.OLD,
                greatest_control_change=float(np.max(np.abs(controls-before))))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('frozen',type=Path);p.add_argument('graph',type=Path);p.add_argument('band',type=Path)
    p.add_argument('out',type=Path);o=p.parse_args()
    print(json.dumps(dict(stage='independent-canonical-physical-parent',**build(o.frozen,o.graph,o.band,o.out))))
