"""Fit one true initial radial metric and the full free spherical disk using two marked radii.

There is no prescribed material patch. The two actual marks lie at the same
radius by reflection. All other scalar jets are free, including those of the
initial shape. The material basis consists of global smooth solid harmonics.
The finer space and time quadrature is used only for the reported diagnostics.
"""
import argparse
import hashlib
import json
import numpy as np
import torch
from scipy.interpolate import CubicSpline
from scipy.linalg import solve
from scipy.special import lpmv, gammaln
from numpy.polynomial.legendre import leggauss
import r940_solve_the_entire_squared_radius_on_a_free_initial_spindle_sphere_by_its_true_local_jet_differential as parent

PI=np.pi
TH=np.arccos(-.157)
RMAX=1.069


class Free(parent.Fit):
    def __init__(self,a,amp,factor):
        self.amp=amp
        self.times=np.linspace(0,amp,4*factor+1)
        r,w=leggauss(a.nv*factor)
        z=(r+1)/2
        self.v=np.arcsin(z)
        self.s=(np.arange(a.ns*factor)+.5)*PI/(a.ns*factor)
        self.weight=np.broadcast_to(w[:,None]/(2*len(self.s)*len(self.times)),(len(z),len(self.s))).copy().ravel()
        z,s=np.meshgrid(z,self.s,indexing='ij')
        z=z.ravel();s=s.ravel()
        c=np.sqrt(1-z*z)
        B=[]
        self.labels=[]
        for l in range(1,a.degree+1):
            for k in range(l%2,min(l,a.angular)+1,2):
                norm=np.exp(.5*(np.log((2*l+1)*(2 if k else 1))+gammaln(l-k+1)-gammaln(l+k+1)))
                P=norm*lpmv(k,l,z)
                prev=norm*lpmv(k,l-1,z) if l>k else np.zeros_like(z)
                Pv=(-l*z*P+(l+k)*prev)/c
                cs=np.cos(k*s);ss=np.sin(k*s)
                value=P*cs
                ds=-k*P*ss/c
                dv=Pv*cs
                dss=-k*k*value/(c*c)-z*dv/c
                dsv=-k*ss*(Pv+z*P/c)/c
                dvv=-l*(l+1)*value-dss
                mark=norm*lpmv(k,l,0.)*np.cos(k*TH)
                B.append([value-mark,ds,dv,dss,dsv,dvv])
                self.labels.append((l,k,norm))
        self.B=np.moveaxis(np.array(B),0,-1)
        self.P=self.B.shape[-1]
        self.timeweights=CubicSpline(np.linspace(0,amp,5),np.eye(5),bc_type='natural')(self.times)[:,1:]
        self.train=factor==1
        y=c*np.sin(s);ys=np.cos(s);yv=-z*np.sin(s)
        # The linear coordinate y satisfies Hess y = -y sigma.
        yj=np.stack([y*y,2*y*ys,2*y*yv,2*ys*ys-2*y*y,2*ys*yv,2*yv*yv-2*y*y])
        coeff=1-.34*self.times
        marker=coeff*np.sin(TH/coeff)/np.sin(TH)
        self.base=((marker*marker-1)/(2*np.sin(TH)**2))[:,None,None]*yj
        self.base[:,0]+=.5

    def extra(self,ctrl):
        f=self.B@ctrl[0]
        motion=self.timeweights@ctrl[1:]
        r0=np.exp(f[0])
        fw=1.+f[1]**2+f[2]**2
        area=r0*r0*np.sqrt(fw)
        rep=[]
        for i in range(len(self.times)):
            uj=torch.tensor(self.base[i]+self.B@motion[i])
            out,d,ch=parent.evaluate(torch.tensor(f),uj,False)
            F,b2,r2,focus,K,W=ch
            if (b2>0).all() and (r2>0).all():
                ar=np.sum(self.weight*len(self.times)*area*np.sqrt(b2)/r2**1.5)
                vol=np.sum(self.weight*len(self.times)*area*np.sqrt(b2))
            else:
                ar=vol=None
            rep.append(dict(t=float(self.times[i]),angle_area_ratio=ar,volume_over_4pi_thirds=vol))
        return dict(maximum_initial_radius=float(r0.max()),min_initial_radius=float(r0.min()),area_volume=rep)


def main(a):
    torch.set_num_threads(1)
    first=Free(a,.03,1)
    c=np.zeros((5,first.P))
    # This changes the true initial geometry along a free latitude. Both
    # initial marks remain exactly at unit radius in every iteration.
    for i,(l,k,norm) in enumerate(first.labels):
        if (l,k)==(a.seeddegree,0):
            c[0,i]=a.seed/norm
    log=[]
    for amp in (.03,.09,.20,.35,.53,.74,1.):
        work=Free(a,amp,1)
        test=Free(a,amp,2)
        ridge=.0008
        for it in range(a.steps+1):
            if it in (0,a.steps//2,a.steps):
                objective,rows=test.compute(c,audit=True)
                extra=test.extra(c)
                rec=dict(amp=amp,it=it,objective=objective,rows=rows,extra=extra)
                log.append(rec)
                print("TWO_RADII",json.dumps(rec),flush=True)
            if it==a.steps:break
            old,(H,G)=work.compute(c,want=True)
            scales=np.maximum(np.diag(H),.0001)
            delta=solve(H+np.diag(ridge*scales+1.e-5),-G,assume_a='pos').reshape(c.shape)
            speed=min(1.,.075/max(1.e-10,np.abs(delta).max()))
            for k in range(12):
                trial=c+speed*delta
                new,_=work.compute(trial)
                if new<old-1.e-15:
                    c=trial
                    ridge=max(1.e-8,ridge*(.77 if k<2 else 1.8))
                    break
                speed*=.5
            else:ridge=min(1.e6,ridge*7)
    np.savez_compressed('two-radii-sphere.npz',controls=c)
    sha=hashlib.sha256(open('two-radii-sphere.npz','rb').read()).hexdigest()
    open('two-radii-sphere.json','w').write(json.dumps(dict(args=vars(a),runs=log,sha=sha),indent=2))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ['nv','ns','degree','angular','steps','seeddegree']:p.add_argument('--'+k,type=int,required=True)
    p.add_argument('--seed',type=float,required=True)
    main(p.parse_args())
