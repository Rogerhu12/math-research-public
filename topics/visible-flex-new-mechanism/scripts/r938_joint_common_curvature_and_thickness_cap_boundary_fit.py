#!/usr/bin/env python3
"""Fixed common rotational K(v) and full Cartesian two-sided cap BVP.

Uses actual short-wide helical cone checkpoints and previous 170 fitted fields.
No forward or reverse Cauchy solution is recomputed. The shell source radius
p(v) is changed once for all times; true K=-p''/p and z'=-sqrt(1-p'^2).
The two p,p',p'' endpoint jets stay exact, so both closing moments are automatic.
An earlier exact inner cap is translated rigidly with the new reference pole.
All source-box references have initial reach >=.235 and D<2.31. With x the
normalized turn arclength, the quintic Hermite radius has derivative Bernstein
controls [a,a,5*(1-pc)/H-2*a,0,0], where H in (.866,.868), .593<pc<.597
and .852<a<.853. Thus 0<=pH'<=a, |pH''|<=16a/(9H)<1.76. The extra
polynomials are Bernstein-scaled so sum|delta p'|<=.012 and sum|delta p''|
<=.33. Hence |p'|<=.865, |beta'|<=2.09/sqrt(1-.865^2)<4.18<1/.235
and p>.582. The prior signed slab proof still applies since z decreases
strictly and both boundary two-jets persist. In the turning layer
p<=min(1.011,.597+.751*x), z<=.9835-.868*x (using z_e=.1155,H<.868).
The norm on these two affine bounds is <1.152 at their endpoints/breakpoint.
The cone-height increase is <.047 by Jensen: total vertical gain <=
sqrt(.868^2-(1-.597)^2), baseline gain >.723. Inner pieces then have
norm <1.087, giving the stated diameter; the ring is unchanged.

On the first .02 of the turn x<.0231; base |p''|<.65 as sin(beta)<.55.
The Hermite |pH''|<4*(.24*3*x+.65*3*x*x)/.866<.082.
Each perturbation p'' is a Bernstein polynomial of degree at most six
with zero first control and absolute coefficient bound .11, so their sum
is at most .33*6*x<.046. Since lambda>=.72, total |p''|<.311 and p>.582,
giving |K|<.535 throughout the physical first .02, not just at one point.
Relative Gram, both principal curvatures and active normal/chord obstructions
enter the 2D physical optimization. All choices freeze on higher grids/times.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import time

import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import leggauss
from scipy.optimize import least_squares

import r938_helical_pole_true_mantle_and_full_chiral_cap_bridge as he
import r938_true_rotational_mantle_rulings_and_full_material_bridge as base


Q,W=leggauss(12)
BTHICK=1/.231
COORDS=['X','U','T','UU','UT','TT']


def bh_bound(p):
    n=p.degree()
    return max(abs(sum(p.coef[j]*math.comb(k,j)/math.comb(n,j) for j in range(k+1)))
               for k in range(n+1))


class CommonMetric:
    def __init__(self,profile):
        self.old=profile; self.length=profile.far-profile.outer
        self.p0=float(profile.p(profile.outer)); self.a=float(profile.p(profile.outer,1))
        H=self.length; jump=(1-self.p0)/H
        self.hermite=Polynomial([self.p0,H*self.a,0,H*(10*jump-6*self.a),
                                   H*(-15*jump+8*self.a),H*(6*jump-3*self.a)])
        x=Polynomial([0,1]); bubble=64*x**3*(1-x)**3
        self.perturb=[]
        for i in range(3):
            f=bubble*(2*x-1)**i
            scale=min(.012*H/(3*bh_bound(f.deriv())),.33*H**2/(3*bh_bound(f.deriv(2))))
            self.perturb.append(scale*f)

    def precompute(self,v):
        shape=v.shape; flat=v.ravel(); x=(flat-self.old.outer)/self.length
        vals=[]
        for d in range(3):
            old=self.old.p(flat,d)
            diff=self.hermite.deriv(d)(x)/self.length**d-old
            cols=[old,diff]+[f.deriv(d)(x)/self.length**d for f in self.perturb]
            vals.append(np.stack(cols,axis=-1).reshape(shape+(5,)))
        return np.stack(vals)

    def vertical_rule(self,v,order):
        # This partition belongs to the fixed physical reference, independently
        # of the BVP collocation. Always resolve both 2epsilon shoulders.
        v=np.asarray(v); shape=v.shape; distances=self.old.far-v.ravel()
        grid=np.unique(np.r_[0.,distances,np.linspace(0,self.length,65),
              self.old.far-self.old.edges[(self.old.edges>=self.old.outer)&(self.old.edges<=self.old.far)]])
        ab,wt=leggauss(order); width=np.diff(grid)
        qv=self.old.far-(grid[:-1,None]+.5*width[:,None]*(ab+1))
        return self.precompute(qv)[1],wt,width,np.searchsorted(grid,distances),shape

    def z_values(self,rule,controls):
        slopes,wt,width,ids,shape=rule
        v=slopes@np.r_[1.,controls]
        ar=.5*width*(np.sqrt(1-v*v)@wt)
        val=np.r_[0.,np.cumsum(ar)]
        return base.old.H+base.old.D_STRAIGHT+base.old.LENGTH+val[ids].reshape(shape)

    def check_frozen_position(self,c):
        """Global-point finite differences and recentered high-resolution
        finite differences of physical position increments. Neither method
        inserts the prescribed second derivative into the measured answer."""
        v0,v1=self.old.outer,self.old.far
        regular=np.linspace(v0+.001,v1-.001,119)
        # All stencils stay on one side of a join; sample every interior part.
        blocks=[('regular',regular,1e-4),('inner_shoulder',
              self.old.switch[1]+base.EPS*np.linspace(-.92,.92,159),base.EPS/64),
              ('outer_shoulder',self.old.switch[2]+base.EPS*np.linspace(-.92,.92,159),base.EPS/64)]
        out={}
        pars=np.r_[1.,c]; q,w=leggauss(48)
        for label,v,h in blocks:
            pos=v[:,None]+h*np.arange(-2,3)
            p,dp,ddp=self.precompute(v)@pars
            sy=np.sqrt(1-dp*dp)
            target_first=np.column_stack((dp,-sy))
            target_second=np.column_stack((ddp,dp*ddp/sy))
            radial=self.precompute(pos)[0]@pars
            zs=[self.z_values(self.vertical_rule(pos,o),c) for o in (12,24,48)]
            absolute=np.stack((radial,zs[-1]),axis=-1)
            d=h*np.arange(-2,3)
            # Position differences through integration in coordinates centered
            # at each physical point avoid O(eps_machine/h²) cancellation.
            nodes=v[:,None,None]+d[None,:,None]*(q+1)/2
            slopes=self.precompute(nodes)[1]@pars
            local=np.stack((slopes,-np.sqrt(1-slopes**2)),axis=-1)
            local=.5*d[None,:,None]*np.einsum('inqc,q->inc',local,w)
            def evaluate(P):
                first=(P[:,0]-8*P[:,1]+8*P[:,3]-P[:,4])/(12*h)
                second=(-P[:,0]+16*P[:,1]-30*P[:,2]+16*P[:,3]-P[:,4])/(12*h*h)
                return dict(first=np.max(abs(first-target_first),axis=0).tolist(),
                            second=np.max(abs(second-target_second),axis=0).tolist())
            out[label]=dict(h=h,position_nodes=len(v),global_z_12_24=float(np.max(abs(zs[0]-zs[1]))),
                global_z_24_48=float(np.max(abs(zs[1]-zs[2]))),
                represented_delta_vs_recentered=np.max(abs(absolute-absolute[:,2,None]-local),axis=(0,1)).tolist(),
                global_double_position_finite_difference=evaluate(absolute),
                recentered_position_finite_difference=evaluate(local))
        v=np.unique(np.r_[np.linspace(v0,v1,97),self.old.edges[(self.old.edges>=v0)&(self.old.edges<=v1)]])
        ab,ws=leggauss(48); width=np.diff(v); nodes=v[:-1,None]+width[:,None]*(ab+1)/2
        force=-(self.precompute(nodes)[2]@pars)
        moments=[float(np.sum(.5*width*(quantity@ws))) for quantity in (force,(v1-nodes)*force)]
        out['independent_closure_moments']=dict(measured=moments,
                      residual=[moments[0]-self.a,moments[1]-(self.p0+self.a*self.length-1)])
        return out

    def schedule(self,c):
        x=np.linspace(self.old.outer,self.old.far,361)
        p,dp,ddp=self.precompute(x)@np.r_[1.,c]
        start=np.unique(np.r_[np.linspace(self.old.outer,self.old.outer+.02,257),self.old.switch[1]+base.EPS])
        ps,_,dds=self.precompute(start)@np.r_[1.,c]
        return dict(K_max_first_physical_02=float(np.max(-dds/ps)),K_after_2eps_shoulder=float((-dds/ps)[np.argmin(abs(start-(self.old.switch[1]+base.EPS)))]),p_range=[float(p.min()),float(p.max())],slope_range=[float(dp.min()),float(dp.max())],
              K_range=[float(np.min(-ddp/p)),float(np.max(-ddp/p))],
              reference_meridian_kappa=float(np.max(abs(ddp)/np.sqrt(1-dp**2))),
              radius_and_first_jet=[float(p[0]),float(dp[0]),float(p[-1]),float(dp[-1])],
              sampled_K=np.column_stack((x[::12],(-ddp/p)[::12])).tolist())


def weight_directions(seed):
    """Keep the actual 170 coefficients; select physical corrections within their full space."""
    old=seed.reshape(2,85); dirs=[]
    groups=[list(range(4))+[11,12,13],list(range(4,7))+[14,15,16,17],
            list(range(7,11))+[18,19,20]]
    for tf in range(2):
        for r in range(4):
            for group in groups:
                q=np.zeros_like(old); ids=np.array(group)+21*r
                q[tf,ids]=old[tf,ids]
                dirs.append(q.ravel())
        for r in (0,1):
            for h in (0,1,4,7,8,11,15,18):
                q=np.zeros_like(old); q[tf,21*r+h]=.14; dirs.append(q.ravel())
        q=np.zeros_like(old); q[tf,-1]=.25; dirs.append(q.ravel())
    return np.stack(dirs,axis=1)


def base_jets(grid,ref,pose,s):
    initial=he.base.boundary(grid,ref,pose,s); X,U,T,TT=initial
    n=len(grid['u']); o=base.old.oval(s,n); circle=base.old.oval(0.,n)
    UU=base.along(U,1)+grid['basis'][0][:,0,None,None]*(o[2]-circle[2]-base.deriv(o[1]-circle[1]))
    UT=base.along(T,1)+grid['basis'][1][:,0,None,None]/grid['end']*(o[1]-circle[1]-base.deriv(o[0]-circle[0]))
    X0,U0,T0,TT0=grid['X'],grid['U'],grid['T'],grid['TT']
    return np.stack((X-X0,U-U0,T-T0,UU-base.along(U0,1),UT-base.along(T0,1),TT-TT0))


def field_jets(grid,s,weights,ix,iu):
    weights=weights.reshape(2,85,-1); co=s*weights[0]+s*(1-s)*weights[1]
    w,h=co[:-1].reshape(4,21,-1),co[-1]
    fs=grid['fields'][:,iu]; df=grid['df'][:,iu]
    ddf=np.stack([base.deriv(f,2) for f in grid['fields']])[:,iu]
    B,dt,dtt=[grid[k][:,ix] for k in ('B','dt','dtt')]
    ev=lambda a,b: np.einsum('rx,rhk,huc->xuck',a,w,b,optimize=True)
    jets=np.stack((ev(B,fs),ev(B,df),ev(dt,fs),ev(B,ddf),ev(dt,df),ev(dtt,fs)))
    for j,d in ((0,0),(2,1),(5,2)):
        jets[j,:,:,2,:]+=grid['basis'][d][ix,3,None,None]*h/grid['end']**d
    return jets


class Material:
    def __init__(self,grid,metric,ix,iu):
        self.old=metric.old; self.metric=metric
        self.u=grid['u'][iu]; self.t=grid['t'][ix]
        U,T=grid['U'],grid['T']
        sel=lambda a:a[ix][:,iu]
        self.base=np.stack([sel(a) for a in (grid['X'],U,T,base.along(U,1),base.along(T,1),grid['TT'])])
        self.E=np.stack([sel(grid[k]) for k in ('p','cross','h')])
        self.mask=self.t>base.old.LENGTH+1e-13
        self.er=np.column_stack((np.cos(self.u),np.sin(self.u),np.zeros(len(iu))))
        self.et=np.column_stack((-np.sin(self.u),np.cos(self.u),np.zeros(len(iu))))
        self.ez=np.zeros_like(self.er); self.ez[:,2]=1
        d=self.t[self.mask]-base.old.LENGTH
        self.values=metric.precompute(self.old.far-d)
        self.zrule=metric.vertical_rule(self.old.far-d,12)

    def K(self,controls):
        p,_,ddp=self.values@np.r_[1.,controls]
        return -ddp/p

    def source(self,controls):
        a=np.r_[1.,controls]; p,pv,pvv=self.values@a
        if np.max(abs(pv))>=1: raise ValueError('invalid physical meridian in certified control box')
        z=self.metric.z_values(self.zrule,controls)
        sy=np.sqrt(1-pv**2); er=self.er; et=self.et; ez=self.ez
        scale=lambda v,f:v[:,None,None]*f[None,:,:]
        X=scale(p,er)+scale(z,ez); U=scale(p,et); T=scale(-pv,er)+scale(sy,ez)
        UU=scale(-p,er); UT=scale(-pv,et); TT=scale(pvv,er)+scale(pv*pvv/sy,ez)
        start=self.base.copy(); start[:,self.mask]=np.stack((X,U,T,UU,UT,TT))
        orth=self.E.copy(); orth[0,self.mask]=p[:,None]; orth[1,self.mask]=0.; orth[2,self.mask]=1.
        return start,orth


def spatial(jets,metric):
    X,U,T,UU,UT,TT=jets; p,cross,h=metric
    dot=base.dot
    A=U/p[:,:,None]; V=(T-cross[:,:,None]*U)/h[:,:,None]
    err=np.stack((dot(A,A)-1,dot(A,V),dot(V,V)-1))
    raw=np.cross(U,T); area=np.linalg.norm(raw,axis=-1); normal=raw/np.maximum(1e-12,area)[:,:,None]
    e,f,g=dot(U,U),dot(U,T),dot(T,T); l,m,n=dot(normal,UU),dot(normal,UT),dot(normal,TT)
    det=np.maximum(1e-16,area**2)
    tr=(g*l-2*f*m+e*n)/det; K=(l*n-m**2)/det
    d=np.sqrt(np.maximum(0,tr**2-4*K))
    return err,(tr+d)/2,(tr-d)/2,area,normal


def curvature_budget(jets,norm,mask,K):
    # Gauss of the candidate metric must be achievable under the pointwise
    # principal curvature bound, independently of the current transverse II.
    _,U,T,UU,UT,_=jets
    E=base.dot(U,U); F=base.dot(U,T)
    area=np.linalg.norm(np.cross(U,T),axis=-1)
    L=base.dot(norm,UU)
    ell=np.abs(L/np.maximum(E,1e-12))[mask]
    mixed=((base.dot(norm,UT)-F*L/np.maximum(E,1e-12))/np.maximum(area,1e-12))[mask]
    B=BTHICK; g=K[:,None]
    upper=(B*mixed**2-(B-ell)*(B*ell-g))/B**3
    lower=(-(B+ell)*(g+B*ell)-B*mixed**2)/B**3
    return np.stack((np.maximum(upper,0.),np.maximum(lower,0.)))


def ordered_pairs(X,N,ids=None,maximum=64):
    """Ordered actual chords on reflected sampled patch. Opposite waist is physical."""
    sy=np.array([1.,1.,-1.]); P=np.concatenate((X.reshape(-1,3),(X*sy).reshape(-1,3)))
    Qn=np.concatenate((N.reshape(-1,3),(N*sy).reshape(-1,3)))
    if ids is None:
        # Rank active constraints on a smaller angular/radial subset.
        nr,nu=X.shape[:2]; ix=np.unique(np.linspace(0,nr-1,min(7,nr)).round().astype(int))
        iu=np.unique(np.linspace(0,nu-1,min(16,nu),endpoint=False).astype(int))
        selected=(ix[:,None]*nu+iu).ravel(); idx=np.r_[selected,selected+nr*nu]
        pts=P[idx]; normals=Qn[idx]
        dx=pts[None,:,:]-pts[:,None,:]; d2=np.sum(dx*dx,axis=-1)
        num=2*abs(np.einsum('ijk,ik->ij',dx,normals))
        ratio=np.divide(num,np.maximum(1e-14,d2))
        np.fill_diagonal(ratio,-np.inf)
        pick=np.argpartition(ratio.ravel(),-maximum)[-maximum:]; i,j=np.unravel_index(pick,ratio.shape)
        ids=np.stack((idx[i],idx[j]))
    i,j=ids
    chord=P[j]-P[i]; d2=base.dot(chord,chord)
    val=2*abs(base.dot(Qn[i],chord))/np.maximum(1e-14,d2)
    # Distinct coincident sample labels are an explicit zero-radius obstruction.
    val=np.where(d2<1e-16,50*BTHICK,val)
    return val,ids


def trial(source,metric,data,coeff):
    reference,dirs=data
    jets=source+reference
    if dirs is not None: jets=jets+dirs@coeff
    err,k1,k2,area,norm=spatial(jets,metric)
    return jets,err,k1,k2,area,norm


def diagnostics(source,metric,data,vec,u,t):
    jets,e,k1,k2,area,norm=trial(source,metric,data,vec)
    a,b,c=e; op=(abs(a+c)+np.hypot(a-c,2*b))/2
    kap=np.maximum(abs(k1),abs(k2)); tix=np.unravel_index(np.argmax(op),op.shape)
    vals,pair=ordered_pairs(jets[0],norm); i=int(np.argmax(vals))
    return dict(gram=float(op.max()),three_gram_max=[float(abs(q).max()) for q in e],
                gram_rms=float(np.sqrt(np.mean(op**2))),max_at=[float(t[tix[0]]),float(u[tix[1]])],
                curvature=float(kap.max()),min_area=float(np.min(area)),
                sampled_normal_chord_radius=float(1/vals[i]),pair_flat_indices=pair[:,i].tolist())


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--summary',required=True); ap.add_argument('--states-dir',required=True)
    ap.add_argument('--output',default='r938_common_curvature_bvp.json')
    ap.add_argument('--state-dir',default='r938_common_curvature_bvp_states')
    ap.add_argument('--fit-evals',type=int,default=9)
    args=ap.parse_args(); srcpath=Path(args.summary); previous=json.loads(srcpath.read_text())
    if previous['geometry']!='short-wide': raise ValueError('expected short-wide fixed-input parent')
    dest=Path(args.state_dir); dest.mkdir(parents=True,exist_ok=True)
    he.geometry('short-wide'); start=time.perf_counter_ns()
    result=dict(input_sha256=hashlib.sha256(srcpath.read_bytes()).hexdigest(),source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                certified_control_box='.72<=lambda<=1; |cj|<=1; common beta from p, both radial endpoints retain value and two jets',
                levels=[],previous_run=46868420180,fit_times=he.TRAIN,physical_B_design=BTHICK)
    choice=None; actual=None
    for row in previous['levels']:
        tic=time.perf_counter_ns(); p=he.IntegratedProfile(max(384,2*row['bend_steps'])); metric=CommonMetric(p)
        filename=Path(args.states_dir)/row['state_file']['name']
        if hashlib.sha256(filename.read_bytes()).hexdigest()!=row['state_file']['sha256']: raise ValueError('NPZ hash mismatch')
        saved=np.load(filename); u=saved['u']; n=len(u)
        sym,grid=he.chart_pair(p,u,row['radial_nodes']); t=grid['t']
        seed=np.array(row['coefficients']); directions=weight_directions(seed)
        w_all=np.column_stack((seed,directions)); k=directions.shape[1]
        refX,refV,refN,_,_,_,db,*_=p.source(p.outer,u); source_end=np.stack((refX,refV,-db*refN))
        base_all={}
        for s in he.TIMES:
            pose=saved['s'+str(round(1000*s))+'_cone_XVA']
            base_all[s]=base_jets(grid,source_end,pose,s)
        info=dict(n=n,parent_npz_sha256=row['state_file']['sha256'],times=[])
        if choice is None:
            # Frequency resolution of saved cone is retained while collocating
            # the bounded BVP on physical points. Derivatives are taken before sampling.
            iu=np.arange(0,n,max(1,n//32))
            ix=np.unique(np.r_[[int(np.argmin(abs(t-z))) for z in np.linspace(0,t[-1],23)],
                       [int(np.argmin(abs(t-base.old.LENGTH))),len(t)-1]])
            mesh=Material(grid,metric,ix,iu); batch={}
            for s in he.TRAIN[1:]:
                field=field_jets(grid,s,w_all,ix,iu)
                batch[s]=(base_all[s][:,ix][:,:,iu]+field[:,:,:,:,0],field[:,:,:,:,1:])
            vals=np.r_[.86,np.zeros(3+k)]
            lo=np.r_[.72,-np.ones(3),-2*np.ones(k)]; hi=np.r_[1.,np.ones(3),2*np.ones(k)]
            hist=[]; checkpoints=0
            def save_progress(candidate,stage,kind,objective):
                nonlocal checkpoints
                weights=seed+directions@candidate[4:]
                final=dest/'retained_common_curvature_fit.npz'
                temp=dest/'retained_common_curvature_fit.tmp.npz'
                np.savez_compressed(temp,geometry=candidate[:4],weights=weights,
                        search_direction_coefficients=candidate[4:],stage=stage,objective=objective,n=n)
                temp.replace(final)
                checkpoints+=1
                status=dict(n=n,stage=stage,kind=kind,objective=float(objective),
                       geometry=candidate[:4].tolist(),updates=checkpoints,elapsed_ns=time.perf_counter_ns()-start,
                       checkpoint=final.name,sha256=hashlib.sha256(final.read_bytes()).hexdigest())
                progress=Path(args.output).with_suffix('.progress.json')
                scratch=progress.with_suffix('.tmp'); scratch.write_text(json.dumps(status,indent=2)+'\n'); scratch.replace(progress)
                # A partial job retains an honest machine-readable receipt and
                # the last real physical fields even before dense validation.
                if not result['levels']:
                    partial=dict(result,partial_fit=status)
                    mainout=Path(args.output); tmpout=mainout.with_suffix('.tmp')
                    tmpout.write_text(json.dumps(partial,indent=2)+'\n'); tmpout.replace(mainout)
            for stage in range(2):
                best=[float('inf')]
                ini,ortho=mesh.source(vals[:4])
                active={s:ordered_pairs(trial(ini,ortho,b,vals[4:])[0][0],
                        trial(ini,ortho,b,vals[4:])[-1])[1] for s,b in batch.items()}
                def residual(v):
                    surface,ot=mesh.source(v[:4]); rows=[]
                    for s,b in batch.items():
                        jets,e,k1,k2,area,norm=trial(surface,ot,b,v[4:])
                        curve=np.stack((np.maximum(0,abs(k1)/BTHICK-1),np.maximum(0,abs(k2)/BTHICK-1)))
                        chords=ordered_pairs(jets[0],norm,active[s])[0]
                        err=e.copy(); err[1]*=np.sqrt(2)
                        rank=np.maximum(0,.5-area/(ot[0]*ot[2]))
                        budget=curvature_budget(jets,norm,mesh.mask,mesh.K(v[:4]))
                        rows.append(np.r_[err.ravel(),1.8*curve.ravel(),1.5*rank.ravel(),1.5*budget.ravel(),
                                          3*np.maximum(0,chords/BTHICK-1)])
                    residuals=np.concatenate(rows)
                    score=float(np.mean(residuals**2))
                    if np.isfinite(score) and score<best[0]*(1-1e-4):
                        best[0]=score
                        save_progress(v,stage,'retained evaluated physical state',score)
                    return residuals
                oldres=residual(vals)
                fit=least_squares(residual,vals,bounds=(lo,hi),max_nfev=args.fit_evals,
                     tr_solver='lsmr',ftol=2e-7,gtol=2e-7,xtol=2e-7,diff_step=2e-5)
                vals=fit.x
                save_progress(vals,stage,'accepted least-squares state',float(np.mean(fit.fun**2)))
                hist.append(dict(stage=stage,nfev=fit.nfev,initial_rms=float(np.sqrt(np.mean(oldres**2))),
                                 final_rms=float(np.sqrt(np.mean(fit.fun**2))),message=fit.message))
            choice=vals[:4].copy(); actual=seed+directions@vals[4:]; info['optimizer']=hist
        info['fixed_geometry_controls']=choice.tolist(); info['physical_coefficients']=actual.tolist()
        info['fixed_K_schedule']=metric.schedule(choice)
        info['independent_frozen_position']=metric.check_frozen_position(choice)
        allx=np.arange(len(t)); allu=np.arange(n); mesh=Material(grid,metric,allx,allu)
        surface,ot=mesh.source(choice)
        keep_ids=np.unique(np.linspace(0,len(t)-1,6).round().astype(int))
        checkpoint=dict(u=u,t=t,trace_t=t[keep_ids],geometry=choice,weights=actual)
        for s in he.TIMES:
            physical=field_jets(grid,s,actual[:,None],allx,allu)[:,:,:,:,0]
            b=(base_all[s]+physical,None)
            d=diagnostics(surface,ot,b,np.zeros(0),u,t); d['s']=s
            j,e,k1,k2,aa,nn=trial(surface,ot,b,np.zeros(0))
            d['sampled_K_budget_violation']=float(np.max(curvature_budget(j,nn,mesh.mask,mesh.K(choice))))
            key='s'+str(round(1000*s)); checkpoint[key+'_six_rows_XN']=np.stack((j[0,keep_ids],nn[keep_ids]))
            info['times'].append(d)
        name=dest/f'r938_common_K_n{n}.npz'
        np.savez_compressed(name,**checkpoint)
        info['state_file']=dict(name=name.name,sha256=hashlib.sha256(name.read_bytes()).hexdigest())
        info['elapsed_ns']=time.perf_counter_ns()-tic; result['levels'].append(info)
        result['elapsed_ns']=time.perf_counter_ns()-start
        Path(args.output).write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
        print(json.dumps(dict(n=n,controls=choice.tolist(),zero=info['times'][0],end=info['times'][-1])),flush=True)


if __name__=='__main__': main()
