#!/usr/bin/env python3
"""Directed full-domain Gram bounds for the literal R334 finite collar.

Radial Bernstein products retain the cancellation of the metric equations.
Angular derivatives through order two use a bounded, explicit radix-2 DFT;
the third-order Taylor remainder uses the complete Fourier spectrum and the
original analytic material curve's C2 curvature bounds. NumPy FFT is not used.
All input binary coefficients denote exact real numbers.
"""
import argparse
import hashlib
import io
import json
import math
import os
import time
import zipfile
from pathlib import Path
for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np
from mpmath import iv
iv.dps=45
EPS=2.0**-53
TINY=1e-295
lo=lambda a:np.nextafter(a,-np.inf)
hi=lambda a:np.nextafter(a,np.inf)
pt=lambda a:(np.asarray(a,dtype=float),np.asarray(a,dtype=float))
def add(a,b):return lo(a[0]+b[0]),hi(a[1]+b[1])
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
    v=(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1])
    return lo(np.minimum.reduce(v)),hi(np.maximum.reduce(v))
def div(a,b):
    if np.any(b[0]<=0):raise ValueError('Nonpositive denominator')
    return mul(a,(lo(1/b[1]),hi(1/b[0])))
def stk(a):return np.stack([x[0] for x in a]),np.stack([x[1] for x in a])
def ivbox(x):return float(lo(float(x.a))),float(hi(float(x.b)))
def center(a):
    c=a[0]/2+a[1]/2
    r=hi(np.maximum(abs(c-a[0]),abs(a[1]-c))*(1+8*EPS)+TINY)
    return c,r
def abs1(z):return hi(abs(z.real)+abs(z.imag))
def bump(x):return hi(x*(1+32*EPS)+TINY)
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        while True:
            b=f.read(1024*1024)
            if not b:break
            h.update(b)
    return h.hexdigest()


def state_rows(path):
    """Only two 0.45 MB radial endpoint blocks are resident, never the full NPZ."""
    with zipfile.ZipFile(path) as z:
        with z.open('deltaSpectrum.npy') as f:
            version=np.lib.format.read_magic(f)
            if version==(1,0):shape,fortran,dtype=np.lib.format.read_array_header_1_0(f)
            elif version==(2,0):shape,fortran,dtype=np.lib.format.read_array_header_2_0(f)
            else:raise ValueError('Unregistered NPY header version')
            if shape!=(257,3,3073,3) or fortran or dtype!=np.dtype('<c16'):
                raise ValueError('Wrong actual spectrum layout')
            size=math.prod(shape[1:])*dtype.itemsize
            for i in range(shape[0]):
                block=f.read(size)
                if len(block)!=size:raise ValueError('Truncated actual coefficients')
                yield np.frombuffer(block,dtype=dtype).reshape(shape[1:])
            if f.read(1):raise ValueError('Trailing coefficient bytes')


class DirectedDFT:
    """Complex Euclidean error discs; exact roots of unity have modulus one.

    A butterfly uses < 20 real rounded operations. For multiplication by a
    unit twiddle, the old input error is not multiplied by sqrt(2). Centers
    use ordinary complex arithmetic; all its rounding is separately paid.
    """
    def __init__(self,n):
        if n<2 or n&(n-1):raise ValueError('Power of two required')
        self.n=n
        bits=n.bit_length()-1
        q=np.arange(n,dtype=np.int64);rev=np.zeros(n,dtype=np.int64)
        for _ in range(bits):rev=(rev<<1)|(q&1);q>>=1
        self.rev=rev
        self.twiddle=[]
        for length in (1<<j for j in range(1,bits+1)):
            self.twiddle.append(self.phase(length//2,2, length))
    @staticmethod
    def phase(count,numerator,denominator):
        c=np.empty(count,dtype=complex);r=np.empty(count)
        for j in range(count):
            a=iv.pi*(numerator*j)/denominator
            rb,ib=ivbox(iv.cos(a)),ivbox(iv.sin(a))
            rc,rr=center(rb);ic,ir=center(ib)
            c[j]=complex(float(rc),float(ic));r[j]=bump(rr+ir)
        return c,r
    @staticmethod
    def times_unit(c,r,w,wr):
        z=c*w
        # Exact |w_true|=1, so |(c+dc)w_true-c*w| <= r+|c|*wr.
        e=bump(r+abs1(c)*wr+32*EPS*abs1(c)*abs1(w))
        return z,e
    def transform(self,c,r):
        if c.shape[-1]!=self.n:raise ValueError('Wrong DFT width')
        c=c[...,self.rev].copy();r=r[...,self.rev].copy()
        shape=c.shape
        length=2
        for w,wr in self.twiddle:
            half=length//2
            cc=c.reshape(*shape[:-1],self.n//length,length)
            rr=r.reshape(*shape[:-1],self.n//length,length)
            a=cc[...,:half].copy();ar=rr[...,:half].copy()
            b,br=self.times_unit(cc[...,half:],rr[...,half:],w,wr)
            rad=bump(ar+br+8*EPS*(abs1(a)+abs1(b)))
            cc[...,:half]=a+b;cc[...,half:]=a-b
            rr[...,:half]=rad;rr[...,half:]=rad
            length*=2
        return c,r


def controls(z0,z1,left,right):
    h=sub(pt(right),pt(left));hh=mul(h,h)
    aa=z0.view(float).reshape(*z0.shape,2)
    bb=z1.view(float).reshape(*z1.shape,2)
    A,B=pt(aa[0]),pt(bb[0])
    lv,rv=[div(mul(h,pt(y)),pt(5)) for y in (aa[1],bb[1])]
    la,ra=[div(mul(hh,pt(y)),pt(20)) for y in (aa[2],bb[2])]
    return stk([A,add(A,lv),add(add(A,mul(pt(2),lv)),la),
                add(sub(B,mul(pt(2),rv)),ra),sub(B,rv),B]),h


def physical_spectra(box,dft,phase):
    """Return all five angular derivatives of degree-five radial controls."""
    cc,rr=center(box)
    c=(cc[...,0]+1j*cc[...,1]).transpose(0,2,1)
    r=bump((rr[...,0]+rr[...,1]).transpose(0,2,1))
    m=c.shape[-1]
    k=np.arange(m,dtype=np.int64)
    w=np.full(m,2.,dtype=float);w[0]=w[-1]=1.
    outc=np.empty((5,*c.shape[:-1],dft.n),dtype=float)
    outr=np.empty(outc.shape,dtype=float)
    for b in range(5):
        # k**b is an exact integer <=3072**4<2**53.
        factor=w*(k**b)
        v=c*((1j)**b)*factor
        er=bump(r*factor+8*EPS*abs1(c)*factor)
        fc=np.zeros((*c.shape[:-1],dft.n),dtype=complex)
        fr=np.zeros(fc.shape,dtype=float)
        fc[...,:m],fr[...,:m]=dft.times_unit(v,er,*phase)
        fc,fr=dft.transform(fc,fr)
        outc[b]=fc.real;outr[b]=fr
    return outc,outr


def radial_derivative(D,h):
    c,r=D
    c0=c[:,1:]-c[:,:-1]
    r0=bump(r[:,1:]+r[:,:-1]+8*EPS*(abs(c[:,1:])+abs(c[:,:-1])))
    f,fr=center(div(pt(5.),h))
    v=c0*f
    er=bump(r0*(abs(f)+fr)+abs(c0)*fr+8*EPS*abs(c0)*abs(f))
    return v,er


def full_angular_bounds(box,h):
    """Whole span, all angles, Euclidean bounds for Dx^(j), Du^(j)."""
    vals=[];cur=box
    for radial in range(2):
        mag=np.maximum(abs(cur[0]),abs(cur[1])).sum(axis=-1)
        # convex hull in the radial Bernstein variable, all 3073 modes.
        mag=mag.max(axis=0)
        k=np.arange(len(mag),dtype=np.int64)[:,None]
        w=np.full(k.shape,2.,dtype=float);w[0]=w[-1]=1.
        powers=[]
        for j in range(4):
            power=j if radial else j+1
            comp=np.sum(mag*w*k**power,axis=0)
            # l1 of component bounds is a valid Euclidean norm bound.
            powers.append(float(hi(comp.sum()*(1+2e-12)+TINY)))
        vals.append(np.array(powers))
        cur=div(mul(pt(5.),sub((cur[0][1:],cur[1][1:]),(cur[0][:-1],cur[1][:-1]))),h)
    return vals[1],vals[0]


def material(data,n):
    if data['nodes']!=n:raise ValueError('Material table and DFT size differ')
    if data['sourceSHA256']!='25f177678620c57338c52b84568b8ac2f08e8e35d904827b84bec311f52d0cfd':
        raise ValueError('Wrong exact R327 material source')
    rows=data['rows'];box=np.empty((3,1,3,n,2))
    U=iv.pi/3
    for j in range(n):
        sector=(3*(2*j+1)+2*n)//(2*n)
        signed=3*(2*j+1)+n-2*sector*n
        odd=abs(signed)
        if not(odd%2==1 and 1<=odd<n):raise ArithmeticError('Unpaid material angle')
        row=rows[(odd-1)//2]
        if row[0]!=odd:raise ValueError('Material table index mismatch')
        sg=1 if signed>0 else -1
        beta=(2*sector-1)*U+sg*iv.mpf(row[1])
        k=iv.mpf(row[2]);kp=sg*iv.mpf(row[3])
        S=iv.sin(beta);C=iv.cos(beta)
        T=(-S,C,iv.mpf(0))
        Tp=(-k*C,-k*S,iv.mpf(0))
        Tpp=(-kp*C+k*k*S,-kp*S-k*k*C,iv.mpf(0))
        for b,v in enumerate((T,Tp,Tpp)):
            for a,x in enumerate(v):box[b,0,a,j]=ivbox(x)
    return center((box[...,0],box[...,1]))


# A polynomial is (center,radius), shape (degree+1,components,angular_nodes).
# Every Bernstein convolution/elevation has <=36 positive rational weights
# and <=3 components; 1e-12 dominates all rounded products and reductions.
def product(A,B):
    a,ar=A;b,br=B
    m=len(a)-1;n=len(b)-1
    N=max(a.shape[-1],b.shape[-1])
    c=np.empty((m+n+1,1,N));r=np.empty_like(c)
    for k in range(m+n+1):
        ia=np.arange(max(0,k-n),min(m,k)+1);ib=k-ia
        w=np.array([math.comb(m,int(i))*math.comb(n,int(j))/math.comb(m+n,k) for i,j in zip(ia,ib)])
        aa,bb=a[ia],b[ib];ra,rb=ar[ia],br[ib]
        ac,bc=abs(aa),abs(bb)
        c[k,0]=np.einsum('i,icn,icn->n',w,aa,bb,optimize=False)
        er=np.einsum('i,icn,icn->n',w,ac,rb,optimize=False)
        er+=np.einsum('i,icn,icn->n',w,ra,bc,optimize=False)
        er+=np.einsum('i,icn,icn->n',w,ra,rb,optimize=False)
        sz=np.einsum('i,icn,icn->n',w,ac+ra,bc+rb,optimize=False)
        r[k,0]=hi((er+1e-12*sz)*(1+1e-12)+TINY)
    return c,r


def elevate(A,n):
    a,ar=A;m=len(a)-1
    if m==n:return A
    if m>n:raise ValueError('Cannot lower degree')
    c=np.empty((n+1,*a.shape[1:]));r=np.empty_like(c)
    for k in range(n+1):
        ii=np.arange(max(0,k-(n-m)),min(m,k)+1)
        w=np.array([math.comb(m,int(i))*math.comb(n-m,int(k-i))/math.comb(n,k) for i in ii])
        c[k]=np.einsum('i,icn->cn',w,a[ii],optimize=False)
        er=np.einsum('i,icn->cn',w,ar[ii],optimize=False)
        sz=np.einsum('i,icn->cn',w,abs(a[ii])+ar[ii],optimize=False)
        r[k]=hi((er+1e-12*sz)*(1+1e-12)+TINY)
    return c,r


def linear(*terms):
    degree=max(len(A[0])-1 for _,A in terms)
    c=r=None
    for f,A in terms:
        a,ar=elevate(A,degree)
        v=f*a;e=hi(abs(f)*ar+1e-14*abs(v)+TINY)
        if c is None:c,r=v.copy(),e.copy()
        else:
            r=hi((r+e+8*EPS*(abs(c)+abs(v)))*(1+16*EPS)+TINY)
            c=c+v
    return c,r


def zpart(A):return A[0][:,2:3],A[1][:,2:3]
def component(A,b):return A[0][b],A[1][b]
def metric_jet(A,B,T,angular):
    termsE=[(2,zpart(component(A,angular)))]
    termsF=[(1,zpart(component(B,angular)))]
    termsG=[]
    for j in range(angular+1):
        w=math.comb(angular,j)
        termsE.append((w,product(component(A,j),component(A,angular-j))))
        termsF.append((w,product(component(A,j),component(B,angular-j))))
        termsF.append((w,product(component(A,j),component(T,angular-j))))
        termsG.append((w,product(component(B,j),component(B,angular-j))))
        termsG.append((2*w,product(component(B,j),component(T,angular-j))))
    return [linear(*t) for t in (termsE,termsF,termsG)]


def target_residual(left,right):
    x=pt(np.array([left,right])[:,None,None]);X=center(x)
    x2=product(X,X);x4=product(x2,x2)
    one=(np.ones((1,1,1)),np.zeros((1,1,1)))
    f=linear((1,one),(10,x4))
    return linear((1,one),(-1,product(f,f)))


def remainders(A,B,data):
    K=data['fullSectorCurvature'][1];K1=data['globalAbsCurvatureFirst'];K2=data['globalAbsCurvatureSecond']
    t1=K;t2=hi(K1+K*K);t3=hi(K2+K**3+3*K*K1)
    E=2*A[3]+2*A[0]*A[3]+6*A[1]*A[2]
    F=A[3]+3*A[2]*t1+3*A[1]*t2+A[0]*t3+B[3]
    F+=sum(math.comb(3,j)*A[j]*B[3-j] for j in range(4))
    G=2*(t3*B[0]+3*t2*B[1]+3*t1*B[2]+B[3])+2*B[0]*B[3]+6*B[1]*B[2]
    return hi(np.array([E,F,G])*(1+1e-12)+TINY)


def prove(args):
    data=json.loads(args.material.read_text());N=data['nodes']
    if sha(args.material)!='eca688666732dddea662923e9d079ad81ba6462422130619ddf01804a1e103c8':
        raise ValueError('Require the actually proved 8192-row R327 tangent table')
    if not all(math.isfinite(data[k]) and data[k]>=0 for k in ('globalAbsCurvatureFirst','globalAbsCurvatureSecond')):
        raise ValueError('Invalid global curvature derivative bounds')
    if sha(args.state)!='acd211cb7d54fd40a1237e1271481f502db052852b727b30f79ac382c28052fd':
        raise ValueError('This certificate binds only the actual R334 state')
    with zipfile.ZipFile(args.state) as f:
        mesh=np.load(io.BytesIO(f.read('mesh.npy')),allow_pickle=False)
    rows=state_rows(args.state);previous=next(rows)
    if len(mesh)!=257 or np.any(previous) or np.any(np.diff(mesh)<=0):raise ValueError('Bad physical mesh')
    start=time.monotonic();T=material(data,N);dft=DirectedDFT(N)
    phase=dft.phase(3073,1,N)
    delta=ivbox(iv.pi/N)[1]
    summary=[];maxima=np.zeros(3);maxbound=0.;maxpoint=np.zeros(3)
    identity=dict(stateSHA=sha(args.state),materialSHA=sha(args.material),sourceSHA=sha(__file__))
    progress=args.out.with_suffix('.progress.json')
    args.out.parent.mkdir(parents=True,exist_ok=True)
    if args.resume and progress.exists():
        saved=json.loads(progress.read_text())
        if any(saved[k]!=v for k,v in identity.items()):raise ValueError('Different checkpointed problem or source')
        summary=saved['details']
        if len({x['span'] for x in summary})!=len(summary):raise ValueError('Duplicate checkpoint spans')
        for x in summary:
            if x['span'] not in range(256):raise ValueError('Wrong checkpoint span')
            vals=[x['absoluteEGF'][0],x['absoluteEGF'][2],x['absoluteEGF'][1]]
            if not all(math.isfinite(y) and y>=0 for y in vals+[x['relative']]):raise ValueError('Invalid checkpoint bound')
            maxima=np.maximum(maxima,vals);maxpoint=np.maximum(maxpoint,x['midpointBernstein'])
            maxbound=max(maxbound,x['relative'])
    indices=list(range(256)) if args.spans is None else [int(s) for s in args.spans.split(',')]
    if len(indices)!=len(set(indices)):raise ValueError('Duplicate requested spans')
    if any(i<0 or i>=256 for i in indices):raise ValueError('Bad span index')
    requested=set(indices)
    completed={x['span'] for x in summary}
    for i in range(256):
        current=next(rows)
        if i not in requested or i in completed:
            previous=current
            continue
        C,h=controls(previous,current,mesh[i],mesh[i+1])
        previous=current
        D=physical_spectra(C,dft,phase)
        A=radial_derivative((D[0][:4],D[1][:4]),h)
        B=(D[0][1:5],D[1][1:5])
        J=[metric_jet(A,B,T,b) for b in range(3)]
        J[0][2]=linear((1,J[0][2]),(1,target_residual(mesh[i],mesh[i+1])))
        ab,bb=full_angular_bounds(C,h);rem=remainders(ab,bb,data)
        bound=[];point=[]
        for r in range(3):
            v=[]
            for b in range(3):
                c,e=J[b][r]
                v.append(hi(np.max(abs(c)+e,axis=(0,1))))
            whole=hi((v[0]+delta*v[1]+delta*delta/2*v[2]+delta**3/6*rem[r])*(1+1e-12))
            bound.append(float(whole.max()));point.append(float(v[0].max()))
        # g=diag(1,f^2), f>=1. These raw row sums also enclose the
        # operator norm of g^{-1/2}(Gram-g)g^{-1/2} without rounded division.
        relative=float(hi(max(bound[0]+bound[1],bound[2]+bound[1])))
        maxima=np.maximum(maxima,bound);maxpoint=np.maximum(maxpoint,point);maxbound=max(maxbound,relative)
        summary.append(dict(span=i,absoluteEGF=[bound[0],bound[2],bound[1]],relative=relative,
                            midpointBernstein=point,thirdDerivative=rem.tolist()))
        temporary=progress.with_suffix('.writing.json')
        with temporary.open('w') as fp:
            json.dump(dict(**identity,details=summary),fp)
            fp.flush();os.fsync(fp.fileno())
        temporary.replace(progress)
        print(json.dumps(dict(span=i,relative=relative,worst=maxbound,seconds=time.monotonic()-start)),flush=True)
        if args.stop_above and relative>args.stop_above:break
    result=dict(schema='R334-actual-full-Gram-Bernstein-Taylor-v1',stateSHA=sha(args.state),
                materialSHA=sha(args.material),sourceSHA=sha(__file__),nodes=N,
                spansCovered=[s['span'] for s in summary],fullDomain={s['span'] for s in summary}==set(range(256)),
                allPhaseReason='rigid rotations and material translations; target is rotational',
                relativeOperatorBound=maxbound,absoluteEFG=maxima.tolist(),
                maximumMidpointBernstein=maxpoint.tolist(),details=summary,elapsed=time.monotonic()-start)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('details','spansCovered')}),flush=True)


def selftest():
    # Independent direct interval DFT, including the last real-Fourier mode.
    n=32;dft=DirectedDFT(n);m=13
    c=np.array([complex((i%7-3)/16,(i%5-2)/32) for i in range(m)])
    phase=dft.phase(m,1,n)
    cc=np.zeros(n,dtype=complex);rr=np.zeros(n)
    cc[:m],rr[:m]=dft.times_unit(c,np.zeros(m),*phase)
    v,r=dft.transform(cc,rr)
    for j in range(n):
        val=iv.mpc(0)
        for k in range(m):
            val+=iv.mpc(c[k].real,c[k].imag)*iv.exp(iv.mpc(0,(2*j+1)*iv.pi*k/n))
        for center0,part in ((v[j].real,val.real),(v[j].imag,val.imag)):
            l,h=ivbox(part)
            assert center0-r[j]<=l and h<=center0+r[j]
    # Bernstein product against an independent exact rational convolution.
    from fractions import Fraction as Q
    a=np.array([1/16,-3/8,7/32])[:,None,None]
    b=np.array([-2/16,1/32,3/16,-5/64])[:,None,None]
    c,r=product((a,np.zeros_like(a)),(b,np.zeros_like(b)))
    for k in range(6):
        x=sum(Q(math.comb(2,i)*math.comb(3,k-i),math.comb(5,k))*Q(float(a[i,0,0]))*Q(float(b[k-i,0,0]))
              for i in range(3) if 0<=k-i<=3)
        assert Q(float(c[k,0,0]-r[k,0,0]))<=x<=Q(float(c[k,0,0]+r[k,0,0]))
    print('Independent interval DFT and rational Bernstein convolution passed.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('state',type=Path,nargs='?');p.add_argument('material',type=Path,nargs='?');p.add_argument('out',type=Path,nargs='?')
    p.add_argument('--spans');p.add_argument('--stop-above',type=float);p.add_argument('--selftest',action='store_true')
    p.add_argument('--resume',action='store_true',help='Continue this same source and input from its local progress receipt')
    a=p.parse_args()
    if a.selftest:selftest()
    else:
        if any(x is None for x in (a.state,a.material,a.out)):p.error('state, material and out required')
        prove(a)
