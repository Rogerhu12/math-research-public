"""Price regularity and both signed curvature conditions of the actual
terminal parallel surface using its independently restored integral bounds.
The weak test also certifies that the signed parallel area is the area
of the immersion for the complete segment of offsets from zero to d."""
from pathlib import Path
import subprocess,json
import numpy as np
from flint import arb,ctx
import spline
from true_changed_terminal_and_parallel_motion import qa
CPP=r'''
struct Bump{int kind;V c,u,d;I h,a;};vector<Bump> fields;
I rp,rm,reg_radius;bool reg_pass,strict_pass;double low_margin=1e80;I dotA,meanA;long long terminal_visits,terminal_accepted,terminal_left,activeN;ofstream face;
I nonnegative(I z){return I(max(0.,z.l),max(0.,z.h));}
V hullpos(const P&p){V z=p[0][0];for(auto row:p)for(auto v:row)cover(z,v);return z;}
bool integral(const P&p,I&A,I&M,bool&hit){
 V X=hullpos(p);auto J=jets(p);V dT[2]{},dH[3]{};hit=false;
 for(const auto&v:fields){V dx=subv(X,v.c);I h2=sq(v.h),dist=length_sq(dx);if(dist.l>h2.h)continue;hit=true;
  I z=dot3(dx,v.u),ha=0;V gp=v.u;
  if(v.kind){gp=scalev(z/v.h,v.u);z=sq(z)/(2*v.h);ha=I(1)/v.h;}
  I e=nonnegative(1-dist/h2),e2=sq(e),e3=e*e2,e4=sq(e2);
  V grad=addv(scalev(e4,gp),scalev(-8*z*e3/h2,dx));I ss[2],gg[2],uu[2];
  for(int i=0;i<2;i++){ss[i]=dot3(dx,J[i]);gg[i]=dot3(gp,J[i]);uu[i]=dot3(v.u,J[i]);dT[i]=addv(dT[i],scalev(v.a*dot3(grad,J[i]),v.d));}
  for(int k=0;k<3;k++){int i=k==2?1:0,j=k==0?0:1;
   I b=48*e2*ss[i]*ss[j]/sq(h2)-8*e3*dot3(J[i],J[j])/h2;
   I y=z*b-8*e3*(ss[i]*gg[j]+ss[j]*gg[i])/h2+e4*ha*uu[i]*uu[j]+dot3(grad,J[2+k]);
   dH[k]=addv(dH[k],scalev(v.a*y,v.d));
  }
 }
 V T[2]={addv(J[0],dT[0]),addv(J[1],dT[1])},c=cross3(J[0],J[1]);
 V dc=addv(addv(cross3(dT[0],J[1]),cross3(J[0],dT[1])),cross3(dT[0],dT[1])),y=addv(c,dc);
 I dd=length_sq(y),d0=length_sq(c);if(dd.l<=0||d0.l<=0)return false;
 A=hit?dot3(dc,addv(y,c))/(root(dd)+root(d0)):I(0);
 I g00=length_sq(T[0]),g01=dot3(T[0],T[1]),g11=length_sq(T[1]);
 V h=addv(subv(scalev(g11,addv(J[2],dH[0])),scalev(2*g01,addv(J[3],dH[1]))),scalev(g00,addv(J[4],dH[2])));
 M=dot3(h,y)/(2*dd);
 const double ax=sqrt(max(1e-300,.5*(g00.l+g00.h))),ab=.5*(g01.l+g01.h)/ax,
              ky=sqrt(max(1e-300,.5*(g11.l+g11.h)-ab*ab));
 if(!(ax>0&&ky>0&&isfinite(1/ky)))return false;
 I l=I(1/ax),m0=I(-ab/(ax*ky)),n0=I(1/ky);
 V U=scalev(l,T[0]),Vv=addv(scalev(m0,T[0]),scalev(n0,T[1]));
 V h0=addv(J[2],dH[0]),h1=addv(J[3],dH[1]),h2=addv(J[4],dH[2]);
 I t0=length_sq(U),t1=dot3(U,Vv),t2=length_sq(Vv);
 I b0=dot3(y,scalev(sq(l),h0))/root(dd),
   b1=dot3(y,addv(scalev(l*m0,h0),scalev(l*n0,h1)))/root(dd),
   b2=dot3(y,addv(addv(scalev(sq(m0),h0),scalev(2*m0*n0,h1)),scalev(sq(n0),h2)))/root(dd);
 auto psd=[&](I radius,int sign){
    I p0=t0+sign*radius*b0,p1=t1+sign*radius*b1,p2=t2+sign*radius*b2;
    I det=p0*p2-sq(p1);return p0.l>0&&p2.l>0&&det.l>0;
 };
 reg_pass=psd(reg_radius,1)&&psd(reg_radius,-1);
 strict_pass=psd(rp,-1)&&psd(rm,1);
 return true;
}

long long totalgeo=0,local_yes=0,local_no=0,bad_reg=0;ofstream rem;
void walk(const P&p,int idx,int dep,unsigned long long route,int&budget,bool prior){
 totalgeo++;budget--;I a,m;bool act=false;strict_pass=reg_pass=false;
 bool ok=integral(p,a,m,act);bool regular=prior||(ok&&reg_pass);
 if(ok&&strict_pass){local_yes++;return;}
 if(dep>=22||(budget<=0&&regular)){local_no++;bad_reg+=!regular;rem<<idx<<" "<<dep<<" "<<route<<" "<<regular<<'\\n';return;}
 P l,h;divideP(p,l,h,dep%2);walk(l,idx,dep+1,2*route,budget,regular);walk(h,idx,dep+1,2*route+1,budget,regular);
}
int main(){setup();ifstream in("terminal-world-bumps.txt");int k;in>>k;
 for(int i=0;i<k;i++){Bump z;double v;in>>z.kind;for(V*p:{&z.c,&z.u,&z.d})for(auto&a:*p){in>>v;a=v;}in>>v;z.h=v;in>>v;z.a=v;fields.push_back(z);}double plusR,minusR,weakR;in>>plusR>>minusR>>weakR;if(!in||plusR<=0||minusR<=0||weakR<=0)return 7;rp=plusR;rm=minusR;reg_radius=weakR;
 rem.open("world/remaining-focused-terminal-cells-at-the-signed-parallel-thresholds.txt");auto X=loadphase(0);ifstream indexFile("first-unpriced-terminal-cell.txt");int first;indexFile>>first;if(!indexFile||X.size()!=size_t(n*m)||first!=22||first>=n*m)return 9;int scanned=0;for(int i=first;i<int(X.size());i++){int budget=850;walk(X[i],i,0,0,budget,false);scanned++;}if(scanned+first!=n*m)return 10;
 cout<<"true-terminal-parallel-regularity-and-two-signs "<<totalgeo<<" "<<local_yes<<" "<<local_no<<" "<<bad_reg<<endl;return 0;}
'''
def main():
 ctx.prec=192;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
 q=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
 k=np.load(p/'actual_world_endpoint_strains_curvature_pressure_and_the_registered_endpoint_mean.npz')
 res=np.load(p/'true_area_preserving_parallel_torus_schedule_and_one_positive_common_density.npz')
 K=q['controls'];D=int(q['denominator']);c=res['reference_controls'][-1];field=[]
 if not np.all(res['reference_controls'][0]==0):raise ArithmeticError('initial must be the original world')
 for i in np.flatnonzero(c):field.append((int(k['kind'][i]),k['center'][i],k['axis'][i],k['width'][i],k['direction'][i],c[i]))
 lines=[str(len(field))];fmt=lambda a:format(float(a),'.17g')
 for kind,o,v,h,d,a in field:lines.append(' '.join([str(kind),*map(fmt,o),*map(fmt,v),*map(fmt,d),fmt(h),fmt(a)]))

 earlier=json.loads((p/'actual-whole-terminal-parallel-regularity-and-focal-ratios.json').read_text())
 first=2*(earlier['two_signed_pass']+earlier['two_signed_pending'])-earlier['visits']
 if first!=22 or earlier['regularity_pending'] or earlier['two_signed_pending']:raise ArithmeticError('first 22 roots')
 Path('first-unpriced-terminal-cell.txt').write_text(str(first));total_cells=K.shape[1]*K.shape[2]
 xs=(p/'complete-terminal-physical-integrals.txt').read_text().split()
 if int(xs[-1]):raise ArithmeticError('missing integral leaf')
 iv=lambda a,b:qa(float(a)).union(qa(float(b)))
 g=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text())
 old=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())['all_records'][-1]['areas'][-1]
 a0=arb(g['initial_area'][0]).union(arb(g['initial_area'][1]));A=arb(old[0]).union(arb(old[1]))+iv(*xs[:2]);S=(a0/A).sqrt()
 h=iv(*xs[2:4])/(S*A);d=qa(res['offset'][-1]);r=arb(263241983)/10**9;M=r*(1-2*d*h).sqrt()
 vals=[(M+d)/S,(M-d)/S,abs(d)/S];upp=[np.nextafter(float(z.upper()),np.inf) for z in vals]
 if not all(qa(v)>z and z>0 for z,v in zip(vals,upp)):raise ArithmeticError('sign thresholds')
 lines.append(' '.join(format(x,'.17g') for x in upp));Path('terminal-world-bumps.txt').write_text('\n'.join(lines)+'\n')
 (K[-1].astype(float)/D).tofile(out/'world-time-spline-sites.bin')
 code=spline.CPP.split('int main(int argc,char**argv){')[0].replace('constexpr int n=81,m=73;',f'constexpr int n={K.shape[1]},m={K.shape[2]};')
 Path('terminal-physical-focal.cpp').write_text(code+CPP);subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','terminal-physical-focal.cpp','-o','terminal-focal'],check=True)
 result=subprocess.run(['./terminal-focal'],check=True,capture_output=True,text=True);print(result.stdout,flush=True);(out/'world-time-spline-sites.bin').unlink()
 counts=list(map(int,result.stdout.strip().split()[-4:]));rr=dict(raw_threshold_upper=upp,integral_leaves=xs[5],visits=counts[0],two_signed_pass=counts[1],two_signed_pending=counts[2],regularity_pending=counts[3],previously_passed_cells=first,additional_cells=total_cells-first,all_material_cells=total_cells,all_segment_offsets_regular=counts[3]==0)
 (out/'complete-terminal-parallel-regularity-across-every-actual-cell.json').write_text(json.dumps(rr));print(rr,flush=True)
if __name__=='__main__':main()
