"""Finite Cartesian Cauchy fields on both inner wings, joined through the inner equator.

The fixed R447 metric supplies a meridian arclength and latitude radius.  The
Codazzi integration only proposes positions.  Every evaluated spatial derivative
of the physical field is taken from a single radial Hermite / angular Fourier
position, added to the analytic parent. The actual released rim translation is
constant on the two integration wings and interpolated through their common return.
"""
import argparse
from functools import lru_cache
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


Q=load('3f95_strong_waist_both_released_returns')
R,C,S,W=Q.R,Q.C,Q.S,Q.W
halfturn=np.pi/3
reflect=np.array([1.,1.,-1.])
pairs=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def metric(v):
    w=np.sqrt(2-v*v)
    y=-v*w
    yp=-2*(1-v*v)/w
    ypp=4*v/w-2*v*(1-v*v)/w**3
    r=1+.75*y+.2*y**6
    ry=.75+1.2*y**5
    rp=ry*yp
    rpp=ry*ypp+6*y**4*yp**2
    x=v/.045
    fp=2*.045*(2.5*x**4-3*x**5+x**6) if x<1 else 2*v-.045
    fpp=2*x**3*(10-15*x+6*x*x) if x<1 else 2.
    zp,zpp=-1.25*fp,-1.25*fpp
    q=np.hypot(rp,zp)
    qp=(rp*rpp+zp*zpp)/q
    return r,q,qp,rp/q,-(rpp*zp-rp*zpp)*zp/(r*q**4)


def codazzi_phase(parent,h,vnodes,n,degree):
    u=2*np.pi*np.arange(n)/n
    z=np.stack(R.B.state(h).six([1.],u,0.,True,False))[:,0]
    p,vr,vu,ar,bu,du=z
    t=-vr
    unit=vu
    norm=np.cross(t,unit)
    state=np.column_stack((-np.sum(norm*bu,axis=1),np.sum(norm*du,axis=1),p,t,unit,norm))
    freq=np.arange(n//2+1)
    deriv=1j*freq*(freq<n/3)
    if min(state[:,1])<=0:raise ValueError(('wrong oriented physical Cauchy trace',min(state[:,1])))
    rr=np.array([0.,.03,.117,.35,.825])
    gg,_,kg=parent.original.geometry(2,rr,np.array([.22]))
    err=max(max(abs(metric(v)[0]**2-gg[i,0,1,1]),abs(metric(v)[1]**2-gg[i,0,0,0]),
                abs(metric(v)[4]-kg[i,0])) for i,v in enumerate(rr))
    if err>2e-10:raise ValueError(('analytic metric mismatch',err))
    def rhs(v,z):
        r,q,qp,fs,K=metric(v)
        b,c=z[:,0],z[:,1]
        a=(K+b*b)/c
        d=np.fft.irfft(np.fft.rfft(np.column_stack((a,b)),axis=0)*deriv[:,None],n=n,axis=0)
        T,U,N=z[:,5:8],z[:,8:11],z[:,11:14]
        return np.column_stack((q/r*(d[:,0]-2*fs*b),q/r*(d[:,1]+fs*(a-c)),
              q*T,q*a[:,None]*N,q*b[:,None]*N,-q*(a[:,None]*T+b[:,None]*U)))
    def dat(v,z):
        r,q,qp,fs,K=metric(v)
        a=(K+z[:,0]**2)/z[:,1]
        return np.stack((z[:,2:5],q*z[:,5:8],qp*z[:,5:8]+q*q*a[:,None]*z[:,11:14]))
    native=np.concatenate([parent.base.six(2,vs,u+h,h)[[0,1,3]]@R.rotation(h)
                           for vs in np.array_split(vnodes, max(1,len(vnodes)//12))],axis=1)
    samples=[]
    v=0.
    seam=None
    ortho=0.
    for idx,stop in enumerate(vnodes):
        while v<stop-1e-15:
            r,q,_,_,K=metric(v)
            b,c=state[:,0],state[:,1]
            wave=q/r*np.max((abs(b)+np.sqrt(abs(K)))/abs(c))
            dt=min(.0006,.18*(2*np.pi/n)/(.1+wave),stop-v)
            if dt<1e-10 or c.min()<=.0003 or not np.isfinite(wave):
                raise ArithmeticError(('Cauchy trace singular on this grid',v,h,c.min(),wave))
            k1=rhs(v,state);k2=rhs(v+dt/2,state+k1*dt/2)
            k3=rhs(v+dt/2,state+k2*dt/2);k4=rhs(v+dt,state+k3*dt)
            state+=dt/6*(k1+2*k2+2*k3+k4);v+=dt
        data=dat(stop,state)
        F=state[:,5:].reshape(n,3,3)
        ortho=max(ortho,np.max(abs(F@F.swapaxes(1,2)-np.eye(3))))
        # Subtract the actual analytic parent in body coordinates.  At v=0 that
        # parent carries the exact (full angular, all-time) two-jet on the rim.
        actual=native[:,idx]
        delta=data-actual
        if stop==0.:
            seam=float(np.max(abs(delta)))
            if seam>1e-9:raise ValueError(('physical incoming jets disagree',h,seam))
            delta[:]=0.
        samples.append(np.fft.rfft(delta,axis=1)[:,:degree+1,:]/n)
    print(json.dumps(dict(stage='inner-cauchy-cartesian-integration',h=h,seam=seam,
          frame_orthogonality=float(ortho),metric_check=err,terminal_min_c=float(state[:,1].min()))),flush=True)
    return np.stack(samples)


def build(parent,path,cells,degree,n,phases,end):
    if 3*degree>n or end>=1 or end<=.045:raise ValueError('spatial range or Fourier Nyquist')
    nodes=np.unique(np.r_[np.linspace(0,end,cells+1),.045])
    rows=[codazzi_phase(parent,h,nodes,n,degree) for h in np.linspace(0,halfturn,phases)]
    np.savez_compressed(path,c=np.stack(rows),v=nodes,parent=parent.physical,
                        g=parent.original.metric_id,source=C.sha(__file__),phases=phases)


def time_mix(co,h):
    times=np.linspace(0.,1.,len(co))
    x=h/halfturn
    # Global Lagrange interpolation is used only in time.  All rows have exact
    # zero boundary jets, so every intermediate phase satisfies the same clamp.
    coeff=np.ones(len(co))
    for i,t in enumerate(times):
        for j,jt in enumerate(times):
            if j!=i:coeff[i]*=(x-jt)/(t-jt)
    return np.tensordot(coeff,co,axes=(0,0))


class Family:
    def __init__(self,parent,path,cut):
        self.base=parent;self.original=parent.original;self.m=parent.m;self.rb=parent.rb
        self.flat,self.rf,self.width,self.bs=self.m.flat,self.m.rf,self.m.width,self.m.bs
        self.cut=float(cut)
        with np.load(path,allow_pickle=False) as z:
            if str(z['parent'])!=parent.physical or str(z['g'])!=self.original.metric_id or str(z['source'])!=C.sha(__file__):
                raise ValueError('incompatible coefficients')
            self.c=z['c'];self.nodes=z['v']
        if not .045<self.cut<=self.nodes[-1]:raise ValueError('cut outside the computed patch')
        self.identity=dict(parent=parent.identity,cauchy_archive=C.sha(path),cut=self.cut.hex(),
                           source=C.sha(__file__),g=self.original.metric_id,field='two Hermite-Fourier Cauchy wings with one axial-height quintic across their equator')
        self.physical=S.identity(self.identity)
        self.freq=np.arange(self.c.shape[-2])
    @lru_cache(maxsize=32)
    def spl(self,h):
        return BPoly.from_derivatives(self.nodes,time_mix(self.c,h))
    def fourier(self,h,x,u):
        p=self.spl(h)
        angle=np.exp(1j*np.outer(u-h,self.freq));scale=np.ones(len(self.freq))*2;scale[0]=1.
        a=[angle*((1j*self.freq)**k*scale) for k in range(3)]
        coeff=[p(x,i) for i in range(3)]
        return np.stack([np.einsum('rkz,uk->ruz',coeff[i],a[k]).real@R.rotation(h).T for i,k in pairs])
    def pose(self,h):
        c=self.base.localpose
        v=np.clip(h/halfturn,0,1)*(len(c)-1);i=min(int(v),len(c)-2);d=v-i
        s=d**3*(10-15*d+6*d*d)
        return ((1-s)*c[i]+s*c[i+1])@R.rotation(h).T
    def axial(self,j,x):
        _,z,_,_,_,dz,_,_,_,d2z,*_=self.original.old._data(j,x)
        return -z,-dz,-d2z
    def six(self,j,x,u,h=0.):
        x=np.asarray(x);u=np.asarray(u);h=float(h)
        if j not in (2,3):return self.base.six(j,x,u,h)
        z=self.base.base.six(j,x,u,h).copy()
        v=x if j==2 else 1-x
        keep=v<=self.cut+2e-15
        pose=self.pose(h)
        if np.any(keep):
            d=self.fourier(h,v[keep],u)
            if j==3:
                d=d*reflect;d[[1,4]]*=-1.
            d[0]+=pose if j==2 else -pose
            z[:,keep]+=d
        if np.all(keep):return z
        xa=np.array([self.cut]);lo,dlo,d2lo=self.axial(2,xa)
        lo,dlo,d2lo=lo[0],dlo[0],d2lo[0]
        hi=-lo
        s,ds,dss=self.axial(j,x[~keep])
        # Construct the polynomial from *angular coefficient functions*.  Its
        # first/second angular derivatives also need endpoint mixed derivatives
        # of up to order (2,2), supplied by the very same finite position.
        p=self.spl(h);ck=[p(self.cut,i) for i in range(3)]
        angle=np.exp(1j*np.outer(u-h,self.freq));weights=np.ones(len(self.freq))*2;weights[0]=1.
        values={}
        for k in range(3):
            a=angle*(weights*(1j*self.freq)**k)
            y=np.stack([np.einsum('kc,uk->uc',c,a).real@R.rotation(h).T for c in ck])
            e=np.stack((y[0],y[1]/dlo,(y[2]-y[1]*d2lo/dlo)/dlo**2))
            f=e*reflect
            f[1]*=-1
            if k==0:e[0]+=pose;f[0]-=pose
            poly=BPoly.from_derivatives([lo,hi],[e,f])
            for i in range(3-k):values[(i,k)]=poly(s,i)
        raw=np.stack([values[key] for key in pairs])
        z[:,~keep]+=S.apply_radial(raw,ds,dss)
        return z


def load_family(exterior,opening,field,cut=.45):
    return Family(R.load_family(exterior,opening),field,cut)


def observe(parent,path,cut):
    fam=Family(parent,path,cut)
    rows=[]
    for h in np.linspace(0,halfturn,13):
        v=np.unique(np.r_[np.linspace(0,1,101),.045,cut-.000001,cut,cut+.000001])
        u=2*np.pi*(np.arange(179)+.379)/179
        score=[]
        for j in (2,3):
            x=v if j==2 else 1-v
            p,V,U,A,B,D=fam.six(j,x,u,h)
            g,_,_=fam.original.geometry(j,x,u)
            X=np.stack((V,U),axis=-2);I=X@X.swapaxes(-1,-2)
            n=np.cross(V,U);norm=np.linalg.norm(n,axis=-1)
            if np.min(norm)<1e-8:raise ArithmeticError('nonimmersed sample')
            n/=norm[...,None]
            II=np.stack([np.sum(z*n,axis=-1) for z in (A,B,B,D)],axis=-1).reshape(I.shape)
            chol=np.linalg.inv(np.linalg.cholesky(g))
            val=np.max(abs(np.linalg.eigvalsh(chol@I@chol.swapaxes(-1,-2)-np.eye(2))),axis=-1)
            inv=np.linalg.inv(np.linalg.cholesky(I))
            K=abs(np.linalg.eigvalsh(inv@II@inv.swapaxes(-1,-2))).max(axis=-1)
            score.append([val[v<=cut].max(),val[v>cut].max(),K[v<=cut].max(),K[v>cut].max()])
        rows.append(np.max(score,axis=0))
    print(json.dumps(dict(stage='single-position-two-Cauchy-wings',physical=fam.physical,
                          cut=cut,own_13phase_wing_bridge_gram_K=np.max(rows,axis=0).tolist())),flush=True)
    return fam,np.max(rows,axis=0)


if __name__=='__main__':
    a=argparse.ArgumentParser()
    for name in ('exterior','opening','out'):a.add_argument(name,type=Path)
    a.add_argument('--cells',type=int,default=112);a.add_argument('--modes',type=int,default=96)
    a.add_argument('--angles',type=int,default=384);a.add_argument('--phases',type=int,default=5)
    a.add_argument('--end',type=float,default=.845)
    v=a.parse_args()
    f=R.load_family(v.exterior,v.opening)
    build(f,v.out,v.cells,v.modes,v.angles,v.phases,v.end)
    scored=[observe(f,v.out,x) for x in (.08,.15,.25,.40,.56,.70,.82)]
    best=min(scored,key=lambda item:max(item[1][:2])+max(0.,max(item[1][2:])-2.703))
    C.complete(best[0],79,163,17)
    print(json.dumps(dict(stage='inner-Cauchy-full-terminal',selected_cut=best[0].cut,
                          physical=best[0].physical,identity=best[0].identity,
                          material=W.material(*W.witnesses(best[0])))),flush=True)
