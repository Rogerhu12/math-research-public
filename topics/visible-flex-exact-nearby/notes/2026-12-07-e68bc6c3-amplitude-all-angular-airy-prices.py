"""Directed whole-angular operator bounds for the common homogeneous Airy pair."""
from fractions import Fraction as F
from pathlib import Path
import json
import runpy

shared = runpy.run_path(str(Path(__file__).with_name(
    '2026-12-07-e68bc6c3-amplitude-matched-airy-variation.py')))
root_up = shared['root_up']
sqrt_up = shared['sqrt_up']
above = shared['above']
factorial = shared['factorial']

SCALE = 10**15

def root_down(q, n):
    return max(F(0), root_up(q,n,SCALE)-F(1,SCALE))

def wave_bound(j, low, high):
    if high <= 0:
        return F(0)
    # h^(-1/3) [1 - (4j(j+h)/(2j+h)^2)^(1/6)]
    near = root_up(F(high**5),3,SCALE)/(24*j*j)
    if low <= 0:
        return near
    deficit = 1-root_down(F(4*j*(j+high),(2*j+high)**2),6)
    return min(near,root_up(F(1,low),3,SCALE)*deficit)

def all_price(j):
    cut = 256*j
    weights = [F(0),F(0),F(0)]
    split_weights = [F(0),F(0),F(0)]
    lo = 1
    while lo <= cut:
        hi = min(cut, lo+lo//48)
        for edge in (8,460,2*j-1):
            if lo <= edge:
                hi = min(hi, edge)
        f = wave_bound(j,lo,hi)
        if lo >= 2*j:
            f = max(f,wave_bound(j,lo-2*j,hi-2*j))
        for order in (1,2):
            weights[order] += 2*(hi-lo+1)*f*f/F(lo**(2*order))
        order = 0 if lo <=8 else 1 if lo <=460 else 2
        split_weights[order] += 2*(hi-lo+1)*f*f/F(lo**(2*order))
        lo=hi+1
    # A uniform all-j cap for the unsummed angular tail.
    sat = root_up(F(1,j),3,SCALE)/6
    for order in (1,2):
        rem = 2*sat*sat/F((2*order-1)*cut**(2*order-1))
        weights[order] += rem
        if order == 2:
            split_weights[order] += rem
    norms = [F('11.610'),F('95.198'),F('43899')]
    # The directed real ranges from the first independent root certificate.
    ranges = [(F('1.129547'),F('9.358211')),(F('39.955214'),F('54.944475'))]
    norms[0] = sum((b-a)/2 for a,b in ranges)
    gamma_low = 4*sum(F(-8)**k/factorial(k)/(k+F(2,3)) for k in range(50))
    ai=1/(F('2.08')*gamma_low)
    pi=F(355,113)
    C=2*pi*ai*root_up(F(3,8),3,SCALE)/3
    aa = C*min(norms[1]*sqrt_up(weights[1]),norms[2]*sqrt_up(weights[2]),
               sum(M*sqrt_up(q) for M,q in zip(norms,split_weights)))
    # The mixed primitive has p^(1/6) times J(p^2-1), at every output/input ratio p.
    den1=2*sum(F(-8)**k/factorial(k)/(k+F(1,3)) for k in range(50))
    den1upper=2*sum(F(-8)**k/factorial(k)/(k+F(1,3)) for k in range(51))
    den1upper += 1/(4*sum(F(8)**k/factorial(k) for k in range(31)))
    beta=den1upper**2/(3*gamma_low)
    assert F(7,5)<beta<F('1.78')
    # For p>=2 use beta p^(1/6)/(p^2-1)^(1/3) <= beta.
    # For 1<=p<=2, p^(1/6)<7/5. For p<=1, the integrand is bounded by (1-t^3)^(-2/3).
    ai1=1/(F('1.4422')*den1)
    # Absolute full angular Fourier sum via a finite core plus derivative L2 tail.
    wiener=min(sum((a+b+(b-a)*sqrt_up(F(1+2*B)))/2 for a,b in ranges)
                + norms[1]*sqrt_up(F(2,B)) for B in range(4,25))
    coeff = 2*pi*sqrt_up(F(3))*ai1**2*root_up(F(3,4),3,SCALE)/3
    mixed=aa/(2*F('1.732')*j) + coeff*root_up(F(1,j**4),3,SCALE)*beta*wiener
    return {'AiAi_absolute':above(aa),'AiBi_with_output_row_removed':above(mixed),
            'allAngularWienerUpper':above(wiener)}

if __name__=='__main__':
    print(json.dumps({'allFourierDifferences':True, 'bothFrequencySigns':True,
          'angularDerivativeOrder':2,'normalization':'R518 both halfweights',
          'thresholds':{str(j):all_price(j) for j in (64,128,200,512,1000,11700,262144)}},indent=2))
