#!/usr/bin/env python3
"""Certify a genuine thick continuum k=2 root and its entire quadratic jet.

The C++ worker uses outward binary64 intervals for elementary operations,
explicit Taylor remainders for trig and 2x2 exponentials, and scalar Pruefer
comparison. The published floating cubic root is only the centre for a real
interval sign proof. No third-order or finite branch is certified here.
"""
import argparse
from decimal import Decimal
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import subprocess
import tempfile
import time

WORKER = r'''#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using std::max; using std::min;
const double INF=std::numeric_limits<double>::infinity();
double dn(double x){return std::nextafter(x,-INF);}
double up(double x){return std::nextafter(x,INF);}
struct I{double l,h; I(double x=0):l(x),h(x){} I(double a,double b):l(a),h(b){}};
I dec(const char* s){double x=std::stod(s);return {dn(x),up(x)};}
I operator+(I a,I b){return {dn(a.l+b.l),up(a.h+b.h)};}
I operator-(I a){return {-a.h,-a.l};} I operator-(I a,I b){return a+(-b);}
I operator*(I a,I b){double q[]={a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h};return {dn(*std::min_element(q,q+4)),up(*std::max_element(q,q+4))};}
I operator/(I a,I b){if(b.l<=0&&b.h>=0)throw std::runtime_error("interval division");return a*I(dn(1/b.h),up(1/b.l));}
I powi(I a,int n){I y=1;while(n){if(n%2)y=y*a;a=a*a;n/=2;}return y;}
I hull(I a,I b){return {min(a.l,b.l),max(a.h,b.h)};}
I positive(I a){a.l=max(0.,a.l);return a;}
double mag(I a){return max(std::abs(a.l),std::abs(a.h));}
const I one=1,half=I(1)/2,pi2=I(dn(0x1.921fb54442d18p+0),up(0x1.921fb54442d18p+0));
const I eps=I(22)/1000, cone=I(23)/1000, fall=I(7)/100;
I point_sin(double t){
    I x=t,xx=x*x,term=x,sum=x;
    for(int n=1;n<=12;n++){term=-term*xx/I((2*n)*(2*n+1));sum=sum+term;}
    // |t| <= 1.571; the following Taylor remainder is less than 1e-20.
    return sum+I(-1e-20,1e-20);
}
I sin_true(I x){
    // True angles lie in [0,pi/2], including either endpoint.
    double l=max(0.,x.l),r=min(pi2.h,x.h);
    I lo=point_sin(l),hi=point_sin(r);
    if(r>=pi2.l)hi=I(1);
    return {max(0.,lo.l),min(1.,hi.h)};
}
struct Params{I d,b,u,B,sf,rise,v;};
struct Phase{int kind;I w;};
struct Angle{I beta,minus_der;}; // derivative in the normalized local subinterval
Angle angle(const Params& p,int j,I x){
    I delta=pi2-p.v,C=one/(one-2*p.rise/3-fall/2);
    if(j==0)return {pi2-delta*C*p.rise*powi(x,3)/3,delta*C*p.rise*x*x};
    if(j==1){I a=one-fall-p.rise;return {pi2-delta*C*(p.rise/3+a*x),delta*C*a};}
    if(j==2){I z=one-x;return {p.v+delta*C*fall*z*z/2,delta*C*fall*z};}
    I dc=p.d+eps/2;
    if(j==6)return {p.u,I(0)};
    if(j==7)return {dc,I(0)};
    if(j==8){I y=one-x;return {p.d+eps*(y-powi(y,3)+powi(y,4)/2),eps*x*x*(3-2*x)};}
    I a,b;
    if(j==3){a=p.v;b=p.b;} else if(j==4){a=p.b;b=p.u;} else {a=p.u;b=dc;}
    I h=2*x-1;
    I S=I(9)/8*(x-(powi(h,9)+1)/18);
    I f=I(9)/8*(one-powi(h,8)); f.l=max(0.,f.l); f.h=min(f.h,1.125);
    return {a+(b-a)*S,(a-b)*f};
}
struct Trig{I c,s;};
Trig trig(I b){return {sin_true(pi2-b),sin_true(b)};}
std::array<Phase,9> make(const Params&p){
    I dc=p.d+eps/2;
    return {{{0,p.rise},{1,one-fall-p.rise},{2,fall},{3,(p.b-p.v)*I(9)/(8*p.B)},
        {4,(p.b-p.u)*I(9)/(8*(I(39)/10))},{6,p.sf},{5,(dc-p.u)*I(9)/(8*(I(37)/10))},{7,cone},{8,eps}}};
}
struct Ray{double a,f;};
double mid(I x){return .5*x.l+.5*x.h;}
I det(Ray z,I a,I f){return I(z.a)*f-I(z.f)*a;}
Ray reset(I a,I f,bool lower){
    double ma=mid(a),mf=mid(f),size=max(std::abs(ma),std::abs(mf));
    if(!(size>0))throw std::runtime_error("zero comparison direction");
    // A tiny certified rotation replaces each interval direction by a point ray
    // on its exterior side, keeping rounding enclosure from wrapping.
    double e=1e-14;
    for(int j=0;j<8;j++,e*=8){
        double q=lower?e:-e;
        Ray z{ma+q*mf,mf-q*ma}; int power=std::ilogb(max(std::abs(z.a),std::abs(z.f)));
        z.a=std::ldexp(z.a,-power);z.f=std::ldexp(z.f,-power);
        I dd=det(z,a,f),dp=I(z.a)*a+I(z.f)*f;
        // dot and cross also certify that the extra oriented angle is <.001.
        if(dp.l>0&&mag(dd)<dp.l*.0009&&((lower&&dd.l>=0)||(!lower&&dd.h<=0)))return z;
    }
    throw std::runtime_error("outward comparison ray reset unresolved");
}
Ray flow(Ray z,double U,double V,bool lower){
    I u=U,v=V,w=u*v;
    if(mag(w)>.02||max(std::abs(U),std::abs(V))>.24)throw std::runtime_error("comparison step too wide");
    I c=1,s=1,tc=1,ts=1;
    for(int j=1;j<=5;j++){tc=tc*w/((2*j-1)*(2*j));ts=ts*w/((2*j)*(2*j+1));c=c+tc;s=s+ts;}
    // For |w|<=.02 the tail sum is bounded by 2*.02^6/12! < 3e-19.
    c=c+I(-3e-19,3e-19);s=s+I(-3e-19,3e-19);
    return reset(c*I(z.a)+s*u*I(z.f),c*I(z.f)+s*v*I(z.a),lower);
}
struct Audit{int sign=0;double dlo,dhi,rad,curv,tlo,thi,endLo,endHi,sinwidth;};
Audit solve(const Params&p,int N,int k){
    auto phases=make(p); I dt=one/N,M=100;std::vector<std::vector<Trig>> av(9),box(9);
    std::vector<std::vector<I>> nb(9); I target=sin_true(p.d),extra=0,mainq=0;
    // Since beta is monotone on each piece, endpoint hulls bound s,c.
    // For speed integration the midpoint remainder on each unit local x cell is 100h^3/24.
    // Internally |beta'|<4 and |beta''|<28 for all material parameters accepted below.
    I pad=M*powi(dt,2)/24;
    for(auto ph:phases){
        auto& A=av[ph.kind]; auto& B=box[ph.kind];auto& C=nb[ph.kind];A.reserve(N);B.reserve(N);C.reserve(N);
        I integral=0;Angle ql=angle(p,ph.kind,I(0));
        for(int i=0;i<N;i++){
            I r=I(i+1)/N,x=I(2*i+1)/(2*N);
            Angle qr=angle(p,ph.kind,r),qm=angle(p,ph.kind,x);I bb=hull(ql.beta,qr.beta);
            Trig v=trig(qm.beta),b=trig(bb);
            A.push_back({v.c+I(-pad.h,pad.h),v.s+I(-pad.h,pad.h)});B.push_back(b);
            I n=hull(ql.minus_der,qr.minus_der);
            // The flat-top negative transition has its unique rate maximum at x=1/2.
            if(ph.kind>=3&&ph.kind<=5&&2*i<=N&&2*(i+1)>=N)n=hull(n,angle(p,ph.kind,half).minus_der);
            C.push_back(n); integral=integral+A.back().c*dt;ql=qr;
        }
        if(ph.kind<3)mainq=mainq+ph.w*integral;else extra=extra+ph.w*integral;
    }
    I T=(one-target-extra)/mainq;
    if(T.l<=0)throw std::runtime_error("negative physical turn");
    I x=1,z=I(1175)/10000,ball=x*x+z*z,C=one/(one-2*p.rise/3-fall/2);
    double cur=max({1.,p.B.h,3.900000000000001,3.700000000000001,((pi2-p.v)*C/T).h});
    Ray lo{1,0},hi{1,0};double mingap=INF,lambda=4*k;
    for(auto ph:phases){
        I w=ph.kind<3?T*ph.w:ph.w;
        if(w.h==0)continue;
        for(int i=0;i<N;i++){
            const auto& avv=av[ph.kind][i];const auto& bb=box[ph.kind][i];I minus=nb[ph.kind][i];
            I next=x-w*dt*avv.c,zn=z+w*dt*avv.s;I radius=hull(x,next);I y=bb.s;
            if(radius.l<=0||y.l<=0)throw std::runtime_error("lost positive orthogonal chart");
            cur=max(cur,(y/radius).h);ball.h=max(ball.h,(x*x+zn*zn).h);
            I u=I(lambda)*dt*w*y/(radius*radius);
            I v=I(k*k)*dt*radius*minus/(I(lambda)*y*y);
            lo=flow(lo,u.h,v.l,true);hi=flow(hi,u.l,v.h,false);
            I dg=I(lo.a)*hi.a+I(lo.f)*hi.f;mingap=min(mingap,dg.l);
            if(dg.l<=0)throw std::runtime_error("comparison cone exceeds right angle; subdivide parameter or physical step");
            x=next;z=zn;
        }
    }
    I pole=z+one-trig(p.d).c;ball.h=max(ball.h,(pole*pole).h);
    I lower=I(lambda)*lo.f+I(k)*lo.a,upper=I(lambda)*hi.f+I(k)*hi.a;
    int sign=(lower.l>0&&upper.l>0)?1:((lower.h<0&&upper.h<0)?-1:0);
    return {sign,lower.l,upper.h,up(std::sqrt(ball.h)),cur,T.l,T.h,x.l,x.h,mingap};
}
int main(int ac,char**argv){
    static_assert(std::numeric_limits<double>::is_iec559,"binary64 required");
    if(ac!=11)return 2;
    Params p{dec(argv[1]),dec(argv[2]),dec(argv[3]),dec(argv[4]),dec(argv[5]),dec(argv[6]),hull(dec(argv[7]),dec(argv[8]))};
    if(!(p.d.l>=.18&&p.d.h<=.46&&p.v.l>.01&&p.v.h<p.b.l&&p.b.h<1&&p.u.l>.01&&p.u.h<p.b.l
        &&p.u.h<p.d.l+.0109&&p.B.l>2&&p.B.h<4.1&&p.sf.l>=-1e-13&&p.sf.h<.05&&p.rise.l>.54&&p.rise.h<.8))return 3;
    p.sf=positive(p.sf);
    try{auto r=solve(p,std::stoi(argv[9]),std::stoi(argv[10]));
    std::cout<<std::setprecision(17)<<"{\"sign\":"<<r.sign<<",\"lower_ray_Robin\":"<<r.dlo
       <<",\"upper_ray_Robin\":"<<r.dhi<<",\"ball_radius_upper\":"<<r.rad<<",\"curvature_upper\":"<<r.curv
       <<",\"T\":["<<r.tlo<<","<<r.thi<<"],\"seam_radius\":["<<r.endLo<<","<<r.endHi
       <<"],\"smallest_dot_lower\":"<<r.sinwidth<<"}\n";}
    catch(const std::exception&e){std::cout<<"{\"unresolved\":\""<<e.what()<<"\"}\n";}
}
'''


def pi_check():
    def arctan_inv(d):
        x=Fraction(1,d); s=0
        for k in range(40): s+=(-1)**k*x**(2*k+1)/(2*k+1)
        return s,s+x**81/81
    a,b=arctan_inv(5); c,d=arctan_inv(239)
    low=8*a-2*d; high=8*b-2*c
    p=float.fromhex('0x1.921fb54442d18p+0')
    return Fraction.from_float(math.nextafter(p,-math.inf))<low<high<Fraction.from_float(math.nextafter(p,math.inf))


def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--two-summary',required=True)
    ap.add_argument('--output',default='r938_certified_prufer_mode.json')
    ap.add_argument('--maximum-grid',type=int,default=16384); args=ap.parse_args(); now=time.perf_counter_ns()
    raw=Path(args.two_summary).read_bytes(); sha=hashlib.sha256(raw).hexdigest()
    if sha!='f20a8571d5fb75471fa9ac2d119ba283a2f1c629bca95a58623d5f508e0b92a0': raise ValueError('wrong actual three-root receipt')
    if not pi_check(): raise ArithmeticError('rational pi enclosure verification')
    got=json.loads(raw,parse_float=Decimal)
    p=next(x for x in got['new_roots'] if x.get('condition')=='cubic' and x.get('status','').startswith('verified')
           and x['parameters'][0]==Decimal('.44'))
    row=list(map(str,p['parameters'])); center=p['beta']
    out=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),input_sha256=sha,
             material=row,decimal_bracket_center=str(center),pi_enclosure_rational=True,levels=[],verified=False,
             theorem='a common continuum k2 root with nonresonant k4 has a complete spatial quadratic jet; no cubic root certified')
    def save():
        target=Path(args.output); tmp=target.with_suffix('.tmp'); tmp.write_text(json.dumps(out,indent=2)+'\n'); tmp.replace(target)
    save()
    with tempfile.TemporaryDirectory() as d:
        folder=Path(d); cpp=folder/'worker.cpp'; exe=folder/'worker'; cpp.write_text(WORKER)
        subprocess.run(['g++','-std=c++17','-O2','-fno-fast-math','-ffp-contract=off',str(cpp),'-o',str(exe)],check=True)
        def run(l,r,n,k):
            ans=subprocess.run([str(exe),*row,str(l),str(r),str(n),str(k)],capture_output=True,text=True,check=True)
            return json.loads(ans.stdout)
        for n in (512,2048,8192,16384,32768):
            if n>args.maximum_grid or out['verified']: break
            for radius in map(Decimal,('.0005','.0015','.003')):
                l=center-radius; r=center+radius; low=run(l,l,n,2); high=run(r,r,n,2)
                lev=dict(N=n,beta=[str(l),str(r)],left=low,right=high); out['levels'].append(lev); save()
                if low.get('sign',0)*high.get('sign',0)!=-1: continue
                uniform=[]
                def inside(a,b,depth):
                    ev=run(a,b,n,4)
                    if ev.get('sign',0):
                        uniform.append(dict(beta=[str(a),str(b)],**ev)); return True
                    if depth<=0: return False
                    m=(a+b)/2; return inside(a,m,depth-1) and inside(m,b,depth-1)
                ok=inside(l,r,3); lev['complete_k4_partition']=ok; lev['partition']=uniform; save()
                if not ok or len({e['sign'] for e in uniform})!=1: continue
                rad=max(e['ball_radius_upper'] for e in uniform); kap=max(e['curvature_upper'] for e in uniform)
                # Compare outward bound endpoints as exact rational binary64.
                rr=Fraction.from_float(rad); cc=Fraction.from_float(kap)
                reach=(cc*Fraction(235,1000)<1 and rr*2<Fraction(235,100))
                macro=Fraction(718175,1000000)>Fraction(3,10)*2*rr
                if reach and macro:
                    out.update(verified=True,certified_bracket=[str(l),str(r)],geometry_ball_radius_upper=rad,
                             geometry_curvature_upper=kap,reach_at_least='.235',strict_material_macro_if_waist_reached=True,
                             initial_reference_D_upper=str(2*rr),continuum_k4_Robin_sign=uniform[0]['sign'])
                    break
        out['elapsed_ns']=time.perf_counter_ns()-now; save()
        print(json.dumps(dict(verified=out['verified'],bracket=out.get('certified_bracket'),levels=len(out['levels']),
                              radius=out.get('geometry_ball_radius_upper'),curvature=out.get('geometry_curvature_upper'))),flush=True)


if __name__=='__main__':
    main()
