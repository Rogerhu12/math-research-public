"""Four exact two-jets distinguish curvature on each fixed physical mirror circle."""
import math
import sys
from flint import arb

import r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change as base


def curvature(P,f,x):
    def jet(i,j):
        out=[]
        n=5-i
        weights=[math.comb(n,k)*f**k*(1-f)**(n-k) for k in range(n+1)]
        scale=math.factorial(5)//math.factorial(n)
        for axis in range(3):
            co=P[axis]
            for _ in range(j):
                co=[v.derivative() for v in co]
            v=[poly(x)*base.q.scale for poly in co]
            for _ in range(i):
                v=[b-a for a,b in zip(v,v[1:])]
            out.append(scale*sum(w*y for w,y in zip(weights,v)))
        return out
    U,V=jet(1,0),jet(0,1)
    N=[U[(i+1)%3]*V[(i+2)%3]-U[(i+2)%3]*V[(i+1)%3] for i in range(3)]
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    square=dot(N,N)
    assert square>0
    return (dot(N,jet(2,0))*dot(N,jet(0,2))-dot(N,jet(1,1))**2)/square**2


def main():
    base.initialize(sys.argv[4])
    all_values=[]
    for j,x in ((0,-1),(239,1)):
        raw=base.full(j)
        values=[]
        for k,f in ((0,arb(0)),(55,arb(1)/2)):
            P=base.quartics(raw,j,k)[2][0][0]
            values.append(curvature(P,f,arb(x)))
        print('TRUE_MIRROR_CURVATURE',j,list(map(str,values)),flush=True)
        assert abs(values[0]-values[1])>arb('1e-6')
        all_values.append(values)
    assert abs(all_values[0][0]-all_values[1][0])>arb('1e-6')
    print('THREE_NONCONSTANT_MIRRORS',flush=True)


if __name__=='__main__':
    main()
