"""Directed spin lower bound over all materials and the whole fixed piecewise cubic clock."""
import json
import pathlib
import time
import numpy as np
from scipy.interpolate import CubicSpline
from flint import arb,acb,fmpz_mat,ctx
ctx.prec=144
B=2**77;V=2**76;A=2**58
N=96;M=64;D=384


def near(x,q):
    i=0
    for _ in range(3):i+=int(round(float(x*q-i)))
    if not abs(x*q-i)<1:raise ArithmeticError('certified sine/cosine rounding')
    return i


def lower(x):
    v=float(x)
    while not arb(float(v))<=x:v=np.nextafter(v,-np.inf)
    return float(v)


def upper(x):
    v=float(x)
    while not arb(float(v))>=x:v=np.nextafter(v,np.inf)
    return float(v)


def quant(x,s):
    return np.asarray([int(round(float(v)*s)) for v in x.ravel()],dtype=object).reshape(x.shape)


def cut(C):
    x,y,z,w=C;m=x+3*y+3*z+w
    return [np.stack([8*x,4*(x+y),2*(x+2*y+z),m]),
            np.stack([m,2*(y+2*z+w),4*(z+w),8*w])]


def main():
    start=time.monotonic()
    fn=lambda s:next(pathlib.Path('.').rglob(s))
    data=np.load(fn('one-all-time-period-neutral-spin-space-and-two-full-physical-torus-motions.npz'))
    cert=json.load(open(fn('directed-integer-period-space-nearby-root.json')))
    if not cert['positive'] or not cert['nearby_space_Frobenius_radius']<7.328e-10:
        raise ArithmeticError('upstream exact space')
    U=quant(data['space'],V)
    freq=[(i,j) for i in range(7) for j in range(-4,5) if i or j>0]
    ff=[(0,0)]+freq+freq;f=len(ff);dim=U.shape[1]
    sqrt2=arb(2).sqrt()
    cs=[];sn=[]
    for i in range(D):
        v=acb(0,2*arb.pi()*i/D).exp()*sqrt2
        cs.append(near(v.real,B));sn.append(near(v.imag,B))
    Bgrid=[]
    for i in range(N):
        for j in range(M):
            idx=[(2*(2*i+1)*k+3*(2*j+1)*l)%D for k,l in freq]
            Bgrid.append([B]+[cs[m] for m in idx]+[sn[m] for m in idx])
    base=fmpz_mat(Bgrid)*fmpz_mat(U.reshape(f,4*dim).tolist())
    a=data['coordinates'];h=data['clock'];s=CubicSpline(h,a,axis=0)
    wide=np.diff(h)[:,None]/3
    blocks=quant(np.stack([a[:-1],a[:-1]+wide*s(h[:-1],1),a[1:]-wide*s(h[1:],1),a[1:]],axis=1),A)
    # Exact dyadic control endpoints, including the shared values at each joint.
    if any((blocks[:-1,3]-blocks[1:,0]).ravel()):raise ArithmeticError('cubic time join')
    assert blocks[0,0,0]==A and not any(blocks[0,0,1:])
    bands=lambda C:[v for w in cut(C) for v in cut(w)]
    allc=[v for C in blocks for v in bands(C)]
    factor=A*64;cof=B*V*factor
    mn=None;mx=0;largest=0;rounding=0
    dr=np.array([abs(k)*9*M+abs(l)*9*N for k,l in ff],dtype=object)
    for C in allc:
        largest=max(largest,max(np.sum(abs(C),axis=1)))
        cs0=(U@C.T).reshape(f,4,4)
        Uabs=np.max(abs(cs0),axis=2)
        # Conservative universal bounds per quaternion component throughout the box.
        deriv=int(max(dr@Uabs));roundb=int(max(np.sum(Uabs,axis=0)))
        err=(deriv*B+2*N*M-1)//(2*N*M)+roundb
        rounding=max(rounding,err)
        tmp=fmpz_mat(np.kron(np.eye(4,dtype=int).astype(object),C.T).tolist())
        val=base*tmp
        low=None;high=0
        for i in range(N*M):
            x=[int(val[i,j]) for j in range(16)]
            ray=max(max(min(x[j:j+4]),-max(x[j:j+4])) for j in range(0,16,4))
            high=max(high,max(abs(z) for z in x))
            if low is None or ray<low:low=ray
        this=low-err
        if mn is None or this<mn:mn=this
        mx=max(mx,high+err)
    # 117 is the sum of squares of this exact real Fourier basis at every point.
    shift=arb(117).sqrt()*arb(int(largest))/factor*(arb(8)/10**10)
    lo=arb(int(mn))/cof-shift
    # A bound for the Euclidean norm follows from the four component suprema.
    hi=2*arb(int(mx))/cof+shift
    result=dict(dimension=dim,space_radius=8e-10,space_time_cells=len(allc)*N*M,
        nonzero=bool(lo>0),true_norm_lower=lower(lo),true_norm_upper=upper(hi),
        maximum_coefficient_l1=upper(arb(int(largest))/factor),perturbation_sup=upper(shift),
        saved_bernstein_denominator=str(A),seconds=time.monotonic()-start)
    np.savez_compressed('exact-dyadic-cubic-time-controls-in-the-period-neutral-space.npz',
        controls=np.asarray(blocks,dtype=np.int64),den_bits=58,knot_numerators=np.array([0,5,10,16,23,31,39,47]))
    with open('exact-period-neutral-nonzero-spin-clock.json','w') as fp:json.dump(result,fp)
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)


if __name__=='__main__':main()
