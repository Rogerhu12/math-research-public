"""Whole geometry of R452 plus both actual terms of an independently fixed g* problem."""
import argparse
from fractions import Fraction
from hashlib import sha256
from importlib.util import module_from_spec,spec_from_file_location
import json
from pathlib import Path
from types import SimpleNamespace


def local(name):
    path=Path(__file__).with_name(name+'.py')
    spec=spec_from_file_location(name,path)
    module=module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def control_digest(values):
    out=sha256(b'exact-rational-control-tensor-v1\n')
    out.update((json.dumps(list(values.shape),separators=(',',':'))+'\n').encode('ascii'))
    for v in values.flat:
        out.update(f'{v.numerator}/{v.denominator}\n'.encode('ascii'))
    return out.hexdigest()


def main(a):
    add=local('3f95_r262_fixed_waist_exact_sum')
    _,values,identity=add.load(a.factory,a.exterior,a.reference,a.discovery,a.fixed)
    field=control_digest(values)
    definition=dict(native_physical=identity['native_physical'],corotation_rate=1,
        canonical_basis=identity['basis'],shape=list(values.shape),exact_controls=field)
    physical=sha256(json.dumps(definition,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    selected=SimpleNamespace(controls=values,rate=1.,physical=physical,
        original=SimpleNamespace(definition={'full_c_sha256':field},metric_id=identity['fixed_metric']))
    print(json.dumps(dict(stage='bound-two-term-fixed-geometry',complete_physical=physical,
        complete_control_sha256=field,original_inputs=identity),sort_keys=True),flush=True)
    args=(a.factory,a.exterior,a.reference,a.fixed)
    if a.part in ('material','all'):
        material=local('3f95_r262_r447_candidate_material').run(a.exterior,a.fixed,selected=selected)
        print(json.dumps(dict(stage='actual-complete-fixed-material',complete_physical=physical,
            fixed_metric=identity['fixed_metric'],measurement=material),sort_keys=True),flush=True)
    if a.part in ('diameter','all'):
        d=local('3f95_r262_r447_candidate_diameter')
        size=d.diameter(*args,a.cap,rad0=a.rad,n0=a.angles,arc=a.arc,levels=a.levels,selected=selected)
        print(json.dumps(dict(stage='actual-complete-fixed-initial-diameter',measurement=size),sort_keys=True),flush=True)
        if not size['complete']:
            return False
    if a.part in ('tube','all'):
        n=local('3f95_r262_r447_candidate_normal_tube')
        tube=n.cover(*args,a.rad,a.angles,a.time,a.arc,a.levels,selected=selected,radius=Fraction(a.radius))
        print(json.dumps(dict(stage='actual-complete-fixed-normal-tube',measurement=tube),sort_keys=True),flush=True)
        if not tube['all_six_charts'] or not tube['complete_time']:
            return False
    return True


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('factory','exterior','reference','discovery','fixed'):
        p.add_argument('--'+name,required=True,type=Path)
    p.add_argument('--part',choices=['material','diameter','tube','all'],default='all')
    p.add_argument('--cap',default='3.67')
    p.add_argument('--radius',default='.367')
    for name,value in [('rad',1000),('angles',192),('time',4),('arc',16000),('levels',5)]:
        p.add_argument('--'+name,type=int,default=value)
    if not main(p.parse_args()):
        raise SystemExit(1)
