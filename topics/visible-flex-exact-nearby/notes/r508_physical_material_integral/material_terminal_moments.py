"""Exact-degree integration of the stored time polynomials on common cells."""
import argparse
import bisect
import json
import mmap
import struct
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss, legvander
from scipy.linalg import svd, svdvals
from material_terminal_p import PolynomialMeridian
from material_terminal_design import grid


class Bank:
    def __init__(self, paths, clock, head, reference=None):
        self.clock=np.asarray(json.loads(Path(clock).read_text()))
        self.head=json.loads(Path(head).read_text())
        self.rows=[];self.maps=[]
        for path in paths:
            with open(path,'rb') as f:
                mm=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)
            self.maps.append(mm)
            if mm[:10]!=b'MTERM001\x08\x04':raise ValueError('invalid eight-channel bank')
            pos=10
            while pos<len(mm):
                values=struct.unpack_from('<10d',mm,pos);pos+=80
                record=[]
                for _ in range(32):
                    n=struct.unpack_from('<H',mm,pos)[0];pos+=2
                    if n>709:raise ValueError('out-of-range Fourier order')
                    record.append((pos,n));pos+=8*n
                self.rows.append((values,len(self.maps)-1,record))
            if pos!=len(mm):raise ValueError('invalid final row')
        self.rows.sort(key=lambda r:r[0][0])
        self.starts=np.array([r[0][0] for r in self.rows])
        if any(a[0][1]!=b[0][0] for a,b in zip(self.rows,self.rows[1:])):raise ValueError('row gap')
        self.current=None
        self.ref=None
        if reference:
            import hashlib
            with open(reference,'rb') as f:
                if hashlib.file_digest(f,'sha256').hexdigest()!='5c5eed1ba6ffd4f89631dc4c887fec1b4eda06c6b4abc256cfad3ef4f84f5f29':
                    raise ValueError('wrong reference coefficients')
            self.ref=np.memmap(reference,dtype='<f8',mode='r',shape=(len(self.clock),8,97,4))
        if self.head['state']!='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203':raise ValueError('wrong reference state')


    def data(self,i):
        if self.current==i:return self.coeff
        v,z,pieces=self.rows[i]
        coeff=np.zeros((4,8,709))
        for j,(offset,n) in enumerate(pieces):
            coeff[j%4,j//4,:n]=np.frombuffer(self.maps[z],'<f8',count=n,offset=offset)
        self.current=i;self.coeff=coeff
        return coeff

    def moments(self,l,r,p):
        # In eta rows a cubic field multiplier meets the two reference
        # quadratic metric controls. Against degree 2p the full degree is
        # at most 2p+5 on a common interval.
        q,w=leggauss(p+3)
        acc=np.zeros((2*p+1,8,709))
        i=bisect.bisect_right(self.starts,l)-1
        k=bisect.bisect_right(self.clock[:,0],l)-1
        if i<0 or k<0:raise ValueError('before bank')
        left=l
        while left<r:
            v=self.rows[i][0];c=self.clock[k]
            right=min(r,v[1],c[1])
            if right<=left:raise ValueError('non-increasing common refinement')
            # Form local coordinates directly from endpoints. At a genuine
            # one-ulp cell, constructing absolute Gauss times loses precision.
            def coords(a,b):
                return ((left-a)+(right-b))/(b-a)+(right-left)/(b-a)*q
            x=coords(l,r);y=coords(v[0],v[1]);z=coords(c[0],c[1])
            powers=np.column_stack((np.ones(len(q)),y,y*y,y*y*y))
            Q=legvander(x,2*p).T * (w*(right-left)/(2*(r-l)))
            b=self.data(i)
            transforms=(Q@powers,(Q*(c[3]+z*(c[4]+z*c[5])))@powers,
                                  (Q*(c[7]+z*(c[8]+z*c[9])))@powers)
            for j,f in enumerate((0,0,0,0,1,2,1,0)):
                acc[:,j,:]+=transforms[f]@b[:,j,:]
            if self.ref is not None:
                old=self.ref[int(c[2]),7,:,:3].T
                low=Q@np.column_stack((np.ones(len(z)),z,z*z))@old
                acc[:,7,:97]+=low-transforms[0]@b[:,7,:97]
            left=right
            if right==v[1]:i+=1
            if right==c[1]:k+=1
        return acc*(2*np.arange(2*p+1)+1)[:,None,None]

    def border_error(self):
        if self.ref is None:return None
        low=0.;high=0.
        for c in self.clock:
            e=self.ref[int(c[2]),7,:,3]
            w=2/(1+9*np.arange(97,dtype=float)**2);w[0]=1
            low+=max(c[1]-c[0],0.)*float(w@(e*e))
        for v,_,_ in self.rows:high+=(v[1]-v[0])*v[9]**2/(1+9*97**2)
        # Each term and both sums are positive, including the row widths.
        fee=1+1e-8
        return [low**.5*fee,high**.5*fee,(low+high)**.5*fee]

    def prepare(self,l,r,p,nodes):
        x=2*nodes-1
        coeff=self.moments(l,r,p)
        self.samples=(legvander(x,2*p)@coeff.reshape(2*p+1,-1)).reshape(len(x),8,709)
        self.times=l+(r-l)*nodes

    def value(self,t):
        i=bisect.bisect_left(self.times,t)
        if i==len(self.times) or self.times[i]!=t:raise ValueError('changed quadrature')
        return self.samples[i],1.,1.


class MomentMeridian(PolynomialMeridian):
    def __init__(self,m,p):
        super().__init__(m,p)
        self.p=p
        x,w=leggauss(2*p+1)
        self.nodes=(1+x)/2;self.weights=w/2
        v=legvander(x,p)
        self.val=np.column_stack([1-self.nodes,self.nodes]+[(v[:,k]-v[:,k-2])/(2*k-1) for k in range(2,p+1)])
        self.der=np.column_stack([-np.ones(len(x)),np.ones(len(x))]+[2*v[:,k-1] for k in range(2,p+1)])

    def element(self,stream,l,r):
        stream.prepare(l,r,self.p,self.nodes)
        return super().element(stream,l,r)


if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('--clock',type=Path,required=True);a.add_argument('--head',type=Path,required=True)
    a.add_argument('--bank',type=Path,action='append',required=True);a.add_argument('--m',type=int,default=354)
    a.add_argument('--reference',type=Path)
    a.add_argument('--model',action='append',required=True)
    z=a.parse_args();bank=Bank(z.bank,z.clock,z.head,z.reference)
    if bank.starts[0]!=bank.head['grid'][0] or bank.rows[-1][0][1]!=bank.head['grid'][-1]:raise ValueError('incomplete annulus')
    print(json.dumps(dict(rows=len(bank.rows),hybridBorderH1Dual=bank.border_error())),flush=True)
    previous=None
    for spec in z.model:
        p,h,outer=spec.split(',');L,R=grid(bank,float(h),float(outer));m=MomentMeridian(z.m,int(p))
        result=m.close(m.half(bank,L,False),m.half(bank,R,True));mat=m.terminal
        row=dict(model=spec,m=z.m,minimum=result['minimum'],fieldMinimum=result['fieldMinimum'],lastFive=result['lastFive'])
        if previous is not None:
            v,_,w=svd(mat,check_finite=False);d=mat-previous
            row.update(difference=float(svdvals(d,check_finite=False)[0]),rightResidual=float(np.linalg.norm(d@w[-1].conj())),leftResidual=float(np.linalg.norm(v[:,-1].conj()@d)))
        print(json.dumps(row),flush=True);previous=mat
