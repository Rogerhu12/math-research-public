"""Directed true material-point witness for the unmodified controls of a near-even eight-packet field."""
import argparse,importlib.util,json
from fractions import Fraction as Q
from pathlib import Path
HERE=Path(__file__).resolve().parent
def load(n):
    p=importlib.util.spec_from_file_location(n,HERE/(n+'.py'));v=importlib.util.module_from_spec(p);p.loader.exec_module(v);return v
P=load('3f95_strong_eight_child_point');T=load('3f95_strong_eight_child_transfer')
if __name__=='__main__':
    s=argparse.ArgumentParser();s.add_argument('files',nargs='+',type=Path);s.add_argument('--x',type=Q,required=True);s.add_argument('--y',type=Q,required=True);s.add_argument('--cos',type=Q,required=True);s.add_argument('--sin',type=Q,required=True)
    o=s.parse_args();ids,nets,diff,checked=T.explicit(o.files)
    P.C.inputs=lambda f:(ids,nets)
    print(json.dumps(P.proof(o)))
