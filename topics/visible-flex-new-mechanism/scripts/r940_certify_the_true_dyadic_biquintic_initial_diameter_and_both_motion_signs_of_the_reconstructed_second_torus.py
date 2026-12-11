"""Directed diameter and two endpoint witnesses for a dyadic biquintic torus."""
from fractions import Fraction as F
from pathlib import Path
import subprocess
import numpy as np
from scipy.spatial import ConvexHull,distance
from scipy.optimize import minimize
from flint import arb
import spline,marks
from geometry import Basis
from signed_directed_quaternion_support import quadratic

DEN=2**28
SH=(97,101)
CPP=r'''
int main(int argc,char**argv){
    if(argc!=4)return 9;setup();is_chart=false;auto it=loadphase(0);
    leaf.reserve(it.size()*36);
    for(auto &p:it)for(auto &row:p)for(auto &v:row)leaf.push_back({v});
    build(0,leaf.size());long long lo=0,hi=stoll(argv[1]),unit=stoll(argv[2]);
    auto fits=[&](long long v){I c=I(double(v))/I(double(unit));return accept(0,0,sq(c).l);};
    if(!fits(hi))return 7;
    while(hi-lo>1){long long m=(hi+lo)/2;if(fits(m))hi=m;else lo=m;}
    ofstream out(argv[3]);out<<hi<<" "<<unit<<"\n";return 0;
}
'''


def prepare():
    s=spline.CPP.replace('constexpr int n=81,m=73;','constexpr int n=%d,m=%d;'%SH)
    s=s.replace('int main(int argc,char**argv){','int earlier_spline_main(int argc,char**argv){')
    Path('dyadic_new_torus_diameter.cpp').write_text(s+CPP)
    subprocess.run(['g++','-std=c++17','-O3','-ffp-contract=off','-fno-fast-math','dyadic_new_torus_diameter.cpp','-o','dyadic_new_torus_diameter'],check=True)


def aq(v):
    v=F(v);return arb(v.numerator)/v.denominator


def diameter(K):
    tmp=Path('world/world-time-spline-sites.bin')
    (K.astype('<f8')/DEN).tofile(tmp)
    a=K.astype(np.int64).reshape(-1,3);width=a.max(0)-a.min(0)
    cap=(int(width.sum())+1)*10**8//DEN+4
    try:subprocess.run(['./dyadic_new_torus_diameter',str(cap),str(10**8),'initial_control_hull_cap.txt'],check=True)
    finally:tmp.unlink(missing_ok=True)
    n,d=map(int,Path('initial_control_hull_cap.txt').read_text().split())
    return F(n,d)


def endpoints(K0,K1,q,records,D):
    marks.N,marks.M=SH
    def at(K,z):
        xx=[F(float(a)) for a in z]
        return [aq(y/F(DEN)) for y in marks.exact_at(K,xx)]
    signs=[]
    for sg,rec in zip((1,-1),records):
        ix=rec['labels'];x=[at(K0,q[i]) for i in ix];y=[at(K1,q[i]) for i in ix]
        a,b,c=quadratic(x,y,dict(labels=list(range(len(ix))),sign=sg,weights=rec['weights']))
        val=a+b-2*c;signs.append((val.sqrt()/aq(D)).lower() if val>0 else arb(0))
    z=np.stack(np.meshgrid((np.arange(61)+.31)/61,(np.arange(67)+.31)/67,indexing='ij'),axis=-1).reshape(-1,2)
    p=Basis(z,*SH,0).jets(K1.astype(float)/DEN)[:,0]
    ix=ConvexHull(p).vertices;d=distance.cdist(p[ix],p[ix]);ii,jj=ix[list(np.unravel_index(d.argmax(),d.shape))]
    x,y=at(K1,z[ii]),at(K1,z[jj]);L=sum((a-b)**2 for a,b in zip(x,y)).sqrt()
    image=((L-aq(D))/2).lower()
    return dict(valid=bool(min(signs)>arb(3)/10 and image>0),D=str(aq(D)),D_rational=[D.numerator,D.denominator],
                signed=list(map(str,signs)),image=str(image),terminal_pair=z[[ii,jj]].tolist())


def exact_point(K,q,du=0,dv=0):
    marks.N,marks.M=SH
    z=[F(float(x)) for x in q]
    return [u/F(DEN) for u in marks.exact_at(K,z,du,dv)]


def diameter_lower(K):
    # Choose two material positions numerically, then price only these two rational labels exactly.
    q=np.stack(np.meshgrid((np.arange(109)+.271)/109,(np.arange(113)+.447)/113,indexing='ij'),axis=-1).reshape(-1,2)
    C=K.astype(float)/DEN;p=Basis(q,*SH,0).jets(C)[:,0];j=ConvexHull(p).vertices
    dist=distance.cdist(p[j],p[j]);ii,jj=j[list(np.unravel_index(dist.argmax(),dist.shape))]
    def cost(z):
        w=Basis(z.reshape(2,2)%1.,*SH,1).jets(C);v=w[0,0]-w[1,0]
        return -v@v,2*np.r_[-(w[0,1:3]@v),w[1,1:3]@v]
    z=minimize(cost,q[[ii,jj]].ravel(),jac=True,method='BFGS',options=dict(gtol=1e-11,maxiter=45)).x.reshape(2,2)%1.
    a,b=[exact_point(K,u) for u in z];v=sum((x-y)**2 for x,y in zip(a,b))
    from math import isqrt
    unit=10**11;m=isqrt(v.numerator*unit**2//v.denominator)
    return F(m,unit),z.tolist()


def certify_overload(Ka,Kb,time_fraction,site,vector,radius,other=None,sign=1):
    # Signed ordinary chord and focal requirements are necessary at every true point.
    def jet(q,i=0,j=0):
        a=exact_point(Ka,q,i,j);b=exact_point(Kb,q,i,j)
        return [(1-time_fraction)*x+time_fraction*y for x,y in zip(a,b)]
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    T=[jet(site,1,0),jet(site,0,1)]
    n=[T[0][(i+1)%3]*T[1][(i+2)%3]-T[0][(i+2)%3]*T[1][(i+1)%3] for i in range(3)]
    if other is None:
        v=[F(float(x)) for x in vector]
        b=[jet(site,2,0),jet(site,1,1),jet(site,0,2)]
        du=[v[0]*x+v[1]*y for x,y in zip(*T)]
        w=[v[0]**2*x+2*v[0]*v[1]*y+v[1]**2*z for x,y,z in zip(*b)]
        numerator=radius*abs(dot(n,w));den2=dot(n,n)*dot(du,du)**2
    else:
        d=[y-x for x,y in zip(jet(site),jet(other))]
        numerator=2*radius*sign*dot(n,d);den2=dot(n,n)*dot(d,d)**2
    return bool(den2>0 and numerator>0 and numerator*numerator>den2)
