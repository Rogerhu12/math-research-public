"""Radial Parseval terms of a frozen threefold waist reference made from its physical literal tensor."""
import importlib.util
from pathlib import Path
import numpy as np
sp=importlib.util.spec_from_file_location('tensor',Path(__file__).with_name('3f95_short_waist_child_tensor_bounds.py'));T=importlib.util.module_from_spec(sp);sp.loader.exec_module(T)
S=T.S;I,rat=S.I,S.rat
def parity(path):
    f=np.load(path);m=len(f['ks']);c=f['c'].reshape(int(f['spans'])-1,2*m+1,3)
    # Reflection u -> -u makes every mixed angular mean exactly zero.
    if np.any(c[:,:m+1,1]!=0) or np.any(c[:,m+1:][:,:,[0,2]]!=0):raise ValueError('reference is not exactly reflection-symmetric')
def column(a):return I(a.l[...,None],a.h[...,None])
def put(n,arrays):
    lo=np.zeros((n[0],n[1],3));hi=lo.copy()
    for k,axis,z in arrays:
        lo[:,k,axis]=np.broadcast_to(z.l,(n[0],1))[:,0];hi[:,k,axis]=np.broadcast_to(z.h,(n[0],1))[:,0]
    return I(lo,hi)
def ring_sum(a):
    # Entrywise outward sums. Indices (constant, cosines, sines, xyz).
    v=sum(a[:,0,j] for j in range(3))
    for k in range(1,a.l.shape[1]):
        v+=sum(a[:,k,j] for j in range(3))/2
    return column(v)
def correction(phys,mat,m):
    r,rv,rvv,z,zv,zvv,B,Bv,Bvv,C,Cv,Cvv=phys;ep=rat(S.eps)
    c,cs,css=mat;n=(len(c.l),1+2*m)
    V=put(n,[(1,0,rv),(m+1,1,rv),(0,2,zv),(4,0,-ep*Bv),(m+4,1,-ep*Bv),
             (2,0,-2*ep*Bv),(m+2,1,2*ep*Bv),(3,2,ep*Cv)])
    U=put(n,[(m+1,0,-r),(1,1,r),(m+4,0,4*ep*B),(m+2,0,4*ep*B),
             (4,1,-4*ep*B),(2,1,4*ep*B),(m+3,2,-3*ep*C)])
    cu_l=np.zeros_like(c.l);cu_h=cu_l.copy()
    for k in range(1,m+1):
        a=k*c[:,m+k];b=-k*c[:,k];cu_l[:,k],cu_h[:,k]=a.l,a.h;cu_l[:,m+k],cu_h[:,m+k]=b.l,b.h
    cu=I(cu_l,cu_h)
    return ring_sum(2*V*cs+cs.square()),ring_sum(2*U*cu+cu.square())
