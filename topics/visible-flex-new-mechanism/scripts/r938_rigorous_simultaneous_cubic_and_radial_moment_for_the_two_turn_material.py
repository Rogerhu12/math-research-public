#!/usr/bin/env python3
"""Simultaneous rigorous position, first, forced quadratic and cubic Robin zero.

Four unknowns are b,v,T,c4/64. The four exact residuals are p(d)-sin(d),
R2, R4/64 and (R32-R32_disk)/4096. CAPD encloses every derivative on a
rectangle, propagating a *single* C1 doubleton across eight analytic pieces.
The Krawczyk map is computed using exact rational arithmetic on outward
enclosures. Its inclusion proves a common continuum material. A separate
Pruefer pass covers nonresonant 4/6/8 and geometry on its whole rectangle.
"""
import argparse
from decimal import Decimal, localcontext
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import shlex
import subprocess
import tempfile
import time
import numpy as np
import r938_verified_prufer_enclosure_for_the_thick_two_turn_waist_mode as prufer

PIN='37057e5899bccaa6cd5701057b7e6ea5e232ef8b'
FIN='396a558473573b3a6d1503b5504311c0e6f9554d433392457caea367a1abc14b'
CPP=r'''#include "capd/capdlib.h"
#include "capd/mpcapdlib.h"
#include <array>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>

using namespace capd;
using capd::autodiff::Node;
using I=MpInterval;
using V=MpIVector;
using M=MpIMatrix;
constexpr int dim=10;
int segment=0;
Node squareN(const Node& x){return x*x;}
Node fourth(const Node& x){return squareN(squareN(x));}
void phase(Node time,Node y[],int,Node f[],int,Node c[],int){
  const Node t=time-segment,one(1.),zero(0.);
  const Node b=y[0],v=y[1],T=y[2],p=y[3],a=y[4],F=y[5];
  const Node B=64*y[6],G=64*y[7],C=y[8],J=y[9];
  const Node P2=c[0],rise=c[1],fall=c[2],d=c[3],eps=c[4],u=c[5];
  const Node rate=c[6],dc=c[7],first=c[8],second=c[9],third=c[10],cone=c[11];
  Node ang,minusq,w;
  if(segment==0){
    w=T*rise; ang=P2-(P2-v)*rate*rise*t*t*t/3;
    minusq=(P2-v)*rate*rise*t*t;
  }else if(segment==1){
    Node q=one-rise-fall;
    w=T*q;ang=P2-(P2-v)*rate*(rise/3+q*t);minusq=(P2-v)*rate*q;
  }else if(segment==2){
    Node z=one-t;w=T*fall; ang=v+(P2-v)*rate*fall*z*z/2;minusq=(P2-v)*rate*fall*z;
  }else if(segment<=5){
    Node lo=(segment==3?v:(segment==4?b:u)),hi=(segment==3?b:(segment==4?u:dc));
    Node z=2*t-1,z8=fourth(squareN(z));
    Node g=1.125*(t-(z*z8+1)/18),dg=1.125*(1-z8);
    w=(segment==3?(b-v)*1.125/first:(segment==4?(b-u)*1.125/second:(dc-u)*1.125/third));
    ang=lo+(hi-lo)*g;minusq=(lo-hi)*dg;
  }else if(segment==6){
    w=cone;ang=dc;minusq=zero;
  }else{
    Node z=one-t;w=eps;ang=d+eps*(z-z*z*z+fourth(z)/2);minusq=eps*t*t*(3-2*t);
  }
  const Node sy=sin(ang),h=-cos(ang),n=minusq/w,l0=sy/p,U=sy/(p*p),V0=p*n/(sy*sy);
  const Node l=a/(p*sy),m=F/(2*p*p),nn=-n*l/l0;
  const Node l20=(squareN(h*l+m)-squareN(h*l-m)/3)/(8*l0);
  const Node n20=(-n*l20+(m*m-l*nn)/2)/l0;
  const Node E4=(-m*m-l*nn)/(2*l0),l4=B/(p*sy),m4=G/(4*p*p),n4=-n*l4/l0+E4;
  const Node E=(m*m4-l*(n20+n4/2)-nn*(l20+l4/2))/l0;
  f[0]=zero;f[1]=zero;f[2]=zero;f[3]=w*h;
  f[4]=w*U*F;f[5]=4*w*V0*a;
  f[6]=w*(U*y[7]+sy*h*E4/64); f[7]=16*w*(V0*y[6]-p*E4/64);
  f[8]=w*(U*J+sy*h*E/4096); f[9]=4*w*(V0*C-p*E/4096);
}
void boundary(Node,Node y[],int,Node f[],int,Node c[],int){
  Node a=y[4],b=64*y[6],r=c[0],z=r*r,z2=z*z,z3=z*z2;
  Node c0=(a*b/8-a*a*a/32)/z3,c1=-a*a*a/(48*z3);
  Node disk=8*z2*(3*c0/6+(4*c0+3*c1)*z/8+(c0+4*c1)*z2/10+c1*z3/12);
  f[0]=y[3]-c[1];f[1]=y[5]+2*a;f[2]=y[7]+4*y[6];f[3]=y[9]+2*y[8]-disk/4096;
}
void output(const I& a){
  // Every binary64 boundary is rounded once farther out, independent of the
  // configured MPFR-to-double rounding direction.
  double l=std::nextafter(toDouble(a.leftBound()),-std::numeric_limits<double>::infinity());
  double r=std::nextafter(toDouble(a.rightBound()),std::numeric_limits<double>::infinity());
  if(!std::isfinite(l)||!std::isfinite(r))throw std::runtime_error("nonfinite enclosure");
  std::cout<<"[\""<<std::hexfloat<<l<<"\",\""<<r<<"\"]";
}
int main(int argc,char** argv){
  try{
    if(argc!=11)throw std::runtime_error("worker needs precision, order, and four endpoint pairs");
    MpFloat::setDefaultPrecision(std::stoi(argv[1]));int order=std::stoi(argv[2]);
    I params[12]; params[0]=I(MpFloat::pi(MpFloat::RoundDown),MpFloat::pi(MpFloat::RoundUp))/I(2);params[1]=I(58)/I(100); params[2]=I(7)/I(100);
    params[3]=I(44)/I(100);params[4]=I(22)/I(1000);params[5]=I(19)/I(100);
    params[6]=I(1)/(I(1)-I(2)*params[1]/I(3)-params[2]/I(2));params[7]=params[3]+params[4]/I(2);
    params[8]=I(385)/I(100);params[9]=I(39)/I(10);params[10]=I(37)/I(10);params[11]=I(23)/I(1000);
    int columns[]={0,1,2,6};V initial(dim);
    for(int i=0;i<dim;i++)initial[i]=I(0);
    initial[3]=I(1);initial[4]=I(1);
    for(int j=0;j<4;j++) initial[columns[j]]=I(MpFloat(argv[3+2*j],MpFloat::RoundDown),MpFloat(argv[4+2*j],MpFloat::RoundUp));
    MpC1Rect2Set state(initial);
    for(segment=0;segment<8;segment++){
      MpIMap rhs(phase,dim,dim,12);
      for(int j=0;j<12;j++)rhs.setParameter(j,params[j]);
      MpIOdeSolver flow(rhs,order);flow.setMaxStep(I(.0625));flow.setAbsoluteTolerance(1e-25);flow.setRelativeTolerance(1e-25);
      MpITimeMap tm(flow); tm(I(segment+1),state);
      std::cerr<<"completed true physical segment "<<segment+1<<std::endl;
    }
    V end=static_cast<V>(state);M jac=static_cast<M>(state);
    MpIMap out(boundary,dim,4,2);out.setParameter(0,sin(params[3]/I(2))/cos(params[3]/I(2)));
    out.setParameter(1,sin(params[3]));M df(4,dim);V f=out(end,df);M total=df*jac;
    std::cout<<"{\"residual\":[";
    for(int i=0;i<4;i++){if(i)std::cout<<',';output(f[i]);}
    std::cout<<"],\"jacobian\":[";
    for(int i=0;i<4;i++){if(i)std::cout<<',';std::cout<<'[';
      for(int j=0;j<4;j++){if(j)std::cout<<',';output(total(i+1,columns[j]+1));}std::cout<<']';}
    std::cout<<"]}\n";
  }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}'''


def seed_T(b,v):
    d=.44; u=.19; dc=.451; rise=.58; fall=.07; C=1/(1-2*rise/3-fall/2)
    x,w=np.polynomial.legendre.leggauss(64); x=(x+1)/2; w=w/2; q=1-x
    mu=0.
    for length,beta in ((rise,np.pi/2-(np.pi/2-v)*C*rise*x**3/3),
         (1-rise-fall,np.pi/2-(np.pi/2-v)*C*(rise/3+(1-rise-fall)*x)),
         (fall,v+(np.pi/2-v)*C*fall*q*q/2)):
        mu+=length*(np.cos(beta)@w)
    g=1.125*(x-((2*x-1)**9+1)/18)
    cost=np.sin(d)+.023*np.cos(dc)+.022*(np.cos(d+.022*(q-q**3+q**4/2))@w)
    for a,e,k in ((v,b,3.85),(b,u,3.9),(u,dc,3.7)):
        cost+=abs(e-a)*1.125/k*(np.cos(a+(e-a)*g)@w)
    return (1-cost)/mu


def bound(x): return tuple(Q.from_float(float.fromhex(z)) for z in x)
def plus(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[1],-a[0]
def times(a,x): return (a[0]*x,a[1]*x) if x>=0 else (a[1]*x,a[0]*x)
def mid(a): return (a[0]+a[1])/2
def magnitude(a): return max(abs(a[0]),abs(a[1]))
def dec(x):
    with localcontext() as ct:
        ct.prec=70
        return Decimal(x.numerator)/Decimal(x.denominator)


def krawczyk(at,domain,radii):
    f=list(map(bound,at['residual']))
    jac=[[bound(x) for x in row] for row in domain['jacobian']]
    A=[[float(mid(bound(x))) for x in row] for row in at['jacobian']]
    pre=[[Q.from_float(float(v)) for v in row] for row in np.linalg.inv(A)]
    dr=[Q(v) for v in radii]; images=[]; ratios=[]; displacements=[]
    for i,row in enumerate(pre):
        center=(Q(0),Q(0))
        for a,b in zip(row,f): center=plus(center,times(b,-a))
        displacements.append(dec(mid(center))); h=Q(0)
        for j in range(4):
            x=(Q(int(i==j)),Q(int(i==j)))
            for k in range(4): x=plus(x,times(jac[k][j],-row[k]))
            h+=magnitude(x)*dr[j]
        images.append([str(center[0]-h),str(center[1]+h)])
        ratios.append(magnitude((center[0]-h,center[1]+h))/dr[i])
    # Strictly send the four-box into itself. Gershgorin row sums of
    # Id-P*DF below one then also imply P is nonsingular.
    return dict(strict=all(v<1 for v in ratios),
                exact_image_relative_to_center=images,ratio_upper_decimal=[str(dec(v)) for v in ratios],
                preconditioner=[[str(q) for q in row] for row in pre]),displacements


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--finite-summary',required=True); ap.add_argument('--capd-config',required=True)
    ap.add_argument('--capd-root',required=True)
    ap.add_argument('--bits',type=int,default=112); ap.add_argument('--order',type=int,default=22)
    ap.add_argument('--output',default='r938_capd_cubic_certification.json')
    args=ap.parse_args(); clock=time.perf_counter_ns()
    path=Path(args.output); path.parent.mkdir(parents=True,exist_ok=True)
    raw=Path(args.finite_summary).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=FIN: raise ValueError('wrong actual frozen cubic entry receipt')
    ar=json.loads(raw); q=next(z for z in ar['entry_trials'] if z.get('accepted'))
    row=q['rows'][0]; b=row[1];v=q['beta'][0]
    if row[:1]+row[2:]!=[.44,.19,3.85,0.,.58] or q['labels']!=['two','two']:
        raise ValueError('not the physical two-negative d=.44 entry')
    center=list(map(lambda x:Decimal(str(x)),[b,v,seed_T(b,v),q['centre_coefficients'][0]/64]))
    out=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),finite_input=FIN,
        capd_commit=PIN,initial_material=row,variable_names=['peak','first_valley','positive_length','waist4_div_64'],
        first_seed=list(map(str,center)),bits=args.bits,order=args.order,validated_common_zero=False,
        validated_complete_cubic=False,validated_complete_quartic=False,centers=[],boxes=[],geometry=[])
    def save():
        temp=path.with_suffix('.tmp'); temp.write_text(json.dumps(out,indent=2)+'\n'); temp.replace(path)
    save()
    got=subprocess.check_output(['git','-C',args.capd_root,'rev-parse','HEAD'],text=True).strip()
    if got!=PIN: raise ValueError('CAPD source revision differs')
    flags=shlex.split(subprocess.check_output([args.capd_config,'--cflags','--libs'],text=True))
    if not prufer.pi_check(): raise ArithmeticError('elementary rational Pi check')
    if not any('__HAVE_MPFR__' in f for f in flags): raise ValueError('multiprecision CAPD build required')
    with tempfile.TemporaryDirectory() as temp:
        root=Path(temp); cpp=root/'worker.cpp'; exe=root/'worker';cpp.write_text(CPP)
        subprocess.run(['g++','-std=c++17','-O2','-fno-fast-math','-ffp-contract=off',str(cpp),*flags,'-lmpfr','-lgmp','-o',str(exe)],check=True)
        def run(lo,hi):
            cmd=[str(exe),str(args.bits),str(args.order),*[str(z) for pair in zip(lo,hi) for z in pair]]
            res=subprocess.run(cmd,capture_output=True,text=True)
            if res.returncode: raise ArithmeticError(res.stderr[-2400:])
            return json.loads(res.stdout)
        # Distinct physical variables have very different sensitivities. Each
        # row of the final inclusion is certified; these radii are only seeds.
        radii0=[Decimal(x) for x in ('2e-10','8e-11','3e-10','1e-7')]
        with localcontext() as ctx:
            ctx.prec=65
            try:
                for it in range(3):
                    at=run(center,center);rec=dict(center=list(map(str,center)),**at);out['centers'].append(rec);save()
                    test,step=krawczyk(at,at,radii0);rec['midpoint_update']=list(map(str,step));save()
                    if max(abs(c/r) for c,r in zip(step,radii0))<Decimal('.00001'): break
                    if it<2: center=[a+b for a,b in zip(center,step)]
                for factor in map(Decimal,('1','.01','.0001')):
                    radii=[q*factor for q in radii0];lo=[c-r for c,r in zip(center,radii)];hi=[c+r for c,r in zip(center,radii)]
                    try: box=run(lo,hi)
                    except ArithmeticError as er:
                        out['boxes'].append(dict(lo=list(map(str,lo)),hi=list(map(str,hi)),unresolved=str(er)));save();continue
                    test,_=krawczyk(at,box,radii);out['boxes'].append(dict(lo=list(map(str,lo)),hi=list(map(str,hi)),**box,**test))
                    out['validated_common_zero']=test['strict'];save()
                    print(json.dumps(dict(strict=test['strict'],ratios=test['ratio_upper_decimal'])),flush=True)
                    if test['strict']: break
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as er:
                out['worker_failure']=str(er)
        if out['validated_common_zero']:
            # The old direction worker now ranges BOTH material angles. No
            # sign or geometry claimed for a lone computed decimal centre.
            patched=prufer.WORKER.replace('if(ac!=11)return 2;','if(ac!=12)return 2;').replace(
                    'dec(argv[1]),dec(argv[2]),dec(argv[3])','dec(argv[1]),hull(dec(argv[2]),dec(argv[11])),dec(argv[3])')
            if 'hull(dec(argv[2]),dec(argv[11]))' not in patched: raise ValueError('wrong verified direction-worker source')
            old=root/'directions.cpp';dire=root/'directions';old.write_text(patched)
            subprocess.run(['g++','-std=c++17','-O2','-fno-fast-math','-ffp-contract=off',str(old),'-o',str(dire)],check=True)
            good={}
            for k in (4,6,8):
                for n in (2048,8192,32768):
                    cmd=[str(dire),'.44',str(lo[0]),'.19','3.85','0','.58',str(lo[1]),str(hi[1]),str(n),str(k),str(hi[0])]
                    z=json.loads(subprocess.check_output(cmd,text=True))
                    out['geometry'].append(dict(k=k,N=n,**z));save()
                    if z.get('sign'):
                        rr=Q.from_float(z['ball_radius_upper']);cc=Q.from_float(z['curvature_upper'])
                        good[k]=(Q(235,1000)*cc<1 and 2*rr<Q(235,100) and Q(718175,1000000)>Q(3,10)*2*rr)
                        break
            out['validated_complete_cubic']=good.get(4,False) and good.get(6,False)
            out['validated_complete_quartic']=out['validated_complete_cubic'] and good.get(8,False)
    out['elapsed_ns']=time.perf_counter_ns()-clock;save()
    print(json.dumps({k:out[k] for k in ('validated_common_zero','validated_complete_cubic','validated_complete_quartic','elapsed_ns')}),flush=True)


if __name__=='__main__':
    main()
