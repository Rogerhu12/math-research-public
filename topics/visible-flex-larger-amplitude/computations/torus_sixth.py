"""Continue the formal angular metric equations to the cubic highest harmonic."""
import sys,numpy as np
from scipy.integrate import solve_ivp
from torus_second_order import SecondOrder,parameters
class Sixth:
 def __init__(self,values,second=None):
  model=second or SecondOrder(values);self.model=model;self.ends={};self.branches={}
  Z=model.Z;K=model.k;c=model.c;launch=model.launch
  for mode in (2,6):
   terminal=[];solutions=[];m=mode
   for side,(sol,germ) in zip((-1,1),model.branches):
    def profile(w,side=side):
     kx=K*(np.pi/2+side*w);return 1+np.cos(kx)@c,-side*np.sin(kx)@(K*c)
    def source(w,g=germ,sol=sol,pf=profile):
     r,d=pf(w);dz=-Z*np.sin(w);L=sol.sol(w) if w>=model.start else g(w);U,W,u,a,uh,ah=L;u+=launch*uh;a+=launch*ah
     if w==0:
      yp=(g(1e-6)-g(-1e-6))/(2e-6);Ud,Wd,ud,ad,uhd,ahd=yp;ud+=launch*uhd;ad+=launch*ahd
     else:
      Ud=(-3*d*U-4*dz*W)/r;Wd=-d*Ud/dz;J=(.5625*U*U+W*W)/r;Jd=(1.125*U*Ud+2*W*Wd-d*J)/r
      B=r*Jd-d*J-3*U*Ud-4*W*Wd;E=-3*Ud*Ud/16-Wd*Wd/4
      ud=(B-15*d*u-16*dz*a)/r;ad=(E-d*ud)/dz
     J=(.5625*U*U+W*W)/r;Jd=(1.125*U*Ud+2*W*Wd-d*J)/r;v=(J-u)/4;vd=(Jd-ud)/4
     # plus (sine-sine and lower-sine times upper-cosine) signs for the difference harmonic.
     sign=1 if m==2 else -1
     E=Ud*ud+Wd*ad-sign*Ud*vd/2
     Green=1.5*U*(4*u+v)+8*W*a
     Greend=1.5*(Ud*(4*u+v)+U*(4*ud+vd))+8*(Wd*a+W*ad)
     JM=-sign*Green/(2*r);JMd=-sign*Greend/(2*r)-d*JM/r
     FM=(-Ud*(4*u+v)-4*Wd*a+sign*(Ud*J/2+1.5*U*ud+2*W*ad))/2
     BM=r*JMd-d*JM+m*FM
     return r,d,dz,-E/2,BM
    r,d,zz,e0,b0=source(0.);u0=(b0-r*e0/d)/((m*m-1)*d);u1=e0/d
    e=model.start
    def rhs(w,Y,f=source):
     r,d,dz,E,B=f(w);u,zz,uh,zh=Y
     ud=(B-(m*m-1)*d*u-m*m*dz*zz)/r;zd=(E-d*ud)/dz
     uhd=(-(m*m-1)*d*uh-m*m*dz*zh)/r;zhd=-d*uhd/dz
     return (ud,zd,uhd,zhd)
    initial=[u0+e*u1,0,m*m*Z*e*e/(2*r),1+m*m*d*e/r]
    out=solve_ivp(rhs,(e,np.pi/2),initial,rtol=2e-10,atol=2e-12,method='DOP853',dense_output=True)
    if not out.success:raise ArithmeticError(out.message)
    terminal.append(out.y[:,-1]);solutions.append(out)
   self.ends[m]=np.array(terminal);self.branches[m]=solutions
 def result(self):
  out={}
  for m,end in self.ends.items():
   f=end[:,0];h=end[:,2];den=np.linalg.norm(h);out[m]=dict(force=f,homogeneous=h,scaled=(f[0]*h[1]-f[1]*h[0])/den,preferred=-f/h)
  return out
if __name__=='__main__':
 v=np.load(sys.argv[1]) if len(sys.argv)>1 else parameters();q=Sixth(v);print(q.result())
