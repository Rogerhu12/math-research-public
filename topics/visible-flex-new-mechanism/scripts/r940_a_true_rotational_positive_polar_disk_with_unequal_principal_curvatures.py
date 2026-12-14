"""An actual positive intrinsic-rotational polar disk with unequal principal rates.

The formula is a geodesic-polar chart on a constant-positive-curvature
surface of revolution, centered at a nonumbilic equatorial point.
It returns true position and raw v,phi,vv,vphi,phiphi derivatives.
All use the same position function. No fitted metric or jet interpolation.
"""
import json,time,hashlib
from pathlib import Path
import numpy as np
from scipy.special import ellipeinc

class Jet:
 def __init__(self,d):self.d=tuple(np.asarray(x) for x in d)
 @staticmethod
 def constant(x):return Jet((x,0.,0.,0.,0.,0.))
 def __add__(self,b):
  b=b if isinstance(b,Jet) else Jet.constant(b)
  return Jet([x+y for x,y in zip(self.d,b.d)])
 __radd__=__add__
 def __neg__(self):return Jet([-x for x in self.d])
 def __sub__(self,b):return self+-asjet(b)
 def __rsub__(self,b):return asjet(b)+-self
 def __mul__(self,b):
  a=self.d;b=asjet(b).d
  return Jet((a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
   a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],
   a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],
   a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]))
 __rmul__=__mul__
 def scalar(self,f,df,ddf):
  a=self.d
  return Jet((f,df*a[1],df*a[2],ddf*a[1]*a[1]+df*a[3],
      ddf*a[1]*a[2]+df*a[4],ddf*a[2]*a[2]+df*a[5]))
 def reciprocal(self):
  x=self.d[0];return self.scalar(1./x,-1./x**2,2./x**3)
 def __truediv__(self,b):return self*asjet(b).reciprocal()
 def __rtruediv__(self,b):return asjet(b)*self.reciprocal()
 def array(self):return np.stack(np.broadcast_arrays(*self.d))
def asjet(x):return x if isinstance(x,Jet) else Jet.constant(x)
def sin(x):
 a=x.d[0];return x.scalar(np.sin(a),np.cos(a),-np.sin(a))
def cos(x):
 a=x.d[0];return x.scalar(np.cos(a),-np.sin(a),-np.cos(a))
def asin(x):
 a=x.d[0];q=np.sqrt(1.-a*a);return x.scalar(np.arcsin(a),1./q,a/q**3)
def atan(x):
 a=x.d[0];q=1.+a*a;return x.scalar(np.arctan(a),1./q,-2*a/q**2)
def elliptic_e(x,m):
 a=x.d[0];s=np.sin(a);c=np.cos(a);q=np.sqrt(1.-m*s*s)
 return x.scalar(ellipeinc(a,m),q,-m*s*c/q)
def coordinates(v,phi):
 v,phi=np.broadcast_arrays(np.asarray(v,float),np.asarray(phi,float))
 return Jet((v,1.,0.,0.,0.,0.)),Jet((phi,0.,1.,0.,0.,0.))
def disk_jets(v,phi,a=.05,b=.025,scale=.165):
 assert 0<b<a and np.max(abs(scale*(1.-np.asarray(v))),initial=0.)*np.sqrt(a*b)<.1
 V,P=coordinates(v,phi);r=scale*(1.-V);k=np.sqrt(a*b);A=1./a;m=b/a
 xi=asin(sin(k*r)*sin(P))
 lam=atan(sin(k*r)*cos(P)/cos(k*r))
 theta=lam/(A*k)
 # Stable height: avoid subtracting two almost equal numbers of size A.
 h1=sin(xi/2.);h2=sin(theta/2.)
 X=A*cos(xi)*sin(theta)
 Y=elliptic_e(xi,m)/k
 Z=-2.*A*(h1*h1*cos(theta)+h2*h2)
 return np.stack((X.array(),Y.array(),Z.array()),axis=1)
def flat_jets(v,phi,scale=.165):
 V,P=coordinates(v,phi);r=scale*(1.-V)
 X=r*cos(P);Y=r*sin(P)
 return np.stack((X.array(),Y.array(),(0.*X).array()),axis=1)
def replacement(v,phi,a=.05,b=.025,scale=.165,lo=.90,hi=.95):
 v,phi=np.broadcast_arrays(np.asarray(v,float),np.asarray(phi,float))
 polar=disk_jets(v,phi,a,b,scale);flat=flat_jets(v,phi,scale)
 delta=polar-flat;t=np.clip((v-lo)/(hi-lo),0.,1.)
 w=t**3*(10.-15*t+6*t*t);d=30.*t*t*(1.-t)**2/(hi-lo)
 dd=60.*t*(1.-t)*(1.-2*t)/(hi-lo)**2
 out=delta*w[None,None]
 out[1]+=delta[0]*d;out[3]+=2.*delta[1]*d+delta[0]*dd;out[4]+=delta[2]*d
 return out

def dot(x,y):return np.sum(x*y,axis=0)
def geometry(G,R=.287):
 X,U,V,A,B,C=G;n=np.cross(V,U,axisa=0,axisb=0,axisc=0)
 E,F,H=dot(U,U),dot(U,V),dot(V,V);det=E*H-F*F
 assert det.min()>0
 n/=np.sqrt(det)
 aa,bb,cc=-dot(n,A),-dot(n,B),-dot(n,C)
 trace=(aa*H+cc*E-2*bb*F)/det;K=(aa*cc-bb*bb)/det
 maximum=.5*abs(trace)+np.sqrt(np.maximum(0.,trace*trace/4.-K))
 L=np.array([1.,1.,.0491648]).reshape((3,)+(1,)*(X.ndim-1))
 return dict(focus=float(R*maximum.max()),principal_max=float(maximum.max()),
  gauss_range=[float(K.min()),float(K.max())],radius=float(np.sqrt(dot(X,X)).max()),
  support=float(dot(n,L*(X-R*n)).min()))
def whole_input(t,v,phi):
 from r940_explicit_closed_caps_with_both_flat_poles_and_fractional_parallel_arclength import ClosedCap
 shape=ClosedCap(t);v,phi=np.broadcast_arrays(v,phi);G=shape.evaluate(v,phi)
 gamma=shape.evaluate(0.*phi,phi);h=.06;alpha=.15;q=np.maximum(0.,1.-(v/h)**2)
 B=q**4;B1=-8.*v*q**3/h**2;B2=-8.*q**3/h**2+48.*v*v*q**2/h**4
 w=alpha*v*v*B;w1=alpha*(2*v*B+v*v*B1);w2=alpha*(2*B+4*v*B1+v*v*B2)
 for d,r,j in ((0,w,0),(1,w1,0),(2,w,2),(3,w2,0),(4,w1,2),(5,w,5)):
  G[d,:2]+=r[None]*gamma[j,:2]
 return G+replacement(v,phi)

def diagnostics():
 start=time.monotonic()
 v=np.linspace(.95,.99999,79)[:,None];p=np.linspace(0.,np.pi/2,97)[None,:]
 G=disk_jets(v,p);r=.165*(1-v);k=np.sqrt(.05*.025)
 E,F,H=dot(G[1],G[1]),dot(G[1],G[2]),dot(G[2],G[2])
 Q=(r*np.sinc(k*r/np.pi))**2
 errors=[float(np.max(abs(E/.165**2-1.))),float(np.max(abs(F/(.165*np.sqrt(Q))))),
         float(np.max(abs(H/Q-1.)))]
 assert max(errors)<2.e-12,errors
 poles=disk_jets(np.array([1.,1.]),np.array([0.,np.pi/2]))
 rates=-poles[3,2]/.165**2
 assert np.max(abs(rates-np.array([.05,.025])))<1.e-13
 vv=np.array([.901,.914,.927,.941,.949,.952,.972,.999])
 pp=np.array([.04,.21,.49,.72,.94,1.18,1.42,.83])
 h=2.e-6;true=replacement(vv,pp)
 d1=(replacement(vv+h,pp)-replacement(vv-h,pp))/(2*h)
 d2=(replacement(vv,pp+h)-replacement(vv,pp-h))/(2*h)
 fd=max(float(np.max(abs(d1[:3]-true[[1,3,4]]))),float(np.max(abs(d2[:3]-true[[2,4,5]]))))
 assert fd<1.e-7,fd
 # Both coordinate axes satisfy the physical mirrors, including the jets.
 mirror=disk_jets(vv,-pp);original=disk_jets(vv,pp)
 world=np.array([1.,-1.,1.])[None,:,None];jets=np.array([1.,1.,-1.,1.,-1.,1.])[:,None,None]
 reflection=float(np.max(abs(mirror-original*world*jets)))
 assert reflection<1.e-12
 physical=[]
 vv=np.unique(np.r_[np.linspace(0.,.09,161),np.linspace(.09,.90,121),
      np.linspace(.90,.9999,257),.06/np.sqrt(5),.90,.95])
 pp=np.linspace(0.,np.pi/2,161)
 for t in (0.,.14,.32,.5,.75,1.):
  values=whole_input(t,vv[:,None],pp[None,:]);rec=dict(clock=t,**geometry(values))
  physical.append(rec);print('POSITIVE_POLAR_PHYSICAL',json.dumps(rec),flush=True)
 out=dict(polar_principal_curvatures=rates.tolist(),intrinsic_K=.05*.025,
  rotational_metric_relative_errors=errors,replacement_derivative_error=fd,
  mirror_error=reflection,physical=physical,full_domain_certified=False,
  preserves_one_metric_on_polar_disk=True,whole_common_metric=False,
  seconds=time.monotonic()-start)
 Path('positive-polar-disk.json').write_text(json.dumps(out))
 print('POSITIVE_POLAR_DISK',json.dumps(out),flush=True)
if __name__=='__main__':diagnostics()
