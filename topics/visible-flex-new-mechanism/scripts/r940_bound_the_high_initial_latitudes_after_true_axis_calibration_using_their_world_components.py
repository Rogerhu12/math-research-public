"""Bound the actual high-latitude y coordinate for a sharper initial diameter after axis calibration."""
import json
import multiprocessing as mp
import sys

import r940_check_the_full_angular_exchange_footprint_and_certify_the_absolute_initial_quartic_diameter as base


def column(j):
    P,_=base.initial_panel(j)
    top=base.zero
    arg=None
    for k in range(79,102):
        controls=P[18*k+6:18*k+12]
        # All radial Bernstein weights are nonnegative and sum to one.
        for off in range(4):
            center=base.A(2*off-3)/4
            t=center+base.c.unit/4
            z=max(abs(poly(t)).upper() for poly in controls)
            if z>top:top=z;arg=k
    cap=int(float(top.upper())*10**12)+2
    assert top < base.A(cap)/10**12
    return j,arg,cap


def main():
    base.initialize(sys.argv[4])
    top=base.zero;location=None
    with mp.get_context('fork').Pool(4) as pool:
        for j,k,cap in pool.imap_unordered(column,range(240)):
            value=base.A(cap)/10**12
            if value>top:top=value;location=(j,k)
    # Every actual physical position of the eleven and twelve-patch inputs is inside
    # the existing .00014 Euclidean displacement window about the uncorrected P.
    y=top+base.A('.00014')
    print('HIGH_TAIL_Y',location,str(top),str(y),flush=True)
    assert y<base.A('1.3')
    A=base.A
    for lim in ((-10,31,-20),(-8,33,-17),(-3,37,-12)):
        # Entries are independent upper bounds on the three actual initial logarithms, in ppm.
        x,ylog,z=[A(n)*A('1e-6') for n in lim]
        h=max(x,z)
        tail=((2*h).exp()*A('1.493222287')**2+((2*ylog).exp()-(2*h).exp())*y**2).sqrt()
        low=A('1.49186394')*max(x,ylog,z).exp()
        print('AXES_DIAMETER',lim,str(2*max(low,tail)),flush=True)


if __name__=='__main__':
    main()
