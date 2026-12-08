"""Directed optical mass, stiffness and signed potential moments at the matched R596 field."""
import bisect
import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path

import numpy as np


U = 2**90
ZERO, ONE = F(0), F(1)


def down(x):
    return F(x.numerator * U // x.denominator, U)


def up(x):
    return -down(-x)


def root(x, n, upper=False):
    a = x.numerator * U**n // x.denominator
    if n == 2:
        k = math.isqrt(a)
    else:
        k = 1 << ((a.bit_length() + n - 1) // n)
        while True:
            y = ((n-1)*k + a//k**(n-1))//n
            if y >= k:
                break
            k = y
    return F(k + int(upper), U)


def sinpi(d, upper=False):
    # The argument d is distance to the closest end, divided by S.
    pi = F('3.141592653589794' if upper else '3.141592653589793')
    x = d*pi
    total = sum((-1)**k*x**(2*k+1)/math.factorial(2*k+1)
                for k in range(7 if upper else 6))
    return min(ONE, up(total)) if upper else down(total)


def exact_integral(coef, a, b, l, r):
    p, q = ((2*t-a-b)/(b-a) for t in (l,r))
    return (b-a)/2 * sum(c*(q**n-p**n)/n for n,c in enumerate(coef,1))


def fmt(x, upper):
    n = x * 10**10
    a = -( (-n.numerator)//n.denominator ) if upper else n.numerator//n.denominator
    return ('-' if a < 0 else '') + str(abs(a)//10**10) + '.' + str(abs(a)%10**10).zfill(10)


def bounds(x):
    return [fmt(x[0],False),fmt(x[1],True)]


def run():
    metric = json.loads(Path('metric.json').read_text())
    clipped = json.loads(Path('clipped-curvature.json').read_text())
    if (clipped['totalEta'],clipped['totalXi']) != ('1.000014e-7','.00010022'):
        raise ValueError('unrecognized metric box')
    layout = json.loads(Path('compact-runs.json').read_text())
    bank = np.load('mean-runs.npz')['runs']
    if len(bank)!=8770 or len(layout)!=len(bank):
        raise ValueError('signed plan size')
    # Exact binary64 endpoints are those of the accepted material cells.
    rs,rn = F(4.671418214845624),F(6.230920331077978)
    L,R = rs+F('.00014'), rn-F('.00014')
    d0,d1 = F('.000139999'),F('.000140001')
    rm,rp = 1/F('1.358273'),1/F('.820988')
    smin,smax = F('.68'),F('.70')
    mus = [(F('20.35'),F('20.54')),(F('2.1964'),F('2.27355'))]
    cells=[]
    for row in clipped['rows']:
        i=row['index']; m=metric[i]
        l,r=max(F(m['l']),L),min(F(m['r']),R)
        if l>=r:
            continue
        klo,khi=map(F,map(float,row['minusK']))
        if klo<=0 or (cells and cells[-1][1]!=l):
            raise ValueError('curvature clock gap')
        cells.append((l,r,root(klo,2),root(khi,2,True)))
    if cells[0][0]!=L or cells[-1][1]!=R:
        raise ValueError('incomplete clipped clock')

    def clock(mu):
        return [down(F(2,3)*root(mu[0]*d0**3,2)),
                up(F(2,3)*root(mu[1]*d1**3,2,True))]

    def acc(seq, initial):
        out=[initial]
        for l,r,z0,z1 in seq:
            u,v=out[-1]
            out.append([down(u+(r-l)*z0),up(v+(r-l)*z1)])
        return out

    pre=acc(cells,clock(mus[0]))
    post=acc(reversed(cells),clock(mus[1]))[::-1]
    bk_ends=[F(float(x[3])) for x in bank]
    totals=[[[ZERO,ZERO] for _ in range(3)] for _ in range(3)]
    # a r G density per unit material time has positive part at most Q.
    wlo,whi,Wlo,Whi = 1/F('1.112'),F('1.726'),F('.627'),F('4.426')
    Q=up(3*whi**2*F('.00061')/root(Wlo**5,2))
    hmin=F(1000); hmax=ZERO
    Ig=[[ZERO,ZERO] for _ in range(3)]
    count=0

    def add(m,k,lo,hi):
        totals[m][k][0]+=down(lo);totals[m][k][1]+=up(hi)

    for i,(cl,cr,z0,z1) in enumerate(cells):
        j=bisect.bisect_right(bk_ends,cl); l=cl
        while l<cr:
            row=bank[j]; a,b,bl,br=map(lambda x:F(float(x)),row[:4])
            if not bl<=l<br or float(layout[j][2])!=float(bl) or float(layout[j][3])!=float(br):
                raise ValueError('misaligned signed bank')
            r=min(cr,br); width=r-l
            la=pre[i][0]+(l-cl)*z0; lb=pre[i][1]+(r-cl)*z1
            ra=post[i+1][0]+(cr-r)*z0; rb=post[i+1][1]+(cr-l)*z1
            slo=max(ZERO,rm*la/smax,ONE-rp*rb/smin)
            shi=min(ONE,rp*lb/smin,ONE-rm*ra/smax)
            if not ZERO<slo<=shi<ONE:
                raise ValueError('two acoustic envelopes do not intersect')
            dlo=min(slo,1-shi)
            dhi=min(F(1,2),shi,1-slo)
            h0=down(z0/root(sinpi(dhi,True),3,True))
            h1=up(z1/root(sinpi(dlo),3))
            hmin=min(hmin,h0);hmax=max(hmax,h1)
            eps=F(layout[j][8])*width
            A=-exact_integral([F(float(c)) for c in row[5:9]],a,b,l,r)
            V=exact_integral([F(float(c)) for c in row[17:21]],a,b,l,r)
            if A<=eps:
                raise ValueError('lost strict radial coefficient')
            for k in range(3):
                t0,t1=slo**k,shi**k
                add(0,k,(A-eps)*(rm*h0)**2*t0,(A+eps)*(rp*h1)**2*t1)
                add(1,k,(A-eps)*(rm*z0)**2*t0,(A+eps)*(rp*z1)**2*t1)
                mid=(t0+t1)/2
                err=mid*eps+(t1-t0)/2*(-V+eps+2*Q*width)
                add(2,k,mid*V-err,mid*V+err)
            count+=1;l=r;j+=1
    # The aligned end germs are inside d1 of the true root. The opposite end
    # is farther in optical time, since the near length is less than S/2.
    for side,(ml,mh) in enumerate(mus):
        coeffs=clock((ml,mh))
        qend=up(rp*coeffs[1]/smin)
        if qend>=F('.001'):raise ValueError('end chart')
        tlo,thi=(ZERO,qend) if side==0 else (1-qend,ONE)
        h0=root(F(3,2)*ml*root(ml,2)*smin/(F('3.141593')*rp*root(mh,2,True)),3)
        h1=root(F(3,4)*mh*root(mh,2,True)*smax/(rm*root(ml,2)),3,True)
        hmin=min(hmin,h0);hmax=max(hmax,h1)
        amax=up(F('7.61')/root(Wlo**3,2))
        vmax=up(2*mh*d1/root(Wlo**3,2)+Q)
        for k in range(3):
            add(0,k,ZERO,amax*(rp*h1)**2*d1*thi**k)
            add(1,k,ZERO,amax*rp**2*mh*d1*d1*thi**k)
            add(2,k,-vmax*d1*thi**k,Q*d1*thi**k)
    return {'angularPeriod':'2pi/3','weight':'sin(pi*s/S)^(1/6)',
            'curvatureCells':len(cells),'intersections':count,
            'hBounds':bounds([hmin,hmax]),'rBounds':bounds([hmin/(whi*Whi),hmax/(wlo*Wlo)]),
            'moments':{name:[bounds(x) for x in t] for name,t in
                       zip(('mass','angularStiffness','signedPotential'),totals)}}


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True))
