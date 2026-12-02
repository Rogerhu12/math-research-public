#!/usr/bin/env python3
"""Fit the two full Codazzi residuals with determinant and prescribed shape bounds exact.

A real previously fitted 42-field free-pole receipt is required. Its physical
annular l,m fields are re-evaluated, mapped into the admissible Gauss slice,
and projected into these new variables. Its actual polar controls are carried
over as real raw Hopf data. Original finite field defects and clipping are
reported. No conclusion on genuine ambient curvature or reach follows from
the algebraic shape bound without full position and compatibility checks.
"""
import argparse
import json
from pathlib import Path
import time

import numpy as np
from scipy.optimize import least_squares
from scipy.special import expit
import r938_free_Hopf_polar_disk_and_full_waist_to_pole_boundary_fit as free

gc=free.gc
saddle=free.saddle
B=1/.235
DISK_B=4.05
EPS=.004
TRAIN=(.125,.375,.625,1.)


def ang(z):
    size=z.shape[-1]; f=np.fft.rfft(z,axis=-1)
    return np.fft.irfft(f*1j*np.arange(f.shape[-1]),n=size,axis=-1)


def integrate(f,t):
    dt=np.diff(t)[None,:,None]
    return np.concatenate((np.zeros_like(f[:,:1]),np.cumsum(dt*(f[:,:-1]+f[:,1:])/2,axis=1)),axis=1)


def polar(g,coeff):
    bases,z,lam=g.diskbasis
    vv=np.einsum('jruk,bk->bjru',bases,coeff,optimize=True)
    w,wz,wb=vv[:,0],vv[:,1],vv[:,2]
    cap=(DISK_B-1/DISK_B)/2
    a=1/lam**4; az=(1+abs(z)**2)**3*z.conj()/4
    inv=1/np.sqrt(1+a*abs(w)**2/cap**2)
    dz=(a*(w.conj()*wz+w*wb.conj())+az*abs(w)**2)/cap**2
    q=inv*w; qz=inv*wz-w*inv**3*dz/2; qb=inv*wb-w*inv**3*dz.conj()/2
    H=np.sqrt(1+a*abs(q)**2)
    Hz=(a*(q.conj()*qz+q*qb.conj())+az*abs(q)**2)/(2*H)
    f=q*np.exp(2j*g.u)/lam**2
    return np.stack((H-f.real,f.imag,H+f.real),axis=1),free.RHO*(qb-lam**2*Hz)



class AuditGrid(free.Grid):
    def __init__(self,source,n,rad,shoulder_nodes):
        self.src=source; self.n=n; self.u=2*np.pi*np.arange(n)/n
        self.k=np.arange(n//2+1); self.nf=len(self.k); self.rho=free.RHO
        interval=[]; self.shoulders=[]
        for lo,hi in zip(source.edges[:-1],source.edges[1:]):
            old_mollified=(lo>=source.begin-1e-12 and abs((hi-lo)-2*free.base.EPS)<1e-10)
            count=shoulder_nodes if old_mollified else max(6,round(rad*(hi-lo)/source.end)+1)
            if old_mollified: self.shoulders.append(dict(left=float(lo),right=float(hi),positions=count))
            part=np.linspace(lo,hi,count); interval.extend(part if not interval else part[1:])
        if not self.shoulders: raise ValueError('the true mollified sphere/cone shoulder was not identified')
        self.t=np.array(interval); self.flat=source.flat; self.edges=source.edges
        self.p,self.z,self.pv,self.sy,normal=source.values(self.t)
        self.pt=-self.pv; self.K=normal*self.sy/self.p
        self.form0=np.stack((self.sy/self.p,np.zeros(len(self.t)),normal))
        x=np.clip((self.t-self.flat)/(source.end-self.flat),0,1); self.x=x
        b=gc.bump(x); self.pair=np.column_stack(((1-x)*b,x*b))
        w=(self.t-(source.begin-source.h))/source.h
        self.pair1=np.column_stack((gc.bump((w-.10)/.32),gc.bump((w-.58)/.32)))
        self.transforms=[gc.transfer(v,self.p,self.pt,self.t) for v in (self.pair,self.pair1)]
        self.lift=self.kernel(x*x*(3-2*x))
        fl=[]
        for j in (2,3,4):
            pol=gc.bump(x)*np.polynomial.legendre.legval(2*x-1,[0]*j+[1])
            for k in (0,2,4,6): fl.append(self.project(pol[:,None]*np.cos(k*self.u)[None,:]))
        self.free=np.stack(fl,axis=-1)
        self.rd=np.linspace(free.D,0,max(15,rad//2+1))
        self.disk_time=self.t[-1]+free.D-self.rd; self.disk_p=np.sin(self.rd)
        self.disk_z=self.z[-1]+np.cos(self.rd)-np.cos(free.D)


def direct_steps(g,order):
    t=g.full[0]; dt=np.diff(t); x,w=saddle.rule(order)
    nodes=t[:-1,None]+dt[:,None]*(1+x)/2
    outer=nodes<=g.src.end
    # This is evaluated directly from physical unit speeds. No difference
    # of absolute order-one coordinates is used, including inside 2 epsilon.
    q=np.empty(nodes.shape); sy=np.empty(nodes.shape)
    if outer.any():
        _,_,q0,sy0,_=g.src.values(nodes[outer]); q[outer]=q0; sy[outer]=sy0
    r=free.D-(nodes[~outer]-g.src.end)
    q[~outer]=np.cos(r); sy[~outer]=np.sin(r)
    return np.column_stack((-dt*(q@w)/2,dt*(sy@w)/2))


def forward(g,d,ann,disk,calibrated=True):
    f=np.concatenate((ann,disk[:,:,1:]),axis=2); t,p,z,q,sy,n0=g.full
    shape=(len(f),g.n,3); X=np.broadcast_to(d['X'],shape).copy()
    E=np.broadcast_to(d['e'],shape).copy(); T=np.broadcast_to(d['T'],shape).copy()
    out=[(X,E,T)]; increments=[]
    for i,dt in enumerate(np.diff(t)):
        m=(f[:,1,i]+f[:,1,i+1])/2; n=(f[:,2,i]+f[:,2,i+1])/2
        delta=g.beta[i]-g.beta[i+1]
        if calibrated: n=n-(n0[i]+n0[i+1])/2+delta/dt
        speed=np.hypot(n,m); axis=(m[...,None]*T-n[...,None]*E)/np.maximum(speed,1e-30)[...,None]
        aa=dt*speed; mid=free.rot(T,axis,np.cos(aa/2),np.sin(aa/2)); step=dt*mid
        if calibrated:
            dpr,dz=g.actual_steps[i]
            step+=(-q[i]*dpr+sy[i]*dz-dt*np.cos(delta/2))*T
            step+=(sy[i]*dpr+q[i]*dz+dt*np.sin(delta/2))*np.cross(E,T)
        X=X+step; ca=np.cos(aa); sn=np.sin(aa); E,T=free.rot(E,axis,ca,sn),free.rot(T,axis,ca,sn)
        out.append((X,E,T)); increments.append(step)
    return tuple(np.stack([r[j] for r in out],axis=1) for j in range(3))+(np.stack(increments,axis=1),)


def source_junction_audit(g,inc):
    t,p,z,q,sy,n0=g.full; edges=np.r_[g.edges,t[-1]]
    er=np.column_stack((np.cos(g.u),np.sin(g.u),np.zeros(g.n))); ez=np.zeros_like(er); ez[:,2]=1.
    report=[]
    for k in range(1,len(edges)-1):
        at=int(np.argmin(abs(t-edges[k])))
        truth1=-q[at]*er+sy[at]*ez; truth2=-n0[at]*(sy[at]*er+q[at]*ez)
        pair=[]
        for low,high,right in ((edges[k-1],edges[k],True),(edges[k],edges[k+1],False)):
            ids=np.flatnonzero((t>=low-1e-13)&(t<=high+1e-13))
            sel=ids[-5:] if right else ids[:5]; d=t[sel]-t[at]; scale=max(abs(d))
            mat=np.stack([(d/scale)**i for i in range(5)])
            w=np.linalg.solve(mat,np.eye(5)[:,[1,2]])
            y=np.stack([np.sum(inc[at:i],axis=0) if i>=at else -np.sum(inc[i:at],axis=0) for i in sel])
            one=np.einsum('j,juc->uc',w[:,0],y)/scale
            two=2*np.einsum('j,juc->uc',w[:,1],y)/scale**2
            pair.append((one,two))
        report.append(dict(t=float(t[at]),left_width=float(edges[k]-edges[k-1]),
                right_width=float(edges[k+1]-edges[k]),
                left_errors=[float(gc.norm(pair[0][0]-truth1).max()),float(gc.norm(pair[0][1]-truth2).max())],
                right_errors=[float(gc.norm(pair[1][0]-truth1).max()),float(gc.norm(pair[1][1]-truth2).max())],
                jumps=[float(gc.norm(pair[0][0]-pair[1][0]).max()),float(gc.norm(pair[0][1]-pair[1][1]).max())]))
    return report

def setup(g):
    L=np.sqrt((g.K/B)**2+EPS**2)
    if np.any(g.form0[0]<=L) or np.any(g.form0[0]>=B): raise ValueError('reference circumferential curvature outside chart')
    g.lower=L; g.ref_w=np.log((g.form0[0]-L)/(B-g.form0[0]))
    x=g.x; g.S=x*x*(3-2*x)
    Bs=[]; Bs_m=[]
    for j in range(4):
        pol=np.polynomial.legendre.legval(2*x-1,[0]*j+[1])
        b=gc.bump(x)*pol
        for k in (0,2,4,6): Bs.append(b[:,None]*np.cos(k*g.u))
        for k in (2,4,6): Bs_m.append(b[:,None]*np.sin(k*g.u))
    g.BL=np.stack(Bs,axis=-1); g.BM=np.stack(Bs_m,axis=-1)
    g.powers=np.array([2,1,2,3]*4+[1,2,3]*4+[1]+[max(2,abs(i-j+2)//2) for i,j in free.POWERS[1:]])
    # Quadrature of both source Codazzi equations is independently available.
    g.ref_bias=(g.p*g.form0[0]-1)-gc.cum(g.pt*g.form0[2],g.t)


def logit_l(l,L):
    return np.log((l-L)/(B-l))


def mcap(l,K):
    return np.sqrt(np.maximum(0.,(B-l)*(B*l-K)/B))


def lifts(g,d,disk):
    L=g.lower
    left=logit_l(d['curvature'],L[0])-g.ref_w[0]
    lc,mc=disk[:,0,0],disk[:,1,0]; right=logit_l(lc,L[-1])-g.ref_w[-1]
    cap=mcap(lc,g.K[-1]); ratio=mc/cap
    if np.max(abs(ratio))>=1: raise ValueError('exact disk boundary outside strict global shape chart')
    mr=np.arctanh(ratio); S=g.S[None,:,None]
    return g.ref_w[None,:,None]+(1-S)*left[None,None]+S*right[:,None],S*mr[:,None]


def fields(g,d,s,par):
    size=len(g.powers); co=s**g.powers*(par[:,:size]+(1-s)*par[:,size:])
    disk,cr=polar(g,co[:,28:])
    w,v=lifts(g,d,disk)
    w+=np.einsum('ruk,bk->bru',g.BL,co[:,:16],optimize=True)
    v=v+np.einsum('ruk,bk->bru',g.BM,co[:,16:28],optimize=True)
    L=g.lower[None,:,None]; K=g.K[None,:,None]
    l=L+(B-L)*expit(w); m=mcap(l,K)*np.tanh(v); n=(K+m*m)/l
    return np.stack((l,m,n),axis=1),disk,cr


def weak(g,d,f):
    l,m,n=f[:,0],f[:,1],f[:,2]; p=g.p[None,:,None]
    left=p*l-d['curvature'][None,None]-integrate(ang(m)+g.pt[None,:,None]*n,g.t)
    mixed=p*p*m-integrate(p*ang(n),g.t)
    return left-g.ref_bias[None,:,None],mixed,left


def warm(g,data,old):
    # Fit only actual old material states after pointwise clipping, keeping
    # both exact new boundary lifts and the old physical clock in the mapping.
    ns=len(g.powers); prior=old.reshape(2,-1)
    seed=np.zeros((2,ns)); seed[:,28:]=prior[:,12:]
    targets=[[],[]]; design=[[],[]]; records=[]
    for s,d in data.items():
        f,_,_=free.combined(g,d,s,old[None]); l,m,n=f[0]; K=g.K[:,None]; L=g.lower[:,None]
        pol=s**g.powers[28:]*(seed[0,28:]+(1-s)*seed[1,28:])
        disk,_=polar(g,pol[None]); wl,wm=lifts(g,d,disk)
        low=L+.009*(B-L); high=B-.009*(B-L)
        lc=np.clip(l,low,high); cap=mcap(lc,K)
        ratio=m/np.maximum(1e-14,cap); limited=np.clip(ratio,-.92,.92)
        nc=(K+(cap*limited)**2)/lc
        vals=(logit_l(lc,L)-wl[0],np.arctanh(limited)-wm[0])
        for j,(a,bs,powers) in enumerate(zip(vals,(g.BL,g.BM),(g.powers[:16],g.powers[16:28]))):
            bs=bs*(s**powers); A=np.concatenate((bs,(1-s)*bs),axis=-1)
            design[j].append(A.reshape(-1,A.shape[-1])); targets[j].append(a.ravel())
        records.append(dict(s=s,l_clipped=float(np.mean(l!=lc)),mixed_clipped=float(np.mean(ratio!=limited)),
                            old_n_vs_projected=float(np.max(abs(nc-n)))))
    for j,(lo,hi) in enumerate(((0,16),(16,28))):
        A=np.concatenate(design[j]); rhs=np.concatenate(targets[j])
        ridge=.02*np.eye(A.shape[1]); sol=np.linalg.lstsq(np.vstack((A,ridge)),np.r_[rhs,np.zeros(A.shape[1])],rcond=1e-9)[0]
        seed[:,lo:hi]=sol.reshape(2,hi-lo)
    return np.clip(seed.ravel(),-8.5,8.5),records


def objective(g,data,par,spatial):
    blocks=[]; batch=len(par)
    def add(z,weight):
        v=z.reshape(batch,-1); blocks.append(weight*v/np.sqrt(v.shape[1]))
    for s,d in data.items():
        ann,disk,cr=fields(g,d,s,par)
        a,b,_=weak(g,d,ann)
        add(a,2.2); add(b,2.2)
        # Interval averages test local balance as well as the accumulated flux.
        ids=np.unique(np.linspace(0,len(g.t)-1,15).round().astype(int))
        for trace in (a,b):
            dt=np.maximum(.035,np.diff(g.t[ids]))
            add(np.diff(trace[:,ids],axis=1)/dt[None,:,None],.35)
        add(cr.real,.8); add(cr.imag,.8)
        if spatial:
            X,E,T,inc=forward(g,d,ann,disk); xp,ex,ey=free.polar_stats(g,X,E,T)
            add(xp,3.5); add(ex,1.2); add(ey,1.2)
            ix=np.unique(np.linspace(0,len(g.t)-1,6).round().astype(int))
            U=free.ang(X[:,ix]-d['X'][None,None])+d['e'][None,None]
            add(U/g.p[ix][None,:,None,None]-E[:,ix],1.1)
            xx,N=free.chord_subset(g,d,X,E,T)
            if 'active' not in d: d['active']=saddle.prior.ordered_pairs(xx[0],N[0],maximum=40)[1]
            val=np.stack([saddle.prior.ordered_pairs(x,n,d['active'])[0] for x,n in zip(xx,N)])
            add(np.maximum(val/B-1,0),1.6)
    return np.concatenate(blocks,axis=1)


def solve(g,data,old,iters,out,path,dest,t0):
    start,clipping=warm(g,data,old); out['warm_projection']=clipping
    ns=len(g.powers); keepraw=np.zeros_like(start); xx=keepraw.reshape(2,ns)
    xx[:,28:]=old.reshape(2,-1)[:,12:]
    # Always use the measured old 42 state. Compare its full transfer and
    # bounded polar-only relaxation before selecting the numerical initializer.
    options=[start,.5*(start+keepraw),keepraw]
    values=[float(np.linalg.norm(objective(g,data,v[None],False))) for v in options]
    v=options[int(np.argmin(values))].copy(); out['warm_choices']=values; hist=[]
    for stage in (0,1):
        prev=[None,None]; best=[np.inf]
        def retain(x,sc,kind):
            file=dest/'retained_exact_shape.npz'; tmp=dest/'retained_exact_shape.tmp.npz'
            np.savez_compressed(tmp,controls=x,stage=stage,squared_norm=sc);tmp.replace(file)
            out['retained']=dict(controls=x.tolist(),stage=stage,score=float(sc),kind=kind,file=file.name,
                      sha256=free.digest(file),elapsed_ns=time.perf_counter_ns()-t0)
            saddle.write_json(path,out)
        def fun(x):
            if prev[0] is not None and np.array_equal(x,prev[0]): return prev[1]
            r=objective(g,data,x[None],bool(stage))[0]; sc=float(r@r)
            if sc<best[0]*(1-1e-5): best[0]=sc; retain(x,sc,'evaluated true field')
            prev[:]=[x.copy(),r]; return r
        def jac(x):
            y=fun(x); h=2e-6*(1+abs(x)); parts=[]
            for ii in np.array_split(np.arange(len(x)),(len(x)+5)//6):
                vv=np.broadcast_to(x,(len(ii),len(x))).copy(); vv[np.arange(len(ii)),ii]+=h[ii]
                parts.append((objective(g,data,vv,bool(stage))-y)/h[ii,None])
            return np.concatenate(parts).T
        first=float(np.linalg.norm(fun(v)))
        fit=least_squares(fun,v,jac=jac,bounds=(-9.,9.),x_scale='jac',tr_solver='lsmr',
              max_nfev=iters[stage],ftol=1e-7,gtol=1e-7,xtol=1e-7)
        v=fit.x.copy(); retain(v,fit.fun@fit.fun,'accepted true field')
        hist.append(dict(stage=stage,nfev=fit.nfev,start=first,end=float(np.linalg.norm(fit.fun)),message=fit.message))
    return v,hist

def diagnose(g,d,s,v):
    f,disc,cr=fields(g,d,s,v[None]); w,m,un=weak(g,d,f)
    a=np.concatenate((f,disc[:,:,1:]),axis=2)[0]; l,mixed,n=a
    achieved=(abs(l+n)+np.hypot(l-n,2*mixed))/2
    t,p,z,q,sy,n0=g.full; intendedK=np.r_[g.K,np.ones(len(g.rd)-1)]
    X,E,T,inc=forward(g,d,f,disc); px,ex,ey=free.polar_stats(g,X,E,T)
    x=X[0]; UU=free.ang(x-d['X'],2)+d['UU']; U=free.ang(x-d['X'])+d['e']
    V,VV,joint,noise=free.radial_jet(t,np.r_[g.edges,t[-1]],x,inc[0]); UV=free.ang(V)
    pos=np.flatnonzero(p>1e-10); shape=(len(pos),g.n)
    mt=np.stack((np.broadcast_to(p[pos,None],shape),np.zeros(shape),np.ones(shape)))
    jets=np.stack((x,U,V,UU,UV,VV))[:,pos]
    err,k1,k2,area,N=saddle.prior.spatial(jets,mt)
    op=(abs(err[0]+err[2])+np.hypot(err[0]-err[2],2*err[1]))/2
    xx,rn=free.chord_subset(g,d,X,E,T)
    sel=np.unique(np.r_[np.linspace(0,len(g.t)-1,5).round().astype(int),
                     len(g.t)+(len(g.rd)-2)//2,len(t)-2])
    uid=np.arange(0,g.n,max(1,g.n//14)); rn[0,2:]=N[sel][:,uid]
    vals,_=saddle.prior.ordered_pairs(xx[0],rn[0])
    diag=dict(s=s,prescribed_gauss_max=float(np.max(abs(l*n-mixed**2-intendedK[:,None]))),
          prescribed_max_abs_principal=float(achieved.max()),prescribed_excess_over_B=float(np.maximum(0,achieved-B).max()),
          real_shape_seam=np.max(abs(f[0,:,-1]-disc[0,:,0]),axis=1).tolist(),
          weak_Codazzi_max=[float(np.max(abs(w))),float(np.max(abs(m)))],
          unadjusted_first_Codazzi_max=float(np.max(abs(un))),
          polar_Codazzi_scaled=float(np.max(abs(cr))),
          actual_pole_position_spread=float(gc.norm(px).max()),
          actual_pole_frame_spread=[float(gc.norm(ex).max()),float(gc.norm(ey).max())],
          actual_position_gram=float(op.max()),actual_three_gram=[float(np.max(abs(e))) for e in err],
          actual_position_curvature=float(np.max(np.maximum(abs(k1),abs(k2)))),
          actual_min_area=float(area.min()),actual_sampled_reflected_normal_chord=float(1/vals.max()),
          radial_frame_vs_position=float(gc.norm(T[0]-V).max()),one_sided_positions=joint,
          absolute_vs_recentered_radial=noise)
    if s==0:
        ref=np.stack((p[:,None]*np.cos(g.u),p[:,None]*np.sin(g.u),np.broadcast_to(z[:,None],x.shape[:-1])),axis=-1)
        plain=forward(g,d,f,disc,calibrated=False)[0][0]
        diag.update(source_junctions=source_junction_audit(g,inc[0]),initial_X_error=float(gc.norm(x-ref).max()),
                    initial_unadjusted_X_error=float(gc.norm(plain-ref).max()))
    ids=np.unique(np.r_[np.linspace(0,len(t)-1,10).round().astype(int),len(g.t)-1])
    return diag,np.stack((x[ids],np.cross(E[0,ids],T[0,ids])))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--previous-summary',required=True)
    ap.add_argument('--fit-evals',type=int,nargs=2,default=(8,9))
    ap.add_argument('--output',default='r938_exact_shape_two_Codazzi.json')
    ap.add_argument('--state-dir',default='r938_exact_shape_two_Codazzi_states')
    args=ap.parse_args(); tic=time.perf_counter_ns(); prev=json.loads(Path(args.previous_summary).read_text())
    if len(prev.get('levels',[]))<3 or prev.get('disk')!='free regular complex real-coefficient fields, exact spherical Gauss':
        raise ValueError('a full actually completed 42-field free-polar result is required')
    old=np.asarray(prev['levels'][0]['frozen_fields'])
    if old.shape!=(42,): raise ValueError('wrong physical field dimension')
    free.he.geometry('short-wide'); mode=prev['fixed_material_mode']; waist=free.Waist()
    dest=Path(args.state_dir); dest.mkdir(parents=True,exist_ok=True)
    out=dict(parent_sha256=free.digest(args.previous_summary),source_sha256=free.digest(__file__),
             input_geometry=prev['geometry'],fixed_material_mode=mode,shape_B=B,disk_B=DISK_B,positive_l_floor_epsilon=EPS,
             physical_reference='identical to actual parent; no new initial metric fit',levels=[])
    vec=None
    for j,(n,r) in enumerate(((49,45),(81,85),(129,155))):
        start=time.perf_counter_ns(); prof=free.he.IntegratedProfile((384,500,720)[j])
        src=free.Source(prof,mode); grid=AuditGrid(src,n,r,(17,33,65)[j]); grid.diskbasis=free.disk_basis(grid); setup(grid)
        grid.full=tuple(np.concatenate((x,y[1:])) for x,y in zip(
              (grid.t,grid.p,grid.z,grid.pv,grid.sy,grid.form0[2]),
              (grid.disk_time,grid.disk_p,grid.disk_z,np.cos(grid.rd),np.sin(grid.rd),np.ones_like(grid.rd))))
        grid.beta=np.arctan2(grid.full[4],grid.full[3])
        rough=direct_steps(grid,16); grid.actual_steps=direct_steps(grid,32)
        abs_steps=np.column_stack((np.diff(grid.full[1]),np.diff(grid.full[2])))
        stepcheck=dict(shoulder_intervals=grid.shoulders,
            integrated_16_vs_32=np.max(abs(rough-grid.actual_steps),axis=0).tolist(),
            absolute_subtractions_vs_integrated=np.max(abs(abs_steps-grid.actual_steps),axis=0).tolist(),
            cumulative_32_vs_absolute=np.max(abs(np.cumsum(grid.actual_steps,axis=0)-
                  np.column_stack((grid.full[1][1:]-grid.full[1][0],grid.full[2][1:]-grid.full[2][0]))),axis=0).tolist())
        data={s:free.make_material(grid,waist,s) for s in free.TIMES}
        info=dict(n=n,annulus=len(grid.t),pole=len(grid.rd),direct_physical_steps=stepcheck,times=[])
        if vec is None:
            vec,info['fit']=solve(grid,{s:data[s] for s in TRAIN},old,args.fit_evals,out,args.output,dest,tic)
        info['frozen_controls']=vec.tolist(); state=dict(u=grid.u,t=grid.full[0],controls=vec)
        for s,d in data.items():
            row,trace=diagnose(grid,d,s,vec); info['times'].append(row)
            state['s'+str(round(1000*s))+'_rows_XN']=trace
        file=dest/f'exact_shape_full_cap_n{n}.npz'; np.savez_compressed(file,**state)
        info['state_file']=dict(name=file.name,sha256=free.digest(file)); info['elapsed_ns']=time.perf_counter_ns()-start
        out['levels'].append(info); out['elapsed_ns']=time.perf_counter_ns()-tic; saddle.write_json(args.output,out)
        end=info['times'][-1]
        print(json.dumps(dict(n=n,zero_gram=info['times'][0]['actual_position_gram'],
              end={k:end[k] for k in ('prescribed_gauss_max','prescribed_max_abs_principal','weak_Codazzi_max',
                    'polar_Codazzi_scaled','actual_pole_position_spread','actual_position_gram','actual_position_curvature',
                    'actual_sampled_reflected_normal_chord')})),flush=True)


if __name__=='__main__':
    main()
