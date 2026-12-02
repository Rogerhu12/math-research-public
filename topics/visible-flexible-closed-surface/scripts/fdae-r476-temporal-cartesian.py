"""Joint Bernstein-in-time, cyclic-threefold Cartesian solve in fixed material longitude coordinates."""
import argparse
import hashlib
import importlib
import json
import math
import os
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import cholesky_banded,cho_solve_banded


def included(options):
    for name in options:
        if Path(__file__).resolve().with_name(name+'.py').is_file():return importlib.import_module(name)
    raise FileNotFoundError(options)


def weights(n,t):
    return np.array([math.comb(n,j)*t**j*(1-t)**(n-j) for j in range(n+1)])


def elevate(c,degree):
    while len(c)<=degree:
        n=len(c);y=np.empty((n+1,*c.shape[1:]))
        y[0]=c[0];y[-1]=c[-1]
        for j in range(1,n):y[j]=(j/n)*c[j-1]+(1-j/n)*c[j]
        c=y
    if len(c)!=degree+1:raise ValueError('time refinement is not nested')
    return c


def factors(s,ell):
    pts,weights=np.polynomial.legendre.leggauss(6)
    x=((np.arange(s.spans)[:,None]+(pts+1)/2)/s.spans).ravel()
    w=np.tile(weights,s.spans)/(2*s.spans);bands=[]
    for d in range(3):
        h=np.zeros((6,s.nr))
        for j in range(0,len(x),32):
            rr=s.bs(x[j:j+32],d)/s.L**d
            for k in range(6):
                h[k,:s.nr-k]+=np.einsum('ti,t,ti->i',rr[:,k:],w[j:j+32],rr[:,:s.nr-k],optimize=True)
        bands.append(h)
    return [(cholesky_banded(bands[0]*az**2+2*ell**2*az*bands[1]+ell**4*bands[2],lower=True),True)
            for az in (1+(ell*k)**2 for k in range(len(s.ks)+1))]


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('scripts','native','reference','overlay','warp','warm','out'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--allow-warm',required=True);ap.add_argument('--degree-t',type=int,default=2)
    ap.add_argument('--training-times',type=int,default=5);ap.add_argument('--audit-times',type=int,default=9)
    ap.add_argument('--grid-cache',type=Path,required=True);ap.add_argument('--time-cache',type=Path,required=True)
    ap.add_argument('--steps',type=int,default=1);ap.add_argument('--ell',type=float,default=.026)
    ap.add_argument('--temp-ppm',type=float,default=20.);ap.add_argument('--step-ppm',type=float,default=120.)
    ap.add_argument('--new-grid',type=float,nargs=3,action='append',default=[])
    a=ap.parse_args();sys.path[:0]=[str(Path(__file__).resolve().parent),str(a.scripts)]
    if (a.audit_times-1)%(a.training_times-1) or a.training_times<a.degree_t+1 or a.degree_t<1:raise ValueError('nested time grids')
    M=included(['r476_chiral_release','fdae-r476-chiral-release']);st=included(['r476_stream_refinement','fdae-r476-stream-refinement'])
    ax=importlib.import_module('2026-12-02-2f975-fixed-r436-curved-axial');A=ax.A
    F=ax.CurvedFamily(a.native,a.reference,a.overlay);flat=M.nearby(['flat_meridian_registration.py','fdae-fixed-flat-meridian-registration.py'])
    sm=M.nearby(['waist_full_softmax.py','fdae-fixed-allgrid-softmax.py'])
    with np.load(a.warp) as z:
        w=flat.Warp(int(z['spans']));w.anchor=1/40;warp=z['coeff'];wid=hashlib.sha256(warp.tobytes()).hexdigest()
    with np.load(a.warm) as z:
        if not bool(z['cyclic_threefold']) or str(z['overlay'])!=F.field_id or str(z['warp'])!=wid or str(z['metric'])!=F.metric_id:raise ValueError('wrong initial position/mark')
        n=int(z['spans']);nk=len(z['ks']);raw=z['temporal'] if 'temporal' in z else z['c'];is_time='temporal' in z
        if hashlib.sha256(raw.tobytes()).hexdigest()!=a.allow_warm:raise ValueError('warm coefficients')
    rel=M.Chiral(A,F,n,nk)
    c=np.array([rel.phy.unpack(v) for v in raw]) if is_time else np.repeat(rel.phy.unpack(raw)[None],a.degree_t+1,axis=0)
    c=elevate(c,a.degree_t);pin=rel.eq
    if np.any(c[:,pin]):raise ValueError('moving equatorial witness')
    cache=included(['r476_grid_cache','fdae-r476-grid-cache'])
    grids,cfg=cache.grids(st,ax,rel,w,warp,[(int(r),int(k),o) for r,k,o in a.new_grid],a.grid_cache)
    a.time_cache.mkdir(parents=True,exist_ok=True)
    phase=0.
    def setup(t):
        nonlocal phase
        phase=t
    class Envelope(sm.SpectralEnvelope):
        def __init__(self):pass
        @property
        def parts(self):
            for grid in grids:
                grid.set_phase(phase);q,r=grid.harm[:2]
                for _,_,rb,co,E,G in grid.blocks:
                    yield rb[1],rb[0],q,r,grid.decode(co,1)[:,:,0],grid.decode(co,2)[:,:,0],1/np.sqrt(E)[:,:,None],1/np.sqrt(G)[:,:,None]
                grid.drop()
    env=Envelope();tr=np.linspace(0,1,a.training_times);audit=np.linspace(0,1,a.audit_times)
    temp=a.temp_ppm*1e-6
    phase_mass=np.array([weights(a.degree_t,t) for t in tr])
    # At the same coefficient field and phase every grid row has the same quadrature
    # multiplicity as in the original soft spectral envelope.
    def evaluate(z,times,needgrad):
        vals=[];gs=[];peaks=[]
        for t in times:
            wt=weights(a.degree_t,t);cc=np.tensordot(wt,z,1);setup(t)
            ids=hashlib.sha256(cc.tobytes()+repr((float(t),temp,cfg,F.field_id,wid)).encode()).hexdigest()
            path=a.time_cache/(ids+'.npz');done=False
            if path.exists():
                with np.load(path) as zz:
                    if not needgrad or 'g' in zz:
                        e,p=float(zz['energy']),float(zz['peak']);g=zz['g'] if needgrad else None;done=True
            if not done:
                e,p,g=env.evaluate(cc,temp,needgrad)
                zz=dict(energy=e,peak=p)
                if needgrad:zz['g']=g
                tmp=path.with_suffix('.tmp.npz');np.savez(tmp,**zz);os.replace(tmp,path)
                cache.trim()
            vals.append(e);peaks.append(p)
            print(json.dumps(dict(stage="time-slice",count=len(times),t=float(t),gradient=needgrad,peak=p)),flush=True)
            if needgrad:gs.append(wt[:,None,None]*g)
        vals=np.array(vals);mx=vals.max()
        mass=np.exp((vals-mx)/temp);energy=mx+temp*np.log(mass.sum())
        grad=np.tensordot(mass/mass.sum(),gs,1) if needgrad else None
        return energy,np.array(peaks),grad
    fac=factors(rel.s,a.ell)
    inv_t=np.linalg.inv(phase_mass.T@phase_mass/len(tr)+np.eye(a.degree_t+1)*.015)
    def inverse(g):
        y=np.tensordot(inv_t,g,1);y[:,pin]=0
        for j,(k,ph) in enumerate(rel.phy.desc):y[:,:,j]=cho_solve_banded(fac[k],y[:,:,j].T,check_finite=False).T
        y[:,pin]=0;return y
    def physical(z,times):
        out=[]
        for t in times:
            cc=np.tensordot(weights(a.degree_t,t),z,1);setup(t)
            rows=[]
            for grid in grids:
                grid.set_phase(t);rows.append(grid.score(cc)[0]);grid.drop()
            cache.trim();ring=rel.rings(cc);odd=rel.signs(cc)
            ok=(min(b['band'] for b in ring)>1e-6 and all(abs(k)>4e-6 for k in odd)
                and min(rel.signed_ctrl(cc)[0])>0 and all(r['K']<2.700 and r['D']<3.70 and r['rho']>.4 and r['offset']<1.8 and r['support']>.370 for r in rows))
            out.append(dict(time=float(t),grid_peaks=[r['peak'] for r in rows],K=max(r['K'] for r in rows),
                            mixed_included=True,phase=odd,rings=ring,passed=ok))
        return out
    a.out.mkdir(parents=True,exist_ok=True)
    def save(file,z):
        rr=np.stack([rel.phy.pack(row) for row in z]);tmp=file.with_suffix('.tmp.npz')
        np.savez(tmp,temporal=rr,spans=n,ks=rel.s.ks,eps=rel.m.eps,roots=rel.m.bs,equator_multiplicity=3,
                 overlay=F.field_id,warp=wid,metric=F.metric_id,cyclic_threefold=True,
                 time_coordinate='Bernstein-i_d(t), h=pi*t/3 on [0,1]')
        os.replace(tmp,file);return hashlib.sha256(rr.tobytes()).hexdigest(),hashlib.sha256(file.read_bytes()).hexdigest()
    energy,train,g=evaluate(c,tr,True)
    # No sampling equivalence of rotated material angles is assumed in these audits.
    audit_energy,apks,_=evaluate(c,audit,False)
    print(json.dumps(dict(stage='temporal-start',training=train.tolist(),audit=apks.tolist(),maximum=float(apks.max()),native_real=c.size,
             mean_temporal_spread=float(np.max(np.ptp(c,axis=0))),grids=cfg,settings=vars(a)),default=str),flush=True)
    probe=inverse(np.random.default_rng(7407).normal(size=c.shape));probe/=np.linalg.norm(probe)
    d=1e-8;fd=(evaluate(c+d*probe,tr,False)[0]-evaluate(c-d*probe,tr,False)[0])/(2*d)
    adj=float(np.vdot(g,probe));err=abs(adj-fd)/max(abs(adj),1e-9)
    if err>4e-4 or abs(adj)<1e-8:raise ArithmeticError(('temporal derivative',adj,fd,err))
    print(json.dumps(dict(stage='temporal-adjoint',analytic=adj,fd=fd,relative=err)),flush=True)
    for i in range(1,a.steps+1):
        direction=-inverse(g);slope=float(np.vdot(g,direction));direction*=a.step_ppm*1e-6/(-slope)
        for scale in (1.,.5,.2,.07,.025,.008):
            y=c+scale*direction
            if not all(min(rel.signed_ctrl(cc)[0])>0 for cc in y):continue
            v,vpk,_=evaluate(y,tr,False)
            if v>=energy or vpk.max()>=train.max():continue
            av,apk,_=evaluate(y,audit,False)
            if av>=audit_energy or apk.max()>=apks.max():continue
            rows=physical(y,audit)
            if not all(r['passed'] for r in rows):continue
            variations=float(np.max(np.ptp(y,axis=0)))
            if variations<1e-12:raise ArithmeticError('no genuine temporal control update')
            c=y;energy,train,g=evaluate(c,tr,True);apks=apk;audit_energy=av;ids=save(a.out/('step-'+str(i)+'.npz'),c)
            print(json.dumps(dict(stage='accepted',step=i,scale=scale,maximum=float(apks.max()),training=train.tolist(),audit=apks.tolist(),
                      temporal_coefficient_spread=variations,control_changes=[float(np.max(abs(scale*di))) for di in direction],
                      rows=rows,coefficient=ids[0],archive=ids[1])),flush=True)
            break
        else:
            print(json.dumps(dict(stage='no-admissible-time-step',step=i,maximum=float(apks.max()))),flush=True);break


if __name__=='__main__':main()
