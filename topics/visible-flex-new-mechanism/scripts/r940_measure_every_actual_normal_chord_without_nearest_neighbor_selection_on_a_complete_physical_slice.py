"""All unordered physical chords, both ordinary foot directions and both opposite normal centers."""
import ctypes
import subprocess
import tempfile
from pathlib import Path

import numpy as np

CPP=r'''
#include <algorithm>
#include <cmath>
#include <cstdint>
extern "C" int prices(const double*x,const double*n,int m,double r,double*out,int*where){
 double ordinary=0.,opposite=0.,shortest=1e300;
 for(int i=0;i<m;i++)for(int j=0;j<i;j++){
  const double a=x[3*j]-x[3*i],b=x[3*j+1]-x[3*i+1],c=x[3*j+2]-x[3*i+2];
  const double l=a*a+b*b+c*c;
  shortest=std::min(shortest,l);
  if(!(l>1e-25))return -1;
  if(ordinary*ordinary*l>4.000001*r*r && opposite*opposite*l>16.000003*r*r)continue;
  const double u=a*n[3*i]+b*n[3*i+1]+c*n[3*i+2];
  const double v=a*n[3*j]+b*n[3*j+1]+c*n[3*j+2];
  const double o=2*r*std::max(std::abs(u),std::abs(v));
  if(o>ordinary*l){ordinary=o/l;where[0]=i;where[1]=j;}
  const double e=n[3*i]-n[3*j],f=n[3*i+1]-n[3*j+1],g=n[3*i+2]-n[3*j+2];
  const double ds=e*e+f*f+g*g,A=std::abs(u+v);
  if(2*opposite*r*A+r*r*ds>opposite*opposite*l){
   opposite=r*(A+std::hypot(A,std::sqrt(l*ds)))/l;where[2]=i;where[3]=j;
  }
 }
 out[0]=ordinary;out[1]=opposite;out[2]=std::sqrt(shortest);return 0;
}
'''
_LIB=None


def chords(X,n,r):
    global _LIB
    if _LIB is None:
        root=Path(tempfile.mkdtemp(prefix='normal-feet-'));cc=root/'all.cc';lib=root/'all.so'
        cc.write_text(CPP)
        subprocess.run(['c++','-std=c++17','-O3','-fPIC','-shared',str(cc),'-o',str(lib)],check=True)
        _LIB=ctypes.CDLL(str(lib))
        D=np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
        I=np.ctypeslib.ndpointer(dtype=np.int32,flags='C_CONTIGUOUS')
        _LIB.prices.argtypes=[D,D,ctypes.c_int,ctypes.c_double,D,I];_LIB.prices.restype=ctypes.c_int
    X=np.ascontiguousarray(X,dtype=np.float64);n=np.ascontiguousarray(n,dtype=np.float64)
    if X.shape!=n.shape or X.ndim!=2 or X.shape[1]!=3 or np.max(abs(np.linalg.norm(n,axis=1)-1))>2e-9:
        raise ArithmeticError('invalid measured physical coorientation')
    v=np.zeros(3);i=np.zeros(4,np.int32)
    if _LIB.prices(X,n,len(X),r,v,i):
        raise ArithmeticError('coincident physical feet at distinct samples')
    return v,i.reshape(2,2)


def audit(X,n,r):
    v,_=chords(X,n,r)
    a,b=np.triu_indices(len(X),1);d=X[b]-X[a];square=(d*d).sum(1)
    ai=(d*n[a]).sum(1);aj=(d*n[b]).sum(1)
    u=r*2*np.maximum(abs(ai),abs(aj))/square
    w=r*(abs(ai+aj)+np.hypot(ai+aj,np.sqrt(square)*np.linalg.norm(n[a]-n[b],axis=1)))/square
    error=max(abs(v[0]-u.max()),abs(v[1]-w.max()))
    if error>3e-10:raise ArithmeticError(('all signed chord price',error))
    return float(error)
