#!/usr/bin/env python3
"""A new C2 closed reference with two separated negative-curvature bands.

The true unit spherical disk has variable d, followed outwards by an explicit
positive C2 shoulder and a short circular cone. Neither older cone checkpoints
nor the failed one-saddle cubic root are carried across metrics. The two
first-order transfers, forced quadratic mean/four, and the true cubic Wronskian
are computed on each individual material equation. Every real source closes
by its own radial moment; its finite admissibility is an independent question.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import r938_joint_regular_pole_and_cubic_resonance_with_spatial_jets as jet

flat=jet.flat
NAMES=('disk','peak','valley','first_bend_bound','shelf','rise')
EPS=.022; CONE=.023; START=.1175
Q,W=np.polynomial.legendre.leggauss(32); Q=(Q+1)/2; W/=2


def smooth(x):
    return 9/8*(x-((2*x-1)**9+1)/18),9/8*(1-(2*x-1)**8)


def capangle(d,x):
    return d+EPS*(x-x**3+x**4/2),1-3*x*x+2*x**3+0*d


def base(P,v):
    d,b,u,B1,S,rise=P.T; dc=d+EPS/2
    pc=np.sin(d)+EPS*(np.cos(capangle(d[:,None],Q)[0])@W)+CONE*np.cos(dc)
    H1=(b-v)*1.125/B1; HP=(b-u)*1.125/3.9; H2=(dc-u)*1.125/3.7
    K=smooth(Q)[0]; cost=pc+S*np.cos(u)
    for x,y,w in ((v,b,H1),(b,u,HP),(u,dc,H2)):
        cost+=w*(np.cos(x[:,None]+(y-x)[:,None]*K)@W)
    mu=0*v
    for a,z in ((0*rise,rise),(rise,1-.07+0*rise),(1-.07+0*rise,1+0*rise)):
        x=a[:,None]+(z-a)[:,None]*Q
        g=flat.pos(x,4.,rise[:,None],.07,2,1.)[0]
        mu+=(z-a)*(np.sin((np.pi/2-v[:,None])*g)@W)
    tail=(1-cost)/mu
    return pc,(tail,H1,HP,S,H2,CONE+0*v,EPS+0*v)


def slope(P,v,i,x):
    d,b,u,B1,S,rise=P.T; dc=d+EPS/2
    if i==0:
        f,rate=flat.pos(x,4.,rise,.07,2,1.); return np.pi/2+(v-np.pi/2)*f,(np.pi/2-v)*rate
    if i in (1,2,4):
        g,rate=smooth(x); start,end={1:(v,b),2:(b,u),4:(u,dc)}[i]
        return start+(end-start)*g,(start-end)*rate
    if i==6:
        a,n=capangle(d,1-x); return a,EPS*n
    return (u if i==3 else dc),0*v


def subdivisions(P,i):
    rise=P[:,5]
    if i==0: return [0*rise,rise,.93+0*rise,1+0*rise]
    return [0*rise,1+0*rise]


def spherical_integrals(a,b,d):
    r=Q[:,None]*d; p=np.sin(r); h=-np.cos(r); x=np.tan(r/2)/np.tan(d/2)
    a=x*x*a; b=x**4*b; zero=0*b
    y=np.stack((a,-2*a,b,-4*b,zero,zero)); E=jet.shape(p,h,p,1.,y)[1]
    return d*np.sum(W[:,None]*(4*p*a-2*p*h*a)*E,axis=0)


def finish(y,d):
    a,f,b,g,c,j,aa,ff,ip,ih=y
    R4=j+4*c; U4=g+4*b
    # Split the projected disk integral into forcing and homogeneous waist response.
    p=spherical_integrals(a,b,d); h=spherical_integrals(a,b+c,d)-p
    numerator=(ip+p)*R4-(ih+h)*U4
    with np.errstate(divide='ignore',invalid='ignore'):
        c4=-U4/R4
        return dict(R2=f+2*a,R4=R4,forcing4=U4,R6=ff+6*aa,c4=c4,A2=a,A4=b+c4*c,
                    cubic=numerator/R4,continuous_cubic_numerator=numerator,annulus_I=ip+c4*ih,disk_I=p+c4*h)


def batch(P,v,N,full=False):
    pc,width=base(P,v); p=0*v+1; z=0*v+START
    if full:
        y=np.zeros((10,len(v))); y[[0,4,6]]=1
    else: y=np.stack((0*v+1,0*v))
    def rhs(p,b,n,y):
        if full: return jet.deriv(p,b,n,y)
        return np.stack((np.sin(b)*y[1]/p**2,4*p*n*y[0]/np.sin(b)**2))
    for i,w in enumerate(width):
        for l,r in zip(subdivisions(P,i)[:-1],subdivisions(P,i)[1:]):
            nstep=max(4,round(N*(.24 if i==0 else .31 if i in (1,2,4) else .08)))
            dx=(r-l)/nstep; dt=dx*w
            def bn(x):
                b,k=slope(P,v,i,x); n=np.divide(k,w,out=np.zeros_like(k),where=w!=0); return b,n
            for j in range(nstep):
                xx=l+j*dx; b,n=bn(xx); q1=-np.cos(b); z1=np.sin(b); k1=rhs(p,b,n,y)
                b,n=bn(xx+dx/2); q2=-np.cos(b); z2=np.sin(b)
                k2=rhs(p+dt*q1/2,b,n,y+dt*k1/2); k3=rhs(p+dt*q2/2,b,n,y+dt*k2/2)
                b,n=bn(xx+dx); q4=-np.cos(b); z4=np.sin(b); k4=rhs(p+dt*q2,b,n,y+dt*k3)
                p+=dt*(q1+4*q2+q4)/6; z+=dt*(z1+4*z2+z4)/6; y+=dt*(k1+2*k2+2*k3+k4)/6
    if not full: return y[1]+2*y[0]
    ans=finish(y,P[:,0]); ans['seam_radius_error']=p-np.sin(P[:,0]); return ans


def exact(row,v,tol=4e-10,full=True):
    P=row[None]; vv=np.array([v]); pc,ww=base(P,vv); ww=[w[0] for w in ww]
    if ww[0]<=.04 or min(ww[1:])<0: raise ValueError('geometry outside the ordered physical turns')
    y=np.zeros(12 if full else 4); y[0]=1; y[1]=START; y[2]=1
    if full: y[[6,8]]=1
    for i,w in enumerate(ww):
        if w==0: continue
        for l,r in zip(subdivisions(P,i)[:-1],subdivisions(P,i)[1:]):
            def rhs(x,y):
                b,k=slope(P,vv,i,x); b=float(np.asarray(b).reshape(-1)[0]); kk=float(np.asarray(k).reshape(-1)[0])/w; p=y[0]; z=y[2:]
                f=jet.deriv(p,b,kk,z) if full else np.array([np.sin(b)*z[1]/p**2,4*p*kk*z[0]/np.sin(b)**2])
                return w*np.r_[-np.cos(b),np.sin(b),f]
            sol=solve_ivp(rhs,(l[0],r[0]),y,method='DOP853',rtol=tol,atol=tol*.01,max_step=(r[0]-l[0])/6)
            if not sol.success: raise ValueError(sol.message)
            y=sol.y[:,-1]
    if not full: return float(y[3]+2*y[2])
    q=finish(y[2:,None],P[:,0])
    return {**{k:float(x[0]) for k,x in q.items()},'seam_radius_error':float(y[0]-np.sin(row[0]))}


def geometry(P,v,N=512):
    # Monotonicity of all seven angle pieces bounds every true meridian point in a rectangle.
    # The numerics bracket the defining length with monotone Riemann sums as well.
    pc,width=base(P,v); d=P[:,0]
    low=[]; high=[]; qs=[]; zs=[]
    for i in range(7):
        b=np.stack([slope(P,v,i,x)[0] for x in np.linspace(0,1,N+1)])
        q=np.cos(b); s=np.sin(b); qs.append(q); zs.append(s)
        low.append(np.minimum(q[1:],q[:-1]).mean(axis=0)); high.append(np.maximum(q[1:],q[:-1]).mean(axis=0))
    d0=np.sin(d); used_lo=d0.copy(); used_hi=d0.copy()
    for i in range(1,7): used_lo+=width[i]*low[i]; used_hi+=width[i]*high[i]
    lo=(1-used_hi)/high[0]; hi=(1-used_lo)/low[0]
    pu=0*v+1; pl=pu.copy(); z=0*v+START; rad=np.hypot(pu,z)
    cur=0*v
    for i in range(7):
        mn=lo if i==0 else width[i]; mx=hi if i==0 else width[i]
        q=qs[i]; zz=zs[i]
        for a,b,c in zip(np.minimum(q[1:],q[:-1]),np.maximum(q[1:],q[:-1]),np.maximum(zz[1:],zz[:-1])):
            z+=mx*c/N; pl-=mx*b/N; rad=np.maximum(rad,np.hypot(pu,z))
            cur=np.maximum(cur,c/np.maximum(pl,.001)); pu-=mn*a/N
    # The exact unit spherical part has squared norm 1+zc^2+2*zc*cos(r).
    # max over r is at its apex or seam. zc is positive or negative.
    zc=z-np.cos(d)
    disk=np.maximum(np.hypot(np.sin(d),z),z+1-np.cos(d)); rad=np.maximum(rad,disk)
    C=1/(1-P[:,5]*2/3-.07/2)
    cur=np.maximum.reduce([cur,(np.pi/2-v)*C/lo,P[:,3],v*0+3.9,v*0+3.7,v*0+1])
    return dict(D_upper=2*rad,curvature_upper=cur,scaled_curvature=.2*rad*cur,
        macro_lower=.718175/(2*rad),primary_length_lower=lo,primary_length_upper=hi)


def scalar_json(d):
    return {k:float(v) for k,v in d.items()}


def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--previous-jet-summary',required=True)
    ap.add_argument('--resume-summary'); ap.add_argument('--resume-states')
    ap.add_argument('--output',default='r938_two_negative_polar_modes.json')
    ap.add_argument('--state-dir',default='r938_two_negative_polar_states'); ap.add_argument('--refine',type=int,default=3)
    args=ap.parse_args(); clock=time.perf_counter_ns(); prior=Path(args.previous_jet_summary).read_bytes()
    prior_sha=hashlib.sha256(prior).hexdigest()
    if prior_sha!='f5b517373315aca3492570ce355b0806bff5cac50be2b9e38936b316ca41f950': raise ValueError('wrong measured cubic input')
    old=json.loads(prior); dest=Path(args.state_dir); dest.mkdir(parents=True,exist_ok=True)
    out=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),previous_sha256=prior_sha,
        previous_one_saddle_cubic_range=old['cubic_range'],previous_rows_run_again=0,
        material='new unit disk, polynomial monotone shoulder, short cone and two disjoint negative layers',
        names=list(NAMES),new_roots=[],best_controls=[])
    flat.save(args.output,out)
    groups=[]; families=[]
    for d in (.20,.28,.36,.44):
        for u in (.027,.05,.085,.13,.19):
            if d+.011-u<.035: continue
            for B1 in (2.75,3.85):
                for shelf in (0.,.042):
                    for rise in (.58,.76):
                        ix=[]
                        for b in (.29,.37,.45,.53,.61,.69,.77,.85,.93):
                            if b-u<.04: continue
                            ix.append(len(groups)); groups.append([d,b,u,B1,shelf,rise])
                        families.append(ix)
    if bool(args.resume_summary)!=bool(args.resume_states): raise ValueError('provide both archived resume inputs')
    if args.resume_summary:
        import shutil
        raw=Path(args.resume_summary).read_bytes(); sh=hashlib.sha256(raw).hexdigest()
        if sh!='08a152e7e287ff55eabbdeaae4ebf5267edb65aed002746220954448909c1df3': raise ValueError('wrong saved 908-root summary')
        prev=json.loads(raw); meta=prev['state']; src=Path(args.resume_states)/meta['name']
        if hashlib.sha256(src.read_bytes()).hexdigest()!='fa98991ca9d887c74215f7970b5af5fe81c3be00163a8f16bfc39815a482322f' or meta['sha256']!='fa98991ca9d887c74215f7970b5af5fe81c3be00163a8f16bfc39815a482322f':
            raise ValueError('wrong archived two-saddle root table')
        destfile=dest/meta['name']
        if src.resolve()!=destfile.resolve(): shutil.copyfile(src,destfile)
        with np.load(src) as ar:
            P=ar['parameters']; beta=ar['beta']; groups_id=ar['origin']; branch=ar['branch']
            val={k:ar[k] for k in ('R2','R4','forcing4','R6','c4','A2','A4','cubic','continuous_cubic_numerator','annulus_I','disk_I','seam_radius_error')}
            geom={k:ar[k] for k in ('D_upper','curvature_upper','scaled_curvature','macro_lower','primary_length_lower','primary_length_upper')}
        if len(P)!=908: raise ValueError('archived pole-root count')
        thick=(geom['scaled_curvature']<1)&(geom['macro_lower']>=.3)
        for k in ('new_input_families','distinct_first_samples','first_sign_brackets','retained_first_roots','initial_geometry_passing','cubic_negative','thick_cubic_negative','cubic_range','state'):
            out[k]=prev[k]
        out.update(resumed_from=sh,resumed_root_rows=len(P),recomputed_grid_rows=0)
        flat.save(args.output,out)
    else:
        P=np.asarray(groups); oldP=P.copy(); NV=20
        # Distinct branch labels are preserved. The first and last beta nodes depend on the real peak.
        upper=np.minimum(.52,P[:,1]-.025)
        vgrid=.022+(upper[:,None]-.022)*np.linspace(0,1,NV)[None,:]**1.35
        PP=np.repeat(P,NV,axis=0); vv=vgrid.ravel(); ok=base(PP,vv)[1][0]>.20
        rr=np.full(len(vv),np.nan)
        for ids in np.array_split(np.flatnonzero(ok),max(1,np.count_nonzero(ok)//3500+1)):
            if len(ids): rr[ids]=batch(PP[ids],vv[ids],52)
        rr=rr.reshape(vgrid.shape); groups_id=[]; branch=[]; lo=[]; hi=[]
        for i,rv in enumerate(rr):
            ix=np.flatnonzero(rv[1:]*rv[:-1]<=0)
            for n,k in enumerate(ix): groups_id.append(i); branch.append(n); lo.append(vgrid[i,k]); hi.append(vgrid[i,k+1])
        groups_id=np.array(groups_id,int); branch=np.array(branch,int); lo=np.array(lo); hi=np.array(hi); P=oldP[groups_id]
        out.update(new_input_families=len(oldP),distinct_first_samples=int(sum(ok)),first_sign_brackets=len(lo)); flat.save(args.output,out)
        if not len(P): return
        rl=batch(P,lo,90); rh=batch(P,hi,90); good=rl*rh<=0
        P,lo,hi,rl,groups_id,branch=[z[good] for z in (P,lo,hi,rl,groups_id,branch)]
        for it in range(18):
            mid=(lo+hi)/2; rm=batch(P,mid,90); left=rm*rl<=0
            hi=np.where(left,mid,hi); lo=np.where(left,lo,mid); rl=np.where(left,rl,rm)
        beta=(lo+hi)/2; states=[]; shapes=[]
        for ix in np.array_split(np.arange(len(P)),max(1,len(P)//500+1)):
            if len(ix):
                states.append(batch(P[ix],beta[ix],180,True)); shapes.append(geometry(P[ix],beta[ix],512))
        val={k:np.concatenate([r[k] for r in states]) for k in states[0]}
        geom={k:np.concatenate([r[k] for r in shapes]) for k in shapes[0]}
        archive=dest/'fixed_new_input_roots.npz'
        np.savez_compressed(archive,names=NAMES,parameters=P,beta=beta,origin=groups_id,branch=branch,**val,**geom)
        thick=(geom['scaled_curvature']<1)&(geom['macro_lower']>=.3)
        out.update(retained_first_roots=len(P),initial_geometry_passing=int(sum(thick)),
              cubic_negative=int(sum(val['cubic']<0)),thick_cubic_negative=int(sum((val['cubic']<0)&thick)),
              cubic_range=[float(val['cubic'].min()),float(val['cubic'].max())],
              state=dict(name=archive.name,sha256=hashlib.sha256(archive.read_bytes()).hexdigest()))
    rank=lambda i:(not thick[i],max(0.,geom['scaled_curvature'][i]-1)+max(0.,.3-geom['macro_lower'][i]),abs(val['cubic'][i]))
    lookup={(j,n):i for i,(j,n) in enumerate(zip(groups_id,branch))}
    cells={'cubic':[],'R4':[]}
    for jj in families:
        for a,b in zip(jj[:-1],jj[1:]):
            for k in range(int(branch.max())+1):
                if (a,k) not in lookup or (b,k) not in lookup: continue
                i,j=lookup[a,k],lookup[b,k]
                if abs(beta[i]-beta[j])>.15: continue
                for key in cells:
                    if val[key][i]*val[key][j]>=0: continue
                    if key=='cubic' and val['R4'][i]*val['R4'][j]<=0: continue
                    score=max(geom['scaled_curvature'][i],geom['scaled_curvature'][j])+max(0.,.3-min(geom['macro_lower'][i],geom['macro_lower'][j]))
                    cells[key].append((score,i,j))
    out['crossing_cells']={k:len(x) for k,x in cells.items()}
    out['best_screen_rows']=[dict(parameters=P[i].tolist(),beta=float(beta[i]),**scalar_json({k:v[i] for k,v in val.items()}),
                **scalar_json({k:v[i] for k,v in geom.items()})) for i in sorted(range(len(P)),key=rank)[:8]]
    flat.save(args.output,out); print(json.dumps(dict(n=len(P),thick=int(sum(thick)),cells=out['crossing_cells'],
                                        cube=out['cubic_range'],negative=out['thick_cubic_negative'])),flush=True)
    for key in ('cubic','R4'):
        for _,i,j in sorted(cells[key])[:max(0,args.refine)]:
            row=P[i].copy(); p0=row[1]; p1=P[j,1]
            rec=dict(condition=key,base=row.tolist(),peak_bracket=[float(p0),float(p1)]); out['new_roots'].append(rec)
            cache={}
            def cont(peak,tol):
                pt=(float(peak),tol)
                if pt in cache: return cache[pt]
                q=row.copy(); q[1]=peak; guess=beta[i]+(beta[j]-beta[i])*(peak-p0)/(p1-p0)
                rg=lambda v:exact(q,v,tol,False)
                for sh in (.003,.009,.023,.05):
                    l=max(.01,guess-sh); r=min(peak-.003,guess+sh)
                    if rg(l)*rg(r)<=0: break
                else: raise ValueError('independent first pole branch lost')
                v=brentq(rg,l,r,xtol=2e-13); rr=exact(q,v,tol); cache[pt]=(v,rr); return v,rr
            try:
                x0=cont(p0,3e-9)[1]; x1=cont(p1,3e-9)[1]
                rec['independent_endpoints']=[[x0['R4'],x0[key]],[x1['R4'],x1[key]]]
                if x0[key]*x1[key]>0 or (key=='cubic' and x0['R4']*x1['R4']<=0):
                    rec['status']='independent signs disagree'; flat.save(args.output,out); continue
                seq=[]
                for tol in (3e-8,2e-10):
                    peak=brentq(lambda x:cont(x,tol)[1][key],p0,p1,xtol=1e-11); v,state=cont(peak,tol)
                    seq.append(dict(peak=float(peak),beta=float(v),values=state))
                q=row.copy(); q[1]=peak; same=[exact(q,v,tol) for tol in (3e-8,2e-10,5e-12)]
                g=geometry(q[None],np.array([v]),4096); rec.update(parameters=q.tolist(),beta=float(v),
                        refined=seq,fixed=same,geometry=scalar_json({k:val[0] for k,val in g.items()}),
                        status='verified numerically on same physical source')
                if key=='R4': rec['quadratic_compatibility']='requires also forcing4=0 for pure order-two start'
                der={}
                for nam,di in (('peak',.00002),('beta',.000012)):
                    a=q.copy(); b=q.copy(); va=v; vb=v
                    if nam=='peak': a[1]+=di; b[1]-=di
                    else: va+=di; vb-=di
                    up=exact(a,va); dn=exact(b,vb)
                    der[nam]=[(up[k]-dn[k])/(2*di) for k in ('R2',key)]
                rec['finite_difference_joint_jacobian']=der
            except (ValueError,FloatingPointError) as exc: rec['status']=str(exc)
            out['elapsed_ns']=time.perf_counter_ns()-clock; flat.save(args.output,out)
            print(json.dumps(dict(key=key,status=rec['status'],geometry=rec.get('geometry'),
                        condition=rec.get('fixed',[{}])[-1].get(key))),flush=True)
    # Preserve at least one independent validated new root of each sign when no joint match survived.
    selected=[]
    for sign in (-1,1):
        ix=np.flatnonzero(np.sign(val['cubic'])==sign)
        if len(ix): selected.append(min(ix,key=rank))
    for i in selected:
        q=P[i]; c=beta[i]
        f=lambda v:exact(q,v,3e-10,False)
        l=max(.012,c-.006); r=min(q[1]-.002,c+.006)
        if f(l)*f(r)>0: continue
        v=brentq(f,l,r,xtol=2e-13); sc=exact(q,v,5e-12); gg=geometry(q[None],np.array([v]),4096)
        out['best_controls'].append(dict(parameters=q.tolist(),beta=float(v),exact=sc,
            geometry=scalar_json({k:z[0] for k,z in gg.items()}))); flat.save(args.output,out)
    out['elapsed_ns']=time.perf_counter_ns()-clock; flat.save(args.output,out)


if __name__=='__main__':
    main()
