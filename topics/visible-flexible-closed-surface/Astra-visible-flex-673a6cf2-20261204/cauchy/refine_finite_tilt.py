"""Nested finite-angle solves and independent physical curvature observations."""
from pathlib import Path
import argparse
import hashlib
import numpy as np
from finite_tilt_height import Surface, physical, seed_module
from finite_tilt_cartesian import refine, solve


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--initial",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--angle",type=float,default=.148)
    p.add_argument("--previous",type=int,nargs=2,default=[16,10])
    p.add_argument("--next",type=int,nargs=2,default=[32,14])
    p.add_argument("--fit",type=int,nargs=2,default=[109,51])
    p.add_argument("--steps",type=int,default=5)
    args=p.parse_args()
    donor,_=seed_module()
    old=Surface(args.angle,*args.previous,donor)
    shape=Surface(args.angle,*args.next,donor)
    coef=refine(np.load(args.initial),old,shape)
    print("inserted field",shape.n,physical(shape,coef,321,97,geometry=True),flush=True)
    coef=solve(shape,coef,args.steps,*args.fit,checkpoint=args.output)
    np.save(args.output,coef)
    for nn,mm in ((181,65),(361,97),(721,129)):
        print("geometric observations",nn,mm,physical(shape,coef,nn,mm,geometry=True),flush=True)
    print("actual final coefficient SHA",hashlib.sha256(coef.tobytes()).hexdigest(),flush=True)


if __name__=="__main__":
    main()
