"""Release both Fourier phases at every C3-compatible angular frequency and recover the curved branches."""
import argparse
import hashlib
import importlib
import json
from pathlib import Path

import numpy as np
from scipy.sparse import vstack

T=importlib.import_module('2026-12-02-2f975-fixed-three-sector-spacetime-steps')
G,A,D,S=T.G,T.A,T.D,T.S

class Modes:
    def __init__(self,phy,h):
        self.phy=phy;self.h=h
    def angular(self,u,b):
        a=self.phy.angular(u,b)
        # Dividing a first angular derivative by the positive wavenumber
        # yields the other real member of the same C3 representation.
        k=np.arange(1,self.phy.n)
        q=self.phy.angular(u,b+1)[:,1:]/k[None,:,None]
        both=np.concatenate((a,q),axis=1)
        return np.concatenate([weight*both for weight in T.time_columns(self.h)],axis=1)

class Family(T.Family):
    def __init__(self,base,n,k,c):
        self.base=base;self.original=base.original;self.m=base.m
        self.s,self.phy,self.ix=T.space(base,n,k)
        self.c=c;self.metric_id=base.metric_id
        if c.shape!=(int(self.ix.sum()),2*(2*self.phy.n-1)):raise ValueError('C3 tensor shape')
        self.physical=S.key(dict(parent=base.physical,metric=base.metric_id,source=S.sha(__file__),
            controls=hashlib.sha256(c.tobytes()).hexdigest(),spans=n,degree=k))
    def six(self,j,x,u,h=0.):
        p=self.base.six(j,x,u,h)
        if j not in (0,1,4,5):return p
        rb=T.radial(self.s,self.ix,self.base,j,x)
        az=[Modes(self.phy,h).angular(u-h,k) for k in range(3)]
        for i,(a,b) in enumerate(A.W.JET):
            p[i]+=np.einsum('ri,id,udk->ruk',rb[a],self.c,az[b],optimize=True)@T.rot(h)
        return p

def load(native,ref,overlay,packet):
    with np.load(packet,allow_pickle=False) as z:
        base=S.Family(native,ref,overlay,float(z['k']))
        f=Family(base,int(z['spans']),int(z['degree']),z['c'])
        if f.physical!=str(z['physical']) or f.metric_id!=str(z['metric']):raise ValueError('wrong released C3 archive')
    return f

def promote(c,n):
    # Each time fiber is (even[0:k+1], odd[1:k+1]).
    d=np.zeros((len(c),2*(2*n-1)))
    d[:,:n]=c[:,:n];d[:,2*n-1:3*n-1]=c[:,n:]
    return d

def makegrid(base,s,phy,ix,spec):
    nr,nu,off,h,wide=spec
    g=T.grid(base,s,phy,ix,nr,nu,off,h,wide)
    g.harm=[Modes(phy,h).angular(g.u,k) for k in range(3)]
    return g

def band(base,s,phy,ix,h,nr,nu):
    b=T.FullSectorBands(base,s,phy,ix,h,nr,nu)
    angles=np.linspace(0,2*np.pi/3,nu+1);az=[Modes(phy,h).angular(angles,k) for k in range(3)]
    b.blocks=[(r,az,y) for r,old,y in b.blocks]
    return b

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('native','reference','overlay','previous','out'):p.add_argument(k,type=Path)
    p.add_argument('--steps',type=int,default=8);p.add_argument('--floor',type=float,default=.00024)
    p.add_argument('--damping',type=float,default=3e-7)
    z=p.parse_args();old=T.load(z.native,z.reference,z.overlay,z.previous);base=old.base
    s,phy,ix=old.s,old.phy,old.ix;n=phy.n;c=promote(old.c,n);z.out.mkdir(exist_ok=True,parents=True)
    specs=[(256,103,0.,0.,False),(256,106,.5,0.,False),(268,109,.217,0.,False),
        (521,129,.7291,0.,False),(601,143,.3511,0.,False),(757,157,.417,0.,False),
        (257,108,.411,np.pi/9,True),(287,107,.333,np.pi/6,True),
        (311,119,.283,np.pi/3,True),(369,127,.619,np.pi/14,True),
        (411,137,.517,0.,True),(313,113,.862,5*np.pi/18,True)]
    grids=[makegrid(base,s,phy,ix,q) for q in specs]
    hs=[0.,np.pi/9,np.pi/6,np.pi/3]
    guard=[band(base,s,phy,ix,h,9,119) for h in hs]
    hold=[band(base,s,phy,ix,h,17,227) for h in hs]
    def lowest(y):
        return min(v for b in hold for v in b.data(y))
    def say(st,**kw):print(json.dumps(dict(stage=st,**kw)),flush=True)
    rows=[g.score(c)[0] for g in grids];origin=max(r['peak'] for r in rows)
    say('start',parent=old.physical,metric=base.metric_id,peak=origin,controls=c.size,low=lowest(c),specs=specs)
    for i in range(z.steps):
        bb=lowest(c);peak=max(r['peak'] for r in rows)
        data=[b.data(c,True) for b in guard];val=np.concatenate([x[1] for x in data])
        jj=vstack([x[2] for x in data],format='csr');del data
        gap,jk=G.curvature_constraints(grids,c,2.683)
        val=np.r_[val,z.floor+gap];jj=vstack([jj,jk],format='csr');del jk
        best=None
        for power in (2.,8.):
            op=D.System([grids[j] for j in (0,6,7,8)],c,power,z.damping)
            dc,info,sc,fac=op.solve_banded(return_factor=True)
            for raw in (dc,np.zeros_like(c)):
                d,ncut=G.protect(raw,val,jj,sc,fac,z.floor)
                for alpha in (1.,.65,.4,.22,.12,.06,.03,.012,.005,.002):
                    y=c+alpha*d;lo=lowest(y)
                    settling=bb<z.floor
                    if settling and lo<=bb+1e-8:continue
                    if not settling and lo<z.floor:continue
                    bound=origin*1.45 if settling else peak
                    rr=[]
                    for g in grids:
                        row=g.score(y)[0]
                        if row['peak']>=bound or row['K']>=2.7 or row['support']<=.370 or row['offset']>=1.8 or row['rho']<=.4 or row['D']>=3.70:break
                        rr.append(row)
                    if len(rr)!=len(grids):continue
                    value=max(r['peak'] for r in rr)
                    score=(max(0.,z.floor-lo),value)
                    if best is None or score<best[0]:best=score,y,rr,lo,alpha,power,ncut
                    if lo>=z.floor:break
            del op
        if best is None:say('stop',step=i+1,peak=peak,low=bb);break
        score,c,rows,lo,alpha,power,ncut=best
        f=Family(base,s.spans,n-1,c);target=z.out/f'step-{i+1}.npz';temp=target.with_suffix('.tmp.npz')
        np.savez(temp,c=c,k=base.k,spans=s.spans,degree=n-1,metric=f.metric_id,physical=f.physical)
        temp.replace(target)
        odd=max(np.max(abs(c[:,n:2*n-1])),np.max(abs(c[:,3*n-1:])))
        say('accepted',step=i+1,peak=score[1],low=lo,physical=f.physical,archive=S.sha(target),
            odd_max=float(odd),alpha=alpha,power=power,cuts=ncut,rows=rows)
if __name__=='__main__':main()
