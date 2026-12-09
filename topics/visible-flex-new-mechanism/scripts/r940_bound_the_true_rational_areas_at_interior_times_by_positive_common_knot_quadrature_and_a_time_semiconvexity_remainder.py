"""Enclose areas at interior time nodes of the actual rational torus.
A positive Gauss rule integrates a bounded relative polynomial surrogate
for squared oriented area on every cell of the common knot partition."""
from pathlib import Path
from fractions import Fraction as F
import json,subprocess
import numpy as np
from flint import arb,ctx
from true_high_accuracy_rational_area_feet import roots
from certify_complete_areas_and_material_motion import fr,values
from true_complete_rational_area_scales import aligned,l2
from forward_bounds import I,differences,normlast
NUM=16
SIDE=2
CODE=r'''
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iostream>
#include <iomanip>
#include <limits>
#include <vector>
using namespace std;
using L=long double;
struct Basis{double x[25];int base[2];};
struct Table{vector<Basis> rows;vector<double> widths;};
Table inputs(const char* path){
 ifstream f(path,ios::binary);int n;f.read((char*)&n,4);if(n<1||n>500)throw 2;
 Table tab;tab.widths.resize(n);tab.rows.resize(n*30);
 for(int i=0;i<n;i++){
   f.read((char*)&tab.widths[i],8);
   for(int j=0;j<30;j++){auto &a=tab.rows[30*i+j];f.read((char*)a.base,8);f.read((char*)a.x,25*8);}
 }if(!f)throw 3;return tab;
}
int mod(int i,int n){return(i%n+n)%n;}
int main(){
 if(numeric_limits<L>::digits<63||numeric_limits<double>::digits!=53)return 20;
 int n,m,nx,ny,count,nt;ifstream meta("rational-integrand-input.txt");meta>>n>>m>>nx>>ny>>count>>nt;
 if(!meta||nt<2||nt>64)return 21;
 auto X=inputs("rational-x.bin"),Y=inputs("rational-y.bin");
 ifstream E("rational-eta.bin",ios::binary);vector<double> eta(nx*ny);E.read((char*)eta.data(),8*eta.size());if(!E)return 22;
 ofstream f("world/intermediate-rational-area-quadrature.txt");f<<setprecision(19);
 for(int o=0;o<count;o++){
    int ph;meta>>ph;ifstream in("rational-shape-"+to_string(ph)+".bin",ios::binary);
    vector<double> C(n*m*6);in.read((char*)C.data(),8*C.size());if(!in)return 23;
    vector<L> sum(nt);
    for(int cell=0;cell<(int)X.widths.size();cell++){
       vector<vector<L>> local(Y.widths.size(),vector<L>(nt));
       for(int ix=0;ix<30;ix++){
          const auto &bx=X.rows[30*cell+ix];vector<array<L,12>> cx(m);vector<array<L,2>> ex(ny);
          for(int j=0;j<m;j++)for(int h=0;h<6;h++)for(int a=0;a<6;a++){
              L v=C[6*(mod(bx.base[0]+a-2,n)*m+j)+h];
              cx[j][h]+=v*bx.x[1+a];cx[j][h+6]+=v*bx.x[7+a];
          }
          for(int j=0;j<ny;j++)for(int a=0;a<6;a++){L v=eta[mod(bx.base[1]+a-2,nx)*ny+j];ex[j][0]+=v*bx.x[13+a];ex[j][1]+=v*bx.x[19+a];}
          for(int cy=0;cy<(int)Y.widths.size();cy++)for(int j=0;j<30;j++){
             const auto &by=Y.rows[30*cy+j];L tx[6]{},ty[6]{},d[3]{},e=0,dx=0,dy=0;
             for(int a=0;a<6;a++){
               const auto &v=cx[mod(by.base[0]+a-2,m)];const auto& z=ex[mod(by.base[1]+a-2,ny)];
               for(int h=0;h<6;h++){tx[h]+=v[h+6]*by.x[1+a];ty[h]+=v[h]*by.x[7+a];}
               for(int h=0;h<3;h++)d[h]+=v[h+3]*by.x[1+a];
               e+=z[0]*by.x[13+a];dx+=z[1]*by.x[13+a];dy+=z[0]*by.x[19+a];
             }
             auto &q=local[cy];L ww=L(bx.x[0])*by.x[0];
             for(int h=1;h<nt;h++){
                L u=L(h)/nt,p=1+u*e,w=u*(1+e)/p,g=u*(1-u)/(p*p);L v[3],z[3];
                for(int a=0;a<3;a++){v[a]=tx[a]+w*tx[a+3]+g*dx*d[a];z[a]=ty[a]+w*ty[a+3]+g*dy*d[a];}
                L b0=v[1]*z[2]-v[2]*z[1],b1=v[2]*z[0]-v[0]*z[2],b2=v[0]*z[1]-v[1]*z[0];
                q[h]+=ww*(b0*b0+b1*b1+b2*b2);
             }
          }
       }
       for(int c=0;c<(int)Y.widths.size();c++)for(int h=1;h<nt;h++)sum[h]+=L(X.widths[cell])*Y.widths[c]*sqrt(local[c][h]);
    }
    f<<ph;for(int h=1;h<nt;h++)f<<" "<<double(sum[h]);f<<endl;
 }
}
'''
def table(path,n,k,gauss):
    knots=sorted(set([F(i,n) for i in range(n+1)]+[F(i,k) for i in range(k+1)]))
    cells=[(a+(b-a)*h/SIDE,a+(b-a)*(h+1)/SIDE) for a,b in zip(knots,knots[1:]) for h in range(SIDE)]
    with path.open('wb') as f:
        np.array([len(cells)],np.int32).tofile(f)
        for a,b in cells:
            width=b-a;dt=float(width);assert abs(fr(F(dt))-fr(width))<fr(width)*arb(2)**-48
            np.array([dt]).tofile(f);j=[int((a+b)*c/2) for c in (n,k)]
            for x,w in gauss:
                raw=[w];q=fr(a)+fr(width)*x
                for c,i in zip((n,k),j):
                    u=q*c-i;assert u>0 and u<1
                    raw.extend(values(u,c,0));raw.extend(values(u,c,1))
                vals=[float(v.mid()) for v in raw]
                for h,(v,r) in enumerate(zip(raw,vals)):
                    er=abs(v-fr(F(r)));tol=w*arb(2)**-47 if h==0 else arb(2)**(-38 if (h-1)%12>=6 else -46)
                    if not er<tol:raise ArithmeticError('quadrature weight conversion')
                np.array(j,np.int32).tofile(f);np.array(vals).tofile(f)
    return max(b-a for a,b in cells)
def norm(s):return I(float(normlast(s).h.max()))
def upper(x):return fr(F(float(x.h))).upper()
def main():
    ctx.prec=176;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    k=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
    f=np.load(p/'integer_material_translations_and_rational_world_rotations_for_all_five_actual_sections.npz')
    kt=json.loads((p/'complete-tight-areas-of-the-incident-actual-rational-focal-knots.json').read_text())
    diag=json.loads((p/'source_of_loss_in_the_remaining_actual_rational_curvature_enclosures.json').read_text())
    ph=sorted(a['piece'] for a in diag['piece']);C=k['controls'];n,m=C.shape[1:3];den=int(k['denominator'])
    e=k['material_weight_controls'].astype(float)/(32*2**20);nx,ny=e.shape
    if not den>0 or den&(den-1) or np.abs(C).max()>2**52:raise ArithmeticError('source weights')
    gauss=roots(30);xx=table(Path('rational-x.bin'),n,nx,gauss);yy=table(Path('rational-y.bin'),m,ny,gauss)
    E=I(e);em=I(abs(e).max());emax=upper(em);e.tofile('rational-eta.bin')
    de=[I(float(differences(E,j).mag().max())) for j in (0,1)]
    lam=(upper(de[0])*fr(xx)+upper(de[1])*fr(yy))/(2*(1-emax))
    rel=56*(1+lam)**6*lam**3/(1-lam)**9
    if not rel<.002 or not emax<.03:raise ArithmeticError('denominator local accuracy')
    fac=((1+rel)/(1-rel)).sqrt()
    common=I(1)-em;u1=(1+em)/common.sq();u1e=(1+em)/(common.sq()*common)
    u2=2*em*(1+em)/(common.sq()*common);u2e=2*((1+2*em)/(common.sq()*common)+3*em*(1+em)/common.sq().sq())
    ge=I(.25)/common.sq();records={}
    for i in ph:
        j=i//4;a=i%4
        K=[aligned(c,sh,q,den) for c,sh,q in zip(C[i:i+2],f['shift'][j,a:a+2],f['quaternion'][j,a:a+2])]
        A,B=K;D=B-A
        raw=[]
        for Z in (A,D):
            z=(Z.l+Z.h)*.5
            if np.max(abs(z))>6 or np.max(np.maximum(z-Z.l,Z.h-z))>2e-12:raise ArithmeticError('aligned coefficient conversion')
            raw.append(z)
        np.concatenate(raw,axis=-1).tofile('rational-shape-'+str(i)+'.bin')
        ds=l2(D);ls=[];first=[];second=[];sup=[];err=[];dmax=norm(D)
        for j in range(2):
            di=l2(D,j);t=min(l2(A,j).h,l2(B,j).h)+di+ge*de[j]*ds
            ls.append(t);first.append(u1*di+u1e*de[j]*ds);second.append(u2*di+u2e*de[j]*ds)
            DA=norm(differences(A,j));DD=norm(differences(D,j));sup.append(DA+DD+ge*de[j]*dmax)
            # Each native cardinal evaluation uses at most 36 terms, a value
            # basis of l1 mass one and a derivative basis of l1 mass <=2n.
            # The coefficient, weight and long-double dot-product errors are
            # dominated by these component bounds (n,m<=100, |controls|<=6).
            va=arb('2e-9');dierr=arb('1e-8');ee=arb('2e-9');ederr=arb('1e-8')
            we=arb('.25')/(1-emax-ee)**2;gerr=ee/(2*(1-emax-ee)**3)
            err.append(arb(3).sqrt()*dierr*(2+we*ee)+we*ee*upper(DD)+
                (gerr*upper(de[j])+we*ederr)*(upper(dmax)+arb(3).sqrt()*va)+we*upper(de[j])*arb(3).sqrt()*va+arb('1e-10'))
        if max(n,m,nx,ny)>100:raise ArithmeticError('cardinal error assumptions')
        normal=err[0]*upper(sup[1])+err[1]*upper(sup[0])+err[0]*err[1]+arb('1e-9')
        curv=upper(second[0]*ls[1]+2*first[0]*first[1]+ls[0]*second[1])
        records[i]=dict(normal_error=str(normal.upper()),negative_second_area_derivative_upper=str(curv.upper()))
    Path('rational-integrand-input.txt').write_text(' '.join(map(str,[n,m,nx,ny,len(ph),NUM,*ph])))
    Path('true-rational-integrals.cpp').write_text(CODE)
    subprocess.run(['g++','-std=c++17','-O3','-ffp-contract=off','-fno-fast-math','true-rational-integrals.cpp','-o','true-rational-integrals'],check=True)
    subprocess.run(['./true-rational-integrals'],check=True)
    for line in (out/'intermediate-rational-area-quadrature.txt').read_text().splitlines():
        row=line.split();i=int(row[0]);assert len(row)==NUM
        er=arb(records[i]['normal_error']);v=[arb(kt[str(i)][1])]
        # Weights and physical cell widths have relative errors at most 2^-47.
        # Positive sums use <=900 terms inside each cell and <=40000 outside.
        for x in row[1:]:v.append(fac*(arb(x)*(1+arb('2e-11'))+er))
        v.append(arb(kt[str(i+1)][1]));records[i]['node_upper']=[str(a.upper()) for a in v]
    if len(records)!=len(ph) or any(len(a.get('node_upper',[]))!=NUM+1 for a in records.values()):raise ArithmeticError('missing phase')
    rr=dict(parts=NUM,spatial_subdivisions=SIDE,gauss_degree=30,relative_polynomial_error=str(rel.upper()),records=records)
    (out/'proved-interior-rational-area-upper-banks-on-the-retained-focal-pieces.json').write_text(json.dumps(rr,indent=2))
    print('intermediate-directed-rational-areas',len(ph),len(ph)*(NUM-1),'weight_error',rel,'piece103',records.get(103),flush=True)
if __name__=='__main__':main()
