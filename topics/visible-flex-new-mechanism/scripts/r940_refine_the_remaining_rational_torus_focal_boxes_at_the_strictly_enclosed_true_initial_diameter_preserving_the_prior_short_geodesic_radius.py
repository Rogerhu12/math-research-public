"""Reuse the exact 18,820 remaining regions at the now sharper, proved
initial diameter. Retain the raw curvature floor used in the closed
short-geodesic pair proof. No previously closed region is reopened."""
from pathlib import Path
import json,subprocess
import numpy as np
from flint import arb,ctx
from complete_rational_geometry import bound
from real_rational_slabs import prepare,source
DRIVER=r'''
struct Saved{int idx,d;unsigned long long addr;string tail;};vector<Saved> todo[208];ofstream rem2,res2;
long long nnew,npass,nleft;double lower2,prior_schur_radius;
void rec(const Mixed&q,const Coord&c,int ph,int idx,const Saved&start,string path,int&budget){
 nnew++;budget--;r=I(max(prior_schur_radius,raw_radius(c).h));auto z=decide(q,c);
 if(z.pass){npass++;lower2=min(lower2,z.lower);return;}
 if(path.size()>=16||budget<=0){nleft++;rem2<<ph<<" "<<idx<<" "<<start.d<<" "<<start.addr<<" "<<start.tail<<" "<<(path.empty()?"-":path)<<endl;return;}
 int axis=(c.hi-c.lo>1./64 ? 2:z.split);if(axis==2){Coord l=c,h=c;l.hi=h.lo=.5*(c.lo+c.hi);rec(q,l,ph,idx,start,path+'4',budget);rec(q,h,ph,idx,start,path+'5',budget);return;}
 Mixed l,h;splitj(q.a,l.a,h.a,axis);splitj(q.b,l.b,h.b,axis);divideP(q.d,l.d,h.d,axis);
 Coord cl=c,ch=c;if(axis==0){cl.a++;ch.a++;cl.ia=2*c.ia;ch.ia=2*c.ia+1;}else{cl.b++;ch.b++;cl.ib=2*c.ib;ch.ib=2*c.ib+1;}
 rec(l,cl,ph,idx,start,path+char('0'+2*axis),budget);rec(h,ch,ph,idx,start,path+char('1'+2*axis),budget);
}
int main(){
 setup();ifstream ff("previous/remaining-focal-boxes-after-tightening-the-actual-nodal-areas.txt");int ph,idx,d;unsigned long long addr;int count=0;string tail;
 while(ff>>ph>>idx>>d>>addr>>tail){if(ph<0||ph>=208||idx<0||idx>=n*m||d<0||d>19)return 4;todo[ph].push_back({idx,d,addr,tail});count++;}
 if(!ff.eof()||count!=18820)return 3;
 ifstream f("rational-geometry-metadata.txt");double rr,al;f>>rr>>al>>nx>>ny;rq=rr;amin0=al;ifstream sc("prior-schur-radius.txt");if(!(sc>>prior_schur_radius))return 18;
 for(int i=0;i<nx;i++)for(int j=0;j<ny;j++)f>>coeff[i][j];for(int i=0;i<4;i++)for(int j=0;j<4;j++){double v;f>>v;derivlim[i][j]=v;}
 rem2.open("world/remaining-focal-cells-at-the-required-stationary-diameter.txt");res2.open("world/final-diameter-focal-continuation-by-time-piece.txt");
 long long vtotal=0,ptotal=0,ltotal=0;
 for(int ph=0;ph<208;ph++){double aa,bb,ss;if(!(f>>aa>>bb>>ss))return 5;areaL=aa;areaR=bb;areaC=ss;if(todo[ph].empty())continue;
 auto A=readnet(2*ph),B=readnet(2*ph+1);nnew=npass=nleft=0;lower2=1e300;
 for(auto row:todo[ph]){int k=row.idx;Mixed q;net6(A[k],q.a.data());net6(B[k],q.b.data());for(int i=0;i<6;i++)for(int j=0;j<6;j++)q.d[i][j]=subv(B[k][i][j],A[k][i][j]);
  Coord c;c.ia=k/m;c.ib=k%m;unsigned long long v=row.addr;
  for(int h=row.d-1;h>=0;h--){int digit=(v>>(3*h))&7;if(digit>=6)return 6;int axis=digit/2;
    if(axis==2){double mid=.5*(c.lo+c.hi);if(digit&1)c.lo=mid;else c.hi=mid;continue;}
    Mixed l,u;splitj(q.a,l.a,u.a,axis);splitj(q.b,l.b,u.b,axis);divideP(q.d,l.d,u.d,axis);q=(digit&1)?u:l;
    if(axis==0){c.a++;c.ia=2*c.ia+(digit&1);}else{c.b++;c.ib=2*c.ib+(digit&1);}
  }
  if(row.tail!="-")for(char ch:row.tail){int digit=ch-'0';if(digit<0||digit>5)return 7;int axis=digit/2;
   if(axis==2){double mid=.5*(c.lo+c.hi);if(digit&1)c.lo=mid;else c.hi=mid;continue;}
   Mixed l,u;splitj(q.a,l.a,u.a,axis);splitj(q.b,l.b,u.b,axis);divideP(q.d,l.d,u.d,axis);q=(digit&1)?u:l;
   if(axis==0){c.a++;c.ia=2*c.ia+(digit&1);}else{c.b++;c.ib=2*c.ib+(digit&1);}
  }
  int budget=192;rec(q,c,ph,k,row,"",budget);
 }vtotal+=nnew;ptotal+=npass;ltotal+=nleft;res2<<ph<<" "<<todo[ph].size()<<" "<<nnew<<" "<<npass<<" "<<nleft<<" "<<setprecision(17)<<lower2<<endl;
 }cout<<"stationary-diameter-rational-focal-continuation "<<count<<" "<<vtotal<<" "<<ptotal<<" "<<ltotal<<endl;return 0;
}
'''
def main():
 ctx.prec=176;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
 lines=(p/'remaining-focal-boxes-after-tightening-the-actual-nodal-areas.txt').read_text().splitlines();assert len(lines)==18820
 ph={int(l.split()[0]) for l in lines};w0=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
 ff=np.load(p/'integer_material_translations_and_rational_world_rotations_for_all_five_actual_sections.npz')
 g=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text())
 aa=json.loads((p/'all_true_raw_area_bounds_on_the_208_unbowed_material_rational_pairs.json').read_text())
 tight=json.loads((p/'complete-tight-areas-of-the-incident-actual-rational-focal-knots.json').read_text())
 D=json.loads((p/'true-initial-diameter-after-four-parameter-stationarity.json').read_text())
 if not D['proved_cap']:raise ArithmeticError('initial diameter required')
 raw=arb(int(w0['dnum']))/(10*int(w0['dden']))*(arb(aa['raw_area_range'][0])/arb(g['initial_area'][1])).sqrt()
 old=float(np.nextafter(float(raw.lower()),-np.inf));Path('prior-schur-radius.txt').write_text(format(old,'.17g'))
 for row in aa['time_bounds']:
    i=int(row['index'])
    if i in ph:row['area0']=tight[str(i)];row['area1']=tight[str(i+1)]
 w={a:w0[a] for a in ('controls','denominator','material_weight_controls')};w['dnum']=D['numerator'];w['dden']=D['denominator']
 prepare(w,ff,g,aa,ph);base=source(w['controls']);base=base[:base.rindex('int main(){')]
 Path('required-radius.cpp').write_text(base+DRIVER);subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','required-radius.cpp','-o','required-radius'],check=True)
 subprocess.run(['./required-radius'],check=True)
if __name__=='__main__':main()
