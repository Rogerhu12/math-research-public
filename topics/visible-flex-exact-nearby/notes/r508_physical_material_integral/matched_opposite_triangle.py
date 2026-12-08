"""Bounded floating evaluation of the affine-triangle exponential moments."""
import math
import numpy as np


def cis(x):
    if np.max(abs(x),initial=0)>2e5: raise ValueError('argument reduction range')
    k=np.rint(x*(2/np.pi)).astype(np.int64)
    y=x-k*(np.pi/2)
    if np.max(abs(y),initial=0)>.786: raise ValueError('quadrant reduction')
    t=-y*y
    co=np.full_like(y,1/math.factorial(20))
    si=np.full_like(y,1/math.factorial(21))
    for m in range(9,-1,-1):
        co=1/math.factorial(2*m)+t*co
        si=1/math.factorial(2*m+1)+t*si
    return (co+1j*(y*si))*np.array([1,1j,-1,-1j])[k%4]


def unit(x):
    # Integrals of e^(ixt) and t*e^(ixt), from t=0 to t=1.
    z=1j*x; small=abs(x)<.0625; zs=z[small]
    f=np.empty_like(z); h=np.empty_like(z)
    fs=np.full_like(zs,1/(math.factorial(10)*11)); hs=np.full_like(zs,1/(math.factorial(10)*12))
    for n in range(9,-1,-1):
        fs=1/(math.factorial(n)*(n+1))+zs*fs
        hs=1/(math.factorial(n)*(n+2))+zs*hs
    f[small]=fs; h[small]=hs
    q=~small
    if np.any(q):
        e=cis(x[q]); f[q]=(e-1)/z[q]; h[q]=(e-f[q])/z[q]
    return f,h


def mean(a,b,c,wa,wb,wc):
    u=b-a; v=c-a
    swap=abs(u)>abs(v)
    u,v=np.where(swap,v,u),np.where(swap,u,v)
    w1,w2=np.where(swap,wc,wb)-wa,np.where(swap,wb,wc)-wa
    if np.max(abs(v),initial=0)>512:raise ValueError('phase increment')
    small=abs(v)<.25; out=np.empty_like(a,dtype=complex)
    q=~small
    if np.any(q):
        p=u[q]; t=v[q]
        f,h=unit(p); g,j=unit(p-t)
        iv=1j*t; e=cis(t)
        I=2*(e*g-f)/iv
        I1=2*(e*j-h)/iv; I2=(2*e*(g-j)-I)/iv
        out[q]=wa[q]*I+w1[q]*I1+w2[q]*I2
    if np.any(small):
        p=1j*u[small]; t=1j*v[small]
        base=wa[small]; db=w1[small]; dc=w2[small]
        total=np.asarray(base+(db+dc)/3,dtype=complex)
        tm=np.ones_like(p); hom=tm.copy(); sx=tm.copy(); sy=tm.copy()
        for n in range(1,13):
            tm*=t
            hom=p*hom+tm; sx=p*sx+hom; sy=t*sy+hom
            total+=2*(base*hom/math.factorial(n+2)+(db*sx+dc*sy)/math.factorial(n+3))
        out[small]=total
    return cis(a)*out
