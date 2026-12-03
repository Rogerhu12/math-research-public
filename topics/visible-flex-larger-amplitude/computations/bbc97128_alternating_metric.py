"""Exploratory discrete local/global projection, not a continuous certificate."""
import argparse, json, os, sys
from pathlib import Path
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import numpy as np
from scipy.linalg import solve_banded
source=Path(__file__).resolve().parent
sys.dont_write_bytecode=True
sys.path.insert(0,str(source))
from bbc97128_constructive_candidate import Comparison,ShoulderTrial
p=argparse.ArgumentParser(__doc__)
p.add_argument('trial_dir',type=Path)
p.add_argument('--radial',type=int,default=65)
p.add_argument('--angles',type=int,default=128)
p.add_argument('--steps',type=int,default=160)
p.add_argument('--bending',type=float,default=1e-5)
p.add_argument('--output',type=Path,default=Path('projection.npz'))
args=p.parse_args()
shape=Comparison(source/'bbc97128_constructive_static.json')
old=ShoulderTrial(args.trial_dir,shape.data['old_support'])
ns,nu=args.radial,args.angles
s=np.linspace(0,shape.end,ns);u=np.arange(nu)*2*np.pi/nu
ang=shape.bases(u)
X0=np.array([shape.jets(old,si,ang,u)[0].T for si in s]);X=X0.copy()
ds,du=s[1],2*np.pi/nu
Dr=np.zeros((ns-1,ns));Av=np.zeros_like(Dr)
for i in range(ns-1):
 Dr[i,i:i+2]=[-1/ds,1/ds];Av[i,i:i+2]=.5
D2=np.zeros((ns-2,ns))
for i in range(ns-2):D2[i,i:i+3]=np.array([1,-2,1])/ds**2
R2=D2.T@D2;I=np.eye(ns)
freq=np.fft.fftfreq(nu,1/nu);ep=np.exp(1j*freq*du)
ef=(1+ep)/2;uf=(ep-1)/du;lap=(ep+ep.conj()-2).real/du**2
fixed=np.r_[0,1,ns-2,ns-1];free=np.arange(2,ns-2)
Xbase=np.fft.fft(X0,axis=1)
def tangent(P):
 nxt=np.roll(P,-1,axis=1)
 return ((P[1:]+nxt[1:]-P[:-1]-nxt[:-1])/(2*ds),
         (nxt[:-1]+nxt[1:]-P[:-1]-P[1:])/(2*du))
def diagnostic(P):
 S,U=tangent(P);E,F,G=(S*S).sum(2),(S*U).sum(2),(U*U).sum(2)
 em,gm=E.mean(1)[:,None],G.mean(1)[:,None]
 a,b,c=E/em-1,G/gm-1,F/np.sqrt(em*gm)
 op=abs((a+b)/2)+np.hypot((a-b)/2,c)
 return dict(discrete_gram_max=float(op.max()),discrete_gram_rms=float(np.sqrt(np.mean(a*a+b*b+2*c*c))),
             sampled_radius=float(np.linalg.norm(P,axis=2).max()),max_position_change=float(np.linalg.norm(P-X0,axis=2).max()))
print(json.dumps(dict(step=0,**diagnostic(X))),flush=True)
for step in range(1,args.steps+1):
 S,U=tangent(X)
 a=np.sqrt(np.mean(np.sum(S*S,axis=2),axis=1));r=np.sqrt(np.mean(np.sum(U*U,axis=2),axis=1))
 Z=np.stack([S/a[:,None,None],U/r[:,None,None]],axis=-1)
 left,sv,right=np.linalg.svd(Z,full_matrices=False);frame=left@right
 a=np.mean(np.sum(S*frame[...,0],axis=2),axis=1);r=np.mean(np.sum(U*frame[...,1],axis=2),axis=1)
 ts=a[:,None,None]*frame[...,0];tu=r[:,None,None]*frame[...,1]
 wa,wr=1/a**2,1/r**2
 hs=Dr.T@(wa[:,None]*Dr);hu=Av.T@(wr[:,None]*Av)
 rs=np.einsum('ij,jkc->ikc',Dr.T,wa[:,None,None]*np.fft.fft(ts,axis=1))
 ru=np.einsum('ij,jkc->ikc',Av.T,wr[:,None,None]*np.fft.fft(tu,axis=1))
 XF=Xbase.copy()
 for k in range(nu):
  reg=args.bending*(R2+lap[k]**2*I)
  H=abs(ef[k])**2*hs+abs(uf[k])**2*hu+reg
  rhs=ef[k].conjugate()*rs[:,k]+uf[k].conjugate()*ru[:,k]+reg@Xbase[:,k]
  rhs=rhs[free]-H[np.ix_(free,fixed)]@Xbase[fixed,k]
  h=H[np.ix_(free,free)];n=len(free);ab=np.zeros((5,n))
  for d in range(-2,3):
   j=np.arange(max(0,d),min(n,n+d));ab[2-d,j]=h[j-d,j]
  XF[free,k]=solve_banded((2,2),ab,rhs)
 X=np.fft.ifft(XF,axis=1).real
 if step%10==0 or step==args.steps:print(json.dumps(dict(step=step,**diagnostic(X))),flush=True)
np.savez_compressed(args.output,s=s,u=u,X=X,X0=X0,a=a,r=r,bending=args.bending,steps=args.steps)
