"""Regenerate the signed R1330 complete Cartesian shoulder jets and original material map from authenticated CI parents."""
from pathlib import Path
import argparse,hashlib,importlib,json
import numpy as np
f=importlib.import_module('199e704e_normal_flat_target')
v=f.v;rim=f.rim;ext=f.extended
class Flipped:
 def __init__(self,second):self.second=second
 def values(self,angle):
  xx=list(self.second.values(angle))
  for j in range(3):xx[j]=xx[j].copy();xx[j][0]*=-1
  return xx
class Donor:
 def __init__(self,root):
  root=Path(root);self.model=g=ext.Collar(root);g.second=Flipped(g.second);_,_,quarter=v.restored_quarter(root);self.base=rim.append_state(quarter,root/'state-1.npz')
  with np.load(root/'physical.npz') as z:
   self.B=f.ShoulderBasis(z['harmonics']);self.c=z['coordinates']
  assert v.digest(root/'physical.npz')=='da28d692e102e939ff0e6f91b24a28fd03e4912e4b338ebd67e063b7ecb189ab'
 def evaluate(self,t,u):
  model=self.model;_,_,_,W,P=model.evaluate(t,u);Xo,_=self.base(t,u);X=Xo+self.B.jets(t,u,self.c);selected=P[...,0].max(axis=1)>.995
  if np.any(selected):
   va,q=model.endpoint_chart(t[selected],u);A=model.newprofiles(va[0])[0];s=ext.compose(va,model.radius(va[0]),-A,-model.f.ref(va[0],1)[...,1]);Y=model.developed(s,q);h=ext.compose(va,*early(va[0]));X[:,selected]+=ext.multiply(h[...,None],Y-X[:,selected])
  return X,W,P
def early(v):
 lo,hi=.995,.9971;q=np.clip((v-lo)/(hi-lo),0,1);z=np.minimum(q,1-q);h=z**5*(126+z*(-420+z*(540+z*(-315+70*z))));return np.where(q>.5,1-h,h),630*q**4*(1-q)**4/(hi-lo),2520*q**3*(1-q)**3*(1-2*q)/(hi-lo)**2
def grid(nts,nu,offset):
 x=(np.arange(nts)+(offset if offset else 0))/(nts-(0 if offset else 1));uni=x;cheb=(1-np.cos(np.pi*x))/2; dense=np.r_[np.linspace(.00001,.035,max(20,nts//9)),np.linspace(.995,1.,max(8,nts//15))];t=np.unique(np.r_[cheb,uni,dense,0.,1.]);u=(np.arange(nu)+(offset if offset else 0))*np.pi/(2*(nu-(0 if offset else 1)));return t,u
def main():
 p=argparse.ArgumentParser();p.add_argument('inputs');p.add_argument('out');p.add_argument('--N',type=int,default=95);p.add_argument('--Q',type=int,default=48);p.add_argument('--offset',type=float,default=0);a=p.parse_args();ob=Donor(a.inputs);t,u=grid(a.N,a.Q,a.offset);rows=[]
 for a0 in range(0,len(t),12):rows.append(ob.evaluate(t[a0:a0+12],u))
 X,W,P=np.concatenate([r[0] for r in rows],axis=1),np.concatenate([r[1] for r in rows]),np.concatenate([r[2] for r in rows]);ev,K,R=v.Frame.values(X,W);ix=np.unravel_index(np.argmax(abs(ev)),ev.shape);print('donor',X.shape,np.max(abs(ev)),float(t[ix[1]]),float(u[ix[2]]),2*R.max(),2*R.max()*K.max(),flush=True);np.savez(a.out,t=t,u=u,X=X,W=W,P=P)
if __name__=='__main__':main()
