"""Full directed normal tube for an explicitly named fresh physical lineage.

This is a new consumer. Its accepted parent and child identities are required
arguments. It retains the original bf907 base and every geometric inequality.
No certificate for the old 2533 / ea21 fields is inherited.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import types
from fractions import Fraction
import numpy as np

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def main(a):
    for value in (a.parent_coeff,a.bands_sha,a.child_coeff,a.child_archive):
        assert len(value)==64 and set(value)<=set("0123456789abcdef")
    assert digest(a.bands)==a.bands_sha
    assert digest(a.child)==a.child_archive
    with np.load(a.parent) as raw:
        parent={k:raw[k] for k in raw.files}
    with np.load(a.child) as raw:
        child={k:raw[k] for k in raw.files}
    assert hashlib.sha256(parent["coeff"].astype("<f8").tobytes()).hexdigest()==a.parent_coeff
    assert hashlib.sha256(child["coeff"].astype("<f8").tobytes()).hexdigest()==a.child_coeff
    assert str(child["parabolic_sha"])==a.bands_sha
    assert str(child["model"])==a.model
    assert int(child["zero_controls"])==4
    sys.path.insert(0,str(a.source.resolve()))
    # Keep the old exact polynomial/interval implementation in separately
    # named consumers. Only the immutable physical-input identities differ.
    bands=(a.source/"verified_band_controls.py").read_text()
    replacements={
      "'cbd0802bf2d99531a4ae5f222a0a1997ea0cdcd100ef8a1a36451458e1fe1ba1'":"EXPECTED_CHILD_ARCHIVE",
      "'ea21a270f37a5c05c6343bf63e2e8f8baeee1479894317f779d7ea3eb5ed4762'":"EXPECTED_CHILD_COEFF"}
    for old,new in replacements.items():
        assert bands.count(old)==1
        bands=bands.replace(old,new)
    bm=types.ModuleType("fresh_verified_band_controls")
    bm.__dict__.update(EXPECTED_CHILD_ARCHIVE=a.child_archive,EXPECTED_CHILD_COEFF=a.child_coeff)
    exec(compile(bands,"fresh_verified_band_controls.py","exec"),bm.__dict__)
    sys.modules[bm.__name__]=bm
    tube=(a.source/"parabolic_field_tube.py").read_text()
    old="assert digest=='253356d7346bfbe38f8d3fe4a37b6ac1c8b18e0603cb43f310f0e534aaaca630'"
    assert tube.count(old)==1
    tube=tube.replace(old,"assert digest==EXPECTED_PARENT_COEFF")
    old="from verified_band_controls import band_controls"
    assert tube.count(old)==1
    tube=tube.replace(old,"from fresh_verified_band_controls import band_controls")
    tm=types.ModuleType("fresh_parabolic_field_tube")
    tm.__dict__["EXPECTED_PARENT_COEFF"]=a.parent_coeff
    exec(compile(tube,"fresh_parabolic_field_tube.py","exec"),tm.__dict__)
    print(json.dumps(dict(parent_coeff=a.parent_coeff,bands_sha=a.bands_sha,
          child_coeff=a.child_coeff,child_archive=a.child_archive,
          fresh_band_consumer_sha=hashlib.sha256(bands.encode()).hexdigest(),
          fresh_tube_consumer_sha=hashlib.sha256(tube.encode()).hexdigest(),
          base_bf907_unchanged=True,old_certificates_inherited=False,
          radius=str(a.radius),meridian=a.meridian,angular=a.angular,
          source_commit="4ceb0a5d2070bc7b3352780d797f506f4acaae02")),flush=True)
    tm.calculate(parent,a.parent_coeff,a.meridian,a.angular,block=a.block,
                 model=a.model,bands_path=a.bands,radius=a.radius,
                 sharp=True,child=a.child)
    print(json.dumps(dict(own_full_directed_tube_passed=True,
          candidate=a.child_coeff,radius=str(a.radius),
          material_and_metric_convergence_not_asserted=True)),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for name in ("source","parent","bands","child"):p.add_argument("--"+name,type=Path,required=True)
    for name in ("parent-coeff","bands-sha","child-coeff","child-archive"):p.add_argument("--"+name,required=True)
    p.add_argument("--model",default="n:.88/.966/.015")
    p.add_argument("--radius",type=Fraction,default=Fraction(63,500))
    p.add_argument("--meridian",type=int,default=8192);p.add_argument("--angular",type=int,default=768)
    p.add_argument("--block",type=int,default=4)
    main(p.parse_args())
