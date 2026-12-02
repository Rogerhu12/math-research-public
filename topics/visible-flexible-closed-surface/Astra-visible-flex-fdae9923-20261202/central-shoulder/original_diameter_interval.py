"""Directed diameter bound for the unchanged whole R9009 body before central surgery."""
import argparse
import sys
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path

import numpy as np
from mpmath import iv


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source",type=Path,default=Path(__file__).resolve().parent.parent/"resonant-torus")
    parser.add_argument("--subdivisions",type=int,default=8)
    parser.add_argument("--angular",type=int,default=384)
    args = parser.parse_args()
    sys.path.insert(0,str(args.source))
    from finite_twojet import splines
    from finite_window_tube_interval import I, beziers, dyad, meridian, norm2, pack
    from inner_window_control_bounds import check
    from sharp_meridian_cells import sharpen
    sp = splines(256)
    assert sha256(sp.c.astype("<f8").tobytes()).hexdigest()=="bf907effff343d74276e74c146cfea325de240a675f7303fdaa92d027fbe6411"
    n = 256*args.subdivisions
    B = beziers(sp,args.subdivisions)[0]
    r,z,*_ = sharpen(meridian(n),n)
    allowance = dyad(check()[0]).b
    iv.dps=32
    theta=[iv.mpf([i,i+1])*iv.pi/(3*args.angular) for i in range(args.angular)]
    trig=[(pack([iv.cos(m*t) for t in theta])[None,:],
           pack([iv.sin(m*t) for t in theta])[None,:]) for m in (3,6)]
    q=dyad(F(9,20000))
    bound=0.
    for start in range(0,n,32):
        ix=np.arange(start,min(start+32,n))
        v=[r[ix],I(0.),z[ix]]
        for k,(co,si) in enumerate(trig):
            am=q if k==0 else q*q
            for j,t in enumerate((co,si,co)):
                v[j]=v[j]+am*B[ix,3*k+j,None]*t
        # The C3 true-window difference is confined to y<.4; both horizontal
        # components are bounded in every rotated native frame by the allowance.
        d=np.where(5*ix[:,None]<2*n,allowance,0.)
        v[0]=v[0]+I(-d,d);v[1]=v[1]+I(-d,d)
        bound=max(bound,float(norm2(v).b.max()))
    # Both cylinder endpoints lie on the two reflected shells; the squared
    # Euclidean norm at an intermediate cylinder height is no larger.
    print("R9009 original closed-body squared norm upper",bound,
          "diameter upper",float((2*I(bound).sqrt()).b),
          "radial cells",n,"half-sector angular cells",args.angular,flush=True)
    assert F(bound) < (F(12579,20000))**2


if __name__=="__main__":
    main()
