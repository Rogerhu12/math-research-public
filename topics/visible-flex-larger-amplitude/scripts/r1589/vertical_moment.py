"""Evaluate the new vertical second-order compatibility functional on
the same six actual boxes. Only retrieve their previously verified centers."""
import json,io,os,pathlib,hashlib,zipfile
from flint import arb,ctx
word=int(os.environ['CROSS_WAIST'])
receipts=[[16400022306,11675,"b730df33d74a69e8453ff04cbb47d0ecacde1798e3b6da160c375abfbf965d60"],[16400112203,12047,"54988aea019a426ba94dc4bdfb7d680101322ae44babd9ebf29aa8047f096f2a"],[16400502191,12325,"839046a10a1c8b042a032a1fb9ba3e936c8951e2f9e5e48a4639bbdedabfff53"],[16400930399,12883,"90c54cacf4152ce04e8c4a81ec28ec0f5f197eb6f68b0ccd8eae9675ae7d16a0"],[16400062203,12830,"96e52e60ce5f08c6b3e54d825296dc5a11dee2c2993b5c64d38cf3165cb513a4"],[16400102336,13275,"ed9323c2ae0bf36468683bfb86cbe0f44c350456648a559cce1440871588cfae"]]
aid,sz,digest=receipts[word]
raw=pathlib.Path('control.zip').read_bytes()
assert (len(raw),hashlib.sha256(raw).hexdigest())==(sz,digest)
with zipfile.ZipFile(io.BytesIO(raw)) as z:
    key,=[n for n in z.namelist() if n.split('/')[-1]=='proof.json']
    record=json.loads(z.read(key))
assert record['record']['root'] and record['record']['512'][1]
cen=record['center'];N=record['record']['N'];a,b=record['record']['knots']
scale=10**13
ctx.prec=160
zero=arb(0);one=arb(1)
def ball(r):return arb(0,r)
def dot(v):return sum(v,zero)
eps=one/(10**9)
L=arb(cen[0])/scale
B=arb(cen[1])/scale
def knots(full):
    return [arb(cen[i])/scale+(ball(eps) if full and i in (a,b) else zero) for i in range(2,N+2)]+[-B*B]
def shift(i):return (one if i+2==a else zero,one if i+2==b else zero)
def expand(j,full=True):
    k=knots(full);r=arb(j*j)/(N*N)
    h=[one,zero,zero];d=[zero]*3
    cubics=[];series=[]
    for ii,(A,C) in enumerate(zip(k,k[1:])):
        V=[A,zero,3*(C-A),-2*(C-A)]
        U=[[t,zero,3*(s-t),-2*(s-t)] for t,s in zip(shift(ii),shift(ii+1))]
        cubics.append(V)
        c=[[x,y] for x,y in zip(h,d)]
        for m in range(139):
            for l in range(3):
                val=dot(V[i]*c[l][m-i] for i in (0,2,3) if m>=i)
                if l:val+=dot(U[l-1][i]*c[0][m-i] for i in (0,2,3) if m>=i)
                c[l].append(-r*val/((m+1)*(m+2)))
        # All scaled Taylor coefficients on the disk of radius 2.
        M=10**19
        assert all(abs(z)*(2**i)<M for col in c for i,z in enumerate(col))
        assert all(4*r*dot((abs(V[i])+abs(u[i]))*(2**i) for i in range(4))<140*141 for u in U)
        e=arb(M)/(2**140)
        h=[dot(col)+ball(e) for col in c]
        d=[dot(i*y for i,y in enumerate(col))+ball(142*e) for col in c]
        series.append(c[0])
    return [N*y+j*B*x for x,y in zip(h,d)],series,cubics
def evalhd(c,x):
    h=c[-1];d=zero
    for a in reversed(c[:-1]):d=d*x+h;h=h*x+a
    e=arb(10**19)/(2**140)
    return h+ball(e),N*(d+ball(142*e))
# Pair of a finite power series and a supremum tail on the unit interval.
def norm(v):return dot(abs(y) for y in v)
def times(x,y):
    p,e=x;q,f=y
    c=[zero]*(len(p)+len(q)-1)
    for i,s in enumerate(p):
        for l,t in enumerate(q):
            c[i+l]=c[i+l]+s*t
    return c,norm(p)*f+norm(q)*e+e*f
def sub(x,y,l=1):
    p,e=x;q,f=y
    assert len(p)==len(q)
    return [s-t/l for s,t in zip(p,q)],e+f/l
def field(c):
    e=arb(10**19)/(2**140)
    return (c,e),([N*i*y for i,y in enumerate(c) if i],142*N*e)
values=[expand(j) for j in (1,2,4)]
total=zero;tail=zero
for i in range(N):
    ((g,d),(h,m),(k,_))=[field(t[1][i]) for t in values]
    q=values[0][2][i],zero
    A=times(d,h);C=times(g,m)
    W=sub(A,C,4);D=sub(C,A)
    prod,err=times(times(q,k),times(W,D))
    total-=8*(dot(x/(s+1) for s,x in enumerate(prod))+ball(err.upper()))/N
    tail+=8*err/N
(g,d),(h,_),(k,_)=[evalhd(t[1][-1],one) for t in values]
P=g+d/B;M=g-d/B
outer=-B**3*h*h*k*(3*P*P/2-M*M/10)
final=total+outer
sign=1 if final>0 else (-1 if final<0 else 0)
for precision in [4,6,9,12]:
    den=10**precision
    lo=int(float(final.lower())*den)-2
    hi=int(float(final.upper())*den)+2
    assert arb(lo)/den<final and arb(hi)/den>final
    if lo*hi>0:break
rec=dict(w=word,sign=sign,inner=str(total),outer=str(outer),tail=str(tail),total=str(final),lo=lo,hi=hi,den=den)
print('MOMENT',json.dumps(rec))
data=json.dumps(rec).encode()
pathlib.Path('vertical.json').write_bytes(data)
print('DIGEST','vertical.json',len(data),hashlib.sha256(data).hexdigest())
