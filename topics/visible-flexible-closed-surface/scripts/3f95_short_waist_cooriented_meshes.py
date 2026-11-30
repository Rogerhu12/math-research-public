"""Export the actual cooriented fixed-metric spline, retaining the marked static inner collar."""
import argparse
import hashlib
import importlib.util
import sys
from pathlib import Path
import numpy as np


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    result=importlib.util.module_from_spec(spec);spec.loader.exec_module(result)
    return result


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('field',type=Path);parser.add_argument('out',type=Path)
    parser.add_argument('--expected',required=True)
    parser.add_argument('--rad',default=14,type=int);parser.add_argument('--nu',default=36,type=int)
    args=parser.parse_args()
    with np.load(args.field,allow_pickle=False) as f:
        assert str(f['physical_parent'])=='13b7ec9a' and str(f['target'])=='R395-original-angular-mean'
        assert int(f['equator_multiplicity'])==3 and hashlib.sha256(f['c'].tobytes()).hexdigest()==args.expected
    writer=module('3f95_short_waist_closed_meshes')
    cal=module('3f95_strong_waist_cooriented_full_seed')
    writer.A.O.Outer=cal.Outer
    sys.argv=[writer.__file__,str(args.field),str(args.out),'--rad',str(args.rad),'--nu',str(args.nu)]
    writer.main()
    paths=list(args.out.glob('*.stl'))
    assert len(paths)==3 and all(f.stat().st_size<5_000_000 for f in paths)

if __name__=='__main__':main()
