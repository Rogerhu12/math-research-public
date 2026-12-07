"""Implicit derivative of full R371 direction-to-trace map for a fixed collocated polar metric."""
import numpy as np
from scipy.sparse import issparse
from scipy.sparse.linalg import splu
from scipy.linalg import lu_factor,lu_solve
def trace_matrices(disk):
 J=disk.J;maps=np.zeros((2+J+1+1,disk.size));rim=disk.idx[:,-1]
 def b(m):return rim[J+m//2] if -2*J<=m<=2*J else None
 def h(m):return rim[2*J+1+m//2] if 0<=m<=2*J else None
 def add(i,k,v):
  if k is not None:maps[i,k]+=v
 add(0,h(0),1);add(0,b(2),-1)
 add(1,h(2),2);add(1,b(0),-1);add(1,b(4),-1)
 for j in range(1,J+2):
  k=2*j;add(j+1,b(2+k),1);add(j+1,b(2-k),-1)
 add(-1,h(0),disk.g.R);add(-1,b(0),-disk.g.R)
 return maps
def derivative(disk):
 J=disk.J;f=disk.data;M=trace_matrices(disk);A=disk.res(disk.val,f,True)[1];rhs=np.zeros((disk.size,J))
 for i,k in enumerate(disk.k[:J]):rhs[disk.idx[i,-1],-k//2-1]=1
 fac=splu(A.tocsc()) if issparse(A) else lu_factor(A)
 linear=(lambda z:fac.solve(z)) if issparse(A) else (lambda z:lu_solve(fac,z))
 dy=linear(rhs);return M@disk.val.ravel(),M@dy,linear,M
def perturbed_metric(disk,plus,minus,eps,linear=None,M=None):
 """Directional derivative; plus/minus use the same number/order of nodes. Includes cut-radius derivative."""
 if linear is None or M is None:_,__,linear,M=derivative(disk)
 y=disk.val;f=disk.data;rhs=(minus.res(y,f)[0]-plus.res(y,f)[0])/(2*eps);dy=linear(rhs);metric=(trace_matrices(plus)@y.ravel()-trace_matrices(minus)@y.ravel())/(2*eps)
 return M@dy+metric
if __name__=='__main__':
 from r1385_positive_multi import SpinDisk,Metric
 import json
 J=7;N=16;R=.9901817704162154;p=-.45005292169285915;K=.06391903369362416
 target=np.r_[.035,-.016,.006,np.zeros(J-3)];d=SpinDisk(Metric(R,p,K),J,N).fit(target);y,D,L,M=derivative(d)
 step=2e-6;v=np.cos(np.arange(J)*1.35+.4);v/=np.linalg.norm(v)
 plus=SpinDisk(Metric(R,p,K),J,N).fit(target+step*v,d.val);minus=SpinDisk(Metric(R,p,K),J,N).fit(target-step*v,d.val)
 num=M@(plus.val-minus.val).ravel()/(2*step)
 pp=SpinDisk(Metric(R+step,p,K),J,N);mm=SpinDisk(Metric(R-step,p,K),J,N);pred=perturbed_metric(d,pp,mm,step,L,M)
 pp.fit(target,d.val);mm.fit(target,d.val);fd=(trace_matrices(pp)@pp.val.ravel()-trace_matrices(mm)@mm.val.ravel())/(2*step)
 bd=d.boundary();wanted=np.r_[bd['C'][:2],bd['B'][:J+1],R*bd['n'][0]]
 print(json.dumps(dict(angularProjection=float(np.max(abs(wanted-y))),boundaryJacRelative=float(np.linalg.norm(num-D@v)/np.linalg.norm(num)),cutRadiusJacRelative=float(np.linalg.norm(fd-pred)/np.linalg.norm(fd)))))
