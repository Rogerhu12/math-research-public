"""Certify both signed endpoint motions and the unmarked gap on the actual
seven-step terminal embedding and on its normalized parallel surface.
The changed raw area and its signed integrated mean curvature are enclosed
over every material cell, including the compact ambient support boundaries."""
from pathlib import Path
import subprocess,json
from fractions import Fraction as F
import numpy as np
from flint import arb,ctx
import spline
from certify_complete_areas_and_material_motion import at,fr,quadratic
CPP=r'''
struct Bump{int kind;V c,u,d;I h,a;};vector<Bump> fields;
I dotA,meanA;long long terminal_visits,terminal_accepted,terminal_left,activeN;ofstream face;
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
 M=dot3(h,y)/(2*dd);return true;
}
void coverall(const P&p,int dep,int idx,int route){
 terminal_visits++;I a,mh;bool hit=false;bool ok=integral(p,a,mh,hit);double w=ldexp(1.,-dep)/(n*m);
 if(ok&&((a.h-a.l<.045*w&&mh.h-mh.l<6*w)||dep>=16)){terminal_accepted++;if(hit)activeN++;dotA=dotA+a;meanA=meanA+mh;return;}
 if(dep>=18){terminal_left++;face<<idx<<" "<<dep<<" "<<route<<endl;return;}
 P l,h;int d=dep%2;divideP(p,l,h,d);coverall(l,dep+1,idx,2*route);coverall(h,dep+1,idx,2*route+1);
}
int main(){
 setup();ifstream in("terminal-world-bumps.txt");int k;in>>k;for(int i=0;i<k;i++){Bump z;double v;in>>z.kind;for(V*p:{&z.c,&z.u,&z.d})for(auto&a:*p){in>>v;a=v;}in>>v;z.h=v;in>>v;z.a=v;fields.push_back(z);}if(!in)return 2;
 face.open("world/pending-terminal-integral-cells.txt");auto P=loadphase(0);for(int i=0;i<n*m;i++)coverall(P[i],0,i,0);
 ofstream z("world/complete-terminal-physical-integrals.txt");z<<setprecision(17)<<dotA.l<<" "<<dotA.h<<" "<<meanA.l<<" "<<meanA.h<<" "<<terminal_visits<<" "<<terminal_accepted<<" "<<activeN<<" "<<terminal_left<<endl;
 cout<<"complete-terminal-bump-integrals "<<setprecision(17)<<dotA.l<<" "<<dotA.h<<" "<<meanA.l<<" "<<meanA.h<<" "<<terminal_visits<<" "<<terminal_accepted<<" "<<activeN<<" "<<terminal_left<<endl;return 0;
}
'''
def qa(v):return fr(F(float(v)))
def cp(x,y):return np.array([x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)],object)
def ev(K,den,p,field):
 X=np.array(at(K,p,den),object);T=np.array([at(K,p,den,o) for o in ((1,0),(0,1))],object);Y=X.copy();U=T.copy()
 for kind,c,v,h,d,a in field:
    c,v,d=[np.array([qa(z) for z in y],object) for y in (c,v,d)];h=qa(h);a=qa(a);dx=X-c;e=1-(dx@dx)/h**2
    if e<0:continue
    if not e>0:e=arb(0).union(e.upper())
    z=dx@v;g=v
    if kind:g=v*(z/h);z=z*z/(2*h)
    grad=g*e**4-dx*(8*z*e**3/h**2);Y+=d*(a*z*e**4);U+=np.outer(T@grad,a*d)
 N=cp(*U);return Y,N/(N@N).sqrt()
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
 Path('terminal-world-bumps.txt').write_text('\n'.join(lines)+'\n')
 (K[-1].astype(float)/D).tofile(out/'world-time-spline-sites.bin');code=spline.CPP.split('int main(int argc,char**argv){')[0].replace('constexpr int n=81,m=73;',f'constexpr int n={K.shape[1]},m={K.shape[2]};')
 Path('terminal-physical.cpp').write_text(code+CPP);subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','terminal-physical.cpp','-o','terminal-physical'],check=True)
 subprocess.run(['./terminal-physical'],check=True);(out/'world-time-spline-sites.bin').unlink()
 result=(out/'complete-terminal-physical-integrals.txt').read_text().split()
 if int(result[-1]):raise ArithmeticError(('terminal cells unpriced',result))
 def iv(lo,hi):return qa(float(lo)).union(qa(float(hi)))
 delta=iv(*result[:2]);mean=iv(*result[2:4]);g=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text())
 full=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())
 A0=arb(g['initial_area'][0]).union(arb(g['initial_area'][1]));s0=full['all_records'][-1]['areas'][-1];A=arb(s0[0]).union(arb(s0[1]))+delta;S=(A0/A).sqrt();hm=mean/(S*A)
 dr=arb(263241983)/10**8;marks=full['exact_material_labels'];X=np.array([at(K[0],u,D) for u in marks],object)
 allpoints=marks+q['raw_chord_labels'].tolist();R,N=zip(*(ev(K[-1],D,z,field) for z in allpoints));R,N=np.array(R,object),np.array(N,object);z=[]
 for d in (arb(0),qa(res['offset'][-1])):
    mul=1/(1-2*d*hm).sqrt();sx=mul*S;sy=mul*d;tx=qa(float(sx.mid()));ty=qa(float(sy.mid()));Y=R*tx+N*ty
    # The centers of the two global scalars are exact binary values. Deduct
    # the actual simultaneous position uncertainty in the registered norm.
    err=[abs(sx-tx)*(r@r).sqrt()+abs(sy-ty)*(n@n).sqrt() for r,n in zip(R,N)]
    gains=[]
    for w in full['signed_measures']:
        aa,bb,cc=quadratic(X,Y[:len(marks)],w);ids=w['labels'];ww=[qa(q) for q in w['weights']];e=(sum(a*err[j]**2 for a,j in zip(ww,ids))/sum(ww)).sqrt()
        gains.append(str(((aa+bb-2*cc).sqrt()-e).lower()/dr))
    a,b=Y[-1]-Y[-2],err[-1]+err[-2];un=((a@a).sqrt()-b-dr)/2
    z.append(dict(offset=str(d),signed_motion_over_initial_diameter_cap=gains,unmarked_absolute_lower=str(un.lower())))
 rr=dict(cells=result[4:],changed_terminal_area=str(A),total_signed_mean_curvature_raw=str(mean),normalized_mean_curvature=str(hm),physical_scale=str(S),endpoints=z,diameter_cap=str(dr))
 (out/'certified-actual-terminal-curvature-integral-and-both-macroscopic-motions.json').write_text(json.dumps(rr));print('true-compact-bump-terminal-motion',rr,flush=True)
if __name__=='__main__':main()
