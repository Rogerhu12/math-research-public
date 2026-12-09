"""Enclose the physical area scale of an entire piecewise quintic torus movie.

Each area vector has three Bernstein coefficients in the blend parameter.
A different fixed support direction on each material cell gives a lower
Bernstein control. Cauchy--Schwarz on each cell gives the upper control.
All polynomial moments use exact Gauss rules with checked roundoff budgets.
"""
from pathlib import Path
import json,subprocess
import numpy as np
from flint import arb,ctx
from fractions import Fraction
from certify_complete_areas_and_material_motion import gauss10,values
from direct_positive_harmonic_torus import SH,DEN
from constant_area_parallel_repair import report

CPP=r'''
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
constexpr int nx=77,ny=87,nc=nx*ny;
using V=array<double,3>;using T=array<V,2>;
double coeff[2][2][10][6],wt[10];long long total=0;
const double eps_squared=1./2048,eps_first=1./1000000;
V cross(V x,V y){return {x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]};}
double dot(V x,V y){return x[0]*y[0]+x[1]*y[1]+x[2]*y[2];}
vector<T> tangents(ifstream &in){
 vector<array<int64_t,3>> K(nc);in.read((char*)K.data(),sizeof(K[0])*nc);
 if(!in)throw runtime_error("incomplete physical knot bank");
 vector<V>P(nc);for(int i=0;i<nc;i++)for(int c=0;c<3;c++){
  if(abs(K[i][c])>(1LL<<35))throw runtime_error("input magnitude guard");
  P[i][c]=ldexp((double)K[i][c],-34);
 }
 vector<T> result(nc*100);
 for(int gx=0;gx<10;gx++){
  vector<T> A(nc);
  for(int i=0;i<nx;i++)for(int j=0;j<ny;j++)for(int r=0;r<6;r++){
   auto p=P[((i+r-2+nx)%nx)*ny+j];
   for(int d=0;d<2;d++)for(int c=0;c<3;c++)A[i*ny+j][d][c]+=coeff[0][d][gx][r]*p[c];
  }
  for(int i=0;i<nx;i++)for(int j=0;j<ny;j++)for(int gy=0;gy<10;gy++){
   auto &v=result[(i*ny+j)*100+10*gx+gy];
   for(int r=0;r<6;r++){
    auto a=A[i*ny+(j+r-2+ny)%ny];
    for(int d=0;d<2;d++)for(int c=0;c<3;c++)v[1-d][c]+=coeff[1][1-d][gy][r]*a[d][c];
   }
   for(auto u:v)for(auto x:u)if(abs(x)>32)throw runtime_error("tangent magnitude guard");
  }
 }
 // slot 1 uses the x-constant and y-derivative weights; slot 0 the reverse.
 return result;
}
int main(int argc,char**argv){
 const int count=stoi(argv[1]);ifstream g("area-gauss.bin",ios::binary);
 g.read((char*)coeff,sizeof(coeff));g.read((char*)wt,sizeof(wt));if(!g)throw runtime_error("quadrature");
 ifstream in("area-knots.bin",ios::binary);ofstream out("world/all-area-bernstein-enclosures.txt");out<<setprecision(17);
 auto a=tangents(in);
 for(int j=0;j<count-1;j++){
  auto b=tangents(in);array<double,3>lo{},hi{};
  for(int cell=0;cell<nc;cell++){
   array<V,3>vec{};array<double,3>sq{};
   for(int k=0;k<100;k++){
    auto &x=a[100*cell+k],&y=b[100*cell+k];
    array<V,3>J;J[0]=cross(x[0],x[1]);J[2]=cross(y[0],y[1]);
    auto xy=cross(x[0],y[1]),yx=cross(y[0],x[1]);
    for(int c=0;c<3;c++)J[1][c]=.5*(xy[c]+yx[c]);
    double w=wt[k/10]*wt[k%10];
    for(int h=0;h<3;h++){
     for(int c=0;c<3;c++){
      if(abs(J[h][c])>256)throw runtime_error("area vector magnitude guard");
      vec[h][c]+=w*J[h][c];
     }
     sq[h]+=w*dot(J[h],J[h]);
    }
   }
   V n;for(int c=0;c<3;c++)n[c]=vec[0][c]+vec[2][c];
   double l=sqrt(dot(n,n));
   if(l>1.e-10){for(auto &v:n)v/=l*(1.+1.e-12);}else n={0,0,0};
   for(int h=0;h<3;h++){
    hi[h]+=sqrt(sq[h]+eps_squared);
    lo[h]+=dot(n,vec[h])-eps_first;
   }
  }
  out<<j;for(int i=0;i<3;i++)out<<" "<<lo[i]/nc-1.e-7<<" "<<hi[i]/nc+1.e-7;
  out<<'\n';a.swap(b);
 }
}
'''
def exact(x):
    q=Fraction(float(x));return arb(q.numerator)/q.denominator

def weights():
    gs=gauss10();arr=np.empty((2,2,10,6))
    for ax,n in enumerate(SH):
        for d in (0,1):
            for j,(u,_) in enumerate(gs):
                a=values(u,n,d);v=np.array([float(z.mid()) for z in a]);arr[ax,d,j]=v
                if not sum(abs(z) for z in a)<(2 if d==0 else 200):raise ArithmeticError('unbounded basis l1')
                if not sum(abs(z-exact(w)) for z,w in zip(a,v))<arb(2)**(-48 if d==0 else -40):
                    raise ArithmeticError('coefficient roundoff')
    wt=np.array([float(w.mid()) for _,w in gs])
    if not sum(abs(w-exact(x)) for (_,w),x in zip(gs,wt))<arb(2)**-48:raise ArithmeticError('weight rounding')
    with open('area-gauss.bin','wb') as f:
        arr.astype('<f8').tofile(f);wt.astype('<f8').tofile(f)

def enclose(K,initial_bounds,out):
    weights();Path('area-moments.cpp').write_text(CPP)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','area-moments.cpp','-o','area-moments'],check=True)
    K.astype('<i8').tofile('area-knots.bin')
    subprocess.run(['./area-moments',str(len(K))],check=True)
    Path('area-knots.bin').unlink()
    vals=np.loadtxt(out/'all-area-bernstein-enclosures.txt',ndmin=2)
    if not np.array_equal(vals[:,0],np.arange(len(K)-1)):raise ArithmeticError('incomplete integrated movie')
    out_lower=[];out_upper=[];Q=2**32
    for row in vals:
        lo=min(row[1::2]);hi=max(row[2::2])
        if lo<=0:raise ArithmeticError('failed all-time area positivity')
        z=(initial_bounds[0]/exact(hi)).sqrt().lower();w=(initial_bounds[1]/exact(lo)).sqrt().upper()
        n=int(float(z)*Q)-2;m=int(float(w)*Q)+2
        if not arb(n)/Q<=z or not arb(m)/Q>=w:raise ArithmeticError('scale bracket rounding')
        out_lower.append(n);out_upper.append(m)
    return vals,np.array(out_lower),np.array(out_upper)
def main():
    ctx.prec=180;out=Path('world');out.mkdir(exist_ok=True);p=Path('previous')
    f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    a=np.load(p/'full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    record=json.loads((p/'directed_reference_and_equal_area_endpoint_for_the_actual_full_step_harmonic_torus.json').read_text())
    K=f['world']+a['world_increment'];bounds=[arb(x) for x in record['records'][-1]['initial']]
    vv,lo,hi=enclose(K,bounds,out)
    np.savez_compressed(out/'equal_area_continuous_time_scalings_from_true_material_area_vectors.npz',
        time=f['time'],numerator_lower=lo,numerator_upper=hi,denominator=2**32,area=vv)
    print('complete area-normalized world scale over all time',len(lo),lo.min(),hi.max(),(hi-lo).max(),
          vv[:,1::2].min(),vv[:,2::2].max(),flush=True)
    report(out,'complete_area_vector_bernstein_movie_bounds.json',dict(knots=len(K),min_lower=int(lo.min()),
            max_upper=int(hi.max()),max_width=int((hi-lo).max()),denominator=2**32))
if __name__=='__main__':main()
