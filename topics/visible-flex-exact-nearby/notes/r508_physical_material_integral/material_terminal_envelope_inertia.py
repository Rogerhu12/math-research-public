"""Float64 inertia probe for a symmetric dilation with two independent physical borders.

The outputs are design data until the factorization rounding and continuous
radial elimination have both been bounded. This uses the reference cap
multipliers and their unperturbed metric/source conventions.
"""
import argparse
import bisect
import json
import math
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor,cho_solve,ldl,solve
from material_terminal_form_change import local_table
from material_terminal_moments import Bank,MomentMeridian,graded_grid

class Arrow(MomentMeridian):
    def __init__(self,m,p,which,local,complete=None):
        super().__init__(m,p)
        self.which=which;self.local=local;self.complete=complete
        self.omega2=(3*np.arange(m+1,dtype=float))**2
        self.minimumBlockPivot=float('inf')
        self.columnTotals=np.zeros(4)
    def element(self,bank,l,r):
        bank.prepare(l,r,self.p,self.nodes)
        i=bisect.bisect_right(bank.starts,l)-1
        j=bisect.bisect_left(bank.starts,r)
        if i<0 or j<=i:raise ValueError('gap in physical coefficient envelope')
        fee=self.local(l,r)+np.max([entry[0][2:6] for entry in bank.rows[i:j]],axis=0)
        a,b,c,d=(fee*(1+1e-12)+1e-140)
        mix=math.sqrt(a/c)
        radial=a+mix*b
        angular=c+b/mix
        self.columnTotals=np.maximum(self.columnTotals,fee)
        charges=None
        if self.complete is not None:
            levels,aux,correction=self.complete
            index=np.searchsorted(levels,l)
            if index==len(aux) or levels[index]!=l or levels[index+1]!=r:raise ValueError('different radial reconstruction')
            radial,angular,d=aux[index]
            if self.which<0:charges=correction[index]
        probe=getattr(self,'signed_subspace',None)
        if probe is not None:
            radial,angular,d=probe.adjust(index,radial,angular,d)
        n=self.m+1;z=list(range(n));p=self.p+1
        K=[[0. for _ in range(p)] for i in range(p)]
        nprobe=0 if probe is None else probe.cols
        physical=getattr(self,"physical_source",None)
        nkeep=2+nprobe
        nsource=nkeep+(0 if physical is None else physical.cols)
        F=[np.zeros((n,nsource)) for i in range(p)];H=np.zeros((nsource,nsource));h=r-l
        for node,w,der,val in zip(self.nodes,self.weights,self.der,self.val):
            D,S,X,flux,value=self.forms(bank,l+h*node)
            D[z,z]-=self.which*radial*self.weight
            X[z,z]-=self.which*(angular*self.omega2+d)*self.weight
            for i in range(p):
                F[i][:,:2]+=w*(der[i]*flux+h*val[i]*value)
                for j in range(i,p):
                    K[i][j]-=w*(der[i]*der[j]/h*D+der[i]*val[j]*S+
                                val[i]*der[j]*S.T+h*val[i]*val[j]*X)
        if probe is not None:
            extra=probe.local_sources(index,h,self.weight)
            for i in range(p):F[i][:,2:nkeep]=extra[i]
        if physical is not None:
            for i in range(p):F[i][:,nkeep:]=physical.body[index,i] / physical.scale
        if charges is not None:
            diag = [self.weight*(c0+self.omega2*(c2+self.omega2*c4)) for c0,c2,c4 in charges]
            if getattr(self, "midpoint_jump", False):
                aa=(diag[0]+diag[1])*.25
                K[0][0][z,z]-=aa
                K[1][1][z,z]-=aa
                K[0][1][z,z]-=(diag[0]-diag[1])*.25
                offset=2
            else:
                offset=0
            for k in range(offset,p):
                K[k][k][z,z]-=diag[k]
        if charges is not None and hasattr(probe,"add_local_radial"):
            probe.add_local_radial(index,self.weight,K)
        for k in range(p-1,1,-1):
            inputs=np.column_stack([K[j][k].T for j in range(k)]+[F[k]])
            factor,lower=cho_factor(K[k][k],lower=True,check_finite=False)
            self.minimumBlockPivot=min(self.minimumBlockPivot,np.min(np.diag(factor))**2)
            y=cho_solve((factor,lower),inputs,check_finite=False);yf=y[:,k*n:]
            H-=F[k].T@yf
            for i in range(k):
                F[i]-=K[i][k]@yf
                for j in range(i,k):K[i][j]-=K[i][k]@y[:,j*n:(j+1)*n]
        return K[0][0],K[0][1],K[1][1],F[0],F[1],H

def diagonal_signs(a):
    L,D,perm=ldl(a,lower=True,hermitian=True,check_finite=False)
    negative=0;low=float('inf');k=0
    while k<len(D):
        if k+1<len(D) and D[k,k+1]!=0.:
            eig=np.linalg.eigvalsh(D[k:k+2,k:k+2]);k+=2
        else:eig=[D[k,k]];k+=1
        if any(x==0. for x in eig):raise ArithmeticError('zero floating pivot')
        negative+=sum(x<0. for x in eig);low=min(low,min(abs(x) for x in eig))
    return int(negative),low

def sweep(bank,rows,which,complete=None,cut=None,midpoint_jump=False,checkpoints=None,signed_subspace=None,physical_source=None):
    p,m=6,354;n=m+1
    E=Arrow(m,p,which,rows,complete)
    E.midpoint_jump=midpoint_jump
    E.signed_subspace=signed_subspace
    E.physical_source=physical_source
    first_source=2+(0 if signed_subspace is None else signed_subspace.cols)
    nphysical=0 if physical_source is None else physical_source.cols
    count=first_source+nphysical+2
    L,R=graded_grid(bank,.000875,.012);nodes=np.r_[L,R[-2::-1]]
    if complete is not None:nodes=complete[0]
    if physical_source is not None and (complete is None or physical_source.body.shape[:3]!=(len(nodes)-1,p+1,n)):
        raise ValueError("external load must use the complete physical meridian grid")
    anchor=bank.head['grid'][bank.head['anchor']]
    a=.43;j=np.arange(n);anchor_test=(1-a*a)*j*a**np.maximum(0,j-1)
    K=np.diag(.225620999*3*j*E.weight)
    if cut is not None:K+=np.diag(which*cut[0]*np.sqrt(1+9*j*j)*E.weight)
    C=np.zeros((n,count));C[0,-2]=1.
    if physical_source is not None:C[:,first_source:first_source+nphysical]+=physical_source.cut[0]/physical_source.scale
    H=np.zeros((count,count));neg=0;small=float('inf')
    if checkpoints is not None:checkpoints.mkdir(parents=True,exist_ok=True)
    for i,(l,r) in enumerate(zip(nodes,nodes[1:])):
        if checkpoints is not None and i%64==0:
            np.savez(checkpoints/f"state-{i:04d}.npz",graph=K,columns=C,port=H,index=i,negative=neg)
        ll,lr,rr,fl,fr,hh=E.element(bank,l,r)
        C[:,:-2]+=fl;H[:-2,:-2]+=hh
        if l==anchor:C[:,-1]+=anchor_test
        block=K+ll;v,lo=diagonal_signs(block);neg+=v;small=min(small,lo)
        y=solve(block,np.column_stack((lr,C)),assume_a='sym',check_finite=False)
        H-=C.T@y[:,n:]
        C=-lr.T@y[:,n:];C[:,:-2]+=fr
        K=rr-lr.T@y[:,:n];K=(K+K.T)*.5
        if (i+1)%450==0:print(json.dumps(dict(processed=i+1,negative=neg)),flush=True)
    K+=np.diag(.143429934*3*j*E.weight);C[0,-2]-=1.
    if physical_source is not None:C[:,first_source:first_source+nphysical]+=physical_source.cut[1]/physical_source.scale
    if cut is not None:K+=np.diag(which*cut[1]*np.sqrt(1+9*j*j)*E.weight)
    v,lo=diagonal_signs(K);neg+=v;small=min(small,lo)
    H-=C.T@solve(K,C,assume_a='sym',check_finite=False)
    return dict(model='P6,.000875,.012,graded',which=which,panels=len(nodes)-1,
        fieldSize=((len(nodes)-1)*p+1)*n,negative=neg,referencePortSchur=((H+H.T)*.5).tolist(),
        minRawBlockPivot=small,minInteriorCholeskyPivot=E.minimumBlockPivot,
        maximumFieldFees=E.columnTotals.tolist(),
        omitted='cap changes, column perturbations, radial variational defect and rounding of the design factors')

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--clock',type=Path,required=True)
    a.add_argument('--head',type=Path,required=True);a.add_argument('--bank',type=Path,action='append',required=True)
    a.add_argument('--low-border',type=Path,action='append',required=True)
    a.add_argument('--high-border',type=Path,action='append',required=True)
    a.add_argument('--local',type=Path,required=True)
    a.add_argument('--which',type=int,choices=[-1,1],required=True);a.add_argument('--out',type=Path,required=True)
    z=a.parse_args();B=Bank(z.bank,z.clock,z.head,None,z.low_border,z.high_border)
    if B.starts[0]!=B.head['grid'][0] or B.rows[-1][0][1]!=B.head['grid'][-1]:raise ValueError('incomplete meridian')
    result=sweep(B,local_table(z.local),z.which);z.out.write_text(json.dumps(result)+'\n');print(json.dumps(result))
