"""Enclose the normal second moment and the post-affine area ratio on true time slabs."""
from fractions import Fraction as Q
import subprocess
from pathlib import Path
import numpy as np
from flint import arb
from complete_static_harmonic_torus_reach import strings
from correlated_start_area import root_time
from conformal_weighted_area import b_slab
from cover_the_complete_accepted_area_normalized_affine_quarter_torus import state,outer,signed_float
from actual_postchange_marked_energy_bounds import interpolate,matrix

CPP=r'''struct MomentGauge {V b;I m;array<array<I,3>,3> e;};MomentGauge g;
void whole(const P&a,const P&b,int depth){
    if(depth<4){
        P al,ah,bl,bh;divideP(a,al,ah,depth%2);divideP(b,bl,bh,depth%2);
        whole(al,bl,depth+1);whole(ah,bh,depth+1);return;
    }
    V x=a[0][0];for(const P*q:{&a,&b})for(auto &row:*q)for(auto v:row)cover(x,v);
    auto za=jets(a),zb=jets(b);V u=za[0],v=za[1];cover(u,zb[0]);cover(v,zb[1]);
    V j=cross3(u,v);I js=length_sq(j),xs=length_sq(x),ps=length_sq(g.b),w=I(1)-2*dot3(g.b,x)+ps*xs;
    if(w.l<=0)throw runtime_error("unbounded conformal gauge");
    I J=root(I(max(0.,js.l),js.h)),mass=J/sq(w);
    V n;if(J.l>0){
        V nr=scalev(I(1)/J,j),y=scalev(I(1)/w,subv(x,scalev(xs,g.b))),vv=subv(scalev(ps,x),g.b);
        n=subv(subv(nr,scalev(2*dot3(x,nr),g.b)),scalev(2*dot3(vv,nr),y));
        for(auto &k:n)k=I(max(-1.,k.l),min(1.,k.h));
    }else for(auto &k:n)k=I(-1,1);
    g.m=g.m+mass;for(int i=0;i<3;i++)for(int k=0;k<3;k++)g.e[i][k]=g.e[i][k]+mass*(i==k?sq(n[i]):n[i]*n[k]);
}
int main(){
    setup();is_chart=false;ifstream in("normal-moment-gauges.txt");ofstream out("world/integrated-normal-moments-of-every-needed-affine-slab.txt");
    out<<setprecision(17);int t;
    while(in>>t){
        long long l[3],h[3];for(auto &v:l)in>>v;for(auto &v:h)in>>v;if(!in)throw runtime_error("missing conformal clock");
        g=MomentGauge{};for(int i=0;i<3;i++)g.b[i]=I(ldexp(double(l[i]),-45),ldexp(double(h[i]),-45));
        auto a=loadphase(t),b=loadphase(t+1);for(int k=0;k<n*m;k++)whole(a[k],b[k],0);
        if(g.m.l<=0)throw runtime_error("area lower");out<<t;
        for(auto &row:g.e)for(auto &e:row){I k=e/g.m;out<<" "<<k.l<<" "<<k.h;}out<<"\n";
    }
}'''

def moments(K,ts,mp,ph,o,den):
    with open('normal-moment-gauges.txt','w') as f:
        for t in ph:
            a,b,_=b_slab(float(ts[t]),float(ts[t+1]),mp['knots'],mp['centers'],int(mp['denominator']))
            f.write(' '.join(map(str,[int(t),*map(int,a),*map(int,b)]))+'\n')
    Path('normal-moment.cpp').write_text(strings()[0]+CPP)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','normal-moment.cpp','-o','normal-moment'],check=True)
    bank=o/'world-time-spline-sites.bin';(K.astype('<f8')/den).tofile(bank)
    try:subprocess.run(['./normal-moment'],check=True)
    finally:bank.unlink(missing_ok=True)
    a=np.loadtxt(o/'integrated-normal-moments-of-every-needed-affine-slab.txt',ndmin=2)
    if not np.array_equal(a[:,0],ph) or a.shape[1]!=19:raise ArithmeticError('incomplete normal moments')
    res={}
    for row in a:
        M=np.empty((3,3),object)
        for k,(l,h) in enumerate(row[1:].reshape(9,2)):
            L=arb(float(l));U=arb(float(h));M.flat[k]=(L+U)/2+arb(0,((U-L)/2).upper())
        res[int(row[0])]=M
    return res


def boxes(z,ts,need,mom,radii):
    P=matrix(z);kn=z['knots'];d=16*int(z['denominator'])
    def at(t):return interpolate(t,kn,P,d)
    rows=[];scale_bounds=[]
    with open('selected-affine-clock-boxes.txt','w') as f:
        for t,indices in sorted(need.items()):
            a,b=Q(float(ts[t])),Q(float(ts[t+1]));count=256 if t==0 else 16
            for k in indices:
                k=int(k)
                l=a+(b-a)*root_time(None,Q(k,count))[0];h=a+(b-a)*root_time(None,Q(k+1,count))[1]
                if any(l<Q(float(v))<h for v in kn):raise ArithmeticError('unaccounted interior physical matrix knot')
                lo,hi=at(l),at(h);L,D,J,amin,amax,lip=state(lo,hi)
                M=D+np.eye(3,dtype=np.int64);aa,bb,cc=M[0];_,dd,ee=M[1];_,_,ff=M[2]
                co=np.array([[dd*ff-ee**2,cc*ee-bb*ff,bb*ee-cc*dd],
                    [cc*ee-bb*ff,aa*ff-cc**2,bb*cc-aa*ee],
                    [bb*ee-cc*dd,bb*cc-aa*ee,aa*dd-bb**2]],object)
                # tr(normal moment)=1, even if each entry is enclosed independently.
                shift=(co[0,0]+co[1,1]+co[2,2])/3
                delta=co-np.eye(3,dtype=object)*shift
                s2=(shift+sum((u*v for u,v in zip(mom[t].flat,delta.flat)),arb(0))).upper()
                if not s2>0:raise ArithmeticError('surface normal area moment')
                theta=min(amax.upper(),s2.sqrt().upper())
                row=radii[t,k].copy();scaled=arb(int(row[2]))*theta.sqrt()
                upper=int(np.ceil(float(scaled.upper())))+2
                if not arb(upper)>scaled:raise ArithmeticError('affine radius rounding')
                row[2]=upper;rows.append(row);scale_bounds.append([t,k,float(amax.upper()),float(theta.upper())])
                line=[str(t),str(k)]
                for A in (D,J):
                    for x in A.flat:line.extend((format(signed_float(x,False),'.17g'),format(signed_float(x,True),'.17g')))
                f.write(' '.join(line)+'\n')
    return np.array(rows,np.int64),np.asarray(scale_bounds)
