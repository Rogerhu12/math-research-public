"""Bind a native fitted reference and its actually rolled pair to a complete six-chart position."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np

spec=importlib.util.spec_from_file_location('long_waist',Path(__file__).with_name('3f95_strong_waist_rich_long_rolled_cauchy_family.py'))
L=importlib.util.module_from_spec(spec);spec.loader.exec_module(L)
S=L.S


class Native:
    def __init__(self,position,reference):
        self.original=S.M.J.Waist(position,reference)
        self.m=self.original.m
        definition=dict(native_coefficient=self.original.field_id,reference=self.original.metric_id,
            native_archive=S.sha(position),reference_archive=S.sha(reference),source=S.sha(S.M.J.__file__))
        self.physical=S.identity(definition)
    def six(self,j,x,u,h):
        return np.moveaxis(self.original.jets(j,x,u,h),-2,0)


def load_family(position,reference,upper,lower,receipt,configuration):
    base=Native(position,reference)
    with np.load(configuration,allow_pickle=False) as z:
        if str(z['source'])!=S.sha(__file__):raise ValueError('native waist assembler differs')
        f=L.Whole(base,str(z['metric']),[upper,lower,receipt],float(z['inside']),float(z['outside']))
        if str(z['physical'])!=f.physical or str(z['target'])!=f.original.metric_id:raise ValueError('different complete position or reference')
    return f


def main():
    p=argparse.ArgumentParser()
    for f in ('position','reference','upper','lower','receipt','output'):p.add_argument(f,type=Path)
    p.add_argument('--metric',choices=['original','fixed-normal-marks'],required=True)
    p.add_argument('--inside',type=float,default=.48);p.add_argument('--outside',type=float,default=1.44)
    p.add_argument('--observe',nargs=3,type=int,default=[37,79,11])
    o=p.parse_args()
    base=Native(o.position,o.reference)
    f=L.Whole(base,o.metric,[o.upper,o.lower,o.receipt],o.inside,o.outside)
    np.savez(o.output,source=S.sha(__file__),metric=o.metric,physical=f.physical,target=f.original.metric_id,inside=o.inside,outside=o.outside)
    f=load_family(o.position,o.reference,o.upper,o.lower,o.receipt,o.output)
    print(json.dumps(dict(identity=f.identity,physical=f.physical,configuration=S.sha(o.output),
        physical_seams=L.H.checks(f),independent=L.phase_score(f,*o.observe))),flush=True)


if __name__=='__main__':main()
