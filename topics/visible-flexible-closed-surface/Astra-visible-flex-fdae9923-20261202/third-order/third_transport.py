"""Third-order 3/9 harmonic Cartesian transport forced by the actual resonant two-jet."""
import argparse,sys
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import solve_ivp
from accurate_meridian import positions,tangent

@lru_cache(maxsize=2)
def prep(source,rows):
    sys.path.insert(0,str(source));import finite_twojet as F
    y=np.arange(rows+1,dtype=float)/rows;r=positions(y)[:,0];rp,zp=tangent(y).astype(float).T
    sp=F.splines(256);q=.00045;data=[sp(y,nu=i)*np.array([q]*3+[q*q]*3) for i in (0,1)]
    return y,r,rp,zp,data

def zero_profile(y,coeff):
    side=(y>=.5).astype(int);s=np.where(side==0,2*y,2*y-1);ds=2.;p=4*s*(1-s);pp=4*(1-2*s)*ds; v=np.asarray(coeff).reshape(2,2)[side]
    return [v*a[:,None] for a in (p**4,4*p**3*pp,12*p*p*pp**2-32*ds**2*p**3)]

def build(source,n,rows=4096,zero=(0.,0.,0.,0.)):
    y,r,rp,zp,data=prep(source,rows)
    def uu(v,m):
        a,b,h=v;return (-(m*a+b),a+m*b,-m*h)
    def rotate(z):return np.stack(z,axis=0)
    v1,v2=[rotate(q) for q in np.array_split(data[0].T,2)];l1,l2=np.array_split(data[1].T,2)
    u1,u2=uu(v1,3),uu(v2,6);d1,d2=uu(l1,3),uu(l2,6)
    def g(u,v):return ((1 if n==3 else -1)*(u[0]*v[0]+u[2]*v[2])+u[1]*v[1])
    R=g(u1,u2);R1=g(d1,u2)+g(u1,d2);c=-R/(2*r);cp=-R1/(2*r)-c*rp/r
    e=-(l1[0]*l2[0]+l1[2]*l2[2]+(1 if n==3 else -1)*l1[1]*l2[1])/2
    a12=l1[0]*u2[0]+l1[2]*u2[2];a21=l2[0]*u1[0]+l2[2]*u1[2];b12=l1[1]*u2[1];b21=l2[1]*u1[1]
    f=-(a12+b21+(a21+b12)*(-1 if n==3 else 1))/2
    if n==3 and any(zero):
        (u,v),(up,vp),_=map(np.transpose,zero_profile(y,zero));Radd=2*u*u1[1];R1add=2*(up*u1[1]+u*d1[1]);cadd=-Radd/(2*r)
        cp+=-R1add/(2*r)-cadd*rp/r;c+=cadd;e-=l1[0]*up+l1[2]*vp;f-=l1[1]*u+u1[0]*up+u1[2]*vp
    A=-(n*n-1)*rp/r;B=-n*n*zp/r;S=cp-rp*c/r-n*f/r
    return CubicSpline(y,np.stack((A,B,S,e,rp,zp,c),axis=1)),QFields(y,rp,zp,c,e,f,R)

class QFields:
    def __init__(self,y,rp,zp,c,e,f,R):self.y=y;self.rp=rp;self.zp=zp;self.c=c;self.e=e;self.f=f;self.R=R

def shoot(F,h0,sg,forcing,radius,tol):
    mid=.5;A,B,S,e,rp,zp,c=F(mid);A1,B1,S1,e1,rp1,zp1,c1=F(mid,nu=1)
    S*=forcing;e*=forcing;S1*=forcing;e1*=forcing
    a0=(e/rp-S)/A;ap=e/rp;app=A1*a0+A*ap+B1*h0+S1;hp=(e1-rp1*ap-rp*app)/zp1
    d=sg*radius;y0=mid+d;init=np.array([a0+d*ap+d*d*app/2,h0+d*hp]);
    def rhs(y,v):
        A,B,S,e,rp,zp,c=F(y);ap=A*v[0]+B*v[1]+forcing*S
        return (ap,(forcing*e-rp*ap)/zp)
    sol=solve_ivp(rhs,(y0,mid+.5*sg),init,method='DOP853',rtol=tol,atol=tol*1e-7,dense_output=True,max_step=1/192)
    if not sol.success:raise RuntimeError(sol.message)
    return np.array([a0,h0]),sol

def run(a):
    for n in [3,9]:
        F,Q=build(a.source,n,a.rows);data=[(shoot(F,0.,sign,1,a.radius,a.tol),shoot(F,1.,sign,0,a.radius,a.tol)) for sign in [-1,1]]
        ends=np.array([[z[0][1].y[1,-1],z[1][1].y[1,-1]] for z in data]);print('harmonic',n,'inner/outer forced, homogeneous h',ends.tolist(),flush=True)
        if n==9:
            h=-ends[1,0]/ends[1,1]; print('outer-matched middle h',h,'opposite end defect',float(ends[0,0]+h*ends[0,1]),flush=True)
        else:h=0.
        for side,(x,w) in enumerate(data):
            Y=np.arange(129)/256+(.5 if side else 0);z=x[1].sol(Y)+h*w[1].sol(Y);mid=0 if side else -1;z[:,mid]=x[0]+h*w[0]
            A,B,S,e,rp,zp,c=F(Y).T; b=(c-z[0])/n
            print('side maxima a,b,h',side,np.abs(np.vstack((z[0],b,z[1]))).max(axis=1).tolist(),'endpoint a,b,h',[float(p[-1 if side else 0]) for p in (z[0],b,z[1])],flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--rows',type=int,default=4096);p.add_argument('--radius',type=float,default=1e-5);p.add_argument('--tol',type=float,default=2e-10);run(p.parse_args())
