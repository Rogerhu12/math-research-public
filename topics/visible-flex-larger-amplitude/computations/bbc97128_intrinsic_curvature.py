"""Closed K=1 orbit in the interior of the frozen critical64 shoulder."""
import os,sys,json,argparse
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
source=Path(__file__).resolve().parent
sys.path.insert(0,str(source))
sys.dont_write_bytecode=True
from bbc97128_constructive_candidate import ShoulderTrial,Comparison
def examine(ns,nu,trial_dir):
 shape=Comparison(source/'bbc97128_constructive_static.json')
 old=ShoulderTrial(trial_dir,shape.data['old_support'])
 u=np.arange(nu)*2*np.pi/nu; ss=np.linspace(1.17,1.35,ns); ang=shape.bases(u)
 S=[];U=[];UU=[];Kold=[]
 for s in ss:
  p,a,b,aa,ab,bb=shape.jets(old,s,ang,u)
  S.append(a);U.append(b);UU.append(bb)
  n=np.cross(b.T,a.T).T; ln=np.linalg.norm(n,axis=0);n/=ln
  Kold.append(((n*aa).sum(0)*(n*bb).sum(0)-(n*ab).sum(0)**2)/ln**2)
 S,U,UU=map(np.array,(S,U,UU));Kold=np.array(Kold)
 fs=np.fft.fftfreq(nu,1/nu)
 def Du(a):return np.fft.ifft(np.fft.fft(a,axis=-1)*(1j*fs),axis=-1).real
 def Ds(a):return CubicSpline(ss,a,axis=0)(ss,1)
 dot=lambda a,b:(a*b).sum(axis=1)
 E=dot(S,S);F=dot(S,U);G=dot(U,U);d=E*G-F*F
 normal=np.cross(U,S,axis=1)/np.sqrt(d)[:,None,:]
 K=(dot(normal,Ds(S))*dot(normal,UU)-dot(normal,Du(S))**2)/d
 K0=np.max(abs(K-Kold)[2:-2]);ks=Ds(K);ku=Du(K)
 g2=(G*ks**2-2*F*ks*ku+E*ku**2)/d
 a=(G*ks-F*ku)/np.sqrt(d);b=(E*ku-F*ks)/np.sqrt(d)
 lap=(Ds(a)+Du(b))/np.sqrt(d)
 jc=(ks*Du(g2)-ku*Ds(g2))/np.sqrt(d)
 # The broad bracket is independent of azimuth, so all roots belong to
 # one level with a nonzero radial derivative. Do not use endpoints in Ds.
 lo,hi=1.18,1.34
 curs=[]; ge=[]; la=[];jcs=[]; dsks=[]
 for j in range(nu):
  sk=CubicSpline(ss,K[:,j]);s=brentq(lambda w:sk(w)-1,lo,hi);curs.append(s)
  for f,out in ((g2,ge),(lap,la),(jc,jcs),(ks,dsks)):
   out.append(float(CubicSpline(ss,f[:,j])(s)))
 z=np.array(curs); ge=np.array(ge);la=np.array(la);jcs=np.array(jcs); dsks=np.array(dsks)
 inside=(ss>=lo)&(ss<=hi)
 def pair(x):return [float(np.min(x)),float(np.max(x))]
 i=int(np.argmax(abs(jcs[:nu//4+1])))
 return dict(grid=[ns,nu],bracket=[lo,hi],K_on_both_walls=[pair(CubicSpline(ss,K)(x)) for x in (lo,hi)],
   dKds_on_entire_bracket=pair(ks[inside]),K_vs_source_frame_error=float(K0),s=pair(z),radial_derivative_on_loop=pair(dsks),
   grad_squared=pair(ge),laplace_K=pair(la),invariant_jacobian=pair(jcs),jac_example=[float(z[i]),float(u[i]),float(jcs[i])],
   closed_loop_source_symmetry_error=float(np.max(abs(z-np.roll(z,nu//2)))))
if __name__=='__main__':
 parser=argparse.ArgumentParser(__doc__)
 parser.add_argument('trial_dir',type=Path)
 parser.add_argument('--radial',type=int,default=241)
 parser.add_argument('--angles',type=int,default=256)
 args=parser.parse_args()
 r=examine(args.radial,args.angles,args.trial_dir);print(json.dumps(r))
