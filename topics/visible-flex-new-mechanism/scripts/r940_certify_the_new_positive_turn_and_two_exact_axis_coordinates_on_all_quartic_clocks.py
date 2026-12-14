"""Exact positive angular profiles for the physical first-form trials."""
import math,hashlib,json
from pathlib import Path
import numpy as np
from flint import arb as A,arb_poly as P,ctx
ctx.prec=144

N=960
L=A(1534398)/10**6
PI=A.pi()
h=L/N

def dyadic(x):
    p,q=float(x).as_integer_ratio()
    return A(p)/q

def row(data,mid):
    a=[dyadic(x) for x in data]
    a[0]=A(0);a[-1]=PI/2
    if mid:
        a[N//2]=PI/4
        for i in range(N//2):a[N-i]=PI/2-a[i]
    return a

def integral(a):
    # Extend tangent angles by odd reflection at both endpoints.
    coeff=[-a[1]]+a+[PI-a[-2]]
    x=y=A(0)
    for i in range(N):
        w,p,q,r=coeff[i:i+4]
        b=(w+4*p+q)/6
        delta=P([0,3*(q-w),3*(w-2*p+q),-w+3*p-3*q+r])*(A(1)/6)
        # Both the polynomial and its center are fixed on this panel.
        # The kinematic rate bound gives the absolute Taylor remainder.
        d=A('3.339596')*h
        t=P([1])
        c=b.cos();s=b.sin()
        for j in range(9):
            integral=sum((t[k]/(k+1) for k in range(len(t))),A(0))
            x+=s*integral;y+=c*integral
            t=t*delta*(A(1)/(j+1))
            c,s=-s,c
        rem=d**9/math.factorial(9)
        x+=A(0,1)*rem;y+=A(0,1)*rem
    return x*h,y*h

def main():
    f=Path("positive-waist.npz")
    assert hashlib.sha256(f.read_bytes()).hexdigest()=="8647a1aa8e31a1db479654e4953d530b6bf6f6a7dc2fb62f2904a0724498d18b"
    with np.load(f,allow_pickle=False) as p:
        data=p['p5000']
    assert data.shape==(285,N+1) and np.isfinite(data).all()
    lo=A(10);hi=A(0)
    for j,values in enumerate(data):
        a=row(values,j==284)
        for p,q in zip(a,a[1:]):
            d=(q-p)/h
            lo=min(lo,d.lower());hi=max(hi,d.upper())
    assert lo>A('0.004999') and hi<A('3.339596')
    assert A('.2994')*hi<1
    print('RATE',str(lo),str(hi),flush=True)
    x,y=integral(row(data[0],False))
    assert x-y>A('.8964553')
    assert (x*x+y*y).sqrt()<A('1.41')
    print('AXES',str(x),str(y),str(x-y),flush=True)
    path=Path("waist-turning.json")
    path.write_text(json.dumps(dict(minimum=str(lo),maximum=str(hi),x=str(x),y=str(y),gap=str(x-y))))

if __name__=="__main__":main()
