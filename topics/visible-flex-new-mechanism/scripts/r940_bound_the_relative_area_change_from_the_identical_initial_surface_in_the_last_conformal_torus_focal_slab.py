"""Bound the first-slab area relative to the identical initial surface with exact cancellation at zero blend."""
from fractions import Fraction as F
from pathlib import Path
import subprocess
import numpy as np
from flint import arb
from complete_static_harmonic_torus_reach import strings
from conformal_weighted_area import b_slab
from endpoint_conformal_proof import DEN
NSEG=256
CPP=r'''
struct Gauge {int id;I h;V b,db;I sum_lo,sum_hi;};
vector<Gauge> gs;V b0;
V position_hull(const P&q){V h=q[0][0];for(auto &row:q)for(auto &v:row)cover(h,v);return h;}
void accumulate(const P&X,const P&DX,int depth){
    if(depth<6){
        P a,b,c,d;divideP(X,a,b,depth%2);divideP(DX,c,d,depth%2);
        accumulate(a,c,depth+1);accumulate(b,d,depth+1);return;
    }
    auto z=jets(X),d=jets(DX);V x0=position_hull(X),dx=position_hull(DX);
    V j=cross3(z[0],z[1]),k=addv(cross3(z[0],d[1]),cross3(d[0],z[1])),l=cross3(d[0],d[1]);
    I a0=root(length_sq(j));if(a0.l<=0)throw runtime_error("area rank in subcell");
    V norm=scalev(I(1)/a0,j);
    I s1=dot3(norm,k),s2=dot3(norm,l),x2=length_sq(x0),xx=dot3(x0,dx),dd=length_sq(dx);
    I wt0=1-2*dot3(b0,x0)+length_sq(b0)*x2;
    if(wt0.l<=0)throw runtime_error("initial conformal denominator");
    for(auto &g:gs){
        I h=g.h,h2=sq(h);I bb=length_sq(g.b);
        I dw=-2*(dot3(g.db,x0)+h*dot3(g.b,dx))+dot3(addv(g.b,b0),g.db)*x2
               +bb*(2*h*xx+h2*dd);
        I w=wt0+dw;if(w.l<=0)throw runtime_error("variable conformal denominator");
        I den=sq(w);I corr=-(a0*dw)*(2*wt0+dw)/(den*sq(wt0));
        I support=(h*s1+h2*s2)/den+corr;
        V dj=addv(scalev(h,k),scalev(h2,l));
        I extra=length_sq(dj)/(2*a0*den);
        g.sum_lo=g.sum_lo+I(support.l);g.sum_hi=g.sum_hi+I(support.h)+I(extra.h);
    }
}
int main(){
    setup();is_chart=false;ifstream f("correl-gauges.txt");long long z;
    for(auto &v:b0){if(!(f>>z))throw runtime_error("zero parameter");v=I(ldexp(double(z),-45));}
    int i;while(f>>i){
        Gauge g{};g.id=i;g.h=I(double(i)/256.,double(i+1)/256.);long long lo[3],hi[3];
        for(auto &v:lo)f>>v;for(auto &v:hi)f>>v;
        for(int j=0;j<3;j++){g.b[j]=I(ldexp(double(lo[j]),-45),ldexp(double(hi[j]),-45));g.db[j]=g.b[j]-b0[j];}
        gs.push_back(g);
    }
    auto X=loadphase(0),Y=loadphase(1);
    for(int i=0;i<n*m;i++){
        P d;for(int k=0;k<6;k++)for(int l=0;l<6;l++)d[k][l]=subv(Y[i][k][l],X[i][k][l]);
        accumulate(X[i],d,0);
    }
    ofstream o("world/correlated-area-differences-on-the-actual-first-slab.txt");o<<setprecision(17);
    for(auto &g:gs)o<<g.id<<" "<<g.sum_lo.l<<" "<<g.sum_hi.h<<"\n";
}
'''
def cube_times(tab):
    lo=np.zeros(len(tab));hi=np.ones(len(tab))
    for lev,code,single in ((tab[:,2],tab[:,3],False),(tab[:,4],tab[:,5],True),(tab[:,6],tab[:,7],False)):
        for k in range(int(max(lev))):
            valid=lev>k
            digit=(code>>np.maximum((lev-k-1)*(1 if single else 3),0))&(1 if single else 7)
            if not single:valid=valid&(digit//2==2)
            mid=.5*(lo+hi)
            side=digit%2==1
            lo=np.where(valid&side,mid,lo);hi=np.where(valid&~side,mid,hi)
    return lo,hi

def root_time(ts,z):
    if z in (0,1):u=F(z);return [u,u]
    l,h=F(0),F(1)
    for i in range(64):
        u=(l+h)/2
        if u*u*(3-2*u)<z:l=u
        else:h=u
    return [l,h]

def relative_area(K,ts,maps,proof,mask,cap,o):
    delta=F(float(ts[1]))-F(float(ts[0]));start=F(float(ts[0]))
    attr=maps['centers'][0];den=int(maps['denominator'])
    seed=[int(x)*2**45//den for x in attr]
    if any(q*den!=int(x)*2**45 for q,x in zip(seed,attr)):raise ArithmeticError('exact starting parameter')
    gauges={};lines=[' '.join(map(str,seed))]
    for i in mask:
        lo=start+delta*root_time(ts,F(int(i),NSEG))[0]
        hi=start+delta*root_time(ts,F(int(i)+1,NSEG))[1]
        a=max(float(ts[0]),np.nextafter(float(lo),-np.inf));e=min(float(ts[-1]),np.nextafter(float(hi),np.inf))
        bl,bh,_=b_slab(a,e,maps['knots'],maps['centers'],den)
        gauges[int(i)]=[int(x) for x in np.r_[bl,bh]]
        lines.append(' '.join(map(str,[i,*bl,*bh])))
    Path('correl-gauges.txt').write_text('\n'.join(lines)+'\n')
    c=strings()[0]+CPP;Path('correl-area.cpp').write_text(c)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','correl-area.cpp','-o','correl-area'],check=True)
    bank=o/'world-time-spline-sites.bin';(K[:2].astype('<f8')/DEN).tofile(bank)
    try:subprocess.run(['./correl-area'],check=True)
    finally:bank.unlink(missing_ok=True)
    tt=np.loadtxt(o/'correlated-area-differences-on-the-actual-first-slab.txt',ndmin=2)
    if not np.array_equal(tt[:,0],mask):raise ValueError('correlated area table')
    al,au=[arb(x) for x in proof['raw_area'][0]]
    rows=[];bands=[]
    for j,vmin,vmax in tt:
        lo,up=arb(float(vmin)),arb(float(vmax));j=int(j)
        lower=(1+lo/(al if lo<0 else au)).lower();upper=(1+up/(au if up<0 else al)).upper()
        if not 0<lower<=upper:raise ArithmeticError('relative area')
        rr=(cap*upper.sqrt()/10).upper();number=int(np.ceil(float(rr)*2**42))+2
        if arb(number)/2**42<rr:raise ValueError('rational radius')
        rows.append([j,number,*gauges[j]])
        bands.append([j,float(lower.lower()),float(upper.upper())])
    return np.array(rows,dtype=np.int64),bands
