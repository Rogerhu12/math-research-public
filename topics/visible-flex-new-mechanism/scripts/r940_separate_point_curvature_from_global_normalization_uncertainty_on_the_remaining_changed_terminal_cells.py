"""Distinguish an unpriced endpoint normalization interval from a strict
point obstruction on the remaining signed focal cells of the moved body."""
from pathlib import Path
import json,subprocess
import numpy as np
from flint import arb,ctx
import spline,finite_cov
from whole_critical_sections import PRE
from true_changed_terminal_and_parallel_motion import qa
from stable_terminal_curvature_cells import CPP as FIRST
C=FIRST[:FIRST.index('long long price_count')]
C=C.replace('bool integral(const P&p,const DJ&z,I&A,I&M,bool&hit)', 'I center_k[2]; bool integral(const P&p,const DJ&z,I&A,I&M,bool&hit)')
needle='reg_pass=psd(reg_radius,1)&&psd(reg_radius,-1);'
C=C.replace(needle,'''I gd=t0*t2-sq(t1);
 if(gd.l>0){
   I trace=(t2*b0-2*t1*b1+t0*b2)/gd,det=(b0*b2-sq(b1))/gd;
   I discriminant=nonnegative(sq(trace)-4*det);
   I gap=discriminant.l>0?root(discriminant):I(0,nextafter(sqrt(discriminant.h),INFINITY));
   center_k[0]=.5*(trace-gap);
   center_k[1]=.5*(trace+gap);
 }
 '''+needle)
C+=r'''
long long visits=0,good=0,limited=0,hard=0,unknown=0;double loP,loM,hiP,hiM;
ofstream needs,viol;
void side(P&p,DJ&z,int axis,int bit){
 P l,h;DJ a,b;divideP(p,l,h,axis);splitj(z,a,b,axis);p=bit?h:l;z=bit?b:a;
}
void focus(P p,DJ z,int id,int d,unsigned long long code,string path,string extra,int&budget){
 visits++;budget--;I a,m;bool hit=false;rp=hiP;rm=hiM;reg_pass=strict_pass=false;
 if(integral(p,z,a,m,hit)&&strict_pass){good++;return;}
 P u=p;DJ e=z;side(u,e,0,0);side(u,e,1,0);V x=u[5][5];Deriv jet=e[35];
 for(int j=0;j<36;j++){u[j/6][j%6]=x;e[j]=jet;}
 center_k[0]=center_k[1]=I(-1e300,1e300);strict_pass=false;
 if(!integral(u,e,a,m,hit))throw runtime_error("point geometry did not resolve");
 I pos=center_k[1],neg=-center_k[0];
 if((loP*pos).l>1||(loM*neg).l>1){
    hard++;viol<<id<<" "<<d<<" "<<code<<" "<<path<<" "<<extra<<" "<<pos.l<<" "<<neg.l<<endl;return;}
 bool posblocked=(hiP*pos).l>1,negblocked=(hiM*neg).l>1;
 if(posblocked||negblocked||extra.size()>=16||budget<=0){
    if(posblocked||negblocked)limited++;else unknown++;
    needs<<id<<" "<<d<<" "<<code<<" "<<(path.empty()?"-":path)<<" "<<(extra.empty()?"-":extra)<<" "<<pos.l<<" "<<pos.h<<" "<<neg.l<<" "<<neg.h<<" "<<posblocked<<" "<<negblocked<<"\n";return;}
 P p0,p1;DJ z0,z1;int ax=(d+path.size()+extra.size())%2;divideP(p,p0,p1,ax);splitj(z,z0,z1,ax);
 focus(p0,z0,id,d,code,path,extra+'0',budget);focus(p1,z1,id,d,code,path,extra+'1',budget);
}
int main(){
 setup();ifstream in("terminal-world-bumps.txt");int count;in>>count;
 for(int i=0;i<count;i++){Bump z;double v;in>>z.kind;for(V*p:{&z.c,&z.u,&z.d})for(auto&a:*p){in>>v;a=v;}in>>v;z.h=v;in>>v;z.a=v;fields.push_back(z);}
 double weak;in>>hiP>>hiM>>weak>>loP>>loM;if(!in||loP<=0||hiP<loP||loM<=0||hiM<loM)return 7;reg_radius=weak;
 auto X=loadphase(0);ifstream f("previous/remaining-stable-jet-signed-terminal-curvature-cells.txt");needs.open("world/terminal-cells-after-center-and-scale-separation.txt");needs<<setprecision(17);viol.open("world/definite-terminal-focal-point-failures.txt");viol<<setprecision(17);
 int id,d,root=0;unsigned long long code;string path;
 while(f>>id>>d>>code>>path){if(path=="-")path="";if(id<0||id>=int(X.size())||d<0||d>22||path.size()>19)return 8;P p=X[id];DJ z;net6(p,z.data());
   for(int j=0;j<d;j++)side(p,z,j%2,(code>>(d-1-j))&1);
   for(int j=0;j<int(path.size());j++){if(path[j]!='0'&&path[j]!='1')return 9;side(p,z,(d+j)%2,path[j]-'0');}
   int budget=3500;focus(p,z,id,d,code,path,"",budget);root++;
 }if(!f.eof()||root!=1213)return 10;
 cout<<setprecision(17)<<"point-and-scale-audit "<<root<<" "<<visits<<" "<<good<<" "<<limited<<" "<<hard<<" "<<unknown<<" "<<loP<<" "<<hiP<<" "<<loM<<" "<<hiM<<endl;return 0;}
'''
def main():
    ctx.prec=192;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    q=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
    k=np.load(p/'actual_world_endpoint_strains_curvature_pressure_and_the_registered_endpoint_mean.npz')
    v=np.load(p/'true_area_preserving_parallel_torus_schedule_and_one_positive_common_density.npz')
    K=q['controls'];den=int(q['denominator']);c=v['reference_controls'][-1]
    if den&(den-1) or abs(K[-1]).max()>=2**52:raise ValueError('exact endpoint sites')
    fmt=lambda x:format(float(x),'.17g');lines=[str(np.count_nonzero(c))]
    for i in np.flatnonzero(c):lines.append(' '.join([str(int(k['kind'][i])),*map(fmt,k['center'][i]),*map(fmt,k['axis'][i]),*map(fmt,k['direction'][i]),fmt(k['width'][i]),fmt(c[i])]))
    ss=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text());a0=arb(ss['initial_area'][0]).union(arb(ss['initial_area'][1]))
    raw=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())['all_records'][-1]['areas'][-1]
    x=(p/'complete-terminal-physical-integrals.txt').read_text().split();iv=lambda u,w:qa(float(u)).union(qa(float(w)))
    area=arb(raw[0]).union(arb(raw[1]))+iv(*x[:2]);s=(a0/area).sqrt();d=qa(v['offset'][-1]);hm=iv(*x[2:4])/(s*area)
    r=arb(263241983)/10**9;m=r*(1-2*d*hm).sqrt();rs=[(m+d)/s,(m-d)/s,abs(d)/s]
    ups=[np.nextafter(float(z.upper()),np.inf) for z in rs];los=[np.nextafter(float(z.lower()),-np.inf) for z in rs[:2]]
    if not all(qa(y)>z for y,z in zip(ups,rs)) or not all(qa(y)<z for y,z in zip(los,rs)):raise ArithmeticError('rounding')
    lines.append(' '.join(map(fmt,ups+los)));Path('terminal-world-bumps.txt').write_text('\n'.join(lines)+'\n')
    (K[-1].astype(float)/den).tofile(out/'world-time-spline-sites.bin')
    base=spline.CPP.split('int main(int argc,char**argv){')[0].replace('constexpr int n=81,m=73;',f'constexpr int n={K.shape[1]},m={K.shape[2]};')
    Path('point-scale.cpp').write_text(base+finite_cov.SOURCE.split('double nupper')[0]+PRE+C)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','point-scale.cpp','-o','point-scale'],check=True)
    pr=subprocess.run(['./point-scale'],capture_output=True,text=True);print(pr.stderr[-1800:],flush=True);pr.check_returncode();outp=pr.stdout;print(outp,flush=True)
    (out/'world-time-spline-sites.bin').unlink();(out/'endpoint-point-and-normalization-counts.txt').write_text(outp)
if __name__=='__main__':main()
