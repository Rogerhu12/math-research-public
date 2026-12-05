"""Exact rational radial/Fourier Gram proof on the constructed .26 ring."""
import argparse,hashlib,importlib,json
from fractions import Fraction as Q
from math import comb,lcm
from pathlib import Path
import numpy as np
from c9e73f4a_global_gram_packet import asq,Spline,gate,add,mul,poly,spline_piece
from c9e73f4a_native_cartesian import restored
from types import SimpleNamespace
from c9e73f4a_normal_fit import digest,METRIC
base=importlib.import_module('199e704e_normal_vector')


def firsts(h,k,field):
    z=h[:k+1,field]
    a=np.array([Q(float(x.real)) for x in z],object);b=np.array([Q(float(x.imag)) for x in z],object)
    # Exact mirror parity on the three physical coordinates; H(0) and H(N/2)
    # are the usual real FFT exceptions. The selected count remains below Nyquist.
    f=np.arange(k+1);a[(f%2!=(field!=0))|(field==1)]=0;b[(f%2!=(field!=0))|(field!=1)]=0
    return np.stack((np.r_[a[:0:-1],a],np.r_[-b[:0:-1],b]))


def same_den(a):
    den=lcm(*(x.denominator for x in a.flat))
    return np.array([x.numerator*(den//x.denominator) for x in a.flat],object).reshape(a.shape),den


def dot_product(a,b):
    a,da=same_den(a);b,db=same_den(b);k=a.shape[-1]+b.shape[-1]-1
    r=np.zeros((len(a)+len(b)-1,2,k),object)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            for f in range(x.shape[0]):
                re,im=x[f];R,I=y[f]
                r[i+j,0]+=np.convolve(re,R)-np.convolve(im,I)
                r[i+j,1]+=np.convolve(im,R)+np.convolve(re,I)
    return np.array([Q(x,da*db) for x in r.flat],object).reshape(r.shape)


def radial(x,h):
    X,V,A=x[0];Y,U,B=x[1]
    a0=X;a1=h*V;a2=h*h*A/2
    b0=Y-a0-a1-a2;b1=h*U-a1-2*a2;b2=h*h*B-2*a2
    return np.stack((a0,a1,a2,10*b0-4*b1+b2/2,-15*b0+7*b1-b2,6*b0-3*b1+b2/2))


def restricted(p,l,w):
    if l==0 and w==1:return p.copy()
    return np.stack([sum((p[j]*comb(j,i)*l**(j-i)*w**i for j in range(i,len(p))),np.zeros_like(p[0])) for i in range(len(p))])


def profile(ch,c):
    n=ch.nr;kv=list(map(Q,ch.R.t));C=asq(ch.R.c)
    R=Spline(kv,C@asq(c[-2*n:-n]));A=Spline(kv,C@asq(c[-n:]))
    vf,full,base,cut,L,rho,r0=map(Q,(ch.hard,ch.transition,ch.flat,.91,ch.L,ch.rho,ch.fixed_radius))
    edges=sorted(set(kv+[vf,full,base,cut]))
    def f(l,r):
        if any(l<b<r for b in edges):raise ValueError('crossed target profile piece')
        h=gate(l,r,vf,full);hh=add(poly(Q(1)),-h);s=gate(l,r,base,cut);ss=add(poly(Q(1)),-s)
        lin=poly(rho+L*(1-l),-L*(r-l))
        return (add(poly(L),mul(hh,spline_piece(A,l,r))),add(r0*h,mul(hh,add(add(r0*s,mul(ss,lin)),spline_piece(R,l,r)))))
    return edges,f


def clock(initial,k):
    n=4096
    g=np.zeros((n//2+1,3),complex);g[:7]=initial[:7]
    samples=np.fft.irfft(g*(1j*np.arange(len(g))[:,None]),n=n,axis=0)*n
    w=np.linalg.norm(samples,axis=1);w/=np.mean(w);c=(np.fft.rfft(w)/n)[:k+1].real
    c[1::2]=0.;c[0]=1.
    return c


def subtract_target(data,pol,angles):
    ndeg=max(len(data),len(pol));out=np.zeros((ndeg,*data.shape[1:]),object);out[:len(data)]=data
    center=(out.shape[-1]-1)//2;ka=(len(angles)-1)//2
    for i,a in enumerate(pol):
        out[i,0,center-ka:center+ka+1]-=a*angles
    return sum(abs(x) for x in out.flat)


def run():
    p=argparse.ArgumentParser();p.add_argument('state',type=Path);p.add_argument('--modes',type=int,default=32);p.add_argument('--clock-modes',type=int,default=24)
    p.add_argument('--inputs',type=Path,default=Path('continuation-inputs'));p.add_argument('--geometry-packet',action='store_true')
    a=p.parse_args();k=a.modes
    args=SimpleNamespace(**{key:a.inputs/name for key,name in base.FILES.items()})
    if digest(args.frozen)!=METRIC:raise ValueError('different fixed reference')
    _,ch,c=restored(args);edges,prof=profile(ch,c)
    with np.load(a.state,allow_pickle=False) as z:
        if str(z['target'])!='8bb6da01458089261021c35f78fbfdc18a8f4dc8ad5a19db40aa565eb49a356a':raise ValueError('wrong target')
        knots=list(map(Q,z['knots']));data=z['jet_coefficients'];h0=z['initial_fourier']
    if not (k<data.shape[2]-1 and a.clock_modes<=k and knots[0]>.17 and knots[-1]<.99):raise ValueError('unsupported world')
    if a.geometry_packet:
        path=a.state.with_name('geometry.packet')
        with path.open('w') as fp:
            print(len(knots),k,file=fp)
            for v,row in zip(knots,data):
                print(format(float(v),'.17g'),file=fp)
                for i in range(3):
                    for f in range(3):
                        h=firsts(row[i],k,f)
                        # Input coefficients are exact doubles times zero, one, or two.
                        z=h[0 if f!=1 else 1,k:].copy()
                        if f==1:z=-z
                        z[1:]*=2
                        print(' '.join(format(float(q),'.17g') for q in z),file=fp)
        print(json.dumps(dict(geometry_packet=digest(path))),flush=True)
    clockc=clock(h0,a.clock_modes);clock1=np.array([Q(a) for a in np.r_[clockc[:0:-1],clockc]],object);clock2=np.convolve(clock1,clock1)
    wmin=1-2*sum(abs(Q(c)) for c in clockc[1:]);assert wmin>0
    np.save(a.state.with_name('clock.npy'),clockc)
    gr=np.stack([[[firsts(h,k,f) for f in range(3)] for h in row] for row in data])
    ks=np.arange(-k,k+1);processed=0;bound=Q();worst=[]
    for j,(ll,rr) in enumerate(zip(knots,knots[1:])):
        h=rr-ll;P=radial(gr[j:j+2],h)
        V=np.stack([i*P[i]/h for i in range(1,len(P))])
        U=np.stack((-P[:,:,1]*ks,P[:,:,0]*ks),axis=2)
        E,F,G=(dot_product(x,y) for x,y in ((V,V),(V,U),(U,U)))
        partitions=[ll,*[q for q in edges if ll<q<rr],rr]
        for l,r in zip(partitions,partitions[1:]):
            A,R=prof(l,r);amin=A[0]-sum(abs(a) for a in A[1:]);rmin=R[0]-sum(abs(a) for a in R[1:])
            if amin<=0 or rmin<=0:raise ArithmeticError('target rank')
            shift=(l-ll)/h;width=(r-l)/h
            ep=subtract_target(restricted(E,shift,width),mul(A,A),np.array([Q(1)]))/amin**2
            fp=sum(abs(x) for x in restricted(F,shift,width).flat)/(amin*rmin*wmin)
            gp=subtract_target(restricted(G,shift,width),mul(R,R),clock2)/(rmin*wmin)**2
            peak=fp+max(ep,gp)
            if peak>bound:bound=peak;worst=[j,float(l),float(r),*[float(q) for q in (ep,fp,gp)]]
            processed+=1
        print(json.dumps(dict(piece=j,processed=processed,upper=float(bound),worst=worst)),flush=True)
    print(json.dumps(dict(result='strict_ring',upper_binary64=float(np.nextafter(float(bound),np.inf)),ppm=bound<Q(1,1000000),
        target=METRIC,state=digest(a.state),clock_sha256=digest(a.state.with_name('clock.npy')),fourier=k,clock_modes=a.clock_modes,
        radial_cells=processed,q_clock_lower=float(np.nextafter(float(wmin),0)),v=[str(knots[0]),str(knots[-1])])),flush=True)


if __name__=='__main__':run()
