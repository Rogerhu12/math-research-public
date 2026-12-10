"""Directed Taylor transport for the two original R1576 waist fields.

All intervals are inclusive integer multiples of 2^-BITS. Shifted polynomial
coefficients are Taylor coefficients (not unscaled derivatives).
"""
from fractions import Fraction
from math import comb,isqrt
from pathlib import Path
import json

OUT=Path("directed_buffer_native")
OUT.mkdir(exist_ok=True)
B=1
Z=(0,0)


def rat(a,b=1):
    return a*B//b,-((-a*B)//b)


def add(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[1],-x[0]
def sub(x,y):return add(x,neg(y))
def scale(x,k):return (x[0]*k,x[1]*k) if k>=0 else (x[1]*k,x[0]*k)


def mul(x,y):
    v=[a*b for a in x for b in y]
    return min(v)//B,-((-max(v))//B)


def div(x,y):
    if y[0]<=0:raise ValueError("strict positive divisor required")
    v=[(a*B,b) for a in x for b in y]
    return min(a//b for a,b in v),max(-((-a)//b) for a,b in v)


def root(x):
    if x[0]<0:raise ValueError("nonnegative square root required")
    a=isqrt(x[0]*B);b=isqrt(x[1]*B)
    return a,b+(b*b<x[1]*B)


def absmax(x):return max(abs(x[0]),abs(x[1]))
def pack(x):return [str(x[0]),str(x[1])]


def horner(a,x):
    v=Z
    for c in reversed(a):v=add(c,mul(x,v))
    return v


def plus(a,b):
    n=max(len(a),len(b))
    return [add(a[i] if i<len(a) else Z,b[i] if i<len(b) else Z) for i in range(n)]


def times(a,k):return [scale(v,k) for v in a]


def product(a,b):
    c=[Z]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]=add(c[i+j],mul(x,y))
    return c


def background(x):
    # The printed decimal and its binary64 representation are both included.
    aa=(rat(224561113842990,10**14)[0],rat(224561113842991,10**14)[1])
    h=[rat(1),Z,aa,Z,rat(-3),Z,rat(23,10)]
    h=[horner([scale(h[j],comb(j,i)) for j in range(i,len(h))],x) for i in range(len(h))]
    xp=[x,rat(1)]
    g=[sub(rat(1),mul(x,x)),scale(x,-2),rat(-1)]
    g2=product(g,g);d=[scale(v,i+1) for i,v in enumerate(h[1:])]
    dd=[scale(v,i+1) for i,v in enumerate(d[1:])]
    P=product(g2,h)
    N=plus(plus(times(h,-1),times(product(product(xp,g),d),-2)),product(g2,dd))
    t=root(g[0])
    r=mul(t,h[0]);rp=sub(mul(t,d[0]),div(mul(x,h[0]),t))
    return P,N,r,rp


def coefficients(P,N,k,y,dy,order):
    a=[y,dy]
    for i in range(order-1):
        u=Z
        for j in range(1,min(i,len(P)-1)+1):
            u=add(u,scale(mul(P[j],a[i+2-j]),(i+2-j)*(i+1-j)))
        for j in range(min(i,len(N)-1)+1):
            u=add(u,scale(mul(N[j],a[i-j]),k))
        a.append(div(neg(u),scale(P[0],(i+2)*(i+1))))
    return a


def run(bits,nstep,order):
    global B
    B=2**bits
    h=rat(1,nstep)
    words=[(rat(1),Z),(rat(1),Z)]
    output=[]
    samples={32,46,58,65,68,70,72,75,78,80,82,85,90,92,94}
    for i in range(94*nstep//100):
        x=rat(i,nstep);x1=rat(i+1,nstep)
        p,n,_,_=background(x);pp,nn,_,_=background((x[0],x1[1]))
        for j,(u,v) in enumerate(words):
            k=(2 if j==0 else 4)**2-1
            a=coefficients(p,n,k,u,v,order)
            omega=div(scale(nn[0],k),pp[0]);g=(0,absmax(omega))
            d=sub(rat(1),div(mul(mul(h,h),g),rat(2)))
            if d[0]<=0:raise ValueError("Picard upper bound failed")
            m=div(add((0,absmax(u)),mul(h,(0,absmax(v)))),d)[1]
            d1=absmax(v)+mul(h,mul(g,(0,m)))[1]
            rem=coefficients(pp,nn,k,(-m,m),(-d1,d1),order+1)[order+1]
            # Value Taylor of degree n, derivative Taylor of degree n-1.
            ua=horner(a+[rem],h)
            va=horner([scale(z,j+1) for j,z in enumerate(a[1:])]+[scale(rem,order+1)],h)
            words[j]=ua,va
        if (i+1)*100%nstep==0 and (i+1)*100//nstep in samples:
            _,_,r,rp=background(x1);w=[]
            for j,(u,v) in zip((2,4),words):
                num=add(mul(r,v),scale(mul(rp,u),j*j-1))
                Hf=div(neg(num),rat(j*j))
                w.append(dict(j=j,a=pack(u),aPrime=pack(v),Hf=pack(Hf)))
            output.append(dict(x100=(i+1)*100//nstep,fields=w))
    obj=dict(bits=bits,steps=nstep,order=order,rows=output)
    (OUT/f'true_{bits}.json').write_text(json.dumps(obj))
    # The decimal columns are only readings of the exact integer return.
    for row in output:
        a,b=map(int,row['fields'][1]['Hf'])
        print('DIRECTED_FOUR '+json.dumps(dict(bits=bits,x100=row['x100'],
              Hf4=[str(a),str(b)],read=[float(Fraction(a,B)),float(Fraction(b,B))])),flush=True)
    return len(output)


if __name__=='__main__':
    for cfg in [(112,300,13),(144,600,17)]:
        print('COMPLETE_DIRECTED '+str([*cfg,run(*cfg)]),flush=True)
