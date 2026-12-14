"""Separate the exact frozen-connection curvature cone on each input
two-jet. This module has no mesh or comparison-metric dependencies.
Within a sample the direction search covers the entire real circle.
The output is floating arithmetic without interval certification.

Pass NumPy arrays X,Y of shape (6,3,*shape) ordered position, u, v,
uu, uv, vv in the same scaled pair of directions. The uu, uv, vv entries use the squared
and mixed scales of the first two derivative columns. The same chart is used for X and Y.
The positive linearized first form must be strictly definite throughout.

Invoke compile_kernel() once. evaluate() returns rows in order
ratio, u, v, gamma_u, gamma_v, normal_x, normal_y, normal_z.
For each selected row the direction d=(u,v) satisfies
  2 <dX d,dY d> - |dX d|^2 = 1.
The frozen tangent coefficients gamma are (dX)^+ D^2X[d,d].
The output normal is the unit vector of D^2Y[d,d]-dY gamma.
The separating inequality for fixed X and these row data is
  R normal . (D^2Z[d,d]-dZ gamma)
      <= cap (2 <dX d,dZ d> - |dX d|^2).
If this holds for every direction and every unit normal, positive
linearized first form implies that the actual focal factor at radius R
is at most cap. If cut>0 the unselected rows have ratio below cut.
"""
import numpy as np
from pathlib import Path
import ctypes,subprocess
source=r'''
#include <cmath>
#include <algorithm>
#include <cassert>
struct V{
 double a,b,c;
 V operator+(V w)const{return {a+w.a,b+w.b,c+w.c};}
 V operator-(V w)const{return {a-w.a,b-w.b,c-w.c};}
 V operator*(double s)const{return {s*a,s*b,s*c};}
 double dot(V w)const{return a*w.a+b*w.b+c*w.c;}
 double sq()const{return dot(*this);}
};
struct J{V e,f,h[3];};
extern "C" void sharp(const J *ref,const J *now,int n,double R,double cut,double *out){
#pragma omp parallel for num_threads(4)
 for(int i=0;i<n;i++){
    J X=ref[i],Y=now[i];
    double a=X.e.sq(),b=X.e.dot(X.f),c=X.f.sq(),d=a*c-b*b;
    double l=2*Y.e.dot(X.e)-a,m=Y.e.dot(X.f)+Y.f.dot(X.e)-b,r=2*Y.f.dot(X.f)-c;
    double det=l*r-m*m;
    assert(d>0 && l>0 && det>0);
    double s[3],t[3];V Q[3];
    for(int k=0;k<3;k++){
       double u=X.e.dot(X.h[k]),v=X.f.dot(X.h[k]);
       s[k]=(u*c-b*v)/d;t[k]=(a*v-b*u)/d;
       Q[k]=(Y.h[k]-Y.e*s[k]-Y.f*t[k])*R;
    }
    double u=1/std::sqrt(l),v=-m*u/std::sqrt(det),w=std::sqrt(l/det);
    V A=Q[0]*(u*u),B=Q[0]*(u*v)+Q[1]*(u*w),C=Q[0]*(v*v)+Q[1]*(2*v*w)+Q[2]*(w*w);
    V p=(A+C)*.5,q=(A-C)*.5;
    double aa=q.sq(),ab=q.dot(B),bb=B.sq(),b0=p.dot(q),b1=p.dot(B);
    double delta=std::hypot(aa-bb,2*ab);
    double ub=p.sq()+.5*(aa+bb+delta)+2*std::hypot(b0,b1);
    double* target=out+8*i;
    target[0]=0.;
    if(ub<cut*cut)continue;
    double angle=.5*std::atan2(2*ab,aa-bb);
    double co=std::cos(angle),si=std::sin(angle);
    double U=co*b0+si*b1,W=-si*b0+co*b1;
    double x,y;
    if(U==0. && std::abs(W)<=delta){
       y=delta>0.?W/delta:0.;x=std::sqrt(std::max(0.,1.-y*y));
    }else{
       double lo=std::abs(U),hi=std::hypot(U,W);
       for(int k=0;k<65;k++){
          double h=(lo+hi)*.5,j=h+delta;
          if((U/h)*(U/h)+(W/j)*(W/j)>1)lo=h;else hi=h;
       }
       x=U/hi;y=W/(hi+delta);
       if(std::abs(x*x+y*y-1.)>1.e-8){
          y=std::clamp(y,-1.,1.);
          x=std::copysign(std::sqrt(std::max(0.,1.-y*y)),U);
       }
    }
    double arg=.5*std::atan2(si*x+co*y,co*x-si*y);
    double z=u*std::cos(arg)+v*std::sin(arg),h=w*std::sin(arg);
    double a0=z*z,a1=2*z*h,a2=h*h;
    V P=Q[0]*a0+Q[1]*a1+Q[2]*a2;
    double norm=std::sqrt(P.sq());
    if(norm<cut)continue;
    target[0]=norm;target[1]=z;target[2]=h;
    target[3]=s[0]*a0+s[1]*a1+s[2]*a2;
    target[4]=t[0]*a0+t[1]*a1+t[2]*a2;
    target[5]=P.a/norm;target[6]=P.b/norm;target[7]=P.c/norm;
 }
}
'''
def compile_kernel():
    Path('sharp.cc').write_text(source)
    subprocess.run(['g++','-std=c++17','-O3','-march=native','-fopenmp',
                    '-shared','-fPIC','sharp.cc','-o','sharp.so'],check=True)
    f=ctypes.CDLL('./sharp.so').sharp
    f.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int,ctypes.c_double,ctypes.c_double,ctypes.c_void_p]
    f.restype=None
    return f


def evaluate(sharp,X,Y,radius=.29866,cut=.990):
    assert X.shape==Y.shape and X.shape[:2]==(6,3)
    U=np.ascontiguousarray(X[1:].reshape(15,-1).T,dtype=np.float64)
    D=np.ascontiguousarray(Y[1:].reshape(15,-1).T,dtype=np.float64)
    assert np.all(np.isfinite(U)) and np.all(np.isfinite(D))
    assert radius>0 and cut>0
    out=np.zeros((len(U),8))
    sharp(U.ctypes.data,D.ctypes.data,len(D),radius,cut,out.ctypes.data)
    return out.reshape(X.shape[2:]+(8,))
def sanity(sharp,radius=.29866):
    rng=np.random.default_rng(82461)
    X=rng.normal(size=(72,5,3))
    X[:,:2]=np.eye(3)[None,:2]+.03*X[:,:2]
    Y=X+.05*rng.normal(size=X.shape)
    out=np.empty((len(X),8))
    sharp(X.ctypes.data,Y.ctypes.data,len(X),radius,0.,out.ctypes.data)
    arg=np.pi*np.arange(8192)/8192
    for P,Q,s in zip(X,Y,out):
        z=np.column_stack((np.cos(arg),np.sin(arg)))
        z=np.vstack((z,s[1:3]))
        D=np.column_stack((z[:,0]**2,2.*z[:,0]*z[:,1],z[:,1]**2))
        W=(D@P[2:])@np.linalg.pinv(P[:2])
        B=D@Q[2:]-W@Q[:2]
        a=z@P[:2];b=z@Q[:2]
        L=(a*(2.*b-a)).sum(axis=1)
        f=radius*np.linalg.norm(B,axis=1)/L
        assert abs(L[-1]-1.)<1.e-11 and abs(f[-1]-s[0])<1.e-11
        assert f.max()-s[0]<1.e-11 and s[0]-f[:-1].max()<1.e-6
        assert np.max(abs(W[-1]-s[3:5]))<1.e-11
        assert np.max(abs(radius*B[-1]-s[0]*s[5:]))<1.e-11
    print('Compared',len(X),'jets with',len(arg),'rays each')


if __name__=='__main__':
    sanity(compile_kernel())
