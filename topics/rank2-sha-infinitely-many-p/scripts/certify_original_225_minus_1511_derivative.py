"""Exact interval certificate for E_225 twisted by the fundamental discriminant -1511 and the small split discriminants."""
from bisect import bisect_left
from fractions import Fraction
from math import isqrt
import subprocess

import certify_a102_actual_conductor as I

S = I.SCALE
D = 1511
TERMS = 900000


def coefficients():
    # All the Fourier coefficients here are exact integers.
    cmd = f'E=ellinit([0,0,0,0,225]);v=ellan(E,{TERMS});for(n=1,{TERMS},print(v[n]))\n'
    values = subprocess.run(['gp', '-fq', '-s', '256M'], input=cmd,
                            stdout=subprocess.PIPE, check=True, text=True)
    a = [0] + list(map(int, values.stdout.splitlines()))
    assert len(a) == TERMS+1 and a[1] == 1
    return a


def certify(D, TERMS, v, x, el, eu):
    assert D % 8 == 7 and all(D % r for r in range(2,isqrt(D)+1))
    a, b = I.atan_interval(5,80), I.atan_interval(239,24)
    pl, pu = 16*a[0]-4*b[1], 16*a[1]-4*b[0]
    sqrtlo = isqrt(3*S*S)
    cl = I.scaled_fraction(pl/(45*D*Fraction(sqrtlo+1,S)))
    cu = I.scaled_fraction(pu/(45*D*Fraction(sqrtlo,S)), True)
    assert (TERMS+1)*cu < I.MAX_X
    print('discriminant',-D)
    signs = [0] + [1 if pow(r,(D-1)//2,D)==1 else -1 for r in range(1,D)]
    total = 0,0
    for n in range(1, TERMS+1):
        value = 2*v[n]*signs[n%D]
        if value:
            l,r = bisect_left(x, n*cl)-1, bisect_left(x, n*cu)
            total = I.add_term(total, value, n, (el[r],eu[l]))
    first = TERMS+1
    tail = I.scaled_fraction(4*Fraction(I.exp_minus(first*cl)[1],S)/
                             (first*Fraction(cl,S)*(1-Fraction(I.exp_minus(cl)[1],S))),True)
    total = total[0]-tail, total[1]+tail
    print("derivative interval",I.enclose_text(total))
    print("tail upper",I.decimal_out(tail,30,True))
    return total[0]>0


def main():
    v = coefficients()
    x = [S//131072]
    while x[-1]<I.MAX_X:
        x.append(min(I.MAX_X, I.ceil_div(x[-1]*10001,10000)))
    el, eu = [0]*len(x), [0]*len(x)
    right = I.exp_minus(x[-1])
    eu[-1] = I.ceil_div(right[1]*S,x[-1])
    for j in range(len(x)-2,-1,-1):
        left = I.exp_minus(x[j])
        el[j] = el[j+1]+max(0,left[0]-right[1])*S//x[j+1]
        eu[j] = eu[j+1]+I.ceil_div((left[1]-right[0])*S,x[j])
        right = left
    for d in (71,239,311,1511):
        assert d%3==2 and d%5 in (1,4)
        certify(d, min(TERMS,610*d),v,x,el,eu)


if __name__=='__main__':
    main()


"""Small finite-field witnesses for independence on the two higher twists."""
from fractions import Fraction as F
from math import isqrt
import subprocess


def witnesses(d, pts):
    assert len(pts)==3
    b = -225*d**3
    assert all(y*y==x*x*x+b for x,y in pts)
    basis = {}
    for r in range(11,2000,6):
        if d%r==0 or any(r%l==0 for l in range(2,isqrt(r)+1)):
            continue
        u=pow(-b,(2*r-1)//3,r)
        assert (u**3+b)%r==0
        row=[]
        for x,y in pts:
            if not x.denominator%r or not y.numerator%r:
                break
            a=(x.numerator*pow(x.denominator,-1,r)-u)%r
            row.append(int(pow(a,(r-1)//2,r)!=1))
        if len(row)<3:
            continue
        h=row.copy()
        for j in range(3):
            if not h[j]:
                continue
            if j not in basis:
                basis[j]=h
                print("witness",d,r,u,row,flush=True)
                break
            h=[i^k for i,k in zip(h,basis[j])]
        if len(basis)==3:
            return
    raise ValueError("need more independent rows")


for d in (1511,311):
    cmd=f'E=ellinit([0,0,0,0,-225*{d}^3]);v=ellrank(E,3);print(v);for(i=1,#v[4],print(v[4][i][1]," ",v[4][i][2]))\n'
    result=subprocess.run(['gp','-fq','-s','512M'],input=cmd,text=True,capture_output=True,check=True)
    lines=result.stdout.splitlines()
    print(lines[0],flush=True)
    witnesses(d,[tuple(map(F,line.split())) for line in lines[1:4]])
