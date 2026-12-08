"""Differentiate the P46 projected equation on the actual R590 meridian."""
import argparse
import json
from functools import partial
from pathlib import Path
from nonlinear_optical_root_mass import cuts
from p24_turning_shoulders import close_cell
from p24_wave_exterior import run
from r508_material_scalar import Scalar

# The three rows come from R590's 576-cell strong tube.  The physical
# angular Bernstein factor is 3*46; 9.644 is above sqrt(93).
south=(3.673e-10,1.214e-8,2.151e-9,3.834e-6,9.743e-7,2.128e-7)
north=(3.673e-10,6.411e-9,1.368e-9,6.549e-7,3.269e-7,8.733e-8)
band=(3.672288e-10,1.216776e-8,2.150871e-9,3.833449e-6,9.742321e-7,2.127839e-7)
cell=partial(close_cell,profile=((south,north),band,138,9.644,2.208e-7,8.70e-12))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('data',type=Path)
    parser.add_argument('metric',type=Path)
    parser.add_argument('side',type=int,choices=(0,1))
    parser.add_argument('kind',choices=('shoulder','exterior'))
    args=parser.parse_args()
    if args.kind=='shoulder':
        Z=Scalar(args.data/'meta.json',args.data/'jets.bin')
        rows=json.loads(args.metric.read_text())[args.side]
        result=cuts(Z,rows,args.side,512,observer=cell)
    else:
        result=run(args.data,args.metric,args.side,256,observer=cell)
    print(json.dumps(result,sort_keys=True),flush=True)
