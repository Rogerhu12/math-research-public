"""Rational interpolation on the ground curve or the static parameter rectangle, with a directed holomorphic remainder."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb


def interval_sum(weights,values):
    lo=Q(0);hi=Q(0)
    for c,(a,b) in zip(weights,values,strict=True):
        lo+=c*(a if c>=0 else b);hi+=c*(b if c>=0 else a)
    return lo,hi


def cardinal(nodes,j):
    poly=[Q(1)]
    for i,x in enumerate(nodes):
        if i==j:continue
        nxt=[Q(0)]*(len(poly)+1);d=nodes[j]-x
        for k,a in enumerate(poly):
            nxt[k]-=x*a/d;nxt[k+1]+=a/d
        poly=nxt
    return poly


def bern(poly,a,b):
    n=len(poly)-1;h=b-a
    p=[h**j*sum(Q(comb(k,j))*a**(k-j)*poly[k] for k in range(j,n+1)) for j in range(n+1)]
    return [sum(Q(comb(i,j),comb(n,j))*p[j] for j in range(i+1)) for i in range(n+1)]


@lru_cache(None)
def matrices(degree,sub):
    nodes=tuple(Q(2*i,degree)-1 for i in range(degree+1))
    basis=[cardinal(nodes,j) for j in range(len(nodes))]
    rows=[];leb=Q(1)
    for a,b in zip(nodes[:-1],nodes[1:]):
        m=(a+b)/2
        signs=[1 if sum(u*m**k for k,u in enumerate(p))>=0 else -1 for p in basis]
        for s in range(sub):
            l=a+(b-a)*Q(s,sub);r=a+(b-a)*Q(s+1,sub)
            cols=[bern(p,l,r) for p in basis]
            for row in zip(*cols,strict=True):
                rows.append(row)
                leb=max(leb,sum(x*y for x,y in zip(row,signs,strict=True)))
    return nodes,rows,leb


def bound(samples,degree,sub,M,Rb,Rd,dim):
    nodes,rows,leb=matrices(degree,sub)
    rem=lambda R:R/(R-1)*(2/(R-1))**(degree+1)
    center=samples[(Q(0),)*dim]
    shift=sum(center)/2
    delta={k:(v[0]-shift,v[1]-shift) for k,v in samples.items()}
    lo=hi=None
    def add(v):
        nonlocal lo,hi
        lo=v[0] if lo is None else min(lo,v[0])
        hi=v[1] if hi is None else max(hi,v[1])
    if dim==1:
        vs=[delta[(x,)] for x in nodes]
        for r in rows:add(interval_sum(r,vs))
        remainder=M*rem(Rd)
    else:
        table=[[delta[(x,y)] for x in nodes] for y in nodes]
        for r in rows:
            fixed=[interval_sum(r,v) for v in table]
            for s in rows:add(interval_sum(s,fixed))
        remainder=M*(rem(Rb)+leb*rem(Rd))
    return (shift+lo-remainder,shift+hi+remainder),dict(
        interpolation=[str(shift+lo),str(shift+hi)],cauchy_error=str(remainder),lebesgue_upper=str(leb))
