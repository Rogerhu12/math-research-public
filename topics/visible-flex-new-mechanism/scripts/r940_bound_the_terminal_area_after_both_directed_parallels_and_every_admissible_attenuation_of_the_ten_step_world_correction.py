"""Integrate a difference of actual physical area densities. The first
regular parallel is exactly normalized to the initial area. Gauss--Bonnet
removes the squared offset of the second parallel; all later real bumps
are applied before the final prescribed-area dilation.
"""
from pathlib import Path
from fractions import Fraction as F
import json,subprocess
import numpy as np
from flint import arb,ctx
import spline
from true_changed_terminal_and_parallel_motion import qa
CPP=r'''
struct Jet {V x,t[2],h[3];};
struct Field {int kind;V c,u,v;I width,coef;};
vector<Field> group[4];I first_physical_scale,fac,d1,d2;
V zeroV(){return V{};}
struct Geo {V normal,dn[2];I J,mean;};
Geo data(const Jet&W){
 V co=cross3(W.t[0],W.t[1]);I det=length_sq(co);if(det.l<=0)throw 1;
 I J=root(det);V N=scalev(I(1)/J,co);
 I g=length_sq(W.t[0]),f=dot3(W.t[0],W.t[1]),k=length_sq(W.t[1]);
 V a=scalev(I(1)/det,subv(scalev(k,W.t[0]),scalev(f,W.t[1])));
 V b=scalev(I(1)/det,subv(scalev(g,W.t[1]),scalev(f,W.t[0])));
 I B[3];for(int i=0;i<3;i++)B[i]=dot3(W.h[i],N);
 Geo z;z.J=J;z.normal=N;z.mean=(k*B[0]-2*f*B[1]+g*B[2])/(2*J);
 for(int i=0;i<2;i++)z.dn[i]=scalev(-1,addv(scalev(B[i],a),scalev(B[i+1],b)));
 return z;
}
Jet parallel(const Jet&W,const Geo&g,I d,I sim,I post){
 Jet out;out.x=scalev(post,addv(scalev(sim,W.x),scalev(d,g.normal)));
 for(int i=0;i<2;i++)out.t[i]=scalev(post,addv(scalev(sim,W.t[i]),scalev(d,g.dn[i])));
 for(int k=0;k<3;k++){int i=k==2?1:0,j=k==0?0:1;out.h[k]=scalev(-dot3(out.t[i],g.dn[j]),g.normal);}
 return out;
}
Jet displacement(const Jet&W,const vector<Field>&fs){
 Jet dv{};for(const auto&q:fs){
   V x=subv(W.x,q.c);I rr=sq(q.width),dist=length_sq(x);
   if(dist.l>rr.h)continue;I e=1-dist/rr;e.l=max(0.,e.l);e.h=max(0.,e.h);
   I e2=sq(e),e3=e*e2,e4=sq(e2),val=dot3(q.u,x),hp=0;V gp=q.u;
   if(q.kind==1){gp=scalev(val/q.width,q.u);val=sq(val)/(2*q.width);hp=I(1)/q.width;}
   if(q.kind==2){gp=zeroV();val=q.width;}
   dv.x=addv(dv.x,scalev(q.coef*val*e4,q.v));
   V gradient=subv(scalev(e4,gp),scalev(8*e3*val/rr,x));I u[2],g[2],a[2];
   for(int i=0;i<2;i++){
    dv.t[i]=addv(dv.t[i],scalev(q.coef*dot3(gradient,W.t[i]),q.v));
    u[i]=dot3(x,W.t[i]);g[i]=dot3(gp,W.t[i]);a[i]=dot3(q.u,W.t[i]);}
   for(int k=0;k<3;k++){int i=k==2?1:0,j=k==0?0:1;
    I y=dot3(gradient,W.h[k])+48*val*e2*u[i]*u[j]/sq(rr)
       -8*e3*(val*dot3(W.t[i],W.t[j])+u[i]*g[j]+u[j]*g[i])/rr+e4*hp*a[i]*a[j];
    dv.h[k]=addv(dv.h[k],scalev(q.coef*y,q.v));}
 } return dv;
}
Jet plusJ(Jet w,const Jet&d){
 w.x=addv(w.x,d.x);for(int i=0;i<2;i++)w.t[i]=addv(w.t[i],d.t[i]);
 for(int i=0;i<3;i++)w.h[i]=addv(w.h[i],d.h[i]);return w;
}
I delta(const Jet&a,const Jet&dw){
 V n0=cross3(a.t[0],a.t[1]),d=addv(addv(cross3(dw.t[0],a.t[1]),cross3(a.t[0],dw.t[1])),cross3(dw.t[0],dw.t[1]));
 V n1=addv(n0,d);I j=length_sq(n0),k=length_sq(n1);
 if(j.l<=0||k.l<=0)throw 1;
 return dot3(d,addv(n0,n1))/(root(j)+root(k));
}
I transform(const P&p){
 Jet w;w.x=p[0][0];for(auto&row:p)for(auto x:row)cover(w.x,x);
 auto j=jets(p);for(int i=0;i<2;i++)w.t[i]=j[i];for(int i=0;i<3;i++)w.h[i]=j[i+2];
 w=plusJ(w,displacement(w,group[0]));w=parallel(w,data(w),d1,first_physical_scale,fac);
 I change=0;for(int k:{1,2}){Jet dw=displacement(w,group[k]);change=change+delta(w,dw);w=plusJ(w,dw);}
 Geo g=data(w);change=change-2*d2*g.mean;w=parallel(w,g,d2,I(1),I(1));
 return change+delta(w,displacement(w,group[3]));
}
long long visits=0,leaves=0,broad=0;
I aggregate(const P&p,int depth,int budget){
 visits++;try{
   I z=transform(p);double weight=ldexp(1./double(n*m),-depth);
   if(z.h-z.l<.22*weight||depth>=15||budget<3){leaves++;if(z.h-z.l>=.22*weight)broad++;return z;}
 }catch(int e){if(e!=1||depth>=24)throw;}
 P l,h;divideP(p,l,h,depth%2);return aggregate(l,depth+1,(budget-1)/2)+aggregate(h,depth+1,budget/2);
}
I readI(ifstream&f){double l,h;f>>l>>h;return I(l,h);}
int main(){
 setup();ifstream f("all-field-rows.txt");first_physical_scale=readI(f);fac=readI(f);d1=readI(f);d2=readI(f);
 for(auto&fs:group){int n;f>>n;for(int j=0;j<n;j++){Field r;f>>r.kind;
   for(V*v:{&r.c,&r.u,&r.v})for(I&i:*v){double x;f>>x;i=x;}
   double w;f>>w;r.width=w;r.coef=readI(f);fs.push_back(r);}}
 if(!f)return 5;auto cells=loadphase(0);I area=0;
 for(auto&x:cells)area=area+aggregate(x,0,127);
 ofstream o("world/change-area.txt");o<<setprecision(17)<<area.l<<" "<<area.h<<" "<<visits<<" "<<leaves<<" "<<broad<<endl;
}
'''
def main():
    ctx.prec=224;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    a=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
    k=np.load(p/'actual_world_endpoint_strains_curvature_pressure_and_the_registered_endpoint_mean.npz')
    v=np.load(p/'true_area_preserving_parallel_torus_schedule_and_one_positive_common_density.npz')
    n=np.load(p/'full_changed_world_and_marked_periods_with_independent_compact_terminal_moves.npz')
    b=np.load(p/'registered_normal_neighbors_and_true_harmonic_amplitudes_on_the_rolling_torus.npz')
    z=np.load(p/'real_second_parallel_midpoint_on_the_four_normal_steps.npz')
    y=np.load(p/'endpoint_safe_actual_world_and_area_normalized_positive_common_tensor.npz')
    g=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text())
    A0=arb(g['initial_area'][0]).union(arb(g['initial_area'][1]))
    ar=arb('14.81202073239').union(arb('14.81256167864'))
    mean=arb('23.23671535277').union(arb('23.25784037636'))
    S=(A0/ar).sqrt();d1=qa(v['offset'][-1]);fac=1/(1-2*d1*mean/(S*ar)).sqrt();d2=qa(z['offset'][-1])
    t=min([F(1)]+[F(float(c))+22*(1-F(float(t))) for t,c in zip(b['attenuation_times'],b['attenuation_caps'])])
    att=arb(t.numerator)/t.denominator
    def bounds(a):
        return [float(np.nextafter(float(a.lower()),-np.inf)),float(np.nextafter(float(a.upper()),np.inf))]
    groups=[[(int(t),c,u,di,h,qa(hh)) for t,c,u,h,di,hh in zip(k['kind'],k['center'],k['axis'],k['width'],k['direction'],v['reference_controls'][-1]) if hh]]
    groups.append([(int(r[10]),r[1:4],r[4:7],r[7:10],r[11],qa(h)*att) for r,h in zip(n['spec'],n['control']) if int(r[0])==7 and h])
    groups.append([(2,r[1:4],np.zeros(3),r[4:7],r[7],qa(h)) for r,h in zip(b['spec'],b['controls']) if int(r[0])==7 and h])
    groups.append([(2,r[1:4],np.zeros(3),r[4:7],r[7],arb(0).union(qa(h))) for r,h in zip(y['world_spec'],y['world_control']) if int(r[0])==7 and h])
    fmt=lambda v:format(float(v),'.17g')
    lines=[' '.join(fmt(i) for x in (S,fac,d1,d2) for i in bounds(x))]
    for gg in groups:
        lines.append(str(len(gg)))
        for kind,c,u,dr,w,coef in gg:
            lines.append(' '.join([str(kind),*map(fmt,[*c,*u,*dr,w,*bounds(coef)])]))
    Path('all-field-rows.txt').write_text('\n'.join(lines)+'\n')
    K=a['controls'][-1];den=int(a['denominator'])
    if den<=0 or den&(den-1) or np.abs(K).max()>2**52:raise ArithmeticError('exact endpoint')
    (K.astype(float)/den).tofile(o/'world-time-spline-sites.bin')
    base=spline.CPP.split('void chase(')[0].replace('constexpr int n=81,m=73;',f'constexpr int n={K.shape[0]},m={K.shape[1]};')
    Path('area-through-cuts.cpp').write_text(base+CPP)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','area-through-cuts.cpp','-o','area-through-cuts'],check=True)
    subprocess.run(['./area-through-cuts'],check=True)
    (o/'world-time-spline-sites.bin').unlink()
    v=(o/'change-area.txt').read_text().split();cost=qa(float(v[0])).union(qa(float(v[1])))
    sr=(A0/(A0+cost)).sqrt();flag=sr>arb('0.98643151')
    ans=dict(change=str(cost),initial_area=str(A0),terminal_scale=str(sr),uniform=bool(flag),counts=v[2:],
        affected_fields=[len(x) for x in groups],ratio_upper=str(((A0+cost)/A0).upper()))
    (o/'directed_terminal_area_after_every_admissible_world_attenuation.json').write_text(json.dumps(ans))
    print('area-difference-all-terminal-fields',ans,flush=True)
if __name__=='__main__':main()
