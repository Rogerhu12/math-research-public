"""Full C3-polarization physical continuation of the R475-released R436/53d field."""
import argparse
import hashlib
import importlib
import importlib.util
import os
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import cho_solve_banded


def nearby(names):
    for name in names:
        p=Path(__file__).resolve().with_name(name)
        if p.is_file():break
    else:raise FileNotFoundError(names)
    sp=importlib.util.spec_from_file_location('fdae_'+p.stem,p)
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    return m


D=nearby(['r475_released_waist.py','fdae-r475-released-waist.py'])


class RotationModes:
    def __init__(self,s):
        self.s=s;self.desc=[(0,'z')]
        for k in s.ks:
            self.desc.extend([(int(k),'even'),(int(k),'odd')])
        self.n=len(self.desc)
    def angular(self,u,b):
        ans=np.zeros((len(u),self.n,3))
        if b==0:ans[:,0,2]=1.
        for k in self.s.ks:
            a=2*k-1
            co=k**b*np.cos(k*u+b*np.pi/2);si=k**b*np.sin(k*u+b*np.pi/2)
            if k%3==0:
                ans[:,a,2]=co;ans[:,a+1,2]=si
            else:
                sig=1 if k%3==1 else -1
                ans[:,a,0]=co;ans[:,a,1]=sig*si
                ans[:,a+1,0]=-sig*si;ans[:,a+1,1]=co
        return ans
    def pack(self,c):
        m=len(self.s.ks);z=np.zeros((self.s.nr,self.s.nu,3));z[:,0,2]=c[:,0]
        for k in self.s.ks:
            a,b=c[:,2*k-1],c[:,2*k]
            if k%3==0:z[:,k,2]=a;z[:,m+k,2]=b
            else:
                sig=1 if k%3==1 else -1
                z[:,k,0]=a;z[:,m+k,1]=sig*a;z[:,k,1]=b;z[:,m+k,0]=-sig*b
        return z.reshape(-1,3)
    def unpack(self,raw):
        m=len(self.s.ks);z=raw.reshape(self.s.nr,self.s.nu,3)
        c=np.zeros((self.s.nr,self.n));c[:,0]=z[:,0,2]
        for k in self.s.ks:
            c[:,2*k-1]=z[:,k,2 if k%3==0 else 0]
            c[:,2*k]=z[:,m+k,2] if k%3==0 else z[:,k,1]
        if not np.array_equal(raw,self.pack(c)):raise ValueError('not exact cyclic threefold parity')
        return c


class Chiral(D.Release):
    def __init__(self,A,F,spans,degree):
        super().__init__(A,F,spans,degree)
        self.phy=RotationModes(self.s);self.c=np.zeros((self.s.nr,self.phy.n));self.c3=5
    def seed_odd(self,c,amp):
        t=np.array([np.mean(self.s.bs.t[i+4:i+9]) for i in range(self.s.nr)])
        q=np.minimum(t,1-t);w=np.clip(q/(4*self.capq),0,1)
        y=c.copy();y[:,12]+=amp*64*w**3*(1-w)**3
        return y
    def signs(self,c):
        # The sine-six cosine-three invariant is determined from the entire actual latitude,
        # including native and remapped contributions. Each of the 193 Fourier samples
        # is at the actual physical point. The directed verifier pays this test separately.
        self.c=c;u=2*np.pi*np.arange(193)/193
        out=[]
        for j in (4,1):
            r=1.02+.1*.7;x=np.array([(r-1)/self.m.flat if j==4 else (self.m.rf-r)/self.m.flat])
            z=self._jets(j,x,u,0.,None,False)[0,:,0,2]
            a,b=[2*np.sum(z*np.exp(-1j*k*u))/len(u) for k in (3,6)]
            y=b*np.conj(a)**2
            out.append(float(y.imag/abs(a)**2) if abs(a)>1e-13 else 0.)
        return out
    def rings(self,c):
        self.c=c;out=[];u=2*np.pi*np.arange(769)/(3*768)
        for j in (4,1,5,0):
            if j in (4,1):
                rr=1.02+.1*np.linspace(.298,.302,9);x=(rr-1)/self.m.flat if j==4 else (self.m.rf-rr)/self.m.flat;sg=1
            else:
                v=np.linspace(.023,.027,9);x=v if j==5 else 1-v;sg=-1
            _,V,U,A,B,H=np.moveaxis(self._jets(j,x,u,0.,None,False),-2,0)
            n=-np.cross(V,U);norm=np.linalg.norm(n,axis=-1)
            dd=self.A.dd;e=dd(V,V);g=dd(U,U)
            ll=sg*dd(n,A)/(e*norm);bb=sg*dd(n,B)/(np.sqrt(e*g)*norm);hh=sg*dd(n,H)/(g*norm)
            eig=(ll+hh)/2-np.hypot((ll-hh)/2,bb)
            out.append(dict(chart=j,ring=float(eig[4].min()),band=float(eig.min())))
        return out


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('scripts','native','base-overlay','reference','warp','warm','out'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--allow-overlay',default='44922635ba553c5e2fc52674e819bc1e307f1d79f66f8be4e8b62b1ea172bb11')
    ap.add_argument('--allow-warm',required=True)
    ap.add_argument('--spans',type=int,default=256);ap.add_argument('--degree',type=int,default=25)
    ap.add_argument('--odd',type=float,default=.00003);ap.add_argument('--min-odd',type=float,default=.000004)
    ap.add_argument('--ell',type=float,default=.024);ap.add_argument('--step-ppm',type=float,default=130.)
    ap.add_argument('--temp-ppm',type=float,default=25.);ap.add_argument('--steps',type=int,default=3)
    ap.add_argument('--new-grid',type=float,nargs=3,action='append',default=[])
    a=ap.parse_args();sys.path.insert(0,str(a.scripts))
    ax=importlib.import_module('2026-12-02-2f975-fixed-r436-curved-axial');A=ax.A
    flat=nearby(['flat_meridian_registration.py','fdae-fixed-flat-meridian-registration.py'])
    sm=nearby(['waist_full_softmax.py','fdae-fixed-allgrid-softmax.py'])
    F=ax.CurvedFamily(a.native,a.reference,a.base_overlay)
    if F.field_id!=a.allow_overlay or F.metric_id!=flat.REF:raise ValueError('physical parent/metric')
    with np.load(a.warp) as z:
        w=flat.Warp(int(z['spans']));w.anchor=1/40;warp=z['coeff'];wid=hashlib.sha256(warp.tobytes()).hexdigest()
        if wid!='53cce18eeebe74a0609b5fee7611797f3312dce5073e590ffa03a3d797b4c3de':raise ValueError('frozen marking')
    with np.load(a.warm) as z:
        if hashlib.sha256(z['c'].tobytes()).hexdigest()!=a.allow_warm or str(z['overlay'])!=F.field_id or str(z['warp'])!=wid:raise ValueError('wrong warm position')
        chiral='cyclic_threefold' in z and bool(z['cyclic_threefold'])
    rel=Chiral(A,F,a.spans,a.degree);phy=rel.phy
    c=phy.unpack(A.N.Eq.load(a.warm,rel.s))
    if not chiral:c=rel.seed_odd(c,a.odd)
    pin=rel.eq
    if np.any(c[pin]):raise ValueError('moving material witness')
    specs=[(int(r),int(n),o) for r,n,o in a.new_grid]
    # Inside the grid re-evaluation below replace the D3 half-sector by the union of
    # that exact old grid and its reflected points, leaving every old sample untouched.
    original_grid=ax.RF.P.Grid
    class Sector(original_grid):
        def __init__(self,*v):
            super().__init__(*v)
            self.u=np.unique(np.r_[self.u,2*np.pi/3-self.u])
    ax.RF.P.Grid=Sector
    try:grids,cfg=D.registration_grid(ax,rel,w,warp,specs)
    finally:ax.RF.P.Grid=original_grid
    env=sm.SpectralEnvelope(grids)
    fac=A.inverse(rel.s,a.ell);facs=[fac[k] for k,phase in phy.desc]
    def inv(b):
        y=b.copy();y[pin]=0.
        y=np.stack([cho_solve_banded(v,r,check_finite=False) for v,r in zip(facs,y.T,strict=True)],axis=1)
        y[pin]=0.;return y
    a.out.mkdir(parents=True,exist_ok=True)
    cfgout={k:str(v) if isinstance(v,Path) else v for k,v in vars(a).items()}
    def save(path,z):
        raw=phy.pack(z);tmp=path.with_suffix('.tmp.npz')
        np.savez(tmp,c=raw,spans=rel.s.spans,ks=rel.s.ks,eps=rel.m.eps,roots=rel.m.bs,equator_multiplicity=3,
               overlay=F.field_id,warp=wid,metric=F.metric_id,cyclic_threefold=np.array(True))
        os.replace(tmp,path)
        return hashlib.sha256(raw.tobytes()).hexdigest(),hashlib.sha256(path.read_bytes()).hexdigest()
    def gate(rows,br,ss,phase):
        return all(r['K']<2.700 and r['D']<3.70 and r['rho']>.4 and r['support']>.370 and r['offset']<1.8 for r in rows) and min(r['band'] for r in br)>1.e-6 and min(ss)>0 and all(abs(v)>a.min_odd for v in phase)
    def observe(z):return [gr.score(z)[0] for gr in grids],rel.rings(z),rel.signed_ctrl(z)[0],rel.signs(z)
    obs,br,ss,phase=observe(c)
    temp=a.temp_ppm*1e-6;energy,inc,g=env.evaluate(c,temp)
    if not gate(obs,br,ss,phase):
        A.emit('failed-seed',rows=obs,rings=br,signs=ss,phase=phase,maximum=inc);return
    ids=save(a.out/'start.npz',c)
    A.emit('chiral-start',rows=obs,maximum=inc,rings=br,signs=ss,phase=phase,coefficient=ids[0],archive=ids[1],
           native_slots=c.size,grids=cfg,sector_angles=[len(gr.u) for gr in grids],settings=cfgout)
    probe=inv(np.random.default_rng(476).normal(size=c.shape));probe/=np.linalg.norm(probe)
    eps=1e-8;fd=(env.evaluate(c+eps*probe,temp,False)[0]-env.evaluate(c-eps*probe,temp,False)[0])/(2*eps)
    adj=float(np.vdot(g,probe));err=abs(fd-adj)/max(abs(adj),1e-9)
    if err>5e-4 or abs(adj)<1e-7:raise ArithmeticError(('chiral derivative',adj,fd))
    A.emit('chiral-adjoint',fd=fd,analytic=adj,relative=err)
    for i in range(1,a.steps+1):
        direction=-inv(g);slope=float(np.vdot(g,direction));direction*=a.step_ppm*1e-6/(-slope)
        for scale in (1.,.5,.2,.07,.025,.008,.002):
            y=c+direction*scale;v,mx,_=env.evaluate(y,temp,False)
            if v>=energy or mx>=inc:continue
            obs,br,ss,ph=observe(y)
            if not gate(obs,br,ss,ph) or any(p*q<=0 for p,q in zip(ph,phase,strict=True)):
                A.emit('chiral-rejected',scale=scale,maximum=mx,rows=obs,rings=br,phase=ph);continue
            c=y;phase=ph;energy,inc,g=env.evaluate(c,temp);ids=save(a.out/('step-'+str(i)+'.npz'),c)
            A.emit('chiral-step',step=i,scale=scale,maximum=inc,rows=obs,rings=br,phase=ph,coefficient=ids[0],archive=ids[1])
            break
        else:break
    A.emit('terminal',maximum=inc,coefficient=ids[0])


if __name__=='__main__':main()
