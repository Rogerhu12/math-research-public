"""Check both signed principal-radius inequalities over all material
coordinates on the two genuinely nearly active polynomial time slices.
The raw radius uses directed integrals for that exact section."""
from pathlib import Path
from fractions import Fraction
import json,subprocess
import numpy as np
from flint import arb,ctx
import spline,finite_cov

PRE=r'''
using DJ=array<Deriv,36>;
void splitjet(const Deriv&a,const Deriv&b,Deriv&z){
  for(int j=0;j<5;j++)z.v[j]=scalev(.5,addv(a.v[j],b.v[j]));
}
void splitj(const DJ&c,DJ&l,DJ&h,int dim){
 for(int j=0;j<6;j++){
  Deriv q[6];for(int i=0;i<6;i++)q[i]=c[dim==0?6*i+j:6*j+i];
  for(int k=0;k<6;k++){int a=dim==0?6*k+j:6*j+k,b=dim==0?6*(5-k)+j:6*j+5-k;
   l[a]=q[0];h[b]=q[5-k];for(int i=0;i<5-k;i++){Deriv d;splitjet(q[i],q[i+1],d);q[i]=d;}}
 }
}
'''
DRIVER=r'''
long long visits,passes,lefts;double margin;ofstream leftfile;
void go(const DJ& c,int phase,int idx,unsigned long long route,int dep,int&budget){
 visits++;budget--;
 Decision d=cell(c);
 if(d.pass){passes++;margin=min(margin,d.lower);return;}
 if(dep>=26||budget<=0){lefts++;leftfile<<phase<<" "<<idx<<" "<<dep<<" "<<route<<"\n";return;}
 int dir=d.split%2;DJ l,h;splitj(c,l,h,dir);go(l,phase,idx,4*route+2*dir,dep+1,budget);go(h,phase,idx,4*route+2*dir+1,dep+1,budget);
}
int main(){
 setup();leftfile.open("world/pending-whole-high-slice-material-boxes.txt");ofstream log("world/whole-high-slice-focal-coverage.txt");
 ifstream radii("radii.txt");for(int phase=0;phase<2;phase++){int index;double upper;if(!(radii>>index>>upper))return 2;
 r=I(upper);auto nets=loadphase(phase);visits=passes=lefts=0;margin=1e300;
 for(size_t i=0;i<nets.size();i++){DJ w;net6(nets[i],w.data());int budget=16000;go(w,index,int(i),0,0,budget);}
 log<<index<<" "<<setprecision(17)<<r.h<<" "<<visits<<" "<<passes<<" "<<lefts<<" "<<margin<<endl;
 cout<<"actual-continuous-knot-focal "<<index<<" raw_radius "<<setprecision(17)<<r.h<<" boxes "<<visits<<" passing "<<passes<<" remaining "<<lefts<<" relative_lower "<<margin<<endl;
 }return 0;
}
'''
def main():
 ctx.prec=176;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
 w=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
 ss=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text())
 idx=[];rs=[];a0=arb(ss['initial_area'][0]);rad=arb(int(w['dnum']))/(10*int(w['dden']))
 for k in ('focal','ball'):
    rec=ss['physical_foot_results'][k];idx.append(int(rec['index']))
    rr=rad*(arb(rec['raw_area'][1])/a0).sqrt();u=float(np.nextafter(float(rr.upper()),np.inf))
    if not arb(u)>rr:raise ArithmeticError('raw radius upper conversion')
    rs.append(u)
 K=w['controls'][idx];d=int(w['denominator'])
 if d<=0 or d&(d-1) or abs(K).max()>=2**52:raise ArithmeticError('exact control encoding')
 (K.astype(float)/d).tofile(out/'world-time-spline-sites.bin')
 Path('radii.txt').write_text(''.join(f'{i} {v:.17g}\n' for i,v in zip(idx,rs)))
 code=spline.CPP.split('int main(int argc,char**argv){')[0]
 old='constexpr int n=81,m=73;';assert old in code
 code=code.replace(old,f'constexpr int n={K.shape[1]},m={K.shape[2]};')
 mid=finite_cov.SOURCE.split('long long active_count')[0]
 pre,tail=mid.split('Decision nonlinear(const Slab&s){')
 line='net6(s.ends[0],W);net6(s.ends[1],W+36);'
 if line not in tail:raise ValueError('wrong covariant Bernstein kernel')
 tail=tail.replace(line,'for(int i=0;i<72;i++)W[i]=c[i%36];')
 # Both identical copies of the 36 controls receive half the central
 # Bernstein weight. This leaves the original correlated matrix proof intact.
 code+=pre+PRE+'Decision cell(const DJ&c){'+tail+DRIVER
 Path('whole-knot.cpp').write_text(code);subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','whole-knot.cpp','-o','whole-knot'],check=True)
 subprocess.run(['./whole-knot'],check=True)
 # The two raw binary arrays are recovered exactly from the pinned input.
 (out/'world-time-spline-sites.bin').unlink()
if __name__=='__main__':main()
