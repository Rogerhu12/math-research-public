"""Directed integrals for a closed material torus after a conformal, linear and bounded quadratic world change."""
from fractions import Fraction
from pathlib import Path
import subprocess
import numpy as np
from scipy.ndimage import spline_filter
from flint import arb
import directed_affinity_area_and_trial_lengths as comp
from exact_periods import Periods,gradient,minusdiv

ADJOINTRULE=r'''
template<class T> array<T,nm+1> evaluate(const array<Vec<T>,7>& v){
    auto x=v[4],tx=v[0],ty=v[1],wx=v[2],wy=v[3],bx=v[5],by=v[6];
    T x2=norm2(x),w(I(1)),b2(length_sq(mob));Vec<T> z,diff,position{};
    for(int i=0;i<3;i++) w=w-I(2)*mob[i]*x[i];
    w=w+b2*x2;
    for(int i=0;i<3;i++){z[i]=(x[i]-mob[i]*x2)/w;diff[i]=b2*x[i]-T(mob[i]);}
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)position[i]=position[i]+affine[i][j]*z[j];
    const int axes[6][3]={{1,0,0},{0,1,0},{0,0,1},{1,1,0},{0,1,1},{1,0,1}};
    auto transformed=[&](const Vec<T>& t){
        T xx=I(2)*scalar(x,t),dd=I(2)*scalar(diff,t);Vec<T> rr,base{};
        for(int i=0;i<3;i++)rr[i]=(t[i]-mob[i]*xx-z[i]*dd)/w;
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)base[i]=base[i]+affine[i][j]*rr[j];
        Vec<T> ans=base;
        for(int k=0;k<6;k++){
            bool used=false;for(int i=0;i<3;i++)if(field[k][i].l!=0 || field[k][i].h!=0 || field[k+6][i].l!=0 || field[k+6][i].h!=0)used=true;
            if(!used)continue;
            T s{},dv{};for(int i=0;i<3;i++)if(axes[k][i]){s=s+position[i];dv=dv+base[i];}
            auto ss=second_power(s),h=second_power(T(I(1))+ss);
            auto a=(T(I(1))-ss)*dv/h,b=I(2)*s*dv/h;
            for(int i=0;i<3;i++)ans[i]=ans[i]+field[k][i]*a+field[k+6][i]*b;
        }
        return ans;
    };
    auto u=transformed(tx),t=transformed(ty);auto normal=product(u,t);T j=positive_root(norm2(normal));
    for(int i=0;i<3;i++)normal[i]=normal[i]/j;
    auto form=[&](T a,T b){Vec<T> L;for(int i=0;i<3;i++)L[i]=a*t[i]-b*u[i];return L;};
    auto l=form(wx[0],wy[0]),m=form(wx[1],wy[1]),db=form(bx[0],by[0]),gamma=form(bx[1],by[1]);
    T ll=norm2(l),mm=norm2(m),len=positive_root(ll);auto star=product(normal,gamma);
    Vec<T> residual;for(int i=0;i<3;i++)residual[i]=j*l[i]/len-db[i]-star[i];
    return {j,len,positive_root(mm),ll/j,scalar(l,m)/j,mm/j,scalar(db,l)/j,norm2(residual)/j,len/j};
}
array<Net,7> nets(const P& x,const P& u,const P& y){
    Net a(x),b(u),c(y);return {a.derivative(0),a.derivative(1),b.derivative(0),b.derivative(1),a,c.derivative(0),c.derivative(1)};
}
'''


def build(shape):
    start=comp.MEASURES
    start=start[:start.index('template<class T> array<T,nm> evaluate(')]+ADJOINTRULE+start[start.index('Measures node_integral('):]
    changes=[
        ('constexpr int nm=6;','constexpr int nm=8; double minimum_norm=INFINITY; array<array<I,3>,12> field; array<I,2> periods;'),
        ('array<Net,5>','array<Net,7>'),('array<Values,5>','array<Values,7>'),('array<V,5>','array<V,7>'),
        ('array<JetVector,5>','array<JetVector,7>'),('k<5;k++','k<7;k++'),('i<5;i++','i<7;i++'),
        ('const P& u,int depth','const P& u,const P& y,int depth'),
        ('auto a=nets(x,u);','auto a=nets(x,u,y);'),
        ('double choose[2]{};','double local_floor=0;double choose[2]{};'),
        ('auto e=evaluate(v);','auto e=evaluate(v);local_floor=max(local_floor,e[nm].a[0].l);'),
        ('if(big<ldexp(4.e-9,-depth)||depth>=18){','if((big<ldexp(4.e-9,-depth)||depth>=18)&&local_floor>0){'),
        ('leaves_count++;max_depth','minimum_norm=min(minimum_norm,local_floor);leaves_count++;max_depth'),
        ('P xl,xh,ul,uh;','if(depth>=18)throw 7; P xl,xh,ul,uh,yl,yh; divideP(y,yl,yh,axis);'),
        ('cover_cell(xl,ul,depth+1)','cover_cell(xl,ul,yl,depth+1)'),('cover_cell(xh,uh,depth+1)','cover_cell(xh,uh,yh,depth+1)'),
        ('i*24*sizeof(double)','i*100*sizeof(double)'),
        ('is_chart=false;auto x=loadphase(i);is_chart=true;auto y=loadphase(i);',
         'for(auto &r:field)for(auto &w:r)w=load_bound();for(auto &w:periods)w=load_bound(); is_chart=false;auto x=loadphase(i);is_chart=true;auto y=loadphase(2*i);auto aux=loadphase(2*i+1);'),
        ('auto &s=y[a*m+b];','auto &s=y[a*m+b];auto &dual=aux[a*m+b];'),
        ('s[p][q][0]=s[p][q][0]+','dual[p][q][1]=dual[p][q][1]+periods[0]*(I(a)+I(p)/5)/I(n)+periods[1]*(I(b)+I(q)/5)/I(m); s[p][q][0]=s[p][q][0]+'),
        ('cover_cell(x[a*m+b],s,0)','cover_cell(x[a*m+b],s,dual,0)'),
        ('out<<defaultfloat<<work','out<<minimum_norm<<" "<<defaultfloat<<work'),
    ]
    for old,new in changes:
        if old not in start:raise ArithmeticError('unmatched integration source '+old)
        start=start.replace(old,new)
    initial=comp.MEASURES
    try:
        comp.MEASURES=start
        comp.build(shape)
    finally:comp.MEASURES=initial


def coefficients(samples):
    z=np.stack([spline_filter(x,order=5,mode='grid-wrap') for x in samples],axis=-1)
    return np.rint(z*2**35)/2**35


def potentials(T,basis):
    p=Periods(T);n,m=p.shape
    x=np.stack(np.meshgrid(np.arange(n)/n+.125,np.arange(m)/m,indexing='ij'),axis=-1)
    raw=p.U-x;zero=np.zeros((n,m))
    original=coefficients([raw[...,0],raw[...,1],zero])
    test=basis.jets(original)[:,1:3,0].reshape(n,m,2)+[1.,0.]
    norm=np.sqrt(np.einsum('...i,...ij,...j->...',test,p.inverse,test))
    if min(norm.ravel())<=0:raise ArithmeticError('trial has a zero on the fitting grid')
    u=test/norm[...,None]
    b=p.solve(minusdiv(np.einsum('...ij,...j->...i',p.C,u),p.k,p.l))
    residual=np.einsum('...ij,...j->...i',p.C,u-gradient(b,p.k,p.l))
    closed=np.stack((residual[...,1],-residual[...,0]),axis=-1)
    means=np.rint(closed.mean(axis=(0,1))*2**35)/2**35
    k,l=np.meshgrid(p.k.imag,p.l.imag,indexing='ij');lap=k*k+l*l;lap[0,0]=1.
    right=minusdiv(closed-means,p.k,p.l)
    h=np.fft.ifft2(np.fft.fft2(right-right.mean())/lap).real
    dual=coefficients([b,h,zero])
    return original,dual,means


def real(x):
    a=Fraction(float.fromhex(x));return arb(a.numerator)/a.denominator


def result(line):
    w=line.split()
    if len(w)!=20:raise ArithmeticError('incomplete true primal/adjoint integration')
    bounds=[]
    for a,b in zip(w[:16:2],w[1:16:2]):
        l,h=real(a),real(b);bounds.append((l+h)/2+arb(0,((h-l)/2).upper()))
    area,num,_,E,off,F,couple,res=bounds;m=real(w[16])
    det=(E*F-off**2).upper()
    d2=max(arb(0),(E*(1-1/max(arb(1),det))).upper());d=d2.sqrt().upper()
    if not m>0 or not E>d2:raise ArithmeticError('trial norm or harmonic energy not bounded below')
    rho=max(arb(0),res.upper()).sqrt().upper()
    l=max(arb(0),((num-couple-rho*d)/(area*E).sqrt()).lower())
    u=min(arb(1),((num-couple+rho*d+d2/(2*m))/(area*(E-d2)).sqrt()).upper())
    if l>u:raise ArithmeticError('reversed corrected affinity')
    return [l,u],dict(affinity=[str(l),str(u)],area=str(area),test_energy=str(E),trial_error=str(d),
       adjoint_error=str(rho),trial_norm_floor=str(m),pairing=str(couple),work=list(map(int,w[17:])))
