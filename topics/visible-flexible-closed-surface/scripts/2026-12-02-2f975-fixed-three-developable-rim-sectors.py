"""A stationary three-sector bending on each of the two R436 planar rims."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib
import json
import math
from pathlib import Path

import numpy as np

RF = importlib.import_module('3f95_strong_waist_rich_revolution_family')
A = RF.A
Jet = importlib.import_module('3f95_strong_waist_rich_projective_cylindrical_rim').Jet

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def key(d):
    return hashlib.sha256(json.dumps(d,sort_keys=True).encode()).hexdigest()

def gram(p):
    a=np.moveaxis(p[1:3],0,-2)
    return a@np.swapaxes(a,-1,-2)

def primitive(t,k):
    # Integral of cos(k t^3)-1 and sin(k t^3) from zero. The displayed
    # sums keep through orders 18 and 19 in k t^3.
    z=k*t**3;q=z*z
    a=np.zeros_like(t);b=np.zeros_like(t)
    for n in range(9,0,-1):
        a=(a+(-1)**n/(math.factorial(2*n)*(6*n+1)))*q
    for n in range(9,-1,-1):
        b=b*q+(-1)**n/(math.factorial(2*n+1)*(6*n+4))
    return t*a,t*z*b

class Family:
    def __init__(self,native,reference,overlay,k):
        self.base=RF.Family(native,reference,overlay)
        self.original=self.base.original;self.m=self.base.m
        if not 0<abs(k)<=.01:raise ValueError('curvature coefficient')
        self.k=float(k)
        self.rule=dict(source=sha(__file__),curvature=self.k.hex(),native=sha(native),
            reference=sha(reference),static_source=sha(A.W.__file__),active_metric=self.original.metric_id,
            static='induced on charts 2/3 and the entire marked parts of 1/4 at radius at most 51/50',
            sector_radius='51/100',radial_gate=['11/10','13/10'],height_gate=['2/25','4/25'])
        self.metric_id=key(self.rule)
        self.physical=key(dict(parent=self.base.physical,warp=self.rule))
    def warp(self,arr):
        out=arr.copy()
        x,y,z=(Jet(arr[...,i]) for i in range(3))
        radial=1-(x*x+y*y).sqrt().step(1.10,1.30)
        for sign in (1,-1):
            kk=sign*self.k;d=z-sign*self.m.h
            gate=radial*d.step(-.16,-.08)*(1-d.step(.08,.16))
            if not np.any(gate.q):continue
            for angle in (0,2*np.pi/3,4*np.pi/3):
                cs,sn=np.cos(angle),np.sin(angle)
                s=x*cs+y*sn-.51;t=np.maximum(s.q[0],0.)
                z0=kk*t**3;zp=3*kk*t*t;zpp=6*kk*t
                a,b=primitive(t,kk)
                theta=s.compose(z0,zp,zpp)
                dx=s.compose(a,-2*np.sin(z0/2)**2,-np.sin(z0)*zp)-d*theta.sin()
                dz=s.compose(b,np.sin(z0),np.cos(z0)*zp)+d*theta.cosm1()
                wx=(gate*dx).q
                out[...,0]+=cs*wx;out[...,1]+=sn*wx;out[...,2]+=(gate*dz).q
        return out
    def six(self,j,x,u,h=0.):
        return self.warp(self.base.six(j,x,u,h))
    def metric(self,j,x,u):
        g=self.original.geometry(j,x,u)[0]
        r=self.m.base(j,x)[0]
        stat=np.ones(len(x),bool) if j in (2,3) else ((r<=self.m.ri) if j in (1,4) else np.zeros(len(x),bool))
        if np.any(stat):g[stat]=gram(self.six(j,x[stat],u,0.))
        return g

def ambient(k):
    k=Q(abs(k));t=Q(13,10)-Q(51,100);d=Q(4,25)
    th=k*t**3;prime=3*k*t*t
    move=k*k*t**7/14+d*th+k*t**4/4+d*th**2/2
    grad=Q(15,8)*(5+Q(25,2))
    lip=2*(th**2+2*th+d*prime*(1+th)+grad*move)
    return dict(displacement=str(2*move),derivative=str(lip),display=[float(2*move),float(lip)])

def rings(f):
    u=2*np.pi*np.arange(360)/360
    out=[]
    for j,x in [(1,(f.m.rf-f.m.ri)/f.m.flat),(4,(f.m.ri-1)/f.m.flat)]:
        p=f.six(j,np.array([x]),u,0.)[:,0];q=f.base.six(j,np.array([x]),u,0.)[:,0]
        n=np.cross(p[1],p[2]);n/=np.linalg.norm(n,axis=-1)[:,None]
        ku=np.einsum('ui,ui->u',n,p[5])/np.einsum('ui,ui->u',p[2],p[2])
        out.append(dict(chart=j,displacement=float(np.linalg.norm(p[0]-q[0],axis=-1).max()),
            ku=[float(ku.min()),float(ku.max())],gram_difference=float(np.max(abs(gram(p)-gram(q))))))
    return out

def observe(f,nr,nu,hs):
    obs=[];static_peak=0.
    for h in hs:
        row=dict(h=float(h),peak=0.,K=0.,support=10.,rho=10.,offset=0.,D=0.)
        u=2*np.pi*np.arange(nu)/nu
        for j in range(6):
            x=np.unique(np.r_[np.linspace(0,1,nr),.025,.975,
                              [(.01/.12),(.11/.12),(.02/.12),(.10/.12)] if j in (1,4) else []])
            for i in range(0,len(x),16):
                t=x[i:i+16];p=f.six(j,t,u,h);g=f.metric(j,t,u)
                inv=np.linalg.inv(np.linalg.cholesky(g));b=inv@(gram(p)-g)@np.swapaxes(inv,-1,-2)
                ev=np.linalg.eigvalsh(b);ix=np.unravel_index(abs(ev).argmax(),ev.shape)
                e=float(abs(ev[ix]))
                if e>row['peak']:row.update(peak=e,at=[j,float(t[ix[0]]),float(u[ix[1]]),int(ix[2])])
                if j in (2,3):static_peak=max(static_peak,e)
                _,_,cur,supp,offs,rho=A.evaluate(np.moveaxis(p,0,-2),g[...,0,0],g[...,1,1])
                row['K']=max(row['K'],float(cur.max()));row['support']=min(row['support'],float(supp.min()))
                row['offset']=max(row['offset'],float(offs.max()));row['rho']=min(row['rho'],float(rho.min()))
                row['D']=max(row['D'],float(2*np.linalg.norm(p[0],axis=-1).max()))
        print(json.dumps(dict(phase=row)),flush=True);obs.append(row)
    return obs,static_peak

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('native','reference','overlay','out'):p.add_argument(n,type=Path)
    p.add_argument('--k',type=float,default=.004);p.add_argument('--radial',type=int,default=53)
    p.add_argument('--angles',type=int,default=79);p.add_argument('--phases',type=int,default=7)
    a=p.parse_args();f=Family(a.native,a.reference,a.overlay,a.k)
    r=rings(f);b=ambient(f.k)
    print(json.dumps(dict(rims=r,ambient=b,metric=f.metric_id,physical=f.physical)),flush=True)
    obs,stat=observe(f,a.radial,a.angles,np.linspace(0,np.pi/3,a.phases))
    a.out.write_text(json.dumps(dict(parent=f.base.physical,physical=f.physical,metric=f.metric_id,
        rule=f.rule,rim=r,ambient=b,radial=a.radial,angular=a.angles,observations=obs,static_error=stat)))
if __name__=='__main__':main()
