#!/usr/bin/env python3
"""Exact modular gcds of the Legendre Hasse polynomial and finite logarithm."""
import argparse, hashlib, json, math
ap=argparse.ArgumentParser()
ap.add_argument("--bound",type=int,default=1000)
args=ap.parse_args()
def trim(a):
    while a and a[-1]==0: a.pop()
    return a
def add(a,b,p):
    c=[0]*max(len(a),len(b))
    for i,x in enumerate(a): c[i]=(c[i]+x)%p
    for i,x in enumerate(b): c[i]=(c[i]+x)%p
    return trim(c)
def scale(a,c,p): return trim([(x*c)%p for x in a])
def mul(a,b,p):
    c=[0]*(len(a)+len(b)-1) if a and b else []
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]=(c[i+j]+x*y)%p
    return trim(c)
def rem(a,b,p):
    a=a.copy(); inv=pow(b[-1],p-2,p)
    while len(a)>=len(b) and a:
        t=a[-1]*inv%p; shift=len(a)-len(b)
        for j,y in enumerate(b): a[j+shift]=(a[j+shift]-t*y)%p
        trim(a)
    return a
def gcd(a,b,p):
    while b: a,b=b,rem(a,b,p)
    return scale(a,pow(a[-1],p-2,p),p) if a else []
def power(a,n,m,p):
    v=[1]
    while n:
        if n&1:v=rem(mul(v,a,p),m,p)
        a=rem(mul(a,a,p),m,p); n//=2
    return v
def divexact(a,b,p):
    a=a.copy(); q=[0]*max(1,len(a)-len(b)+1); inv=pow(b[-1],p-2,p)
    while a and len(a)>=len(b):
        j=len(a)-len(b); t=a[-1]*inv%p; q[j]=t
        for k,y in enumerate(b):a[j+k]=(a[j+k]-t*y)%p
        trim(a)
    assert not a
    return trim(q)
def primes(n):
    s=bytearray(b"\1")*(n+1);s[:2]=b"\0\0"
    for k in range(2,math.isqrt(n)+1):
        if s[k]: s[k*k:n+1:k]=b"\0"*(((n-k*k)//k)+1)
    return [i for i in range(5,n+1) if s[i]]
rows=[]
for p in primes(args.bound):
    n=(p-1)//2
    inv=[0,1]+[0]*(p-2)
    for k in range(2,p):inv[k]=-(p//k)*inv[p%k]%p
    h=[1]; c=1
    for k in range(1,n+1):
        c=c*(n-k+1)*inv[k]%p;h.append(c*c%p)
    l=[0]+inv[1:]
    g=gcd(h,l,p); gh=gcd(g,[2,-3,-3,2],p); ge=gcd(g,[1,-1,1],p)
    generic=divexact(divexact(g,gh,p),ge,p)
    deg=len(generic)-1
    rational=[1]
    if deg:
        x=[0,1]; xp=power(x,p,generic,p)
        one_minus_x=add([1],scale(x,-1,p),p)
        one_minus_xp=add([1],scale(xp,-1,p),p)
        den=mul(mul(x,x,p),mul(one_minus_x,one_minus_x,p),p)
        denp=rem(mul(mul(xp,xp,p),mul(one_minus_xp,one_minus_xp,p),p),generic,p)
        v=add(add([1],scale(x,-1,p),p),mul(x,x,p),p)
        vp=add(add([1],scale(xp,-1,p),p),mul(xp,xp,p),p)
        num=mul(mul(v,v,p),v,p);nump=rem(mul(mul(vp,vp,p),vp,p),generic,p)
        rational=gcd(generic,add(mul(num,denp,p),scale(mul(nump,den,p),-1,p),p),p)
    row={"p":p,"deg":len(g)-1,"equianharmonic":len(ge)-1,"harmonic":len(gh)-1,"generic":deg,"generic_rational_j":len(rational)-1}
    if deg:row["generic_poly"]=generic; row["rational_j_poly"]=rational
    rows.append(row)
blob=json.dumps(rows,sort_keys=True,separators=(",",":")).encode()
print("PARAMETERS",vars(args))
print("SHA256",hashlib.sha256(blob).hexdigest())
print("PRIMES",len(rows))
print("GENERIC",[r for r in rows if r["generic"]])
print("HARMONIC",[r for r in rows if r["harmonic"]])
print("DEGREES",[(r["p"],r["deg"]) for r in rows])
