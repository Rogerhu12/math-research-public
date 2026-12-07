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


class Border:
    def __init__(self,paths,first,last):
        self.first=first;self.last=last;self.rows=[];self.maps=[];self.index=None
        unique={}
        for path in paths:
            with open(path,'rb') as f:mm=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)
            self.maps.append(mm);k=len(self.maps)-1
            expected=b'KWB00001' if first==0 else b'KWB09701'
            if mm[:8]!=expected:raise ValueError('invalid border tape')
            pos=8
            while pos<len(mm):
                l,r,e=struct.unpack_from('<3d',mm,pos);pos+=24;parts=[]
                if not(l<r and np.isfinite(e) and e>=0) or l in unique:raise ValueError('overlap or invalid border')
                for _ in range(4):
                    n=struct.unpack_from('<H',mm,pos)[0];pos+=2
                    if n>last-first:raise ValueError('invalid Fourier order in border tape')
                    parts.append((pos,n));pos+=8*n
                unique[l]=(l,r,e,k,parts)
            if len(mm)!=pos:raise ValueError('incomplete border row')
        self.rows=sorted(unique.values());self.starts=[r[0] for r in self.rows]
        if not self.rows or any(a[1]!=b[0] for a,b in zip(self.rows,self.rows[1:])):raise ValueError('gap in border tape')

    def data(self,j):
        if j!=self.index:
            l,r,e,k,parts=self.rows[j]
            self.center=np.zeros((4,self.last-self.first))
            for i,(p,n) in enumerate(parts):self.center[i,:n]=np.frombuffer(self.maps[k],'<f8',count=n,offset=p)
            self.index=j
        return self.center

    def moments(self,l,r,p,x,w):
        # Field/border centers are independent tapes, so their time moments
        # can be integrated independently even when the knots interlace.
        out=np.zeros((2*p+1,self.last-self.first));j=bisect.bisect_right(self.starts,l)-1;lo=l
        while lo<r:
            a,b,*_=self.rows[j];hi=min(r,b)
            if hi<=lo:raise ValueError('invalid border edge')
            t=((lo-l)+(hi-r))/(r-l)+(hi-lo)/(r-l)*x
            z=((lo-a)+(hi-b))/(b-a)+(hi-lo)/(b-a)*x
            q=legvander(t,2*p).T*(w*(hi-lo)/(2*(r-l)))
            out+=(q@np.column_stack((np.ones(len(x)),z,z*z,z*z*z)))@self.data(j)
            lo=hi;j+=1
        return out


class Bank:
    def __init__(self, paths, clock, head, reference=None, low=None, high=None):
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
        self.borders=[]
        if low:self.borders.append(Border(low,0,97))
        if high:self.borders.append(Border(high,97,355))
        if any(v.rows[0][0]!=self.rows[0][0][0] or v.rows[-1][1]!=self.rows[-1][0][1] for v in self.borders):raise ValueError("incomplete border domain")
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
        for v in self.borders:acc[:,7,v.first:v.last]=v.moments(l,r,p,q,w)
        return acc*(2*np.arange(2*p+1)+1)[:,None,None]

    def border_error(self):
        if len(self.borders)==2:
            ez=[sum((r-l)*e**2 for l,r,e,_,_ in b.rows)/(1+9*b.first**2) for b in self.borders]
            return [np.sqrt(v)*(1+1e-8) for v in ez+[sum(ez)]]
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


def cone_test(paths,L,R,m,p):
    mus=None;cells=[]
    for path in paths:
        with path.with_name('cones.ndjson').open() as source:
            mu=json.loads(next(source))
            if mus is None:mus=mu
            if mu!=mus:raise ValueError('incompatible Dirichlet comparison parameters')
            cells.extend(json.loads(row) for row in source)
    cells.sort(key=lambda a:a[0]);starts=[row[0] for row in cells]
    if any(a[1]!=b[0] for a,b in zip(cells,cells[1:])):raise ValueError('gap in Dirichlet cones')
    points=np.r_[L,R[-2::-1]]
    reports=[]
    for pdiv in (3.14159265358979,2*p-1):
        lower=[];failed=[]
        for l,r in zip(points,points[1:]):
            i=bisect.bisect_right(starts,l)-1;j=bisect.bisect_left(starts,r)
            if i<0 or j<=i:raise ValueError('invalid cone domain')
            a=cells[i:j];h=(r-l)*(1+1e-14);w=(h/pdiv)**2
            v=max(row[2] for row in a)+1e-18
            vals=[]
            for k,mu in enumerate(mus):
                if all(row[k+3] is not None for row in a):
                    g=max(0.,-min(row[k+3] for row in a))+1e-18
                    vals.append(mu-w*((3*m)**2*g+v))
            if not vals:lower.append(None);failed.append(float(l));continue
            val=max(vals)-4.5e-6*(1+w*(1+(3*m)**2))
            val-=1e-11*(1+abs(val)+w*(1+(3*m)**2))
            lower.append(val)
            if val<=0:failed.append(float(l))
        reports.append(dict(verifiedPositive=len(lower)-len(failed),panels=len(lower),
            minimum=min(x for x in lower if x is not None),failedFirst=failed[:8]))
    return reports


def graded_grid(bank,spacing,outer):
    src=bank.head['grid'];mid=src[bank.head['anchor']]
    knots=[src[0],4.48,4.64,4.670,mid,6.233,6.263,6.423,src[-1]]
    steps=[outer,.003,.001,spacing,spacing,.001,.003,outer]
    g=[np.linspace(l,r,1+int(np.ceil((r-l)/h))) for l,r,h in zip(knots,knots[1:],steps)]
    return np.concatenate([x[:-1] for x in g[:3]]+[g[3]]),np.concatenate([x[:-1] for x in g[4:7]]+[g[7]])[::-1]


if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('--clock',type=Path,required=True);a.add_argument('--head',type=Path,required=True)
    a.add_argument('--bank',type=Path,action='append',required=True);a.add_argument('--m',type=int,default=354)
    a.add_argument('--reference',type=Path);a.add_argument('--low-border',type=Path,action='append');a.add_argument('--high-border',type=Path,action='append')
    a.add_argument('--save',type=Path)
    a.add_argument('--model',action='append',required=True)
    z=a.parse_args();bank=Bank(z.bank,z.clock,z.head,z.reference,z.low_border,z.high_border)
    if bank.starts[0]!=bank.head['grid'][0] or bank.rows[-1][0][1]!=bank.head['grid'][-1]:raise ValueError('incomplete annulus')
    print(json.dumps(dict(rows=len(bank.rows),hybridBorderH1Dual=bank.border_error())),flush=True)
    previous=None
    for spec in z.model:
        pieces=spec.split(',');p,h,outer=pieces[:3]
        L,R=grid(bank,float(h),float(outer)) if len(pieces)==3 else graded_grid(bank,float(h),float(outer))
        print(json.dumps(dict(model=spec,lockedFullAndComplementCones=cone_test(z.bank,L,R,z.m,int(p)))),flush=True)
        m=MomentMeridian(z.m,int(p))
        result=m.close(m.half(bank,L,False),m.half(bank,R,True));mat=m.terminal
        if z.save:
            z.save.mkdir(parents=True,exist_ok=True)
            np.save(z.save/('terminal-'+spec+'.npy'),mat)
        row=dict(active=result['active'],model=spec,m=z.m,minimum=result['minimum'],fieldMinimum=result['fieldMinimum'],lastFive=result['lastFive'])
        if previous is not None:
            v,_,w=svd(mat,check_finite=False);d=mat-previous
            row.update(difference=float(svdvals(d,check_finite=False)[0]),rightResidual=float(np.linalg.norm(d@w[-1].conj())),leftResidual=float(np.linalg.norm(v[:,-1].conj()@d)))
        print(json.dumps(row),flush=True);previous=mat
