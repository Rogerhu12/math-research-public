"""Finite-gap and commutator prices for the locked physical Cayley factor."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import json

p=Path(__file__).with_name('2026-12-07-e68bc6c3-amplitude-locked-halfweight-cayley.py')
spec=spec_from_file_location('cayley',p);cq=module_from_spec(spec);spec.loader.exec_module(cq)
g=cq.g
def angle(j):
    l,h=j*g.alpha_lo,j*g.alpha_hi
    n=(l+F(1,2))//1
    assert (h+F(1,2))//1==n
    aa=[t*z for t in (l-n,h-n) for z in (g.pi_lo,g.pi_hi)]
    x=F((min(aa)*10**18)//1,10**18)
    er=max(aa)-x
    si=sum((-1)**k*x**(2*k+1)/factorial(2*k+1) for k in range(15))
    co=sum((-1)**k*x**(2*k)/factorial(2*k) for k in range(15))
    e=er+max(abs(x)**29/factorial(29),abs(x)**30/factorial(30))
    return si,co,e
def down(x,d=10):
    v=(x*10**d)//1
    return str(v//10**d)+'.'+str(v%10**d).zfill(d)
def gaps():
    bl=g.pi_lo*F('.69717177049');bh=g.pi_hi*F('.70254181488')
    t=(bl+bh)/2;er=(bh-bl)/2;items=[]
    for j in range(8,200):
        s,c,e=angle(j)
        z=abs(c-t*s/j)-e*(1+bh/j)-er*abs(s)/j
        assert z>0
        items.append((2*j*z/cq.sum_square(1,bh/j),j))
    price,where=min(items)
    high=F('.6123940')-2*bh**3/(3*200**2)
    return price,where,high
def price():
    lo,where,gap=gaps()
    assert lo>gap
    b=g.pi_hi*F('.70254181488')
    g0=2*sum(cq.three.d); g1=2*sum(j*d for j,d in enumerate(cq.three.d,1))
    d3=2*sum(d*cq.three.chord_upper(j) for j,d in enumerate(cq.three.d,1))
    v=F(cq.price()['exactChosenSlowFluctuationUpper']);s=(v+F('.2'))/3
    da=F('.1'); d=da+d3; out=[]
    for J in [8,12,16,24,32,64,100,200]:
        ex=1/(1-2*g0/J); gl=1/(1-s/J)
        eps0=((s+b)*d+2*s*b)/(J-s)
        eps=ex*(eps0+2*b*g1/J**2)+2*b*d3/J+(ex-1)*(d3+d)
        raw=(gap-da-eps)/(ex*gl)
        out.append({'J':J,'knownErrorUpper':cq.three.up(eps,9),'rawErrorAllowanceLower':down(raw)})
    return {'signedFiniteModes':[8,199],'finiteCayleyGapLower':down(lo),'leastCertifiedMode':where,
            'entireHighCayleyGapLower':down(gap),'assumedSupQminusQ3':'0.2',
            'assumedSupAminusA3':'0.1','cutoffs':out}
if __name__=='__main__':print(json.dumps(price(),indent=2))
