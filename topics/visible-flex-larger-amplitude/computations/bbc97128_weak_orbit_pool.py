"""Free the prescribed waist label on the complete mirrored cylindrical trial.

The active inequality uses a pool of true cardinal quarter-turn material orbits
and both caps. The parameter theta is the source's material arclength clock.
This is a design search in which the candidate common metric is recomputed.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy import sparse

from bbc97128_weak_cylindrical import CurvedModel,CurvedRaw,check
from bbc97128_sparse_free import optimize
from bbc97128_material_orbits import scan

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

class OrbitModel(CurvedModel):
    def __init__(self,raw,args,settings):
        cap=raw.endcap
        super().__init__(args.k,args.j,raw.l,float(raw.tw),np.pi/2,0.,
                         4*args.k,3,settings,cap)
        # Keep both physical cap conditions; eliminate the old fixed-t label.
        self.anchor=self.anchor[1:]; self.rhs=self.rhs[1:]; self.reset_constraints()
        self.args=args
        # Rational witness2 includes the bare Fourier-spline only outside the
        # cylindrical lift. The complete cap is still present in D and audits.
        stop=max(0.,1-cap.width/self.l-1.e-9)
        self.lat=np.unique(np.r_[0.,np.linspace(0,stop,args.orbits+1),
                          np.clip(float(raw.tw)+np.linspace(-.05,.05,25),0,stop)])
        self.apos=[]; self.amap=[]
        for t in self.lat:
            rows=np.array([self.world_row(t,u,c) for u,c in ((0.,0),(np.pi/2,0),(0.,2),(np.pi/2,1))])
            base=np.array([self.world_offset(t,u,c) for u,c in ((0.,0),(np.pi/2,0),(0.,2),(np.pi/2,1))])
            self.apos.append(base+rows@self.xp);self.amap.append(np.asarray(self.T.T@rows.T).T)
        self.apos=np.array(self.apos);self.amap=np.array(self.amap)
        self.st=np.unique(np.r_[np.linspace(0,1,args.dsamp+1),self.lat,
                      np.clip(1-np.linspace(0,cap.width,25)/self.l,0,1)])
        self.ang=np.linspace(0,np.pi/2,args.usamp+1)
        self.sh=self.B(self.st)
        k=np.arange(self.k+1)[:,None]; self.cos=np.cos(k*self.ang); self.sin=np.sin(k*self.ang)
        self.lift=cap.jets(self.st,self.ang,self.l)[0]
        self.capr=np.linspace(0,raw.rho,13)
        self.prow=self.world_row(1.,0.,0)
        self.poff=self.world_offset(1.,0.,0)
        # At t=1 the Cartesian x includes a non-polynomial cap contribution at
        # u=0. The pole's x is the constant coefficient alone.
        for c,k,A,p0,ids in self.rows:
            if c==0 and k==0:
                self.prow=np.zeros(self.next);self.prow[ids]=A[-1];self.poff=p0[-1];break

    def world_row(self,t,u,c):
        w=np.zeros(self.next);B=self.B(t)
        for j,k,A,p0,ids in self.rows:
            if c==j:
                w[ids]=(np.sin(k*u) if c==1 else np.cos(k*u))*(B@A)
        return w

    def world_offset(self,t,u,c):
        B=self.B(t);v=0.
        for j,k,A,p0,ids in self.rows:
            if c==j:
                v+=(np.sin(k*u) if c==1 else np.cos(k*u))*(B@p0)
        return v

    def orbit(self,z):
        xy=self.apos+np.einsum('tcn,n->tc',self.amap,z)
        d=np.column_stack((abs(xy[:,0])-abs(xy[:,1]),abs(xy[:,2])-abs(xy[:,3])))
        g=np.linalg.norm(d,axis=1);i=int(g.argmax());gap=float(g[i])
        q=np.array([d[i,0],-d[i,0],d[i,1],-d[i,1]])*np.sign(xy[i])/max(gap,1.e-15)
        gap_grad=q@self.amap[i]
        x=self.xp+self.T@z;coords=self.lift.copy()
        for c,k,A,p0,ids in self.rows:
            v=self.sh@(A@x[ids]+p0)
            coords[c]+=v[:,None]*(self.sin[k] if c==1 else self.cos[k])
        rad=np.linalg.norm(coords,axis=0);j,k=np.unravel_index(rad.argmax(),rad.shape)
        cap=self.endcap.polar(self.poff+self.prow@x,self.capr,self.ang)[0]
        cr=np.linalg.norm(cap,axis=0);j1,k1=np.unravel_index(cr.argmax(),cr.shape)
        if rad[j,k]>=cr[j1,k1]:
            radius=float(rad[j,k]); vec=coords[:,j,k]/max(radius,1e-15)
            rd=sum(vec[c]*self.world_row(self.st[j],self.ang[k],c) for c in range(3))
        else:
            radius=float(cr[j1,k1]);rd=cap[0,j1,k1]/max(radius,1e-15)*self.prow
        diameter=2*radius;dd=2*np.asarray(self.T.T@rd).ravel()
        defect=self.args.ratio*diameter-gap
        weight=self.args.weight
        return dict(t=float(self.lat[i]),gap=gap,D=diameter,gap_over_D=gap/diameter,
                    hinge=weight*max(0.,defect)),(weight*(self.args.ratio*dd-gap_grad) if defect>0 else np.zeros_like(z))

    def residual(self,z):
        r=super().residual(z);o,d=self.orbit(z)
        return np.r_[r,o['hinge']]

    def normal(self,z):
        h,g=super().normal(z);o,d=self.orbit(z)
        if o['hinge']:
            dr=sparse.csr_matrix(d[None,:]);h=h+dr.T@dr;g=g+d*o['hinge']
        return h.tocsc(),g

    def write(self,z,file):
        o,_=self.orbit(z); self.tw=o['t']
        super().write(z,file)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source');p.add_argument('out')
    p.add_argument('--source-sha');p.add_argument('--ratio',type=float,default=.2007)
    p.add_argument('--weight',type=float,default=45.)
    p.add_argument('--fair',type=float,default=.025);p.add_argument('--peak',type=float,default=.012)
    p.add_argument('--gauge',type=float,default=0.);p.add_argument('--support',type=float,default=.2552)
    p.add_argument('--kr',type=float,default=3.84);p.add_argument('--rb',type=float,default=1.28)
    for k,v in [('k',0),('j',0),('steps',50),('orbits',96),('dsamp',85),('usamp',32)]:
        p.add_argument('--'+k,type=int,default=v)
    a=p.parse_args()
    if a.source_sha and sha(a.source)!=a.source_sha:raise ValueError('source SHA-256 mismatch')
    raw=CurvedRaw(a.source);a.k=a.k or raw.k;a.j=a.j or raw.j
    opts=dict(stream=True,peak=a.peak,arc=True,rel=True,exactk=True,cw=.7,rw=5.,kr=a.kr,rb=a.rb,
              gauge=a.gauge,arc_fair=a.fair,mirror_ball=.255,ball_weight=8.,support=a.support,
              support_weight=6.,collar_points=20)
    model=OrbitModel(raw,a,opts);z=model.initial(raw)
    before,_=model.orbit(z);print(json.dumps(dict(stage='transferred',active=before,source_sha=sha(a.source))),flush=True)
    z=optimize(model,z,a.steps,a.out)
    after,_=model.orbit(z);a1=check(a.out,7,max(144,8*a.k));a2=check(a.out,3,max(72,4*a.k),True)
    measure=scan(a.out,110,max(160,8*a.k))
    print(json.dumps(dict(stage='whole',active=after,whole=a1,
        sampled_pair_upper=a2['two_point_radius_sample'],arclength_orbits=measure,
        output_sha=sha(a.out))),flush=True)
if __name__=='__main__':main()
