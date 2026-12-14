"""True whole-cap bending, leaving the negative waist and exact pole charts.

The barrel is evaluated as an analytic Cartesian map, not by fitting jets.
Small-argument entire-function series avoid any division by polar radius.
The mathematical definition uses exact sin(sqrt(q))/sqrt(q),cos(sqrt(q)).
"""
import json,time,math
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
import r940_explicit_closed_caps_with_both_flat_poles_and_fractional_parallel_arclength as caps
from r940_a_true_rotational_positive_polar_disk_with_unequal_principal_curvatures import (
 Jet,asjet,sin,cos,asin,atan,elliptic_e,disk_jets,dot,geometry)

def polynomial(x,coefficients):
 y=asjet(coefficients[-1])
 for c in coefficients[-2::-1]:y=y*x+c
 return y

def barrel_on_cartesian_jets(G,a=.001,b=.0005):
 assert 0<b<a
 x,y=Jet(G[:,0]),Jet(G[:,1]);k=np.sqrt(a*b);A=1./a;m=b/a
 q=k*k*(x*x+y*y)
 assert np.max(abs(q.d[0]))<.003
 # For q<=.003 the value and first two q-derivative truncation errors
 # of these 13-term series are below 1e-49.
 S=polynomial(q,[(-1.)**n/math.factorial(2*n+1) for n in range(13)])
 C=polynomial(q,[(-1.)**n/math.factorial(2*n) for n in range(13)])
 xi=asin(k*y*S);lam=atan(k*x*S/C);theta=lam/(A*k)
 h1,h2=sin(xi/2.),sin(theta/2.)
 X=A*cos(xi)*sin(theta);Y=elliptic_e(xi,m)/k
 Z=-2*A*(h1*h1*cos(theta)+h2*h2)
 return np.stack((X.array(),Y.array(),Z.array()),axis=1)

def bare_negative_waist(t,v,phi):
 shape=caps.ClosedCap(t);v,phi=np.broadcast_arrays(v,phi)
 G=shape.evaluate(v,phi);gamma=shape.evaluate(0.*phi,phi)
 h=.06;alpha=.15;q=np.maximum(0.,1.-(v/h)**2)
 B=q**4;B1=-8.*v*q**3/h**2;B2=-8.*q**3/h**2+48.*v*v*q**2/h**4
 w=alpha*v*v*B;w1=alpha*(2*v*B+v*v*B1);w2=alpha*(2*B+4*v*B1+v*v*B2)
 for d,r,j in ((0,w,0),(1,w1,0),(2,w,2),(3,w2,0),(4,w1,2),(5,w,5)):
  G[d,:2]+=r[None]*gamma[j,:2]
 return G

def whole_input(t,v,phi,a=.001,b=.0005,lo=.10,hi=.40):
 v,phi=np.broadcast_arrays(v,phi);G=bare_negative_waist(t,v,phi)
 barrel=barrel_on_cartesian_jets(G,a,b);delta=barrel.copy();delta[:,:2]-=G[:,:2]
 u=np.clip((v-lo)/(hi-lo),0.,1.)
 w=u**3*(10.-15*u+6*u*u);d=30.*u*u*(1.-u)**2/(hi-lo)
 dd=60.*u*(1.-u)*(1.-2*u)/(hi-lo)**2
 change=delta*w[None,None]
 change[1]+=delta[0]*d;change[3]+=2.*delta[1]*d+delta[0]*dd;change[4]+=delta[2]*d
 return G+change

def radial_grid():
 p=caps.ClosedCap(0.)
 def arc(v):
  y=min(v,p.top);f=p.total/p.top-p.advance
  return p.advance*v+f*(y+p.top*np.sin(np.pi*y/p.top)/np.pi)
 targets=[p.height,p.height+p.arc*p.tau,p.height+p.arc*(1-p.tau),p.total]
 trans=[brentq(lambda z:arc(z)-u,0.,.9,xtol=2.e-15) for u in targets]
 near=[max(0.,min(.99999,z+d)) for z in trans for d in (0.,-1e-8,1e-8,-1e-6,1e-6,-.0001,.0001)]
 return np.unique(np.r_[np.linspace(0.,.09,321),np.linspace(.09,.65,401),
   np.linspace(.65,.9999,251),near,.06/np.sqrt(5),.1,.4,.6,.9,.95,.975])

def intrinsic_gauss(G):
 U,V,A,B,C=G[1:]
 n=np.cross(V,U,axisa=0,axisb=0,axisc=0);det=dot(n,n);n/=np.sqrt(det)
 return (dot(n,A)*dot(n,C)-dot(n,B)**2)/det

def main():
 start=time.monotonic();v=radial_grid();p=np.linspace(0.,np.pi/2,241)
 physical=[]
 for t in (0.,.14,.32,.5,.75,1.):
  G=whole_input(t,v[:,None],p[None,:]);K=intrinsic_gauss(G)
  rec=dict(clock=t,**geometry(G),cutoff_gauss_min=float(K[(v>=.1)&(v<=.4)].min()),
   exterior_gauss_min=float(K[v>=.4].min()),
   sign_change_range=[int(f(np.count_nonzero((K[1:]>0)!=(K[:-1]>0),axis=0))) for f in (np.min,np.max)],
   waist_gauss_range=[float(K[0].min()),float(K[0].max())],
   beyond_seed_gauss_min=float(K[v>=.06].min()))
  physical.append(rec);print('WHOLE_POSITIVE_CAP_PHYSICAL',json.dumps(rec),flush=True)
 vv=np.linspace(.90,.9999,77)[:,None];pp=np.linspace(0.,np.pi/2,97)[None,:]
 true=whole_input(0.,vv,pp);direct=disk_jets(vv,pp,a=.001,b=.0005)
 shape=caps.ClosedCap(0.);base=shape.evaluate(vv,pp);direct[0,2]+=base[0,2]
 pole_error=float(np.max(abs(true-direct)))
 assert pole_error<2e-12,pole_error
 vv=np.array([.103,.117,.149,.189,.237,.318,.392,.405,.55,.63,.80,.94,.999])
 pp=np.array([.03,.17,.38,.59,.81,1.02,1.24,1.49,.14,.63,1.29,.89,.41])
 h=1.e-6;Y=whole_input(0.,vv,pp)
 d1=(whole_input(0.,vv+h,pp)-whole_input(0.,vv-h,pp))/(2*h)
 d2=(whole_input(0.,vv,pp+h)-whole_input(0.,vv,pp-h))/(2*h)
 derivative_error=max(float(np.max(abs(d1[:3]-Y[[1,3,4]]))),float(np.max(abs(d2[:3]-Y[[2,4,5]]))))
 assert derivative_error<2e-6,derivative_error
 # Waist fields are exactly the old negative-waist input.
 wv=np.linspace(0.,.06,57)[:,None];wp=np.linspace(0.,np.pi/2,53)[None,:]
 waist_error=float(np.max(abs(whole_input(.3,wv,wp)-bare_negative_waist(.3,wv,wp))))
 assert waist_error==0.
 out=dict(a=.001,b=.0005,positive_polar_K=.0000005,cutoff=[.1,.4],
  exact_pole_six_jet_error=pole_error,derivative_error=derivative_error,
  waist_error=waist_error,physical=physical,full_domain_certified=False,
  whole_common_metric=False,seconds=time.monotonic()-start)
 Path('whole-positive-cap.json').write_text(json.dumps(out))
 print('WHOLE_POSITIVE_CAP',json.dumps(out),flush=True)
if __name__=='__main__':main()
