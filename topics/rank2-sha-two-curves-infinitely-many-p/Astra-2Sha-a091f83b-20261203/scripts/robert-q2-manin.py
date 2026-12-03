"""Exact signed cyclotomic second coefficients at p from level 32 Manin symbols."""
from functools import lru_cache
from math import comb, gcd
import sys
from sympy import Matrix, kronecker_symbol
N=32
units=[u for u in range(N) if u%2]
@lru_cache(None)
def norm(c,d):
    return min((u*c%N,u*d%N) for u in units)
classes=sorted({norm(c,d) for c in range(N) for d in range(N) if (c|d)&1})
idx={v:i for i,v in enumerate(classes)}

def egcd(a,b):
    if b==0: return (1,0)
    x,y=egcd(b,a%b)
    return y,x-a//b*y

def cum_path(b,d):
    """Oriented Manin labels along the path from infinity to b/d."""
    if d==0: return []
    x,y=b,d
    a0,c0,b0,d0=0,1,1,0
    steps=[]
    while y:
        z,x,y=x//y,y,x%y
        a0,c0,b0,d0=b0,d0,a0+z*b0,c0+z*d0
        det=a0*d0-b0*c0
        assert abs(det)==1
        steps.append(idx[norm((c0*det)%N,d0%N)])
    return steps

def manin():
    n=len(classes); eq=[]; rhs=[]
    def add(pairs,value=0):
        row=[0]*n
        for j,w in pairs: row[j]+=w
        eq.append(row);rhs.append(value)
    def label(c,d):return idx[norm(c%N,d%N)]
    for j,(c,d) in enumerate(classes):
        add([(j,1),(label(d,-c),1)])
        add([(j,1),(label(d,-c-d),1),(label(-c-d,c),1)])
        add([(j,1),(label(-c,d),-1)])
        while gcd(c,d)!=1: c+=N
        w,v=egcd(d,c); a=w;b=-v
        coeff=[]
        for A,B,D in [(1,i,3) for i in range(3)]+[(3,0,1)]:
            for k in cum_path(A*b+B*d,D*d): coeff.append((k,1))
            for k in cum_path(A*a+B*c,D*c): coeff.append((k,-1))
        add(coeff)
    add([(label(0,1),1)],1)  # 4 times the minimal real-period symbol.
    M=Matrix(eq); v=Matrix(rhs)
    sol,pars=M.gauss_jordan_solve(v)
    assert not pars and all(x.q==1 for x in sol)
    return [int(x) for x in sol]

def moments(p,dfa,t,weights):
    m=p**t
    chi=[(s,int(kronecker_symbol(dfa,s))) for s in range(dfa) if gcd(dfa,s)==1]
    # a has same wild label as its Teichmuller reduction times (1+p)^j
    teal={pow(a,p**(t-1),m) for a in range(1,p)}
    ex={v*pow(1+p,j,m)%m:j for j in range(p**(t-1)) for v in teal}
    assert len(ex)==p**(t-1)*(p-1)
    n=m*dfa
    ans=0
    for a,j in ex.items():
        wt=comb(j,2) if t==2 else (j%p)*(j//p)
        if wt%p==0:continue
        for s,v in chi:
            val=sum(weights[h] for h in cum_path((dfa*a+s*m)%n,n))
            ans+=wt*v*val
    return ans%p
if __name__=='__main__':
    p=int(sys.argv[1]);w=manin()
    assert len(w)==48
    rows=[]
    for dfa in [137,876]:
        row=[(-moments(p,dfa,2,w))%p,moments(p,dfa,3,w)]
        rows.append(row)
    print('column scalars (4 times base symbol and primitive twist sum)',p,rows,'det',(rows[0][0]*rows[1][1]-rows[0][1]*rows[1][0])%p)
