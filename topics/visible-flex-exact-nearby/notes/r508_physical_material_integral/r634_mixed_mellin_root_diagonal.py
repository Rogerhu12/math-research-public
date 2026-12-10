"""R518 mixed Robin projection of both signed frozen Mellin root means."""
import argparse
from bisect import bisect_right
from fractions import Fraction as F
from hashlib import sha256
import json
from math import isqrt
from pathlib import Path

from r634_common_signed_directional import Q, alpha, box, ceildiv, magnitude, neg, pi, plus, prod, scale, trig

def divpos(x, y):
    assert x[0] > 0 and y[0] > 0
    return (x[0]*Q//y[1], ceildiv(x[1]*Q, y[0]))

def icube(v):
    x = 1 << ceildiv(v.bit_length(), 3)
    while True:
        z=(2*x+v//(x*x))//3
        if z>=x:
            assert x**3<=v<(x+1)**3
            return x
        x=z

def interval(lo,hi):
    return (box(lo)[0],box(hi)[1])

def num(q):
    return F(q,Q)

s3i=isqrt(3*Q*Q)
s3=(s3i,s3i+1)
b=interval('.69447969872','.70523388664')
cb=interval('1.103056','1.103057')
C=interval('38.40','64.32')

def A(j):
    root=icube(3*j*Q**3)
    W=(box(6*j)[0],box(6*j+F('2.55'))[1])
    return divpos(scale(prod(cb,C),2*j),prod((root,root+1),W))

def diag(j):
    co,si=trig(j)
    # sin N = -sin(pi j alpha). cos(N+pi/6) = (sqrt3*cos(pi j alpha)+sin(pi j alpha))/2.
    trigpart=scale(plus(prod(s3,co),si),1,2)
    return plus(plus(scale(co,2*j),neg(scale(prod(prod(pi,b),si),2))),neg(prod(A(j),trigpart)))

def initial_list(path):
    data=path.read_bytes()
    assert sha256(data).hexdigest()=='58a70c8c1fb9c919c1af4ddc12451c615f10f332db021cff91823e43f5c45f2b'
    cuts=[24576,27500,32000,38000,45000,64000,68500,75000,2**19,2**28]
    thresholds=[5189,2995,2149,1864,1152,1280,951,654,385]
    def retained(j):
        if j>=2**38:
            return False
        if not cuts[0]<=j<cuts[-1]:
            return True
        l,h=alpha[0]*j,alpha[1]*j
        k=l//Q
        assert k==h//Q
        diff=max(0,j*(l-k*Q-Q//2)+b[0],-j*(h-k*Q-Q//2)-b[1])
        return diff<=Q*thresholds[bisect_right(cuts,j)-1]
    result=[j for j in map(int,data.split()) if retained(j)]
    assert len(result)==37380
    assert sha256(''.join(f'{j}\n' for j in result).encode()).hexdigest()=='31e47b09dff888a82ebbb6baa753fc43dec3aa1120e0a750335bab4564cf0c4f'
    return result

def main(path):
    # C3 bounds at both true R607 roots: (2/3)^(2/3)(r0 sqrt(mu))^(-4/3) < 1.
    assert F('.7369748')**2*F('2.1964')>F(2,3)
    assert F('1.0786008')+F('37.3286809')-2*F('2e-6')>F('38.4')
    assert F('8.4869815')+F('55.8219911')+2*F('2e-6')<F('64.32')
    assert F('1.898482')*F('3.206395e-7')<F('2e-6') and F('.728048')*F('1.065889e-6')<F('2e-6')
    # R624 gamma(2/3) interval propagated by cubing; all quantities positive.
    lo,hi=map(F,['1.354117939425','1.354117939427'])
    assert (3*lo**2)**3 > F('1.103056')**3*4*num(pi[1])**3
    assert (3*hi**2)**3 < F('1.103057')**3*4*num(pi[0])**3

    K=4096
    au=num(A(K)[1])*(1+F('2.55')/(6*K)) # May also use W=6j directly.
    assert au<F('1.04')
    # t=(pi*b+A/4)/(j-sqrt3*A/4), so b_eff=j atan(t)/pi.
    tJ=(num(pi[1])*num(b[1])+au/4)/(1-num(s3[1])*au/(4*K))
    befflo=num(b[0])-tJ**3/(3*K**2*num(pi[0]))
    beffhi=tJ/num(pi[0])
    assert befflo>F('.69447') and beffhi<F('.789')
    gap=F('.093')
    hmax=beffhi+gap
    nmin=24*num(s3[0])*(befflo-gap)
    nmax=24*num(s3[1])*hmax+6772*hmax**2/K**2
    assert nmin>25 and nmax<37
    # odd t -> Norm=1 mod 4; reducing the quadratic form mod 9 gives (t+5*j)^2 mod 9.
    possible={(1693*t*t+4456*j*t+2932*j*j)%36 for t in range(1,72,2) for j in range(36)}
    assert not any(r%36 in possible for r in range(26,37))
    x=num(pi[0])*gap
    uniform=(2-num(s3[1])*au/(2*K))*(x-x**3/(6*K*K))
    assert uniform>F('.58427')
    roster=initial_list(path)
    groups=[(355,K),(K,24576),(24576,2**19),(2**19,2**28),(2**28,2**38),(355,2**38)]
    # The original list contains every 355..4095. Record both the whole first band and sparse tail.
    assert list(range(355,K))==[j for j in roster if 355<=j<K]
    vals={j:magnitude(diag(j))[0] for j in roster if j>=355}
    rows=[]
    for l,h in groups:
        v,j=min((p,j) for j,p in vals.items() if l<=j<h)
        rows.append({"lo":l,"hiExclusive":h,"count":sum(l<=j<h for j in vals),"smallestMode":j,
                     "lowerFloor1e9":v*10**9//Q})
    assert rows[0]["lowerFloor1e9"]>1284_000_000
    assert rows[-1]["lowerFloor1e9"]>584_270_000
    print(json.dumps({"arithmeticTailAllIntegerLowerFloor1e9":uniform*10**9//1,"actualRoster":rows},indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('retained_input',type=Path)
    main(p.parse_args().retained_input)
