"""Outward area integral at the genuine spline sections seen by the new
continuous-foot search. Real total-area normalization is evaluated here."""
from pathlib import Path
from fractions import Fraction as F
from math import factorial
import ctypes,subprocess,json
import numpy as np
from numpy.polynomial.legendre import leggauss
from flint import arb,ctx
from certify_complete_areas_and_material_motion import ai,fr,legendre,values,convolution,cross,at
from forward_bounds import I,stack,normlast,radius,differences
from rational_area_and_registered_endpoint_proof import at as ratat

NGAUSS=14
CPP=r'''
#include <cmath>
#include <limits>
#include <cstdint>
extern "C" double integrate(const double* C,int n,int m,int side,
 const int* mask,const double* x,const double* y,int g){
  if(std::numeric_limits<long double>::digits<63 || std::numeric_limits<double>::digits!=53) return NAN;
  long double total=0;
  for(int i=0;i<n;i++)for(int j=0;j<m;j++)if(mask[i*m+j]){
    for(int a=0;a<g;a++){
      const double* w=x+13*a;
      double vx[6][3]={},xx[6][3]={};
      for(int r=0;r<6;r++)for(int s=0;s<6;s++){
        const int ii=(i+r-2+n)%n,jj=(j+s-2+m)%m;
        const double* z=C+3*(ii*m+jj);
        for(int h=0;h<3;h++){vx[s][h]+=w[1+r]*z[h];xx[s][h]+=w[7+r]*z[h];}
      }
      for(int b=0;b<g;b++){
        const double* v=y+13*b;double tx[3]={},ty[3]={};
        for(int s=0;s<6;s++)for(int h=0;h<3;h++){tx[h]+=xx[s][h]*v[1+s];ty[h]+=vx[s][h]*v[7+s];}
        const double u0=tx[1]*ty[2]-tx[2]*ty[1],u1=tx[2]*ty[0]-tx[0]*ty[2],u2=tx[0]*ty[1]-tx[1]*ty[0];
        total+=(long double)w[0]*(long double)v[0]*(long double)std::sqrt(u0*u0+u1*u1+u2*u2);
      }
    }
  }
  return double(total/((long double)n*m));
}
'''
def native(out):
    path=out.parent/'rational-area-kernel.cpp';path.write_text(CPP)
    lib=out.parent/'rational-area-kernel.so'
    subprocess.run(['g++','-std=c++17','-O3','-ffp-contract=off','-fno-fast-math','-shared','-fPIC',str(path),'-o',str(lib)],check=True)
    z=ctypes.CDLL(str(lib.resolve())).integrate
    z.argtypes=[np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS'),ctypes.c_int,ctypes.c_int,ctypes.c_int,
              np.ctypeslib.ndpointer(np.int32,flags='C_CONTIGUOUS'),np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS'),
              np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS'),ctypes.c_int];z.restype=ctypes.c_double
    return z
def roots(n):
    pts=[];last=F(-1)
    for g in leggauss(n)[0]:
        lo,hi=F(float(g))-F(1,2**36),F(float(g))+F(1,2**36)
        v=legendre(lo,n)
        if lo<=last or v*legendre(hi,n)>=0:raise ArithmeticError('root bracket')
        for k in range(100):
            mid=(lo+hi)/2
            if v*legendre(mid,n)>0:lo=mid
            else:hi=mid
        last=hi;x=fr(lo).union(fr(hi));w=(1-x**2)/(n*n*legendre(x,n-1)**2)
        pts.append(((1+x)/2,w))
    if not sum(w for x,w in pts).contains(1):raise ArithmeticError('Gauss mass')
    return pts
def quadrature(n,side,points):
    bank=[];ew=arb(0);eb=arb(0);ed=arb(0)
    for j in range(side):
        for x,w in points:
            u=(x+j)/side;b=values(u,n,0);d=values(u,n,1)
            raw=[w/side,*b,*d];z=[float(v.mid()) for v in raw]
            eps=[abs(fr(F(v))-t).upper() for v,t in zip(z,raw)]
            ew=max(ew,eps[0]/raw[0]);eb=max(eb,*eps[1:7]);ed=max(ed,*eps[7:13]);bank.append(z)
    if eb>arb(2)**-47 or ed>arb(2)**-39 or ew>arb(2)**-45:raise ArithmeticError('quadrature and cardinal weight enclosures')
    return np.ascontiguousarray(bank)
def derivative_bounds(C):
    H={};v=C
    for i in range(6):
        w=v
        for j in range(6):
            H[i,j]=I(radius(w))
            if j!=5:w=differences(w,1)
        if i!=5:v=differences(v,0)
    return H
def local_derivative_bounds(C):
    H={};v=C
    for i in range(6):
        w=v
        for j in range(6):
            v0=normlast(w).h
            ranges=np.maximum.reduce([np.roll(v0,-a,axis=0) for a in range(-2,4)])
            ranges=np.maximum.reduce([np.roll(ranges,-b,axis=1) for b in range(-2,4)])
            H[i,j]=I(ranges)
            if j!=5:w=differences(w,1)
        if i!=5:v=differences(v,0)
    return H
def scalar_error(H,dx,dy,ax,ay):
    out=I(0.)
    for i in range(6-ax):
        for j in range(6-ay):
            if i+j:
                val=H[i+ax,j+ay]/(factorial(i)*factorial(j))
                for _ in range(i):val=val*dx
                for _ in range(j):val=val*dy
                out=out+val
    return out
def accurate_area(Cint,den,gauss,native):
    if den<=0 or den&(den-1) or abs(Cint).max()>=2**52:raise ArithmeticError('exact input coefficients')
    n,m=Cint.shape[:2];cf=np.ascontiguousarray(Cint.astype(float)/den);C=I(cf);H=derivative_bounds(C);local=local_derivative_bounds(C);remaining=np.ones((n,m),bool)
    total=arb(0);tail=arb(0);hist=[];Mabs=fr(F(float(H[1,0].h)))*fr(F(float(H[0,1].h)))
    # Each difference bound uses the smallest appropriate degree
    # cardinal basis; Taylor series terminate on the original knot cell.
    for side in (1,2,4,8,16,32):
        rad=2;dx=I(rad)/(2*n*side);dy=I(rad)/(2*m*side)
        ex=scalar_error(local,dx,dy,1,0);ey=scalar_error(local,dx,dy,0,1)
        good=remaining.copy();maxM=np.zeros((n,m))
        for a in range(side):
            u=fr(F(2*a+1,2*side));xx=convolution(C,0,values(u,n,1));x0=convolution(C,0,values(u,n,0))
            for b in range(side):
                v=fr(F(2*b+1,2*side));T=convolution(xx,1,values(v,m,0));S=convolution(x0,1,values(v,m,1))
                nt=normlast(T);ns=normlast(S);eta=nt*ey+ns*ex+ex*ey;nn=normlast(cross(T,S))
                good&=((2*nn+eta)*eta).h<nn.sq().l
                maxM=np.maximum(maxM,(nn+eta).h)
        ncell=int(good.sum())
        if ncell:
            x=quadrature(n,side,gauss);y=quadrature(m,side,gauss)
            val=native(cf,n,m,side,np.ascontiguousarray(good,dtype=np.int32),x,y,len(x))
            if not np.isfinite(val):raise ArithmeticError('binary kernel')
            count=ncell*len(x)**2
            # The coordinate accumulator is a two-pass dot product of
            # length six per pass. 128 binary64 operations are a safe
            # upper bound along a dependency path. Each basis has unit
            # mass, and the derivative basis l1 norm is at most 2*n.
            eps=arb(2)**-53;gamma=128*eps/(1-128*eps);eb=arb(2)**-47;ed=arb(2)**-39
            cmax=fr(F(float(abs(cf).max())))
            def de(k):
                return arb(3).sqrt()*cmax*(6*ed*(1+6*eb)+(2*k)*6*eb+gamma*(2*k+6*ed)*(1+6*eb))
            et,es=de(n),de(m);tp=fr(F(float(H[1,0].h)));sp=fr(F(float(H[0,1].h)))
            normalerr=tp*es+sp*et+et*es+64*eps*(tp+et)*(sp+es)+arb(2)**-950
            longops=arb(8*count+16)*arb(2)**-63
            if longops>.01:raise ArithmeticError('summation bound')
            en=normalerr+(Mabs+normalerr)*(3*arb(2)**-45+longops/(1-longops)+4*eps)
            # For a holomorphic function bounded by M on a polydisk
            # twice the subbox radii, truncation before degree 2n in
            # each variable has tail <=8*M*2^(-2n). The exact integral
            # and its positive unit-mass quadrature each contribute it.
            em=16*fr(F(float(maxM[good].max())))*arb(2)**(-2*NGAUSS)
            total+=fr(F(val));tail+=(en+em)*ncell/(n*m);remaining[good]=False
            hist.append([side,ncell,int(count),str(em.upper()),str(en.upper())])
        if not remaining.any():break
    if remaining.any():raise ArithmeticError(('holomorphic radius uncovered',int(remaining.sum())))
    return (total-tail).lower(),(total+tail).upper(),hist
def cprod(x,y):return np.array([x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)],object)
def main():
    ctx.prec=176;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);lib=native(out);G=roots(NGAUSS)
    w=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
    a=np.load(p/'integer_material_translations_and_rational_world_rotations_for_all_five_actual_sections.npz')
    hot=json.loads((p/'localized-continuous-geometry-high-points-on-the-unbowed-positive-rational-torus.json').read_text())
    den=int(w['denominator']);K=w['controls'];rc=arb(int(w['dnum']))/(10*int(w['dden']))
    amin,amax,hh=accurate_area(K[0],den,G,lib)
    result={};scale_box={}
    for name in ('focal','ball'):
        y=hot[name];j=y['segment'];k=y['pair'];n=y['fraction_numerator'];d=y['fraction_denominator']
        if n not in (0,d):raise ArithmeticError('candidate is not a saved polynomial slice')
        k+=int(n==d);ii=4*j+k;sh=a['shift'][j,k]
        if ii not in scale_box:scale_box[ii]=accurate_area(K[ii],den,G,lib)
        al,au,h=scale_box[ii];factor=(al/amax).sqrt().union((au/amin).sqrt());q=[F(float(z)) for z in y['parameters']]
        def get(pt,idx):
            return np.array([fr(z) for z in ratat(K[ii],pt,den,idx,tuple(sh))],object)
        T=np.array([get(q[:2],u) for u in [(1,0),(0,1)]],object);N=cprod(*T);N=N/(N@N).sqrt()
        if name=='focal':
            E=T[0]@T[0];F0=T[0]@T[1];gg=T[1]@T[1];D=E*gg-F0**2
            l,m,bb=[N@get(q[:2],o) for o in [(2,0),(1,1),(0,2)]]
            s=gg*l-2*F0*m+E*bb;disc=(s*s-4*D*(l*bb-m*m)).sqrt()
            ratio=max(abs((s+disc)/(2*D)),abs((s-disc)/(2*D)))*rc*factor
        else:
            qd=get(q[2:],(0,0))-get(q[:2],(0,0));ratio=2*rc*factor*abs(N@qd)/(qd@qd)
        result[name]=dict(index=int(ii),raw_area=[str(al),str(au)],spline_fraction=[n,d],world_time=y['true_time_display'],
            area_normalized_ratio_at_proved_initial_diameter_cap=str(ratio),area_boxes=h)
    rr=dict(initial_area=[str(amin),str(amax)],initial_cells=hh,physical_foot_results=result,actual_scope='Directed values only at the two genuine spatiotemporal candidate feet. The entire time/intermediate surface thickness remains a separate problem.')
    (out/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').write_text(json.dumps(rr,indent=2))
    print('high-accuracy-real-area-feet',rr,flush=True)
if __name__=='__main__':main()
