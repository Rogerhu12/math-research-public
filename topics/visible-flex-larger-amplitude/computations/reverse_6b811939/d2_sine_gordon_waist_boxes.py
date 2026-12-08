"""R1402 waist in the principal coordinates of its constant negative curvature continuation.

Place alongside whole_d2_waist_curvature.py (SHA256
5e3f1a4c0a0530e4f25d7c6225c7c94a603099ea0d007c540308bd3a2b5ad562).
This program uses its exact independent input and its integer Bernstein conversion.
"""
import math
from fractions import Fraction as F

from whole_d2_waist_curvature import difference, integer_bernstein, multiply, waist


def split(row, t):
    left = [row[0]]
    right = [row[-1]]
    while len(row) > 1:
        row = [(1-t)*a+t*b for a,b in zip(row,row[1:])]
        left.append(row[0])
        right.append(row[-1])
    return left, right[::-1]


def box(c, xmin, xmax):
    a,b = (1+xmin)/2,(1+xmax)/2
    row = list(map(F,integer_bernstein(c[:])))
    if a:
        _,row = split(row,a)
    if b<1:
        row,_ = split(row,(b-a)/(1-a))
    den = math.lcm(*(v.denominator for v in row))
    todo = [([int(v*den) for v in row],0)]
    count = depth = 0
    while todo:
        row,d = todo.pop()
        count += 1
        depth = max(depth,d)
        if min(row)>0:
            continue
        if max(row)<=0 or d>=32:
            raise ArithmeticError('Bernstein positivity failed')
        n = len(row)-1
        left,right = [row[0]<<n],[row[-1]<<n]
        for power in range(n-1,-1,-1):
            row = [p+q for p,q in zip(row,row[1:])]
            left.append(row[0]<<power)
            right.append(row[-1]<<power)
        todo += [(left,d+1),(right[::-1],d+1)]
    return count,depth


def main():
    _,Y,Z=waist()
    if not F(111260911,10**8)<sum(Z)<F(1113,1000):
        raise ArithmeticError('wrong z semiaxis')
    if not F(5942,10000)<-sum(t*[0,1,0,-1][j%4] for j,t in enumerate(Y))<F(595,1000):
        raise ArithmeticError('wrong y semiaxis')
    d=len(Y)-1
    Sy,Sz,P=([F(0)]*(d+1) for _ in range(3))
    for i in range(1,d+1,2):
        for j in range(1,d+1,2):
            u,v=abs(i-j)//2,(i+j)//2
            yy,zz=i*j*Y[i]*Y[j]/2,i*j*Z[i]*Z[j]/2
            yz,zy=-i*j*j*Y[i]*Z[j]/2,-i*j*j*Z[i]*Y[j]/2
            Sy[u]+=yy
            Sy[v]+=yy
            Sz[u]+=zz
            Sz[v]-=zz
            P[u]+=yz+zy
            P[v]+=yz-zy
    S=[a+b for a,b in zip(Sy,Sz)]
    S2=multiply(S,S)
    S3=multiply(S2,S)
    P2=multiply(P,P)
    c2=F(81,2500)
    turn=difference(P2,c2,S3)
    speed=difference(difference(S2,1,P2),c2,S3)
    a,b=F(2,3),F(5,6)
    print('curvature > .18 outside the four waist arcs',
          box(turn,F(-1),a),box(turn,b,F(1)))
    print('principal coordinate speed < 1 on each arc',box(speed,a,b))
    print('tangent angle strictly between pi/6 and pi/3 on first-quadrant arc',
          box(difference([3*z for z in Sz],1,Sy),a,b),
          box(difference([3*y for y in Sy],1,Sz),a,b))

    c,C=F(18,100),F(388730,100000)
    alo,blo=F(111260911,10**8),F(5942,10000)
    R,h=F(1263,1000),F(523,1000)
    assert F(1113,1000)**2+F(595,1000)**2<R**2 and alo*blo>R*h
    assert R**2-h**2<F(115,100)**2
    om=F(107,1000)
    k=F(9644,10**6)/c
    assert 2*(k-k**3/3)>om
    sinlo=lambda v:v-v**3/6
    a=F(8,100)
    V=F(1,2)
    w1=om-a*a/2
    w2=(om+F(157,100))/2-V*V/2
    assert w1>=F(1038,10000) and w2>F(713,1000)
    assert c/(w1/2)<C and c/(w2/2)<C
    assert (a*sinlo(w1/2)+(V-a)*sinlo(w2/2))/c>F(835,1000)
    for v,ratio in [(F(29,100),F(411,1000)),(F(14,100),F(198,1000))]:
        assert ratio*ratio>2*v*v
        support=h*(1-ratio**2/2)-F(115,100)*ratio
        assert support>(F(5,1000) if v>F(2,10) else F(285,1000))
        assert 1-ratio**2/2-v*v>F(83,100)
        initial=sinlo(om/2)
        assert initial-a*a/2>F(50,1000)
        lower=(initial+F(707,1000))/2-v*v/2
        assert F(707,1000)**2<F(1,2)
        xb=(a*F(50,1000)+(v-a)*lower)/c
        if v>F(2,10):
            assert lower>F(338,1000) and xb>F(416,1000)
        else:
            tau=F(257,1000)
            assert tau*C<1 and xb>F(1456,10000)
            assert xb-tau*v>F(109,1000)>F(7,100)+tau*v
    tau_max=1/F(38872,10000)
    assert (4*tau_max)**2-(alo-tau_max)**2<F(572056,10**6)**2
    print('Fermi immersion width > .835; embedding width > .41; normal tube .257 on .07')
    print('closed tenth-reach continuation of the full symmetric band must cut before .572056')


if __name__ == '__main__':
    main()
