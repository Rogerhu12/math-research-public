"""Damped normal equations for the actual scalar spindle disk including its initial metric.

The squared radius is affine in its free motion coefficients. Within a step the
unclipped Darboux determinant is exactly quadratic for fixed initial geometry.
The independent quadrature includes the intermediate material times.
"""
import argparse
import hashlib
import json
import numpy as np
import torch
from scipy.interpolate import CubicSpline
from scipy.linalg import solve
from r940_fit_the_weighted_scalar_determinant_on_a_free_initial_radial_sphere_and_the_complete_spindle_disk import Price


def evaluate(fj, uj, derivatives):
    f, x, y, xx, xy, yy = fj
    u, a, b, aa, ab, bb = uj
    rr = (2 * f).exp()
    # True initial squared radius and its scalar first and second jets.
    U = u + (rr - 1) / 2
    p = a + rr*x
    q = b + rr*y
    A, B, C = 1+x*x, x*y, 1+y*y
    D = 1+x*x+y*y
    dot = (x*p+y*q)/D
    b2 = 2*U-(p*p+q*q-D*dot*dot)/rr
    h11 = aa+rr*(xx+2*x*x)-2*x*p+dot*(A-xx)-rr*A
    h12 = ab+rr*(xy+2*x*y)-x*q-y*p+dot*(B-xy)-rr*B
    h22 = bb+rr*(yy+2*y*y)-2*y*q+dot*(C-yy)-rr*C
    detS = (h11*h22-h12*h12)/(rr*rr*D)
    K = ((A-xx)*(C-yy)-(B-xy)**2)/(rr*D*D)
    F = detS-K*b2
    p2 = torch.clamp(b2,min=.045)
    r2 = torch.clamp(2*U,min=.045)
    W = (r2**1.25/p2**1.75)*rr.sqrt()*D**.25
    tr = (C*h11-2*B*h12+A*h22)/(rr*D)
    gap = torch.sqrt(torch.clamp(tr*tr/4-detS,min=1.e-14))
    focus = .207*(abs(tr)/2+gap)/p2.sqrt()
    channels = [W*F, 1.8*torch.relu(focus-.92),8.*torch.relu(.20-b2),
                5.*torch.relu(rr.sqrt()-1.055),8.*torch.relu(.22-r2)]
    ds = []
    if derivatives:
        for ch in channels:
            dj = torch.autograd.grad(ch.sum(),(fj,uj),retain_graph=True,allow_unused=True)
            ds.append([j.detach().numpy() if j is not None else np.zeros(tuple(fj.shape)) for j in dj])
    return [ch.detach().numpy() for ch in channels],ds,[x.detach().numpy() for x in (F,b2,r2,focus,K,W)]


class Fit:
    def __init__(self,a,amp,factor):
        self.amp=amp
        price=Price(4*factor+1,a.nv*factor,a.ns*factor,a.radial,a.angle,amp,a.hard,a.bulge)
        self.B=np.stack([b.numpy() for b in price.bs])
        self.weight=price.weights.numpy().reshape(-1)
        self.v,self.s=price.v,price.s
        self.times=price.t
        self.timeweights=CubicSpline(np.linspace(0,amp,5),np.eye(5),bc_type='natural')(self.times)[:,1:]
        Z=[q.numpy().reshape(len(self.times),-1) for q in price.base]
        z,x,y,xx,xy,yy=Z
        r2=np.exp(2*z)
        self.base=np.stack([r2/2,r2*x,r2*y,r2*(xx+2*x*x),r2*(xy+2*x*y),r2*(yy+2*y*y)],axis=1)
        self.P=self.B.shape[-1]
        self.train=factor==1
        self.weight=self.weight/len(self.times)

    def compute(self,ctrl,want=False,audit=False):
        p=self.P
        fj=torch.tensor(self.B@ctrl[0],requires_grad=want)
        motion=self.timeweights@ctrl[1:]
        loss=0.
        if want:
            assert self.train
            H=np.zeros((5*p,5*p))
            G=np.zeros(5*p)
        report=[]
        for j,t in enumerate(self.times):
            uj=torch.tensor(self.base[j]+self.B@motion[j],requires_grad=want)
            out,ds,z=evaluate(fj,uj,want)
            loss+=sum(np.dot(self.weight,x*x) for x in out)
            if want:
                # The first representer is common to all material poses. The
                # other four blocks are the independent positive-time anchors.
                for ch,(df,du) in zip(out,ds):
                    jf=(self.B*df[:,:,None]).sum(axis=0)
                    if j:
                        ju=(self.B*du[:,:,None]).sum(axis=0)
                        J=np.concatenate([jf,ju],axis=1)
                        ix=np.r_[0:p,j*p:(j+1)*p]
                    else:
                        J,ix=jf,np.arange(p)
                    if np.any(ch) or np.any(J):
                        H[np.ix_(ix,ix)]+=J.T@(self.weight[:,None]*J)
                        G[ix]+=J.T@(self.weight*ch)
            if audit:
                F,b2,r2,focus,K,W=z
                ok=(b2>0).all() and (r2>0).all()
                rms=None
                if ok:
                    W=W*(r2/np.maximum(r2,.045))**1.25*(np.maximum(b2,.045)/b2)**1.75
                    rms=float(np.sqrt(np.dot(self.weight*len(self.times),(W*F)**2)))
                k=np.unravel_index(np.argmax(np.abs(W*F)),(len(self.v),len(self.s)))
                report.append(dict(t=float(t),rms=rms,b2_min=float(b2.min()),formal_focus=float(focus.max()),
                           K_initial=[float(K.min()),float(K.max())],worst_at=[float(self.v[k[0]]),float(self.s[k[1]])]))
        return loss,(H,G) if want else report


def main(a):
    torch.set_num_threads(1)
    p=a.radial*a.angle
    ctrl=np.zeros((5,p))
    log=[]
    for amp in [.045,.12,.27,.50,.74,1.]:
        work=Fit(a,amp,1)
        fine=Fit(a,amp,2)
        ridge=.002
        for it in range(a.steps+1):
            if it==0 or it==a.steps or it==a.steps//2:
                score,rows=fine.compute(ctrl,audit=True)
                info=dict(amp=amp,it=it,score=score,rows=rows)
                log.append(info)
                print("SQGN",json.dumps(info),flush=True)
            if it==a.steps:break
            old,(H,G)=work.compute(ctrl,want=True)
            scale=np.maximum(np.diag(H),.0001)
            delta=solve(H+np.diag(ridge*scale+5.e-6),-G,assume_a='pos').reshape(ctrl.shape)
            speed=min(1.,.09/max(1.e-10,np.abs(delta).max()))
            success=False
            for k in range(12):
                trial=ctrl+speed*delta
                new,_=work.compute(trial)
                if new<old-1.e-14:
                    ctrl=trial
                    ridge=max(1.e-7,ridge*(.75 if k<2 else 2))
                    success=True
                    break
                speed*=.5
            if not success:ridge=min(1.e6,ridge*8)
    np.savez_compressed('radial-normal-equations.npz',controls=ctrl)
    sha=hashlib.sha256(open('radial-normal-equations.npz','rb').read()).hexdigest()
    open('radial-normal-equations.json','w').write(json.dumps(dict(args=vars(a),runs=log,sha=sha),indent=2))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ['nv','ns','radial','angle','steps']:p.add_argument('--'+k,type=int,required=True)
    for k in ['hard','bulge']:p.add_argument('--'+k,type=float,required=True)
    main(p.parse_args())
