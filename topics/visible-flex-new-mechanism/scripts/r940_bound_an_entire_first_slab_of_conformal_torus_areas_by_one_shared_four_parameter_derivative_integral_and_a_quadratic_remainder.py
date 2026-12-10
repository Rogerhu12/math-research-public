"""One spatial subdivision estimates all first-slab area changes from their four true derivatives and a Taylor remainder."""
from pathlib import Path
import subprocess
import numpy as np
from flint import arb
from complete_static_harmonic_torus_reach import strings
from endpoint_conformal_proof import DEN

CPP=r'''
V origin,b_range;
I local_norm(const V& v){I w=length_sq(v);return I(0,out(0,sqrt(max(0.0,w.h))).h);}
I h_range, term[7];
V full_hull(const P&q){V b=q[0][0];for(const auto&row:q)for(const auto&x:row)cover(b,x);return b;}
void accumulate_jet(const P&X,const P&D,int depth){
    auto subdivide=[&](){P a,b,c,d;divideP(X,a,b,depth%2);divideP(D,c,d,depth%2);
        accumulate_jet(a,c,depth+1);accumulate_jet(b,d,depth+1);};
    if(depth<8){subdivide();return;}
    auto v=jets(X),e=jets(D);V x0=full_hull(X),dx=full_hull(D),x=addv(x0,scalev(h_range,dx));
    V J0=cross3(v[0],v[1]),J1=addv(cross3(v[0],e[1]),cross3(e[0],v[1])),J2=cross3(e[0],e[1]);
    V J=addv(J0,addv(scalev(h_range,J1),scalev(sq(h_range),J2)));
    I q0=length_sq(J0),qj=length_sq(J);
    if(q0.l<=0||qj.l<=0){if(depth<16){subdivide();return;}throw runtime_error("true Jacobian not separated on area subcell");}
    I a0=root(q0),aj=root(qj);
    I w0=1-2*dot3(origin,x0)+length_sq(origin)*length_sq(x0);
    I w=1-2*dot3(b_range,x)+length_sq(b_range)*length_sq(x);
    if(!(aj.l>0&&a0.l>0&&w.l>.1&&w0.l>.1))throw runtime_error("rank or pole in area-jet domain");
    I aH=dot3(J0,J1)/a0;
    I wH=-2*dot3(origin,dx)+2*length_sq(origin)*dot3(x0,dx);
    term[0]=term[0]+aH/sq(w0)-2*a0*wH/(sq(w0)*w0);
    for(int i=0;i<3;i++){
        I wi=-2*x0[i]+2*origin[i]*length_sq(x0);
        term[i+1]=term[i+1]-2*a0*wi/(sq(w0)*w0);
    }
    I dn=local_norm(dx),xn=local_norm(x),bn=local_norm(b_range);
    I ah=local_norm(addv(J1,scalev(2*h_range,J2)));
    I ahh=2*local_norm(J2)+sq(ah)/I(aj.l);
    I wh=2*(bn+sq(bn)*xn)*dn,wk=2*(xn+bn*sq(xn));
    I w2=I(1)/sq(I(w.l)),w3=w2/I(w.l),w4=w3/I(w.l);
    I A=I(aj.h);
    I hh=ahh*w2+4*ah*wh*w3+4*A*sq(bn)*sq(dn)*w3+6*A*sq(wh)*w4;
    I hk=4*ah*wk*w3+2*A*(4*dn+8*bn*xn*dn)*w3+12*A*wh*wk*w4;
    I kk=4*A*sq(xn)*w3+6*A*sq(wk)*w4;
    term[4]=term[4]+hh;term[5]=term[5]+hk;term[6]=term[6]+kk;
}
int main(){
    setup();is_chart=false;ifstream f("area-jet-parameter-box.txt");
    long long h,z[9];if(!(f>>h))throw runtime_error("missing area-jet parameters");
    for(auto&v:z)if(!(f>>v))throw runtime_error("area-jet conformal parameter");
    h_range=I(0,ldexp(double(h),-32));
    for(int j=0;j<3;j++){origin[j]=I(ldexp(double(z[j]),-45));b_range[j]=I(ldexp(double(z[3+j]),-45),ldexp(double(z[6+j]),-45));}
    for(auto&c:term)c=I(0);
    auto X=loadphase(0),Y=loadphase(1);
    for(int j=0;j<n*m;j++){
        P d;for(int k=0;k<6;k++)for(int l=0;l<6;l++)d[k][l]=subv(Y[j][k][l],X[j][k][l]);
        accumulate_jet(X[j],d,0);
    }
    ofstream out("world/true-initial-area-jet-and-hessian-enclosures.txt");
    out<<setprecision(17);for(auto&c:term)out<<c.l<<" "<<c.h<<"\n";
}
'''

def area_jet(K,maps,boxes,hmax,out):
    seed=[int(x)*2**45//int(maps['denominator']) for x in maps['centers'][0]]
    if any(v*int(maps['denominator'])!=int(x)*2**45 for v,x in zip(seed,maps['centers'][0])):raise ArithmeticError('initial parameter scaling')
    lo=np.minimum(np.asarray(seed),np.min(boxes[:,:3],axis=0));hi=np.maximum(np.asarray(seed),np.max(boxes[:,3:],axis=0))
    h=int(np.ceil(np.nextafter(float(hmax),np.inf)*2**32))
    Path('area-jet-parameter-box.txt').write_text(' '.join(map(str,[h,*seed,*lo,*hi]))+'\n')
    Path('area-jet.cpp').write_text(strings()[0]+CPP)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','area-jet.cpp','-o','area-jet'],check=True)
    bank=out/'world-time-spline-sites.bin';(K[:2].astype('<f8')/DEN).tofile(bank)
    try:subprocess.run(['./area-jet'],check=True)
    finally:bank.unlink(missing_ok=True)
    v=np.loadtxt(out/'true-initial-area-jet-and-hessian-enclosures.txt',ndmin=2)
    if v.shape!=(7,2) or not np.isfinite(v).all():raise ArithmeticError('incomplete spatial derivative integration')
    coeff=[arb(float(np.nextafter(a,-np.inf))).union(arb(float(np.nextafter(b,np.inf)))) for a,b in v]
    return [arb(i)/2**45 for i in seed],coeff

def fraction(derivatives,origin,h,b,A):
    db=[x-y for x,y in zip(b,origin)]
    k=sum(x*x for x in [max(abs(q.lower()),abs(q.upper())) for q in db]).sqrt().upper()
    first=derivatives[0]*h+sum(s*q for s,q in zip(derivatives[1:4],db))
    a,b,c=[v.upper() for v in derivatives[4:]]
    lim=(a*h.upper()**2+b*h.upper()*k+c*k*k)/2
    return 1+(first+arb(0,lim.upper()))/A
