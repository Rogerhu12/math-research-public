"""Couple true positions with the angular endpoint velocities.
The Hermite angle has three bounded derivative controls on each closed
panel. A numerical proposal for both old clocks at the fixed H1.
"""
from pathlib import Path
import numpy as np
import math,json,hashlib,multiprocessing as mp,time
from scipy.optimize import linprog
from scipy.sparse import coo_matrix,diags,hstack,vstack,csr_matrix,eye
def angles(X):
 d=np.diff(X,axis=0)
 w=np.arctan2(-d[:,0],d[:,1])
 return np.r_[0.,(w[:-1]+w[1:])/2.,np.pi/2.]


n=241;d=.0064
nodes,weights=np.polynomial.legendre.leggauss(8)
u=(nodes+1.)/2.;weights/=2.
b0=(1.-u)**2*(1.+2.*u);b1=1.-b0
c0=u*(1.-u)**2;c1=-u**2*(1.-u)
D=diags([-1.,1.],[0,1],shape=(n-1,n),format='csr')
def arc(a,q,h):
 v=h/d
 A=a[:-1,None]*b0+a[1:,None]*b1+v[:,None]*(q[:-1,None]*c0+q[1:,None]*c1)
 ss=np.sin(A)*weights*h[:,None];cc=np.cos(A)*weights*h[:,None]
 X=np.r_[np.cumsum(ss.sum(1)[::-1])[::-1],0.]
 Y=np.r_[0.,np.cumsum(cc.sum(1))]
 def row(W):
  data=[np.asarray(W@a).ravel() for a in (b0,b1,c0,c1)]
  return diags(data[:2],(0,1),shape=D.shape),diags((data[2]*v,data[3]*v),(0,1),shape=D.shape)
 return np.stack((X,Y),axis=1),row(cc),row(-ss)

def fit(item):
 side,t,mode,x0,key,low,h=item
 x=angles(x0);a=key
 v=h/d
 k=np.diff(a)/v
 q=np.r_[k[0],(k[:-1]+k[1:])/2,k[-1]]
 high=1./.29935
 lo=np.r_[low[0],np.maximum(low[:-1],low[1:]),low[-1]]*d
 B=diags([1.,1.],[0,1],shape=D.shape,format='csr')
 M=diags(3./v,0)@D
 phi=np.arange(12)*np.pi/6.
 ang=coo_matrix((np.ones(len(phi)*n),(np.arange(n*len(phi)),np.tile(np.arange(n),len(phi)))),shape=(n*len(phi),n)).tocsr()
 C=ang.multiply(np.repeat(np.cos(phi),n)[:,None]).tocsr()
 S=ang.multiply(np.repeat(np.sin(phi),n)[:,None]).tocsr()
 z=csr_matrix(D.shape);p=csr_matrix((n-1,1))
 R=csr_matrix(ang.shape);J=csr_matrix(-np.ones((len(phi)*n,1)))
 Q=csr_matrix((n,n));I=eye(n,format='csr')
 Z=csr_matrix((n,1));T=csr_matrix(-np.ones((n,1)))
 obj=np.zeros(4*n+2)
 obj[-2:]=[1.,.011 if mode<2 else .08]
 points=hstack((R,R,C,S,J,csr_matrix(J.shape)))
 mid=hstack((M,-B,z,z,p,p))
 plus=hstack((I,Q,Q,Q,Z,T));minus=hstack((-I,Q,Q,Q,Z,T))
 lhs=vstack((points,mid,-mid,plus,minus)).tocsr()
 anchor=csr_matrix(([1.,-1.],([0,0],[2*n,4*n-1])),shape=(1,len(obj)))
 series=[]
 for i,trust in enumerate([.05,.009,.003,.00065,.00012,.000022,.000004,.0000008,.00000015]):
  Y,dx,dy=arc(a,q,h)
  err=Y-x0
  p0=M@a-B@q
  rhs=np.r_[-C@err[:,0]-S@err[:,1],high*d-p0,p0-low*d,x-a,a-x]
  eq=vstack((hstack((*dx,D,z,p,p)),hstack((*dy,z,-D,p,p)))).tocsr()
  end=np.zeros(2*n-2)
  b=[(-trust,trust)]*n+list(zip(lo-q,high*d-q))+[(None,None)]*(2*n)+[(0.,None)]*2
  for j in (0,n-1,3*n-1,3*n):b[j]=(0.,0.)
  if mode==1:
   b[2*n]=(-err[0,0],)*2
   b[4*n-1]=(-err[-1,1],)*2
  elif t==0:
   eq=vstack((eq,anchor)).tocsr()
   end=np.r_[end,err[-1,1]-err[0,0]]
  res=linprog(obj,lhs,rhs,eq,end,bounds=b,
       options={'primal_feasibility_tolerance':1.e-10,'dual_feasibility_tolerance':1.e-10})
  if not res.success:
   series.append([-res.status])
   if i==0:return (side,t,mode),None,None
   break
  a=a+res.x[:n];q=q+res.x[n:2*n]
  series.append([res.fun,*res.x[-2:]])
 Y=arc(a,q,h)[0];w=Y-x0;r=np.linalg.norm(w,axis=1)
 F=np.asarray(M@a-B@q)
 result=dict(t=t,cost=r.max(),at=int(r.argmax()),angle=np.max(abs(x-a)),kmax=max(F.max(),q.max())/d,
             slack=min((F-low*d).min(),(q-lo).min())/d,dx=w[0,0],dy=w[-1,1],
             diff=Y[0,0]-Y[-1,1],last=series[-1])
 return (side,t,mode),result,np.stack((a,q/d))

def main():
 start=time.monotonic()
 p=Path('closest-turns.npz')
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='a575ead0eddf2978d8458a0142bd1ca99e5cf727ba0c31f55c96081abae4511b'
 with np.load(p,allow_pickle=False) as f:
  Y=f['poses'];A=f['angles'][:,0];h=f['length'];K=f['lower']
 print('ORIGINAL',np.max(abs(Y[0]-Y[1])),np.max(abs(A[0]-A[1])),flush=True)
 z=np.zeros((3,71,2,n))
 jobs=[(0,t,0,Y[0,:,t],A[0,t],K,h) for t in range(71)]
 jobs.extend((0,t,i,Y[0,:,t],A[0,t],K,h) for t in [0,1,2,4,10,22,35,37,42,44,53,64,70] for i in (1,2))
 store=[]
 with mp.get_context('fork').Pool(4) as pool:
  for (side,t,mode),v,u in pool.imap(fit,jobs):
   if u is not None:z[mode,t]=u
   store.append([mode,t,v])
   if not t or v is None:print('SINGLE',mode,t,json.dumps(v),flush=True)
 for mode in range(3):
  rows=[v for i,t,v in store if i==mode and v is not None]
  if rows:print('BATCH',json.dumps(dict(mode=mode,n=len(rows),cost=max(rows,key=lambda r:r['cost']),
           angle=max(rows,key=lambda r:r['angle']),maxrate=max(v['kmax'] for v in rows),
           slack=min(v['slack'] for v in rows),elapsed=time.monotonic()-start)),flush=True)
 np.savez_compressed('axis-turns.npz',fields=z,length=h,lower=K)
 raw=json.dumps(store).encode()
 Path('turn-tests.json').write_bytes(raw)
 print('SAVE',json.dumps(dict(sha=hashlib.sha256(raw).hexdigest(),
       data=hashlib.sha256(Path('axis-turns.npz').read_bytes()).hexdigest(),elapsed=time.monotonic()-start)))
if __name__=='__main__':main()