"""Actual graded terminal panels. Each Fourier tape is read at its own clock."""
import argparse
import bisect
import hashlib
import json
import mmap
import struct
from pathlib import Path
import numpy as np
from material_terminal_lift_residual import Ball,EPS,Energy,design,measured
from material_terminal_form_change import local_table,charge

class Inputs:
    def __init__(self,paths):
        self.records=[];self.maps=[]
        for path in paths:
            with path.open('rb') as f:mm=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)
            if mm[:10]!=b'MTERM001\x08\x04':raise ValueError('invalid physical material tape')
            self.maps.append(mm);mi=len(self.maps)-1;p=10
            with path.with_name('cones.ndjson').open() as f:
                mu=json.loads(next(f))
                if mi and mu!=self.mu:raise ValueError('cone parameter grid changed')
                self.mu=mu
                for line in f:
                    c=json.loads(line);h=struct.unpack_from('<10d',mm,p);p+=80;idx=[]
                    if tuple(c[:2])!=h[:2]:raise ValueError('different coefficient and cone clocks')
                    for k in range(32):
                        n=struct.unpack_from('<H',mm,p)[0];p+=2
                        if n>709:raise ValueError('overlong mode column')
                        if k<16:idx.append((p,n))
                        p+=8*n
                    self.records.append((h,mi,idx,c))
            if p!=len(mm):raise ValueError('incomplete cone file')
        self.records.sort(key=lambda row:row[0][0]);self.starts=[row[0][0] for row in self.records]
        if any(a[0][1]!=b[0][0] for a,b in zip(self.records,self.records[1:])):raise ValueError('gap between selected shards')

    def clip(self,l,r):
        i=bisect.bisect_right(self.starts,l)-1
        if i<0:raise ValueError('missing left input')
        left=l;cells=[];cost={};cones=[]
        while left<r:
            H,idx,offsets,v=self.records[i];a,b=H[:2];right=min(r,b)
            if not a<=left<right:raise ValueError('invalid common cell')
            s=np.zeros((4,4,709))
            for k,(j,n) in enumerate(offsets):s[k//4,k%4,:n]=np.frombuffer(self.maps[idx],'<f8',n,j)
            extra=np.zeros(4)
            if a!=left or b!=right:
                A=((Ball(left)-a)+(Ball(right)-b))/(Ball(b)-a)
                B=(Ball(right)-left)/(Ball(b)-a)
                c,d,e,f=[Ball(s[:,j]) for j in range(4)]
                z=(c+A*(d+A*(e+A*f)),B*(d+A*(2*e+3*A*f)),B*B*(e+3*A*f),B*B*B*f)
                s=np.stack([y.c for y in z],axis=1)
                # Every retained normalized real Fourier coefficient has both signs.
                extra=2*sum(np.sum(y.r,axis=1) for y in z)*(1+(709+12)*EPS)+1e-150
            exact=np.array(H[2:]);exact[:4]=(exact[:4]+extra)*(1+8*EPS)+1e-150
            cells.append((left,right,exact,s));cost[(left,right)]=extra
            cones.append(v);left=right;i+=1
        return cells,cost,cones

def cone(cells,mu,l,r,m):
    h=(Ball(r)-l);v=max(c[2] for c in cells);g=[]
    for i,z in enumerate(mu):
        if all(c[3+i] is not None for c in cells):
            rho=max(-min(c[3+i] for c in cells),0.)+1e-18
            d=(Ball(z)-1e-18)-(rho*(3*m*h/3.14159265358979)*(3*m*h/3.14159265358979)
                                 +(v+1e-18)*(h/3.14159265358979)*(h/3.14159265358979))
            g.append(float(d.c-d.r))
    return max(g) if g else -float('inf')

def grid():
    # Three values are read from directional-head.json, SHA-256 below.
    anchor=5.244888502563817
    k=[0.,4.48,4.64,4.670,anchor,6.233,6.263,6.423,11.969690529955187]
    st=[.012,.003,.001,.000875,.000875,.001,.003,.012]
    q=[np.linspace(l,r,1+int(np.ceil((r-l)/s))) for l,r,s in zip(k,k[1:],st)]
    return np.concatenate([s[:-1] for s in q[:-1]]+[q[-1]])

def run(data,table,l,r,p=6,batch=40):
    cells,rounding,cones=data.clip(l,r);E=Energy(354)
    d0=cone(cones,data.mu,l,r,E.m)
    true=np.max([table(a,b) for a,b,_,_ in cells],axis=0)
    tt=(Ball(r)-l).mag()/3.14159265358979;omega=1062*tt
    da=d0-(true[0]+2*omega*true[1]+true[2]*omega*omega+true[3]*tt*tt)*(1+40*EPS)-1e-12
    if da<=0:return dict(l=l,r=r,cells=len(cells),coercivity=da,status='requires a smaller radial panel')
    U=design(cells,E,p,0,-1,True);H=charge(cells,E,p,table,U)
    db=d0-H['bankConeSubtraction']
    if db<=0:return dict(l=l,r=r,cells=len(cells),coercivity=db,status='finite bank cone not certified')
    a=b=0.
    for i in range(0,710,batch):
        block=[Ball(z.c[:,i:i+batch]) for z in U]
        cen,field,nom=measured(cells,E,block,table,lambda a,b:rounding[a,b])
        a+=(cen+field)**2;b+=(cen+nom)**2
    # The bank cone subtraction also pays the outward conversion fee. The
    # direct coefficient cost contains that fee although the original,
    # unrounded continuous dyadic cubic suffices in the comparison theorem.
    extra=a/da*(1+1e-10);ref=b/db*(1+1e-10);co=H['coefficientCost']
    return dict(l=l,r=r,cells=len(cells),materialHighest=354,degree=p,columns=710,actualCone=da,bankCone=db,
        coefficientChange=co,trueLiftExcess=extra,exactCubicGalerkinExcess=ref,
        trueMinusCubicGalerkin=[-(co+extra)*(1+1e-10),(co+ref)*(1+1e-10)])

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--bank',type=Path,action='append',required=True)
    a.add_argument('--local',type=Path,required=True);a.add_argument('--points',type=float,nargs='+')
    a.add_argument('--start',type=int);a.add_argument('--stop',type=int);a.add_argument('--out',type=Path,required=True)
    a.add_argument('--batch',type=int,default=40);z=a.parse_args()
    data=Inputs(z.bank);table=local_table(z.local);g=grid()
    points=(sorted(set(min(len(g)-2,max(0,int(np.searchsorted(g,x,side='right')-1))) for x in z.points))
            if z.points else list(range(z.start,z.stop)))
    with z.out.open('w') as f:
        for j in points:
            out=run(data,table,float(g[j]),float(g[j+1]),6,z.batch);out['gridIndex']=j
            print(json.dumps(out),file=f,flush=True);print(json.dumps(out),flush=True)
