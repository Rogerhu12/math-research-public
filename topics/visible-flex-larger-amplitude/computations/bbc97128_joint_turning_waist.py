"""Eleven free planar waist harmonics in the entire world map, preserving its perimeter, axis gap and Gauss jet."""
import json
from fractions import Fraction as Q
import numpy as np
from scipy import sparse
from bbc97128_crossed_cap_body import Model
from bbc97128_radius_waist_choices import planar,positive_bounds
from bbc97128_cap_order_three import quint
from bbc97128_smooth_waist_metric import Smooth

class Joint(Model):
    def __init__(self,ref,data,k,j):
        super().__init__(ref,data,k,j);self.reference=Smooth(ref,512)
    def release(self):
        self.basec=list(map(Q,self.recipe['radius_coefficients']));M=len(self.basec)-1;self.nd=M-1
        ds=[];chg=[];base=np.asarray(planar(self.basec),dtype=object);I=lambda j:Q(2,1-4*j*j) if j%2 else Q(0)
        for j in range(2,M+1):
            c=self.basec.copy();c[j]+=1;c[1]-=I(j)/I(1);ds.append(np.asarray(planar(c),dtype=object)-base)
            chg.append(np.asarray(c,dtype=object)-self.basec)
        self.chg=np.asarray(chg,dtype=object).T;D=np.asarray(ds,float).transpose(1,2,0)
        kn=self.B.t;g=np.array([np.mean(kn[i+1:i+4]) for i in range(len(kn)-4)])
        P=np.array([sum(kn[i+p]*kn[i+q] for p,q in [(1,2),(1,3),(2,3)]) for i in range(len(g))])
        cut=1-quint(np.clip((g-.09)/.34,0.,1.))[0];old=self.next;cols=[];rows=[]
        for c,k,A,p,idx in self.rows:
            if c and k<=25:
                j=(k-1)//2;aK=self.waist.v**2*self.waist.K
                W=cut[:,None]*(D[c-1,j]+(self.l**2*aK/6)*P[:,None]*D[c+1,j])
                act=np.flatnonzero(abs(W).max(axis=0)>1e-16);A=np.column_stack((A,W[:,act]))
                idx=np.r_[idx,np.arange(self.next,self.next+len(act))];self.next+=len(act);cols.extend(act)
            rows.append((c,k,A,p,idx))
        self.rows=rows;C=sparse.coo_matrix((np.ones(len(cols)),(np.arange(len(cols)),cols)),shape=(self.next-old,self.nd))
        self.T=sparse.block_diag((self.T,C),format='csr');self.xp=np.r_[self.xp,np.zeros(self.next-old)]
        self.grid=np.unique(np.r_[0.,self.grid]);self.rings=None
        self.cs=np.cos(2*np.arange(M+1)[:,None]*np.linspace(0,np.pi/2,1025))
        self.dmat=np.asarray(self.chg,float);self.c0=np.asarray(self.basec,float);self.c0[0]=self.waist.r
    def residual(self,z):
        c=self.c0+self.dmat@z[-self.nd:];v=c@self.cs
        err=np.pi/(4*(self.cs.shape[1]-1))*np.sum(2*np.arange(len(c))*abs(c))
        if v.min()-err<=.257 or v.max()+err>=2.57:return np.array([1.e9])
        return super().residual(z)
    def write(self,z,path):
        rnd=lambda v:Q(round(v*2**45),2**45)
        dy=np.asarray([rnd(v) for v in z[-self.nd:]],dtype=object)
        c=list(np.asarray(self.basec,dtype=object)+self.chg@dy);y,zz,ny,nz=planar(c)
        w=self.waist;delta=w.r-float(c[0]);Y=np.asarray(ny,float);Z=np.asarray(nz,float);Y[0]+=delta;Z[0]-=delta
        change=sum(abs(a-b) for a,b in zip(c,self.basec))
        lo=Q(self.recipe['monotone_radius_dot_lower'])-change;hi=Q(self.recipe['curvature_radius_upper'])+change
        if lo<=Q(1,25):
            try:lo,hi=positive_bounds(c,512)
            except ArithmeticError:lo,hi=positive_bounds(c,8192)
        d=dict(**self.recipe);d.update(turning_angle_radius='joint-finite-radius',radius_coefficients=list(map(str,c)),
            gamma_y=list(map(str,y)),gamma_z=list(map(str,zz)),acc_y=list(map(str,map(rnd,w.v*w.v*w.K*Y))),
            acc_z=list(map(str,map(rnd,w.v*w.v*w.K*Z))),monotone_radius_dot_lower=str(lo),
            determinant_lower=str(lo**2),curvature_radius_upper=str(hi),physical_radius_band='13/40-arclength-quintic')
        old=self.recipe;self.recipe=d
        try:super().write(z,path)
        finally:self.recipe=old
