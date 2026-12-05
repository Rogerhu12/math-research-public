"""Finite meridian closure by a three-dimensional convex direction shift on each material line."""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BPoly
import r939_eliminate_the_free_cartesian_velocity_of_the_whole_repaired_annulus_before_choosing_each_true_polar_disk_velocity_and_taking_a_finite_step as base

spec=base.spec
disk=base.disk
unit=spec.unit
TAU=2*np.pi
eps=1.e-12


def project(fields,angles,u):
    # Fourier-project the three radial jets; angular derivatives are taken
    # from this same position map, including the Nyquist convention.
    H=spec.integ.Harmonic(angles);d=fields.transpose(2,0,1,3)
    out=np.stack([H.periodic(d[:,i],u,k).transpose(1,0,2) for i,k in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
    return out


def disk_at(t,v,x,u):
    a,b=np.meshgrid(x,u,indexing='ij');theta=.83+(1-disk.variables(a.ravel(),1))*1.24/disk.S
    ang=disk.variables(b.ravel(),2);cur=disk.MovingDisk(t,base.parameters(v),40)
    X=cur.material(theta,ang)[0]
    return disk.pack(X).reshape(6,len(x),len(u),3)


class Hard:
    def __init__(self,a,c):
        source=spec.cv.v.yaw.receiver.op.prior.before.read(a.input/'native',c['native']['samples'])
        wide=spec.cv.v.yaw.receiver.old.ports.world.Wide(source,2);self.ref=spec.Reference(wide);self.end=wide.grid[23]
        self.curve=spec.fit_factor(wide,[1,2,3,4,3,2,1])[0]
        self.v=np.asarray(c['shoulder_refinement']['disk_velocity']);self.table={}
        for m in c['shoulder_refinement']['controls']:
            with np.load(a.input/'spectral_parent'/m['name']) as f:
                self.table[float(f['t'])]=f['s'],spec.integ.Harmonic(f['u']),f['controls']

    def get(self,right,t,x,u):
        if right:return disk_at(t,self.v,x,u)
        s=self.end+1.24*x
        if t:
            ss,H,C=self.table[t];v=spec.gc.evaluate(self.ref,self.curve,t,H,ss,C,np.clip(s,0,self.end),u)[1]
        else:
            v=np.stack([self.ref.raw(np.full(len(u),max(0.,min(si,self.end))),u) for si in s],axis=1)
        if any(s<0):
            v[0,s<0,:,2]+=s[s<0,None];v[1,s<0]=[0.,0.,1.];v[3,s<0]=0.;v[4,s<0]=0.
        return v*base.mult[:,None,None,None]


def poly(x,v):
    return BPoly.from_derivatives(x,np.moveaxis(v,0,1))


def speed(v,a):
    l=np.linalg.norm(v,axis=-1);n=v/l[...,None]
    ld=np.sum(n*a,axis=-1);nd=(a-ld[...,None]*n)/l[...,None]
    return l,ld,n,nd


class Directions:
    def __init__(self,W,L,R,bulge):
        self.W=W;self.L=L;self.R=R;self.bulge=bulge
        X=np.array([0.,1.]);v,vx= W(X,1),W(X,2)
        l,ld,n,nd=speed(v,vx)
        ll,lld,t,td=speed(np.stack((L[1],R[1])),np.stack((L[3],R[3])))
        self.shift_log=np.stack((np.log(ll/l),lld/ll-ld/l),axis=1)
        self.shift_T=np.stack((t-n,td-nd),axis=1)
        self.T=BPoly.from_derivatives(X,self.shift_T)
        self.Lg=BPoly.from_derivatives(X,self.shift_log)
        self.axis=unit(np.cross(t[0],t[1])+np.cross(t[0]+t[1],unit(R[0]-L[0])))

    def at(self,x):
        v,vx=self.W(x,1),self.W(x,2);l,ld,n,nd=speed(v,vx)
        corr=self.Lg(x);dlog=self.Lg(x,1)
        magnitude=l*np.exp(corr);rate=np.exp(corr)*(ld+l*dlog)
        b=16*x*x*(1-x)**2;db=32*x*(1-x)*(1-2*x)
        factor=(x-.5)*b;fd=b+(x-.5)*db
        q=n+self.T(x)+self.bulge*factor[:,None,None]*self.axis
        qd=nd+self.T(x,1)+self.bulge*fd[:,None,None]*self.axis
        return magnitude,rate,q,qd,b,db


def solve_moment(direction,z,w,delta):
    v,_,q,_,b,_=direction.at(z)
    # The moment is the gradient of the convex integral of v/b |q+bc|.
    # A damped Newton step is accepted only after recomputing the moment.
    count=len(delta);c=np.zeros_like(delta)
    def at(c,hess=False):
        a=q+b[:,None,None]*c;rho=np.linalg.norm(a,axis=-1);T=a/np.maximum(rho,1.e-13)[...,None]
        res=np.einsum('x,xu,xuj->uj',w,v,T)-delta
        if not hess:return res
        dw=w[:,None]*b[:,None]*v/np.maximum(rho,1.e-13)
        G=np.sum(dw,axis=0)[:,None,None]*np.eye(3)-np.einsum('xu,xui,xuj->uij',dw,T,T)
        return res,G,rho
    history=[]
    for it in range(32):
        res,G,rho=at(c,True);norm=np.linalg.norm(res,axis=1)
        history.append(float(norm.max()))
        if norm.max()<2.e-11:break
        dc=-np.linalg.solve(G+1.e-10*np.eye(3),res[...,None])[...,0]
        size=np.linalg.norm(dc,axis=1);dc*=np.minimum(1.,3./np.maximum(size,eps))[:,None]
        accepted=np.zeros(count,dtype=bool);old=c.copy()
        for scale in (1.,.5,.25,.125,.06,.025,.007):
            candidate=old+scale*dc;other=np.linalg.norm(at(candidate),axis=1)
            ok=(other<norm)&~accepted;c[ok]=candidate[ok];accepted|=ok
        if not np.any(accepted):break
    res,G,rho=at(c,True)
    return c,dict(closure=float(np.max(np.linalg.norm(res,axis=1))),
        sigma=float(np.linalg.eigvalsh(G).min()),nonzero=float(rho.min()),iterations=history,
        length_surplus=float(np.min(w@v-np.linalg.norm(delta,axis=1))),cmax=float(np.max(np.linalg.norm(c,axis=1))))


class Actual:
    def __init__(self,hard,t,x,u,reference,bulge,quadrature):
        self.hard=hard;self.t=t;self.u=u
        L=hard.get(False,t,np.array([0.]),u)[:,0];R=hard.get(True,t,np.array([1.]),u)[:,0]
        field=Directions(reference,L,R,bulge)
        gl,gw=np.polynomial.legendre.leggauss(quadrature);D=np.diff(x)
        z=(x[:-1,None]+.5*D[:,None]*(1+gl)).ravel();w=(.5*D[:,None]*gw).ravel()
        c,stats=solve_moment(field,z,w,R[0]-L[0]);self.stats=stats
        def velocity(s):
            v,dv,q,dq,b,db=field.at(s)
            a=q+b[:,None,None]*c;da=dq+db[:,None,None]*c
            n=np.linalg.norm(a,axis=-1);T=a/np.maximum(n,eps)[...,None]
            rate=dv[...,None]*T+v[...,None]*(da-np.sum(T*da,axis=-1)[...,None]*T)/np.maximum(n,eps)[...,None]
            return v[...,None]*T,rate,n
        V,A,n=velocity(x);T,_,_=velocity(z)
        delta=np.einsum('j,ijuk->iuk',gw,T.reshape(len(D),quadrature,len(u),3))*(.5*D[:,None,None])
        X=np.concatenate((L[0][None],L[0][None]+np.cumsum(delta,axis=0)),axis=0)
        self.stats['integral_error']=float(np.linalg.norm(X[-1]-R[0],axis=1).max())
        self.stats['minimum_grid_norm']=float(n.min())
        X[-1]=R[0];V[0]=L[1];V[-1]=R[1];A[0]=L[3];A[-1]=R[3]
        self.P=poly(x,np.stack((X,V,A)))

    def eval(self,x,u):
        y=np.clip(x,0.,1.);tr=np.stack([self.P(y,j) for j in range(3)])
        Y=project(tr,self.u,u)
        for right in (False,True):
            edge=1. if right else 0.;d=(edge-x) if right else (x-edge);native=d<=0.
            if np.any(native):Y[:,native]=self.hard.get(right,self.t,x[native],u)
            rows=(d>0)&(d<.012)
            if not np.any(rows):continue
            vals=0.;delta=x[rows]-edge
            for j,weight in ((1,6.),(2,-8.),(3,3.)):
                a=edge-j*delta
                target=self.hard.get(right,self.t,a,u)
                source=self.hard.get(right,self.t,a,self.u)
                projected=project(source[[0,1,3]],self.u,u)
                vals=vals+weight*np.array([1,-j,1,j*j,-j,1])[:,None,None,None]*(target-projected)
            scale=1/.012 if right else -1/.012
            left=np.zeros_like(vals)
            Y[:,rows]+=base.mix(left,vals,base.cutoff(1.-d[rows]/.012,scale))
        return Y


def main(a,c):
    start=time.perf_counter();hard=Hard(a,c);worlds=[]
    for k in (0,1):
        with np.load(a.input/'saved_reference'/f'clean-reference-{k}.npz') as z:
            worlds.append((z['x'],z['u'],spec.warp(z['W'])))
    # The velocity proposal uses a single declared interpolating tensor.
    # The true metric comparisons below always use the original unmodified
    # Cartesian two-jets at the two stored layouts.
    x0,u0,W0=worlds[1];inside=(x0>1.e-12)&(x0<1.-1.e-12)
    knots=np.r_[0.,x0[inside],1.]
    x=np.unique(np.r_[knots,np.linspace(0.,1.,117)])
    x=x[np.r_[True,np.diff(x)>1.e-11]]
    match=[]
    for xx,uu,W in worlds:
        row=[]
        for right in (False,True):
            valid=xx>=1. if right else xx<=0.
            exact=hard.get(right,0.,xx[valid],uu)
            row.append(np.max(abs(exact-W[:,valid]),axis=(1,2,3)).tolist())
        match.append(row)
    out=dict(results=[],initial_hard_replay=match,status='in progress')
    def save():out['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    for resolution in c['arc']['resolutions']:
        u=TAU*(np.arange(resolution)+.193)/resolution
        old=np.concatenate((hard.get(False,0.,np.array([0.]),u)[[0,1,3]],
                project(W0[[0,1,3]][:,inside],u0,u)[[0,1,3]],hard.get(True,0.,np.array([1.]),u)[[0,1,3]]),axis=1)
        reference=poly(knots,old)
        for t in c['arc']['times']:
            for bulge in c['arc']['bulges']:
                A=Actual(hard,t,x,u,reference,bulge,c['arc']['quadrature'])
                rec=dict(t=t,bulge=bulge,resolution=resolution,moment=A.stats,fields=[])
                nm=f'meridian-polynomial-{resolution}-{t}-{bulge}.npz'
                rec['coefficient']=spec.save_npz(a.out/nm,x=x,u=u,c=A.P.c)
                for j,(xx,us,W) in enumerate(worlds):
                    Y=A.eval(xx,us);r=base.two_ball_measure(W,Y,xx,us)
                    Wt=W[1];Yt=Y[1]
                    vals=np.einsum('xui,xui->xu',Yt,Yt)/np.einsum('xui,xui->xu',Wt,Wt)-1
                    i,k=np.unravel_index(abs(vals).argmax(),vals.shape)
                    r.update(radial_error=float(abs(vals[i,k])),radial_site=[float(xx[i]),float(us[k])])
                    ix=(xx>0)&(xx<1)
                    approx=project(np.stack([reference(xx[ix],h) for h in range(3)]),u,us)[1]
                    r['source_speed_error']=float(np.max(abs(np.linalg.norm(approx,axis=-1)/np.linalg.norm(Wt[ix],axis=-1)-1.)))
                    r['field']=spec.save_npz(a.out/f'meridian-physical-{resolution}-{t}-{bulge}-{j}.npz',x=xx,u=us,W=Y)
                    rec['fields'].append(r)
                out['results'].append(rec);save()
    out['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('input','out','config'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
