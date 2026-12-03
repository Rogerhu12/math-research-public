"""Jointly move the three true cylinder profile parameters and the whole spline surface."""
import argparse
import hashlib
import json

import numpy as np
from scipy import sparse

from bbc97128_material_orbits import scan
from bbc97128_sparse_free import optimize
from bbc97128_weak_cylindrical import Cap,CurvedRaw,check
from bbc97128_weak_orbit_pool import OrbitModel,sha

class FreeCap(OrbitModel):
    def __init__(self,raw,args,settings):
        self.original=raw.endcap
        super().__init__(raw,args,settings)
        self.constraint=sparse.block_diag((self.T,sparse.eye(3)),format='csr')

    def encode(self):
        c=self.original;rem=c.rho-c.eta-c.ramp
        return np.log([c.eta/rem,c.ramp/rem,c.c])

    def decode(self,p):
        c=self.original
        g=np.r_[p[:2],0.];w=np.exp(g-max(g));w/=w.sum()
        curv=np.exp(p[2])
        return Cap(c.rho,c.rho*w[0],c.rho*w[1],curv,c.width,c.stop)

    def select(self,cap):
        self.endcap=cap;self.lift=cap.jets(self.st,self.ang,self.l)[0]

    def residual(self,v):
        try:
            cap=self.decode(v[-3:]);self.select(cap)
            r=OrbitModel.residual(self,v[:-3])
            return np.r_[r,self.settings['cw']*max(0.,cap.c-self.settings['kr'])]
        except (FloatingPointError,OverflowError,ValueError):
            return np.array([np.inf])

    def sampled(self,b,y,jac=False):
        r=b.build(y).reshape(-1,self.nu)
        if not jac:
            if self.peak>0:r[:2]*=np.sqrt(1+(r[:2]/self.peak)**2)
            return (r[:,self.active]*self.w).ravel()
        dr=b.build(y,True).reshape(-1,self.nu,len(y))
        if self.peak>0:
            q=(r[:2]/self.peak)**2;w=np.sqrt(1+q)
            dr[:2]*=((1+2*q)/w)[:,:,None]
        return (dr[:,self.active,:]*self.w[:,None]).reshape(-1,len(y))

    def normal(self,v):
        z,p=v[:-3],v[-3:];cap=self.decode(p);self.select(cap)
        x=self.xp+self.T@z;ep=2.e-5;eye=np.eye(3)
        pert=[self.decode(p+sign*ep*d) for d in eye for sign in (1,-1)]
        steps=[c.jets(self.grid,self.u,self.l) for c in pert]
        base=cap.jets(self.grid,self.u,self.l)
        h=np.zeros((self.next+3,self.next+3));grad=np.zeros(self.next+3)
        pc=np.arange(self.next,self.next+3)
        for i,t in enumerate(self.grid):
            b,ids=self.ring(t,self.settings);y=x[ids];r=self.sampled(b,y);jz=self.sampled(b,y,True)
            jp=np.zeros((len(r),3))
            if self.l*(1-t)<cap.width:
                initial=b.base
                for d in range(3):
                    b.base=initial+steps[2*d][:,:,i,:]-base[:,:,i,:]
                    high=self.sampled(b,y)
                    b.base=initial+steps[2*d+1][:,:,i,:]-base[:,:,i,:]
                    low=self.sampled(b,y);jp[:,d]=(high-low)/(2*ep)
                b.base=initial
            ids=np.r_[ids,pc];g=np.column_stack([jz,jp])
            h[np.ix_(ids,ids)]+=g.T@g;grad[ids]+=g.T@r
        h=(self.constraint.T@sparse.csr_matrix(h)@self.constraint).tocsc()
        grad=self.constraint.T@grad
        o,dz=self.orbit(z);dp=[]
        for c in pert:
            self.select(c);dp.append(self.orbit(z)[0]['hinge'])
        self.select(cap)
        dr=np.r_[dz,(np.array(dp[::2])-np.array(dp[1::2]))/(2*ep)]
        if o['hinge']>0:
            row=sparse.csr_matrix(dr[None,:]);h=h+row.T@row;grad+=dr*o['hinge']
        if cap.c>self.settings['kr']:
            d=self.settings['cw']*cap.c;idx=len(v)-1
            cur=sparse.coo_matrix(([d*d],([idx],[idx])),shape=h.shape).tocsc()
            h=h+cur;grad[idx]+=d*self.settings['cw']*(cap.c-self.settings['kr'])
        return h.tocsc(),grad

    def write(self,v,file):
        self.select(self.decode(v[-3:]));OrbitModel.write(self,v[:-3],file)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source');p.add_argument('out')
    p.add_argument('--source-sha',required=True);p.add_argument('--steps',type=int,default=55)
    p.add_argument('--ratio',type=float,default=.2007);p.add_argument('--weight',type=float,default=45.)
    p.add_argument('--fair',type=float,default=.025);p.add_argument('--support',type=float,default=.2552)
    p.add_argument('--peak',type=float,default=.012)
    a=p.parse_args();actual=sha(a.source)
    if actual!=a.source_sha:raise ValueError('wrong saved complete input')
    raw=CurvedRaw(a.source);a.k=raw.k;a.j=raw.j;a.orbits=96;a.dsamp=85;a.usamp=32
    opts=dict(stream=True,peak=a.peak,arc=True,rel=True,exactk=True,cw=.7,rw=5.,kr=3.84,rb=1.28,
              gauge=0.,arc_fair=a.fair,mirror_ball=.255,ball_weight=8.,support=a.support,
              support_weight=6.,collar_points=20)
    model=FreeCap(raw,a,opts);z=model.initial(raw);v=np.r_[z,model.encode()]
    print(json.dumps(dict(stage='source',sha=actual,orbit=model.orbit(z)[0],cap=model.endcap.description())),flush=True)
    v=optimize(model,v,a.steps,a.out);after=check(a.out,7,max(144,8*a.k));pairs=check(a.out,3,96,True)
    print(json.dumps(dict(stage='whole',whole=after,cap=model.endcap.description(),orbits=scan(a.out,110,160),
          pair_upper=pairs['two_point_radius_sample'],output_sha=sha(a.out))),flush=True)
if __name__=='__main__':main()
