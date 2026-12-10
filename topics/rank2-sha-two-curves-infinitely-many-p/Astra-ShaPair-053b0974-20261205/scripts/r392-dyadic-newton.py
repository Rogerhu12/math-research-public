from fractions import Fraction as F
from math import factorial, prod
import json, sys

def v(n):
    return (n & -n).bit_length()-1 if n else 10**6

rows = [json.loads(line) for line in open(sys.argv[1])]
assert [(b['J'],b['d']) for b in rows] == [(j,d) for j in range(1,32) for d in (1,3,137,219)]
for d,m,r in [(1,0,0),(3,2,0),(137,12,2),(219,16,2)]:
    a = []
    for b in rows:
        if b['d'] != d: continue
        j = b['J']
        product = prod(((4*i+1)*(4*i+2))**2 for i in range(j))
        a.append(F(int(b['z']),j**r*d**(4*j+2)*product*2**m))
    diff = a[0] - 1
    low = v(diff.numerator)-v(diff.denominator)
    w = []
    for n in range(1,31):
        a = [b1-a1 for a1,b1 in zip(a,a[1:])]
        w.append(v(a[0].numerator)-v(a[0].denominator)-v(factorial(n)))
    assert min(low,min(w)) >= 3
    print(d, low, min(w))
