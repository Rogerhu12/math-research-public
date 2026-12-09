"""Tighten conformal area only on the five remaining slabs by subdividing both space and the true cubic blend."""
from fractions import Fraction as F
from pathlib import Path
import subprocess
import numpy as np
from flint import arb
from forward_bounds import I
from conformal_weighted_area import b_slab
from endpoint_conformal_proof import gauss10,values,convolution,fr,DEN,SH,isum
import integrated_area_bernstein_movie as base

NB=16
SS=3
def time_bounds(ts,i,k):
    a,b=map(lambda z:F(float(z)),ts[i:i+2])
    def inverse(f):
        if f==0 or f==1:return f,f
        l,h=F(0),F(1)
        for _ in range(62):
            u=(l+h)/2
            if u*u*(3-2*u)<f:l=u
            else:h=u
        return l,h
    l=inverse(F(k,NB))[0];h=inverse(F(k+1,NB))[1]
    l=max(float(ts[0]),np.nextafter(float(a+(b-a)*l),-np.inf))
    h=min(float(ts[-1]),np.nextafter(float(a+(b-a)*h),np.inf))
    return l,h

def weights(ix,iy):
    gs=gauss10();arr=np.empty((2,2,10,6))
    for ax,(n,shift) in enumerate(zip(SH,(ix,iy))):
        for d in (0,1):
            for j,(g,_) in enumerate(gs):
                vals=values((shift+g)/SS,n,d);w=np.array([float(z.mid()) for z in vals]);arr[ax,d,j]=w
                if not sum(abs(z) for z in vals)<(2 if d==0 else 200):raise ArithmeticError('quadrature basis size')
                if not sum(abs(z-base.exact(q)) for z,q in zip(vals,w))<arb(2)**(-48 if d==0 else -40):raise ArithmeticError('quadrature coefficient error')
    w=np.array([float(q.mid()) for _,q in gs])
    if not sum(abs(q-base.exact(x)) for (_,q),x in zip(gs,w))<arb(2)**-48:raise ArithmeticError('quadrature weight')
    with open('area-gauss.bin','wb') as dst:arr.astype('<f8').tofile(dst);w.astype('<f8').tofile(dst)

def patch_centers(P,ix,iy):
    Z=I(P/DEN)
    x=convolution(Z,0,values(fr(F(2*ix+1,2*SS)),SH[0],0))
    x=convolution(x,1,values(fr(F(2*iy+1,2*SS)),SH[1],0))
    d=sum(np.max(abs(np.roll(P,1,axis=j)-P),axis=(0,1)) for j in (0,1))
    return x.expand(((I(d)/DEN)/(2*SS)).h)

def refine_area(K,ts,maps,proof,phases,out):
    # This is the same directed degree-18 Gauss bound, on each one-ninth cell.
    # The higher integer knot denominator reconstructs the exact 16 blend endpoints.
    assert NB==16
    cpp=base.CPP.replace('>(1LL<<35)','>(1LL<<39)').replace(',-34);',',-38);')
    if '(1LL<<39)' not in cpp or ',-38)' not in cpp:raise RuntimeError('knot conversion')
    cpp=cpp.replace('auto a=tangents(in);','ifstream mult("weight-factor.bin",ios::binary);auto a=tangents(in);')
    cpp=cpp.replace('array<V,3>vec{};', 'double w2[2];mult.read((char*)w2,sizeof(w2));if(!mult||w2[0]<.5||w2[1]>2)throw runtime_error("weight");array<V,3>vec{};')
    cpp=cpp.replace('hi[h]+=sqrt(sq[h]+eps_squared);','hi[h]+=w2[1]*sqrt(sq[h]+eps_squared);')
    cpp=cpp.replace('lo[h]+=dot(n,vec[h])-eps_first;','auto v=dot(n,vec[h])-eps_first;lo[h]+=(v<0?w2[1]:w2[0])*v;')
    cpp=cpp.replace('lo[i]/nc-1.e-7','lo[i]/nc-1.e-6').replace('hi[i]/nc+1.e-7','hi[i]/nc+1.e-6')
    Path('sub-area.cpp').write_text(cpp)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','sub-area.cpp','-o','sub-area'],check=True)
    Dcap=arb(proof['raw_diameter']).upper()
    A0lo=arb(proof['raw_area'][0][0]).lower();rec=[]
    for i in phases:
        ranges=[b_slab(*time_bounds(ts,i,k),maps['knots'],maps['centers'],int(maps['denominator'])) for k in range(NB)]
        with open('area-knots.bin','wb') as f:
            for k in range(NB+1):((NB-k)*K[i]+k*K[i+1]).astype('<i8').tofile(f)
        totals=I(np.zeros((NB,6)))
        for ix in range(SS):
            for iy in range(SS):
                weights(ix,iy);l=patch_centers(K[i],ix,iy);r=patch_centers(K[i+1],ix,iy)
                with open('weight-factor.bin','wb') as dst:
                    for k,(_,_,b) in enumerate(ranges):
                        x0=((NB-k)*l+k*r)/NB;x1=((NB-k-1)*l+(k+1)*r)/NB
                        xx=x0.union(x1);bb=isum(b[j].sq() for j in range(3))
                        w=1-2*isum(b[j]*xx[...,j] for j in range(3))+bb*isum(xx[...,j].sq() for j in range(3))
                        if w.l.min()<=.5:raise ArithmeticError('area pole')
                        v=I(1)/w.sq();np.stack((v.l,v.h),axis=-1).astype('<f8').tofile(dst)
                subprocess.run(['./sub-area',str(NB+1)],check=True)
                z=np.loadtxt(out/'all-area-bernstein-enclosures.txt',ndmin=2)
                if list(z[:,0])!=list(range(NB)):raise ArithmeticError('subarea row')
                totals=totals+I(z[:,1:])
        total=totals/(SS**2)
        for k,(bp,bq,_) in enumerate(ranges):
            h=max(total.h[k,1::2]);r0=(Dcap/10*(base.exact(h)/A0lo).sqrt()).upper()
            rn=int(np.ceil(float(r0)*2**42))+2
            if arb(rn)/2**42<r0:raise ArithmeticError('radius rounding')
            rec.append([int(i),k,rn,*bp,*bq])
        print('directed area on both conformal clocks in one saved slab',i,total.l[:,::2].min(),total.h[:,1::2].max(),flush=True)
    for p in ('area-knots.bin','weight-factor.bin'):Path(p).unlink(missing_ok=True)
    return np.asarray(rec,dtype=np.int64)
