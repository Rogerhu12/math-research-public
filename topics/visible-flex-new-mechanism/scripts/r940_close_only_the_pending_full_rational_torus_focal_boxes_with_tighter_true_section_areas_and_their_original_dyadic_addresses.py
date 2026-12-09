"""Continue exactly the 3,584 pending leaves of the first full focal cover.
Use high-accuracy true areas only at implicated section boundaries; reproduce
each old leaf from its dyadic address and save every remaining descendant."""
from pathlib import Path
import subprocess,json
import numpy as np
from flint import arb,ctx
from real_rational_slabs import prepare,source
from true_high_accuracy_rational_area_feet import accurate_area,native,roots,NGAUSS
DRIVER=r'''
struct Saved{int idx,d;unsigned long long addr;};vector<Saved> todo[208];ofstream rem2,res2;
long long nnew,npass,nleft;double lower2;
void rec(const Mixed&q,const Coord&c,int ph,int idx,const Saved&start,string path,int&budget){
 nnew++;budget--;r=raw_radius(c);auto z=decide(q,c);
 if(z.pass){npass++;lower2=min(lower2,z.lower);return;}
 if(path.size()>=12||budget<=0){nleft++;rem2<<ph<<" "<<idx<<" "<<start.d<<" "<<start.addr<<" "<<(path.empty()?"-":path)<<endl;return;}
 int axis=z.split;if(axis==2){Coord l=c,h=c;l.hi=h.lo=.5*(c.lo+c.hi);rec(q,l,ph,idx,start,path+'4',budget);rec(q,h,ph,idx,start,path+'5',budget);return;}
 Mixed l,h;splitj(q.a,l.a,h.a,axis);splitj(q.b,l.b,h.b,axis);divideP(q.d,l.d,h.d,axis);
 Coord cl=c,ch=c;if(axis==0){cl.a++;ch.a++;cl.ia=2*c.ia;ch.ia=2*c.ia+1;}else{cl.b++;ch.b++;cl.ib=2*c.ib;ch.ib=2*c.ib+1;}
 rec(l,cl,ph,idx,start,path+char('0'+2*axis),budget);rec(h,ch,ph,idx,start,path+char('1'+2*axis),budget);
}
int main(){
 setup();ifstream ff("previous/all-pending-rational-focal-boxes.txt");int ph,idx,d;unsigned long long addr;int count=0;
 while(ff>>ph>>idx>>d>>addr){if(ph<0||ph>=208||idx<0||idx>=n*m||d<0||d>19)return 4;todo[ph].push_back({idx,d,addr});count++;}
 if(!ff.eof()||count!=3584)return 3;
 ifstream f("rational-geometry-metadata.txt");double rr,al;f>>rr>>al>>nx>>ny;rq=rr;amin0=al;
 for(int i=0;i<nx;i++)for(int j=0;j<ny;j++)f>>coeff[i][j];for(int i=0;i<4;i++)for(int j=0;j<4;j++){double v;f>>v;derivlim[i][j]=v;}
 rem2.open("world/remaining-focal-boxes-after-tightening-the-actual-nodal-areas.txt");res2.open("world/tight-radius-focal-continuation-by-interval.txt");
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
  int budget=576;rec(q,c,ph,k,row,"",budget);
 }vtotal+=nnew;ptotal+=npass;ltotal+=nleft;res2<<ph<<" "<<todo[ph].size()<<" "<<nnew<<" "<<npass<<" "<<nleft<<" "<<setprecision(17)<<lower2<<endl;
 }cout<<"rational-focal-pending-continuation "<<count<<" "<<vtotal<<" "<<ptotal<<" "<<ltotal<<endl;return 0;
}
'''
def main():
 ctx.prec=176;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
 entries=np.loadtxt(p/'all-pending-rational-focal-boxes.txt',dtype=np.int64,ndmin=2);assert entries.shape==(3584,4)
 pieces=set(map(int,entries[:,0]));ids=sorted(pieces|{i+1 for i in pieces})
 w=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
 ff=np.load(p/'integer_material_translations_and_rational_world_rotations_for_all_five_actual_sections.npz')
 g=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text())
 aa=json.loads((p/'all_true_raw_area_bounds_on_the_208_unbowed_material_rational_pairs.json').read_text())
 known={0:g['initial_area']};known.update({int(a['index']):a['raw_area'] for a in g['physical_foot_results'].values()})
 K=w['controls'];den=int(w['denominator']);lib=native(out);gauss=roots(NGAUSS);new=0
 for i in ids:
    if i in known:continue
    l,u,h=accurate_area(K[i],den,gauss,lib);known[i]=[str(l),str(u)];new+=1
    if new%10==0:print('new-affected-knot-areas',new,len(ids),flush=True)
 for row in aa['time_bounds']:
    i=int(row['index'])
    if i in pieces:row['area0']=known[i];row['area1']=known[i+1]
 (out/'complete-tight-areas-of-the-incident-actual-rational-focal-knots.json').write_text(json.dumps(known))
 prepare(w,ff,g,aa,pieces);code=source(K);k=code.rindex('int main(){');code=code[:k]+DRIVER
 Path('continued.cpp').write_text(code);subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','continued.cpp','-o','continued'],check=True)
 print('strict-incident-areas',len(pieces),len(ids),new,flush=True);subprocess.run(['./continued'],check=True)
if __name__=='__main__':main()
