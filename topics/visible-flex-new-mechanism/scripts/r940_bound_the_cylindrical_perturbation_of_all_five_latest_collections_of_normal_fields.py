"""Enclose the regularized cylindrical changes from the actual sparse cubic fields."""
import json,hashlib
from pathlib import Path
import numpy as np
out={}
def report(tag,**kw):
 out[tag]=kw
 print(tag,json.dumps(kw,default=float),flush=True)
def compact_bound():
 from itertools import product
 from fractions import Fraction
 from math import comb
 # Exact Bernstein norm bound for the sum of the absolute interior cardinals.
 leb=0
 for h in range(8):
  for i in range(5):
   tot=0
   for j in [1,2,3]:
    a=0
    for pick in product([0,1],repeat=4):
     if sum(pick)!=i:continue
     b=Fraction(1)
     for r,k in zip(pick,[k for k in range(5) if k!=j]):
      b*=(Fraction(h+r,2)-k)/(j-k)
     a+=b
    tot+=abs(a)/comb(4,i)
   leb=max(leb,tot)
 assert leb<2
 report("CARDINAL",upper=str(leb))
 sums=np.zeros((8,8))
 for path,sha,n,m,mode,keys in [["physical-local-foci.npz","b28ec752e68f9e0544162985e8c9a0d1beb9dd1f1b4c3c7e63d70d2ea08d20e6",384,240,1,[2,7]],["incremental-local-foci.npz","38793bb79b36b5401e52e3fc4016fab11c313fcd941a3c1b0e707cd036c1f6a9",384,240,0,[2,7]],["six-local-foci.npz","ea655421e7affd66b4b310bfc4375dff3032a3a7e5607d5527192801b3b14b3a",384,240,0,[0,1,3,4,5,6]],["corner-foci.npz","03b8f48b2c7bb7ede535521aa3ede507ac3021100f08715319bf273958dbba55",768,480,2,[7]],["paired-foci.npz","8428dcb3f650fea4f61cfd211508de9fdac491146a2e1c2a0ee2e8e397ee19a3",768,480,2,[1,7]]]:
  p=Path(path)
  assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
  d=np.load(p,allow_pickle=False)
  for j in keys:
   ix=d['ix'+str(j)]
   assert len(ix)==len(np.unique(ix))
   x=d['x'+str(j)]
   h=d['orientation'+str(j)]
   assert x.dtype==h.dtype==np.float64 and np.all(abs(x)<20) and np.all(abs(h)<.001)
   f=np.zeros((3*(n+1)*(m+1),3))
   f[ix,:]=x[:,None]*h
   F=f.reshape(3,n+1,m+1,3).transpose(0,3,1,2)
   if mode==1:
    F[:,:,:2,:2]=0.;F[:,:,:2,-2:]=0.
   if mode==2:
    for axis,col,r in [(0,0,1),(1,-1,-1)]:
     F[:,axis,0,col]=-.5*(F[:,axis,0,col+r]+F[:,axis,1,col])-.25*F[:,axis,1,col+r]
   def has_zero_product(mask):
    # Verify vanishing by checking factors, independently of any floating product.
    for k,l in zip(*np.nonzero(mask.reshape((-1,3))[ix])):
     assert x[k]==0. or h[k,l]==0.
   mask=np.zeros_like(F,dtype=bool)
   mask[:,:,n-2:,:]=True
   mask[:,2,0,:]=True;mask[:,0,:,-1]=True;mask[:,1,:,0]=True
   if mode==0:
    mask[:,:,:2,:2]=True;mask[:,:,:2,-2:]=True
   has_zero_product(mask.transpose(0,2,3,1))
   assert np.max(abs(F))<.001
   # Mirror differences have the same absolute value as the closest one here.
   # If row i is active then rho >= (n-i-2)/n.
   def rate(A,p):
    t=np.max(abs(A[:,:n-2,:]),axis=(0,2))+1.e-16
    r=(n-2-np.arange(n-2,dtype=float))/n
    return np.max(t/r**p)*(1.+1.e-10)
   vals=[rate(F[:,k],1) for k in [0,1]]
   vals+=[n/2*rate(np.diff(F[:,k],axis=1),int(k==2)) for k in range(3)]
   vals+=[2.*m/3*rate(np.diff(F[:,k],axis=2),1+int(k==2)) for k in range(3)]
   sums[j]+=2*np.array(vals)
 report("COMPACT",maxima=[float(v.max()+1.e-12) for v in sums],
    upper=float(np.max(sums)+1.e-12))
 assert np.max(sums)+1.e-12<.003


compact_bound()
Path("compact-check.json").write_text(json.dumps(out,sort_keys=True))
