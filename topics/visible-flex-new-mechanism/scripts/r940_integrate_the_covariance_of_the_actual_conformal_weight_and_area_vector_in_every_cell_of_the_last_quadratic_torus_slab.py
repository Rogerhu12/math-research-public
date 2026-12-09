"""Bound the spatial variation in the conformal area weight quadratically using exact polynomial Gauss moments."""
from pathlib import Path
import subprocess
import numpy as np
from forward_bounds import I,stack,isum,up,down
from endpoint_conformal_proof import DEN,SH
import restricted_conformal_area as sub
import integrated_area_bernstein_movie as raw

BODY=r'''
int main(){
 ifstream g("area-gauss.bin",ios::binary);g.read((char*)coeff,sizeof(coeff));g.read((char*)wt,sizeof(wt));
 if(!g)throw runtime_error("quadrature");ifstream in("area-knots.bin",ios::binary);
 vector<T>a=tangents(in),b=tangents(in);ofstream out("local-polynomial-moments.bin",ios::binary);
 for(int i=0;i<nc;i++){
  array<double,27>m{};
  for(int k=0;k<100;k++){
   auto A=a[100*i+k],B=b[100*i+k];double w=wt[k/10]*wt[k%10];
   array<V,3>J={cross(A[0],A[1]),{},cross(B[0],B[1])};auto ab=cross(A[0],B[1]),ba=cross(B[0],A[1]);
   for(int c=0;c<3;c++){J[1][c]=.5*(ab[c]+ba[c]);m[c]+=w*A[2][c];m[3+c]+=w*B[2][c];}
   m[6]+=w*dot(A[2],A[2]);m[7]+=w*dot(A[2],B[2]);m[8]+=w*dot(B[2],B[2]);
   for(int h=0;h<3;h++)for(int c=0;c<3;c++){
    if(abs(J[h][c])>256||abs(A[2][c])>2.1||abs(B[2][c])>2.1)throw runtime_error("moment range");
    m[9+3*h+c]+=w*J[h][c];m[18+3*h+c]+=w*dot(J[h],J[c]);
   }
  }
  out.write((const char*)m.data(),sizeof(m));
 }
}
'''
def compile_moments():
    P=raw.CPP.split('int main(int argc,char**argv){')[0]
    P=P.replace('using T=array<V,2>','using T=array<V,3>')
    old='v[1-d][c]+=coeff[1][1-d][gy][r]*a[d][c];'
    if P.count(old)!=1:raise ArithmeticError('physical tensor read')
    P=P.replace(old,old+'for(int c=0;c<3;c++)v[2][c]+=coeff[1][0][gy][r]*a[0][c];')
    Path('quad-moments.cpp').write_text(P+BODY)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','quad-moments.cpp','-o','quad-moments'],check=True)

def dot(a,b):return isum(a[...,i]*b[...,i] for i in range(3))
def sqr(a):return I(down(np.sqrt(np.maximum(0.,a.l))),up(np.sqrt(np.maximum(0.,a.h))))
def combine(a,u):return isum(w*x for w,x in zip(u,a))
def basis(h,k):
    return [(1-h)*(1-k),(1-h)*k+h*(1-k),h*k]
def lohi(a):return I(np.minimum.reduce([x.l for x in a]),np.maximum.reduce([x.h for x in a]))
def summ(x):
    # Balanced binary addition of interval cell contributions.
    y=x
    while len(y.l)>1:
        m=len(y.l)//2;z=y[:2*m:2]+y[1:2*m:2]
        y=I(np.r_[z.l,y.l[-1]],np.r_[z.h,y.h[-1]]) if len(y.l)%2 else z
    return y[0]

def cell_bounds(M,x0,x1,b,l,h):
    # Spatial moments are integrated over each normalized spatial subcell.
    # J_i has bidegree <= (9,9), X_i <=(5,5). All 27 entry degrees <=18.
    X=[I(M[:,i:i+3]).expand(1e-10) for i in (0,3)]
    X2=[I(M[:,i]).expand(1e-8) for i in (6,7,8)]
    J=[I(M[:,9+3*i:12+3*i]).expand(1.5e-6) for i in range(3)]
    JJ=[[I(M[:,18+3*i+k]).expand(.001) for k in range(3)] for i in range(3)]
    U=[basis(l,l),basis(l,h),basis(h,h)]
    meanJ=[combine(J,w) for w in U]
    sqJ=[isum(w[i]*w[j]*JJ[i][j] for i in range(3) for j in range(3)) for w in U]
    # For fixed blend alpha the centered area vector has the same positive
    # Bernstein representation as its uncentered polynomial.
    v=[a-dot(m,m) for a,m in zip(sqJ,meanJ)]
    if np.any(np.maximum.reduce([x.h for x in v])<0):raise ArithmeticError('inconsistent variance')
    sig=sqr(I(np.maximum(0.,np.maximum.reduce([x.h for x in v]))));rms=[sqr(x) for x in sqJ]
    d=np.array(meanJ[1].l);d/=np.maximum(np.linalg.norm(d,axis=1),1e-12)[:,None]*(1.+1e-11)
    n=I(d)
    if np.max(dot(n,n).h)>1.:raise ArithmeticError('support length')
    # Enclose both the cell-mean conformal weight and its full pointwise
    # range. Keeping the mean separately cancels the first-order mean error.
    ave=lohi([(1-u)*X[0]+u*X[1] for u in (l,h)])
    wbar=1-2*dot(ave,b)+dot(b,b)*lohi([combine(X2,w) for w in U])
    hull=((1-l)*x0+l*x1).union((1-h)*x0+h*x1)
    wf=1-2*dot(hull,b)+dot(b,b)*isum(hull[...,j].sq() for j in range(3))
    if min(wf.l.min(),wbar.l.min())<.5:raise ArithmeticError('actual conformal pole')
    delta=I(wf.h)-I(wf.l);m=I(wf.l)
    # E[(|J|-E|J|)(w-Ew)] <= sd(J) range(w)/2.
    # Taylor's remainder of x^-2 is at most 3 (x-Ew)^2 / min(w)^4.
    e=sig*delta/(wbar.sq()*wbar)+3*lohi(rms)*delta.sq()/(m.sq().sq())
    lo=[summ(dot(n,a)/wbar.sq()-I(e.h)) for a in meanJ]
    hi=[summ(a/wbar.sq()+I(e.h)) for a in rms]
    return [I(a.l,b.h) for a,b in zip(lo,hi)]

def integrate(K,ts,maps,active,boxes,divisions=8,blend_intervals=None):
    compile_moments();sub.SS=divisions
    totals={i:[I(0.) for _ in range(3)] for i in [-1,*map(int,active)]}
    initial=I(maps['centers'][0].astype(float)/int(maps['denominator']))
    for j,indices in [(0,[-1]),(1,list(map(int,active)))]:
        nets=(K[0],K[0]) if j==0 else (K[1],K[2])
        np.asarray(nets,dtype='<i8').tofile('area-knots.bin')
        for a in range(divisions):
            for b in range(divisions):
                sub.weights(a,b);subprocess.run(['./quad-moments'],check=True)
                M=np.fromfile('local-polynomial-moments.bin','<f8').reshape(-1,27)
                if len(M)!=int(np.prod(SH)):raise ArithmeticError('moment count')
                x=[sub.patch_centers(P,a,b) for P in nets]
                x=[I(v.l.reshape(-1,3),v.h.reshape(-1,3)) for v in x]
                for i in indices:
                    if i==-1:par=initial;l=h=0.
                    else:
                        g=boxes[i];par=I(np.array(g[:3],float)/2**45,np.array(g[3:],float)/2**45)
                        l,h=(i/256,(i+1)/256) if blend_intervals is None else blend_intervals[i]
                        if not (0<=l<=h<=1 and l*2**26==int(l*2**26) and h*2**26==int(h*2**26)):
                            raise ArithmeticError('exact dyadic Bernstein restriction')
                    z=cell_bounds(M,*x,par,l,h)
                    totals[i]=[p+q for p,q in zip(totals[i],z)]
            print('spatial covariance moment stripe',j,a+1,divisions,flush=True)
    Path('area-knots.bin').unlink(missing_ok=True);Path('local-polynomial-moments.bin').unlink(missing_ok=True)
    return {i:lohi([v/(int(np.prod(SH))*divisions**2) for v in row]) for i,row in totals.items()}
