#!/usr/bin/env python3
"""Solve the scalar Gauss and marked SO(3)/position cap boundary problem.

The .105 anisotropic ring is REPLACED by a straight cylinder of the same
length. Its true terminal oval is W(u) at z=.1155, with inward T=e_z.
The previous signed negative layer is kept with the ACTUALLY frozen source
triple. Actual helical cone fields can be used unchanged because this ring
replacement leaves the whole material inner cap identical. A slower pole
clock uses min(t,.125) by default. No stored pole or cone is re-shot.
The trace lift eliminates both Codazzi moments at every represented Fourier
mode. All fitted quantities are scalar meridian second-form fields.
"""
import argparse
import json
from pathlib import Path
import time

import numpy as np
from scipy.optimize import least_squares

import r938_signed_curvature_cone_budget_and_full_cap_fit as saddle

he=saddle.he
base=saddle.base
SIGNED_SHA='a9368f8464bc80a76e2161ea10cc08482601989e643d1bed6ca6e575d2f5505f'
B=1/.231
TRAIN=(.25,.5,.75,1.)


def cum(q,t):
    h=np.diff(t).reshape((-1,)+(1,)*(q.ndim-1))
    return np.concatenate((np.zeros_like(q[:1]),np.cumsum((q[1:]+q[:-1])*h/2,axis=0)))


def transfer(n,p,pt,t):
    sh=(-1,)+(1,)*(n.ndim-1)
    I=cum(p.reshape(sh)*n,t)
    return I,cum(pt.reshape(sh)*n,t),cum(I/p.reshape(sh)**2,t)


def fft(x):
    return np.fft.rfft(x,axis=1)/x.shape[1]


def dot(a,b):
    return np.sum(a*b,axis=-1)


def norm(a):
    return np.linalg.norm(a,axis=-1)


def bump(x):
    z=np.clip(x,0,1); return 64*(z*(1-z))**3


class Chart:
    def __init__(self,metric,choice,n,r):
        self.metric=metric; self.n=n; self.u=2*np.pi*np.arange(n)/n
        H=metric.length; h,g,c,A,ps,T=metric.constants(choice)
        self.flat=H-h-T
        # Fixed physical knots of the new initial reference are always represented.
        core=np.linspace(0,H,r)
        t=np.unique(np.r_[core,self.flat,H-h,H,
                 H-h+np.linspace(0,h,max(13,r//5))])
        self.t=t; self.p,self.pv,self.pp=metric.values(metric.hi-t,choice)
        p=self.p; self.pt=-self.pv; self.K=-self.pp/p
        self.sy=np.sqrt(1-self.pv**2)
        self.form0=np.stack((self.sy/p,np.zeros_like(p),-self.pp/self.sy))
        self.z=metric.z(metric.hi-t,choice,48)
        self.k=np.arange(n//2+1); self.nf=len(self.k)
        self.x=np.clip((t-self.flat)/(H-self.flat),0,1)
        self.unit=t/H; x=self.x; b=bump(x)
        self.pair=np.stack(((1-x)*b,x*b),axis=1)
        v=(t-(H-h))/h
        self.pair1=np.column_stack((bump((v-.10)/.32),bump((v-.58)/.32)))
        self.end_lift=x*x*(3-2*x)
        self.transforms=[transfer(a,p,self.pt,t) for a in (self.pair,self.pair1)]
        self.condition={}; pc=p[-1]
        for k in self.k[1:]:
            I,D,F=self.transforms[int(k==1)]
            mat=np.stack((I[-1],D[-1]-k*k*F[-1]))
            if np.linalg.matrix_rank(mat)<2: raise ValueError('two moment bubbles lost rank')
            self.condition[int(k)]=float(np.linalg.cond(mat))
        self.fds=build_directions(self)

    def integrate(self,shape,start,end_l,end_m):
        """shape is a delta meridian curvature; last two inputs are delta II."""
        nh=fft(shape); f0=np.fft.rfft(start)/self.n
        fL=np.fft.rfft(end_l)/self.n; fM=np.fft.rfft(end_m)/self.n
        I,D,F=transfer(nh,self.p,self.pt,self.t); k=self.k
        pc=self.p[-1]; shapel=pc*fL-f0-(D[-1]-k*k*F[-1])
        shapei=np.zeros_like(fL); shapei[1:]=pc*pc*fM[1:]/(1j*k[1:])-I[-1,1:]
        for mode in k:
            if mode==0:
                _,d0,_=self.transforms[0]
                nh[:,0]+=self.pair[:,0]*(shapel[0]/d0[-1,0])
            else:
                B0=self.pair1 if mode==1 else self.pair
                A0,D0,F0=self.transforms[int(mode==1)]
                mat=np.stack((A0[-1],D0[-1]-mode**2*F0[-1]))
                pars=np.linalg.solve(mat,[shapei[mode],shapel[mode]])
                nh[:,mode]+=B0@pars
        I,D,F=transfer(nh,self.p,self.pt,self.t)
        lh=(f0[None,:]+D-k[None,:]**2*F)/self.p[:,None]
        mh=1j*k[None,:]*I/self.p[:,None]**2
        return np.stack([np.fft.irfft(a,n=self.n,axis=1)*self.n for a in (lh,mh,nh)])


def build_directions(g):
    y=2*g.x-1; z=np.zeros(g.n); dirs=[]
    # Projection removes two moment directions; quasilinear fields of alternating
    # angular phase retain chirality. Their scale is a curvature, not a displacement.
    waves=[np.ones(g.n)]
    for k in (1,2,4,6):
        waves.extend((np.cos(k*g.u),np.sin(k*g.u)))
    for fn in (np.polynomial.legendre.legval(y,[0,0,1]),
               np.polynomial.legendre.legval(y,[0,0,0,1])):
        for index,w in enumerate(waves):
            scale=.015 if index in (1,2) else .25
            dirs.append(g.integrate(scale*(bump(g.x)*fn)[:,None]*w,z,z,z))
    return np.stack(dirs,axis=-1)


def cone_target(pose,g,phase,sign):
    X,V,A=pose; t=sign*g.u+phase; pc=g.p[-1]
    mirror=np.array([1.,float(sign),1.])
    interp=lambda v:base.trig(v,t)*mirror
    Xc=interp(X); T=-interp(V); U=sign*interp(base.deriv(X)); Tu=-sign*interp(base.deriv(V))
    UU=interp(base.deriv(X,2)); TT=interp(A)
    N=np.cross(U,T); N/=norm(N)[:,None]; e=U/pc
    vals=np.stack((-dot(N,UU)/pc**2,-dot(N,Tu)/pc,-dot(N,TT)))
    return dict(X=Xc,e=e,T=T,N=N,shape=vals,
                frame_gram=float(max(np.max(abs(dot(e,e)-1)),np.max(abs(dot(e,T))),np.max(abs(dot(T,T)-1)))))


def material(g,pose,s,phase,sign):
    X,e,UU,N,_=base.old.oval(s,g.n); X=X.copy(); X[:,2]=g.z[0]
    T=np.zeros_like(X); T[:,2]=1
    curvature=-dot(N,UU)
    end=cone_target(pose,g,phase,sign)
    dl,dm,dn=end['shape']-g.form0[:,-1,None]
    nz=g.end_lift[:,None]*dn
    corrected=g.integrate(nz,curvature-1,dl,dm)
    ref=corrected+g.form0[:,:,None]
    return dict(X=X,e=e,T=T,N=N,UU=UU,form=ref,cone=end)


def rodrigues(v,k,cs,sn):
    return cs[...,None]*v+sn[...,None]*np.cross(k,v)+(1-cs)[...,None]*dot(k,v)[...,None]*k


def trace(g,fields,d,save=False,calibrated=True):
    # fields axes are batch, shape entry (l,m,n), radius, angle.
    m=fields[:,1]; kn=fields[:,2]; batch=fields.shape[0]
    sz=(batch,g.n,3)
    X=np.broadcast_to(d['X'],sz).copy(); E=np.broadcast_to(d['e'],sz).copy()
    T=np.broadcast_to(d['T'],sz).copy()
    previous=(X.copy(),E.copy(),T.copy()) if save else None
    rows=[previous] if save else None
    for j,h in enumerate(np.diff(g.t)):
        mm=(m[:,j]+m[:,j+1])/2; nn=(kn[:,j]+kn[:,j+1])/2
        # Integrate the known reference normal angle exactly and independently
        # retain the unadjusted midpoint calculation for the source check.
        delta=np.arccos(g.pv[j])-np.arccos(g.pv[j+1])
        if calibrated: nn=nn-(g.form0[2,j]+g.form0[2,j+1])/2+delta/h
        speed=np.hypot(mm,nn)
        axis=(mm[...,None]*T-nn[...,None]*E)/np.maximum(speed,1e-30)[...,None]
        ang=h*speed
        mid=rodrigues(T,axis,np.cos(ang/2),np.sin(ang/2))
        if calibrated:
            dp=g.p[j+1]-g.p[j]; dz=g.z[j+1]-g.z[j]
            along=-g.pv[j]*dp+g.sy[j]*dz-h*np.cos(delta/2)
            radial=g.sy[j]*dp+g.pv[j]*dz+h*np.sin(delta/2)
            X=X+h*mid+along*T+radial*np.cross(E,T)
        else:
            X=X+h*mid
        cs=np.cos(ang); sn=np.sin(ang)
        E,T=rodrigues(E,axis,cs,sn),rodrigues(T,axis,cs,sn)
        if save: rows.append((X.copy(),E.copy(),T.copy()))
    return (X,E,T,rows)


def rigid(X,E,T,target):
    # All three sets use the SAME proper rotation. Position translation is free.
    y=target['X']; yc=y-y.mean(axis=0)
    xc=X-X.mean(axis=1,keepdims=True)
    data=np.concatenate((np.broadcast_to(yc,X.shape),.35*np.broadcast_to(target['e'],E.shape),
                         .35*np.broadcast_to(target['T'],T.shape)),axis=1)
    obs=np.concatenate((xc,.35*E,.35*T),axis=1)
    cross=np.swapaxes(data,1,2)@obs
    a,sv,bh=np.linalg.svd(cross); sg=np.where(np.linalg.det(a@bh)>=0,1.,-1.)
    a[:,:,-1]*=sg[:,None]
    rot=a@bh
    return obs-data@rot,rot,X.mean(axis=1)-y.mean(axis=0)@rot


def all_forms(d,g,s,bundle):
    half=g.fds.shape[-1]
    pars=s*bundle[:,:half]+s*(1-s)*bundle[:,half:]
    return d['form'][None]+np.einsum('jruk,bk->bjru',g.fds,pars,optimize=True)

def active_patch(g,rows):
    rid=np.unique(np.linspace(0,len(rows)-1,6).round().astype(int))
    uid=np.arange(0,g.n,max(1,g.n//14))
    X=np.stack([rows[i][0][:,uid] for i in rid],axis=1)
    N=np.stack([np.cross(rows[i][1][:,uid],rows[i][2][:,uid]) for i in rid],axis=1)
    return X,N


def training_result(g,data,vec):
    chunks=[]
    for s,d in data.items():
        f=all_forms(d,g,s,vec); l,m,n=f[:,0],f[:,1],f[:,2]
        gauss=(l*n-m*m-g.K[None,:,None])/3
        curvature=np.abs((l+n)/2)+np.hypot((l-n)/2,m)
        excess=np.maximum(0,curvature/B-1)
        X,E,T,rows=trace(g,f,d,save=True)
        probe,normal=active_patch(g,rows)
        if 'active' not in d:
            _,d['active']=saddle.prior.ordered_pairs(probe[0],normal[0],maximum=40)
        chords=np.stack([saddle.prior.ordered_pairs(x,nm,d['active'])[0] for x,nm in zip(probe,normal)])
        chord_error=np.maximum(0,chords/B-1)
        alignment,_,_=rigid(X,E,T,d['cone'])
        # Give each physical annulus and the terminal boundary finite weight
        # independently of the number of radius samples.
        chunks.extend((gauss.reshape(len(vec),-1)/np.sqrt(gauss[0].size),
                       1.7*excess.reshape(len(vec),-1)/np.sqrt(excess[0].size),
                       1.8*chord_error/np.sqrt(chord_error.shape[1]),
                       3.5*alignment.reshape(len(vec),-1)/np.sqrt(alignment[0].size)))
    return np.concatenate(chunks,axis=1)


def fit(g,data,iters,out,dest,path,start):
    size=g.fds.shape[-1]*2; x=np.zeros(size); best=np.inf; last=None
    def retained(v,score,tag):
        tmp=dest/'retained_circle_moment.tmp.npz'; final=dest/'retained_circle_moment.npz'
        np.savez_compressed(tmp,scalar_controls=v,objective=score,kind=tag); tmp.replace(final)
        out['retained_fit']=dict(scalar_controls=v.tolist(),objective=float(score),kind=tag,
                   file=final.name,sha256=saddle.digest(final),elapsed_ns=time.perf_counter_ns()-start)
        saddle.write_json(path,out)
    def value(v):
        nonlocal best,last
        if last is not None and np.array_equal(v,last[0]): return last[1]
        res=training_result(g,data,v[None,:])[0]
        score=float(res@res)
        if np.isfinite(score) and score<best*(1-2e-5):
            best=score; retained(v,score,'evaluated real scalar field')
        last=(v.copy(),res)
        return res
    def jac(v):
        old=value(v); steps=2e-6*(1+abs(v))
        # Batch the full rigid frame solves. Every numerical derivative includes
        # the changing optimal SO(3) pose and translation for each true cone.
        mats=[]
        for ix in np.array_split(np.arange(size),max(1,(size+7)//8)):
            bundle=np.broadcast_to(v,(len(ix),size)).copy()
            bundle[np.arange(len(ix)),ix]+=steps[ix]
            vals=training_result(g,data,bundle)
            mats.append((vals-old)/steps[ix,None])
        return np.concatenate(mats).T
    initial=float(np.linalg.norm(value(x)))
    res=least_squares(value,x,jac=jac,bounds=(-5.,5.),max_nfev=iters,tr_solver='lsmr',
                      x_scale='jac',ftol=1e-7,gtol=1e-7,xtol=1e-7)
    retained(res.x,res.fun@res.fun,'accepted scalar field')
    return res.x,dict(nfev=res.nfev,njev=res.njev,initial_norm=initial,end_norm=float(np.linalg.norm(res.fun)),
                      optimality=float(res.optimality),message=res.message)


def validation(g,d,s,vec):
    field=all_forms(d,g,s,vec[None,:])
    l,m,n=field[0]
    X,E,T,rr=trace(g,field,d,save=True)
    gap,rot,tr=rigid(X,E,T,d['cone'])
    xp,ee,vt=[np.stack([row[i][0] for row in rr]) for i in range(3)]
    normal=np.cross(ee,vt)
    # For the very sharp final oval, differentiate the actual boundary
    # analytically and differentiate only the physical displacement by Fourier.
    disp=xp-d['X'][None]
    U=base.along(disp,1)+d['e'][None]; UU=base.along(disp,2)+d['UU'][None]
    UT=base.along(vt,1); TT=-n[:,:,None]*normal
    jets=np.stack((xp,U,vt,UU,UT,TT)); metric=np.stack((np.broadcast_to(g.p[:,None],l.shape),
                      np.zeros_like(l),np.ones_like(l)))
    e,k1,k2,area,N=saddle.prior.spatial(jets,metric)
    gram=(abs(e[0]+e[2])+np.hypot(e[0]-e[2],2*e[1]))/2
    chords,ids=saddle.prior.ordered_pairs(xp,N)
    cg=d['cone']; r=rot[0]; shift=tr[0]
    strain=dict(three_gram_max=[float(abs(z).max()) for z in e],gram=float(gram.max()),
          actual_Xu_vs_p_e=float(np.max(norm(U-g.p[:,None,None]*ee))),
          curvature_from_position=float(np.max(np.maximum(abs(k1),abs(k2)))),
          curvature_from_prescribed_shape=float(np.max(abs((l+n)/2)+np.hypot((l-n)/2,m))),
          sampled_normal_chord_radius=float(1/np.max(chords)),min_area=float(area.min()))
    trace_err=field[0,:,-1]-cg['shape']
    strain.update(s=s,gauss=float(np.max(abs(l*n-m*m-g.K[:,None]))),
          source_cone_frame_gram=cg['frame_gram'],mean_cone_m=float(np.mean(cg['shape'][1])),
          end_three_shape_max=np.max(abs(trace_err),axis=1).tolist(),
          end_X_max=float(np.max(norm(X[0]-(cg['X']@r+shift)))),
          end_e_max=float(np.max(norm(E[0]-cg['e']@r))),end_T_max=float(np.max(norm(T[0]-cg['T']@r))),
          pose_rotation=r.tolist(),pose_translation=shift.tolist(),
          end_fit_rms=float(np.sqrt(np.mean(gap**2))),
          reference_centerline_radius_min=float(g.p.min()),
          sampled_circle_J=(g.p**2*np.mean(l,axis=1)**2+g.pt**2).tolist())
    if s==0:
        ref=np.stack((g.p[:,None]*np.cos(g.u),g.p[:,None]*np.sin(g.u),np.broadcast_to(g.z[:,None],l.shape)),axis=-1)
        yr=trace(g,field,d,save=True,calibrated=False)[-1]
        plain=np.stack([row[0][0] for row in yr]); plainT=np.stack([row[2][0] for row in yr])
        targetT=np.stack((-g.pv[:,None]*np.cos(g.u),-g.pv[:,None]*np.sin(g.u),np.broadcast_to(g.sy[:,None],l.shape)),axis=-1)
        strain['source_X_max']=float(np.max(norm(xp-ref)))
        strain['independent_unadjusted_midpoint_xyz']=float(np.max(norm(plain-ref)))
        strain['independent_unadjusted_midpoint_tangent']=float(np.max(norm(plainT-targetT)))
    keep=np.unique(np.linspace(0,len(g.t)-1,8).round().astype(int))
    return strain,np.stack((xp[keep],N[keep]))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--summary',required=True); ap.add_argument('--states-dir',required=True)
    ap.add_argument('--signed-summary',required=True)
    ap.add_argument('--phase-summary'); ap.add_argument('--stop',type=float,default=.125)
    ap.add_argument('--phase',type=float); ap.add_argument('--sign',type=int,choices=(1,-1),default=1)
    ap.add_argument('--fit-evals',type=int,default=14)
    ap.add_argument('--output',default='r938_circle_moments_gauss.json')
    ap.add_argument('--state-dir',default='r938_circle_moments_states')
    args=ap.parse_args(); start=time.perf_counter_ns()
    if saddle.digest(args.summary)!=saddle.SOURCE_HASH or saddle.digest(args.signed_summary)!=SIGNED_SHA:
        raise ValueError('expected frozen physical helical and signed source receipts')
    if args.stop not in he.TIMES or args.stop<=0: raise ValueError('choose a nonzero real stored pole endpoint')
    signed=json.loads(Path(args.signed_summary).read_text()); c=np.array(signed['levels'][0]['normalized_controls'])
    src=json.loads(Path(args.summary).read_text()); he.geometry('short-wide')
    phase=args.phase if args.phase is not None else 0.; sign=args.sign; phase_hash=None
    if args.phase_summary and args.phase is None:
        phase_hash=saddle.digest(args.phase_summary); tester=json.loads(Path(args.phase_summary).read_text())
        if tester.get('parent_sha256')!=saddle.SOURCE_HASH: raise ValueError('incorrect phase screen input')
        choices=[r for r in tester['levels'][-1]['choices'] if r['stop']==args.stop]
        best=min(choices,key=lambda r:r['min_worst']); phase=best['best_phase']; sign=best['sign']
    dest=Path(args.state_dir); dest.mkdir(parents=True,exist_ok=True)
    out=dict(initial_metric='straight .105 circular cylinder and frozen signed saddle mantle',
             source_sha256=saddle.digest(__file__),sources=[saddle.SOURCE_HASH,SIGNED_SHA,phase_hash],
             normalized_controls=c.tolist(),pole_clock_stop=args.stop,material_phase=phase,material_sign=sign,
             design_curvature=B,physical_times=he.TIMES,levels=[])
    vec=None
    for i,row in enumerate(src['levels']):
        begin=time.perf_counter_ns(); profile=he.IntegratedProfile(max(384,2*row['bend_steps']))
        metric=saddle.SignedMetric(profile)
        path=Path(args.states_dir)/row['state_file']['name']
        if saddle.digest(path)!=row['state_file']['sha256']: raise ValueError('cone NPZ mismatch')
        # Use odd material grids so there is no self-conjugate Nyquist harmonic
        # with a missing real sine channel in either moment.
        n=(65,97,129)[i]; radial=(43,79,149)[i]; g=Chart(metric,c,n,radial)
        with np.load(path) as st:
            poses={s:st['s'+str(round(1000*min(s,args.stop)))+'_cone_XVA'] for s in he.TIMES}
        data={s:material(g,pose,s,phase,sign) for s,pose in poses.items()}
        info=dict(n=n,parent_n=row['n'],radial_nodes=len(g.t),times=[],source_physical_controls=metric.constants(c)[:3],
                  condition_k1=g.condition[1],max_unscaled_matrix_condition=max(g.condition.values()))
        if vec is None:
            vec,info['fit']=fit(g,{s:data[s] for s in TRAIN},args.fit_evals,out,dest,args.output,start)
        info['scalar_controls']=vec.tolist()
        state=dict(u=g.u,t=g.t,scalar_controls=vec,physical_controls=info['source_physical_controls'])
        for s,d in data.items():
            obs,subset=validation(g,d,s,vec); info['times'].append(obs)
            state['s'+str(round(1000*s))+'_rows_XN']=subset
        f=dest/f'circle_moment_cap_n{n}.npz'; np.savez_compressed(f,**state)
        info['state_file']=dict(name=f.name,sha256=saddle.digest(f)); info['elapsed_ns']=time.perf_counter_ns()-begin
        out['levels'].append(info); out['elapsed_ns']=time.perf_counter_ns()-start; saddle.write_json(args.output,out)
        end=info['times'][-1]; orig=info['times'][0]
        print(json.dumps(dict(n=n,s0_gram=orig['gram'],initial_plain_X=orig['independent_unadjusted_midpoint_xyz'],
             end={k:end[k] for k in ('gram','gauss','end_three_shape_max','end_X_max','end_e_max',
                                        'end_T_max','curvature_from_position','sampled_normal_chord_radius')})),flush=True)


if __name__=='__main__':
    main()
