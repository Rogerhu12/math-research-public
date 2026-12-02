"""Relax a q151 shell under laboratory projected-yaw drive with free position and tilt.

The upper six mean-pose rows are body coordinates. Fixed laboratory waist pads
see the actual three translations and two tilts. The previous held-pose solver
is retained as a distinct physical condition. Energies in N mm internally.
"""
import argparse
import fcntl
import json
import os
from pathlib import Path

import numpy as np
from scipy.linalg import eigvalsh
from scipy.optimize import minimize
from scipy.sparse.linalg import ArpackNoConvergence, LinearOperator, eigsh
from scipy.spatial.transform import Rotation

from contact_cycle_4f20805d import Isometry, left_jacobian
from contact_readback_4f20805d import model_class
from contact_waist_4f20805d import Contact
from contact_yaw_pose_audit_4f20805d import digest, rz, skew
from phase_enrichment_4f20805d import phase_angles
from q151_ritz import D


class PoseDomainError(ValueError):
    pass


def correlation(T,H):
    """H is two reference radial coordinates by three current coordinates [by DOF]."""
    return T[0]@H[0]+T[1]@H[1]+1j*(T[1]@H[0]-T[0]@H[1])


class Frames:
    def __init__(self,sh,sync):
        self.sh=sh
        self.frames=[]
        self.H0=[]
        self.J=[]
        g=sh.grid
        for side in (1,-1):
            patch=(g.d<=.1*D)&(g.side==side)
            w=sh.weights*patch[:,None]
            w=w/w.sum()
            center=np.einsum('ru,ruc->c',w,g.y0[0])
            if side==1:
                self.center=center
            p=g.y0[0]-center
            self.H0.append(np.einsum('ru,rui,ruj->ij',w,p,g.y0[0],optimize=True))
            self.J.append(np.array([[sh.position_adjoint((w*p[...,i])[...,None]*e)
                                      for e in np.eye(3)] for i in range(3)]))
            self.frames.append(sh.frame(patch[:,None]))
        self.H0=np.asarray(self.H0)
        self.J=np.asarray(self.J)
        upper,lower=self.frames
        self.Wtop=sh.whitener(upper)
        self.Wload=sh.whitener(np.vstack((upper,lower[-1]))) if sync else self.Wtop
        self.lo=lower[-1]
        self.v=np.zeros(sh.size)
        if sync:
            v=self.lo-upper.T@np.linalg.lstsq(upper.T,self.lo,rcond=None)[0]
            denom=self.lo@v
            if denom<=1.e-20:
                raise ValueError('synchronous yaw compensation unavailable in upper body frame')
            self.v=v*(correlation(np.eye(3),self.H0[1]).real/denom)
        self.V=self.J@self.v
        self.upper_metric=np.trace(self.H0[0])*np.eye(3)-self.H0[0]

    def proper(self,x):
        H=self.H0[0]+self.J[0]@x
        A=np.trace(H)*np.eye(3)-(H+H.T)/2
        margin=float(eigvalsh(A,self.upper_metric,subset_by_index=(0,0))[0])
        if margin<=0:
            raise PoseDomainError('improper upper mean body-frame branch')
        return margin

    def map(self,x,r,theta,sync):
        """Constrain both mean yaws exactly, then differentiate the scalar constraint."""
        T=Rotation.from_rotvec(r).as_matrix()
        Hb=self.H0+self.J@x
        base=np.array([correlation(T,H) for H in Hb])
        ca=np.array([correlation(T,V) for V in self.V])
        a=0.
        if sync:
            for _ in range(12):
                h=base+a*ca
                f=np.imag(h[1]*np.conj(h[0]))
                scale=abs(h[0]*h[1])
                if abs(f)<=3.e-14*scale:
                    break
                slope=np.imag(ca[1]*np.conj(h[0])+h[1]*np.conj(ca[0]))
                if abs(slope)<1.e-13*scale:
                    raise PoseDomainError('synchronous projected-angle branch is singular')
                a-=f/slope
        h=base+a*ca
        if min(abs(h[0]),abs(h[1]) if sync else abs(h[0]))<1.e-10:
            raise PoseDomainError('projected yaw undefined')
        lower_angle=float(np.angle(h[1]/h[0])) if sync else None
        if sync and abs(lower_angle)>1.e-10:
            raise PoseDomainError('lost proper synchronized projected-yaw branch')
        S=rz(theta-np.angle(h[0]))
        Q=S@T
        H=Hb+a*self.V
        axes=left_jacobian(r)[:,:2]
        count=2 if sync else 1
        psix=np.array([np.imag(correlation(T,self.J[i])/h[i]) for i in range(count)])
        psit=np.array([[np.imag(correlation(skew(axis)@T,H[i])/h[i]) for axis in axes.T]
                        for i in range(count)])
        psia=np.imag(ca[:count]/h[:count])
        ax=np.zeros_like(x)
        at=np.zeros(2)
        den=None
        if sync:
            den=psia[1]-psia[0]
            if abs(den)<1.e-12:
                raise PoseDomainError('singular differential of lower yaw compensation')
            ax=-(psix[1]-psix[0])/den
            at=-(psit[1]-psit[0])/den
        return dict(Q=Q,x=x+a*self.v,axes=S@axes,psix=psix[0],psit=psit[0],
                    psia=psia[0],ax=ax,at=at,den=den,comp=a,
                    upper_error=float(np.angle(np.exp(-1j*theta)*correlation(Q,H[0]))),
                    lower_error=lower_angle)


class Equilibrium:
    def __init__(self,frames,cp,iso,par,args,seed,theta,hand):
        self.fr,self.sh,self.cp,self.iso=frames,frames.sh,cp,iso
        self.par,self.opt,self.theta,self.hand=par,args,theta,hand
        self.free=hand=='polar'
        self.waist=hand!='waist'
        self.soft=self.waist and par['gap']=='compliant'
        self.sync=not self.free and par['end']=='sync'
        self.W=self.fr.Wtop if self.free else self.fr.Wload
        self.n=self.W.shape[1]
        self.base=seed['x'].copy()
        if self.sync:
            # All internal incremental variables lie in the old top+bottom row
            # nullspace; the one explicit compensator restores exact lower lab yaw.
            self.base-=self.fr.v*((self.fr.lo@self.base)/(self.fr.lo@self.fr.v))
        self.Qseed=seed['Q']
        self.R=rz(theta)
        self.pivot=self.R@frames.center
        d=seed['d'] if self.soft else np.array([])
        # Preserve the laboratory location of the previously driven upper patch.
        t=seed['upper']-self.pivot
        r=np.zeros(3) if self.free else seed['tilt']
        self.z0=np.r_[np.zeros(self.n),d,t,r*args.lever_mm]
        self.start_dofs=len(self.z0)
        self.bad_trials=0

    def evaluate(self,z,details=False):
        n=self.n
        nf=2 if self.soft else 0
        xbase=self.base+self.W@z[:n]
        d=z[n:n+nf] if self.soft else np.zeros(2)
        t=z[n+nf:n+nf+3]
        r=z[n+nf+3:]/self.opt.lever_mm
        if self.free:
            Q=Rotation.from_rotvec(r).as_matrix()@self.Qseed
            x=xbase
        else:
            mapdata=self.fr.map(xbase,np.r_[r,0.],self.theta,self.sync)
            Q,x=mapdata['Q'],mapdata['x']
        margin=self.fr.proper(x)
        shift=self.pivot+t-Q@self.fr.center
        u,gx=self.sh.energy_gradient(x)
        if self.waist:
            cp,gc,gd,_,stats=self.cp.value(x,self.theta,d,self.par['penalty'],Q@self.R.T,shift)
        else:
            cp,gc,gd=0.,np.zeros_like(x),np.zeros(2)
            stats=dict(fingers=[],pose_force_N=[0.]*3,pose_moment_Nmm=[0.]*3)
        F=np.asarray(stats['pose_force_N'])
        M=np.asarray(stats['pose_moment_Nmm'])-np.cross(Q@self.fr.center,F)
        gx=gx+gc
        finger=.5*self.par['finger_stiffness']*(d@d) if self.soft else 0.
        if self.free:
            gxbase=gx
            gt=M@left_jacobian(r)
            lower=None
        else:
            p=mapdata
            work=gx@self.fr.v-M[2]*p['psia']
            gxbase=gx-M[2]*p['psix']+work*p['ax']
            gt=M@p['axes']-M[2]*p['psit']+work*p['at']
            lower=work/p['den'] if self.sync else 0.
        G=np.r_[self.W.T@gxbase,(gd+self.par['finger_stiffness']*d)[:nf],F,gt/self.opt.lever_mm]
        total=u+cp+finger
        if not details:
            return total,G
        total_torque=None if self.free else float((M[2]+F@np.cross([0.,0.,1.],self.pivot))/1000)
        lower_torque=None if lower is None else float(lower/1000)
        row=self.sh.strains(x)
        row.update(self.iso.evaluate(x,self.theta,stats))
        row.update(total_potential_J=float(total/1000),contact_J=float(cp/1000),finger_J=float(finger/1000),
                   drive_torque_Nm=total_torque,lower_drive_torque_Nm=lower_torque,
                   upper_drive_torque_Nm=None if total_torque is None else total_torque-lower_torque,
                   lab_force_gradient_N=F.tolist(),lab_moment_upper_Nmm=M.tolist(),
                   free_rotation_gradient_Nmm=gt.tolist(),upper_lab_centroid_mm=(self.pivot+t).tolist(),
                   lab_rotation=Q.tolist(),lab_translation_mm=shift.tolist(),fingers=stats['fingers'],
                   tilt_parameters_rad=None if self.free else r.tolist(),
                   upper_mean_yaw_error_rad=None if self.free else mapdata['upper_error'],
                   lower_mean_yaw_error_rad=None if self.free else mapdata['lower_error'],
                   lower_shape_compensation=None if self.free else float(mapdata['comp']),
                   upper_pose_positive_margin=margin,grad_inf_scaled=float(abs(G).max()),theta_deg=float(np.rad2deg(self.theta)),
                   release=self.hand)
        # Release endpoints are outputs, not continuation seeds.
        state=dict(x=x.copy(),d=d.copy(),upper=self.pivot+t,Q=Q.copy(),
                   tilt=np.zeros(2) if self.free else r.copy())
        return row,state

    def objective(self,z):
        try:
            return self.evaluate(z)
        except PoseDomainError:
            # The physical angle is undefined on this projected branch. Reject
            # the line-search trial; no penalty is added to the elastic energy.
            self.bad_trials+=1
            return float('inf'),np.zeros_like(z)

    def descend(self,z):
        count=0
        for _ in range(self.opt.restarts+1):
            res=minimize(self.objective,z,jac=True,method='L-BFGS-B',
                         options=dict(maxiter=self.opt.maxiter,maxls=40,maxcor=24,
                                      ftol=2.e-15,gtol=self.opt.gtol/4))
            z=res.x
            count+=int(res.nit)
            if np.max(abs(res.jac))<=self.opt.gtol:
                break
        return res,count

    def directional_check(self,z):
        rng=np.random.default_rng(151)
        probe=z+.006*rng.normal(size=len(z))/np.sqrt(len(z))
        _,G=self.evaluate(probe)
        out=[]
        n,nf=self.n,2 if self.soft else 0
        for label,ids in [('shape',np.arange(n)),('fingers',np.arange(n,n+nf)),
                          ('translation',np.arange(n+nf,n+nf+3)),('rotation',np.arange(n+nf+3,len(z))),
                          ('coupled',np.arange(len(z)))]:
            if not len(ids):
                continue
            v=np.zeros(len(z))
            v[ids]=rng.normal(size=len(ids))
            v/=np.linalg.norm(v)
            e=self.opt.hessian_step
            fd=(self.evaluate(probe+e*v)[0]-self.evaluate(probe-e*v)[0])/(2*e)
            exact=G@v
            out.append(dict(block=label,analytic=float(exact),finite_difference=float(fd),
                       scaled_error=float(abs(fd-exact)/max(1.,abs(fd),abs(exact)))))
        return out

    def least(self,z):
        def hv(v,step):
            norm=np.linalg.norm(v)
            if norm==0:
                return np.zeros_like(v)
            h=step/norm
            return (self.evaluate(z+h*v)[1]-self.evaluate(z-h*v)[1])/(2*h)
        ds=self.opt.hessian_step
        def shifted(v):
            return hv(v,ds)+2.37*v
        op=LinearOperator((len(z),len(z)),matvec=shifted,dtype=float)
        try:
            values,V=eigsh(op,k=1,which='SA',v0=np.random.default_rng(151).normal(size=len(z)),
                           tol=1.e-8,maxiter=self.opt.eigen_maxiter)
        except (ArpackNoConvergence,PoseDomainError) as err:
            return dict(converged=False,reason=type(err).__name__),None
        val,v=float(values[0]-2.37),V[:,0]
        residual=float(np.linalg.norm(hv(v,ds)-val*v))
        half=float(v@hv(v,ds/2))
        tol=max(2.e-4,5*residual,5*abs(half-val))
        return dict(converged=True,least_scaled_curvature=val,half_step_rayleigh=half,
                    residual=residual,tolerance=tol,negative_resolved=val< -tol,
                    nonnegative_within_resolution=val>=-tol),v

    def solve(self):
        z=self.z0.copy()
        checks=self.directional_check(z) if self.opt.gradient_check else []
        res,iterations=self.descend(z)
        history=[]
        for i in range(self.opt.escape_rounds+1):
            if not self.opt.stability:
                break
            spectrum,v=self.least(res.x)
            event=dict(spectrum=spectrum,energy_Nmm=float(res.fun))
            history.append(event)
            if not spectrum.get('negative_resolved') or i==self.opt.escape_rounds:
                break
            trial=[]
            for sign in (-1.,1.):
                alt,nit=self.descend(res.x+sign*self.opt.escape_length*v)
                iterations+=nit
                trial.append(alt)
            event['perturbed_energies_Nmm']=[float(alt.fun) for alt in trial]
            best=min(trial,key=lambda a:a.fun)
            if best.fun>=res.fun-1.e-10:
                break
            res=best
        row,state=self.evaluate(res.x,True)
        row.update(optimizer=str(res.message),iterations=iterations,
                   stationary=row['grad_inf_scaled']<=self.opt.gtol,excluded_domain_trials=self.bad_trials,
                   coupled_stability=history,gradient_checks=checks,
                   gradient_check_passed=(max(a['scaled_error'] for a in checks)<2.e-4 if checks else None))
        return row,state


def vector(text,n):
    v=np.array([float(s) for s in text.split(',')])
    if v.size!=n or not np.isfinite(v).all():
        raise ValueError(f'expected {n} finite comma-separated coordinates')
    return v


def save(out,meta,states):
    n=meta['shell_size']
    fields={'x':(n,), 'd':(2,), 'Q':(3,3), 'upper':(3,), 'tilt':(2,)}
    tmp=out/'yaw-states.npz.tmp'
    with tmp.open('wb') as f:
        np.savez_compressed(f, metadata=json.dumps(meta,allow_nan=False),**{
            key:np.array([s[key] for s in states]).reshape((-1,*shape)) for key,shape in fields.items()})
    tmp.replace(out/'yaw-states.npz')
    tmp=out/'yaw-cycle.json.tmp'
    tmp.write_text(json.dumps(meta,indent=2,allow_nan=False)+'\n')
    tmp.replace(out/'yaw-cycle.json')


def resume(out,meta,plan):
    src=out/'yaw-states.npz'
    if not src.is_file():
        if (out/'yaw-cycle.json').exists():
            raise ValueError('existing human-readable output lacks its restart arrays')
        return []
    with np.load(src,allow_pickle=False) as z:
        old=json.loads(z['metadata'].item())
        if old['identity']!=meta['identity'] or old['shell_size']!=meta['shell_size']:
            raise ValueError('restart inputs, model/solver sources or run parameters differ')
        count=len(old['records'])
        if [r['task'] for r in old['records']]!=plan[:count]:
            raise ValueError('restart is not a prefix of requested trajectory')
        n=meta['shell_size']
        fields={'x':(n,), 'd':(2,), 'Q':(3,3), 'upper':(3,), 'tilt':(2,)}
        if any(z[k].shape!=(count,*dims) or not np.isfinite(z[k]).all() for k,dims in fields.items()):
            raise ValueError('restart numerical state shape or finiteness differs')
        arrays={k:z[k].copy() for k in fields}
        states=[{k:arrays[k][i] for k in fields} for i in range(count)]
    meta['records']=old['records']
    return states


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cycle',type=Path,required=True,help='original held-pose producer JSON')
    p.add_argument('--states',type=Path,required=True,help='its original coefficient archive')
    p.add_argument('--cache',required=True)
    p.add_argument('--grid-dir')
    p.add_argument('--frozen-free-shell',type=Path)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--mode',choices=['continuation','held-probes'],default='continuation',
                   help='continue previous strict state or independently relax original held states')
    p.add_argument('--angles',default='0,45,90',help='ordered physical drive angles in degrees')
    p.add_argument('--probe-direction',choices=['increasing','decreasing'],default='increasing')
    p.add_argument('--initial-translation-mm',default='0,0,0')
    p.add_argument('--initial-tilt-deg',default='0,0')
    p.add_argument('--release-angles',default='45,90')
    p.add_argument('--release-hands',default='waist,polar',help='none, waist, polar, or waist,polar')
    p.add_argument('--contact-radial',type=int)
    p.add_argument('--contact-angular',type=int)
    p.add_argument('--penalty',type=float)
    p.add_argument('--maxiter',type=int,default=1500)
    p.add_argument('--restarts',type=int,default=2)
    p.add_argument('--gtol',type=float,default=2.e-5)
    p.add_argument('--lever-mm',type=float,default=30.)
    p.add_argument('--stability',action=argparse.BooleanOptionalAction,default=True)
    p.add_argument('--gradient-check',action=argparse.BooleanOptionalAction,default=True)
    p.add_argument('--hessian-step',type=float,default=2.e-5)
    p.add_argument('--eigen-maxiter',type=int,default=500)
    p.add_argument('--escape-length',type=float,default=.3)
    p.add_argument('--escape-rounds',type=int,default=3)
    a=p.parse_args()
    if min(a.maxiter,a.gtol,a.lever_mm,a.hessian_step,a.eigen_maxiter,a.escape_length)<=0 or min(a.restarts,a.escape_rounds)<0:
        p.error('invalid convergence, length or iteration parameter')
    data=json.loads(a.cycle.read_text())
    par=dict(data['parameters'])
    original=dict(par)
    for key in ('contact_radial','contact_angular','penalty'):
        value=getattr(a,key)
        if value is not None:
            if value<=0:
                p.error('contact parameters must be positive')
            par[key]=value
    ang=[float(q) for q in a.angles.split(',')]
    relang=[float(q) for q in a.release_angles.split(',') if q]
    hands=[] if a.release_hands=='none' else a.release_hands.split(',')
    if len(set(hands))!=len(hands) or any(h not in ('waist','polar') for h in hands):
        p.error('release hand list is invalid')
    if not ang or not np.isfinite(ang+relang).all():
        p.error('requested angles must be finite')
    shift0=vector(a.initial_translation_mm,3)
    tilt0=np.deg2rad(vector(a.initial_tilt_deg,2))
    if a.mode=='continuation' and abs(ang[0])>1.e-10:
        p.error('a continuation starts from the natural zero-degree state')
    plan=[]
    for i,t in enumerate(ang):
        task=dict(step=i,angle_deg=t,hand=None)
        plan.append(task)
        if any(abs(t-r)<1.e-8 for r in relang):
            plan.extend(dict(step=i,angle_deg=t,hand=h) for h in hands)
    here=Path(__file__).resolve().parent
    Shell,model=model_class(data,here,a.frozen_free_shell)
    sh=Shell(a.cache,par['nr'],par['nt'],par['K'],par['M'],par['h'],
             angles=phase_angles(par.get('family_step_deg',15.)),grid_dir=a.grid_dir)
    if sh.size!=data['n_shell_dofs'] or ('raw_angles_deg' in data and list(sh.angles)!=data['raw_angles_deg']):
        raise ValueError('original shell size or raw phase basis differs')
    cp=Contact(sh,par['contact_radial'],par['contact_angular'],par['radius'])
    if not np.allclose(cp.rest_centers,data['rest_centers_mm'],atol=1.e-10,rtol=0):
        raise ValueError('original rest finger centers differ')
    frames=Frames(sh,par['end']=='sync')
    iso=Isometry(sh)
    with np.load(a.states,allow_pickle=False) as z:
        if 'metadata' in z:
            src=json.loads(z['metadata'].item())
            if src['parameters']!=original or src['model_source_sha256']!=data['model_source_sha256']:
                raise ValueError('original checkpoint and summary identity differ')
        rows=data['states']
        if (z['x'].shape!=(len(rows),sh.size) or z['d'].shape!=(len(rows),2) or
                not np.allclose(z['theta_deg'],[r['theta_deg'] for r in rows],atol=1.e-9,rtol=0)):
            raise ValueError('original saved angle sequence or coefficient count differs')
        X,Df=z['x'],z['d']
    sources=[Path(__file__),*[here/s for s in ('contact_yaw_pose_audit_4f20805d.py',
        'contact_cycle_4f20805d.py','contact_waist_4f20805d.py','contact_readback_4f20805d.py',
        'phase_enrichment_4f20805d.py')]]
    settings={k:v for k,v in vars(a).items() if k not in ('cycle','states','cache','grid_dir','out','frozen_free_shell')}
    identity=dict(settings=settings,cycle_sha256=digest(a.cycle),states_sha256=digest(a.states),
                  shell_sources_sha256=model,solver_sources_sha256={s.name:digest(s) for s in sources},
                  producer_sources_sha256=data['model_source_sha256'])
    meta=dict(version=1,identity=identity,shell_size=sh.size,parameters=par,
              physical_scope='strict projected material yaw; relative shell translations and tilts free',
              fit_scope='material family and radial harmonics in the internally registered upper-frame coordinates',
              closure_scope='stationarity and curvature are native trial-space results; independent shell/contact/step convergence is separate',
              records=[])
    a.out.mkdir(exist_ok=True,parents=True)
    fd=os.open(a.out,os.O_RDONLY)
    try:
        fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        states=resume(a.out,meta,plan)
        loaded={task['step']:i for i,task in enumerate(plan[:len(states)]) if task['hand'] is None}
        for task in plan[len(states):]:
            i,deg,hand=task['step'],task['angle_deg'],task['hand']
            theta=np.deg2rad(deg)
            index=None
            if hand is not None:
                initial=states[loaded[i]]
            elif a.mode=='continuation' and i>0:
                initial=states[loaded[i-1]]
            else:
                if a.mode=='held-probes':
                    candidates=[j for j,row in enumerate(rows) if row['direction']==a.probe_direction
                                and abs(row['theta_deg']-deg)<1.e-8]
                    if not candidates:
                        raise ValueError(f'original sweep lacks {deg:g} degrees in {a.probe_direction}')
                    index=candidates[0]
                initial=dict(x=np.zeros(sh.size) if index is None else X[index].copy(),
                             d=np.zeros(2) if index is None else Df[index].copy(),Q=rz(theta),
                             upper=rz(theta)@frames.center+shift0,tilt=tilt0.copy())
            problem=Equilibrium(frames,cp,iso,par,a,initial,theta,hand)
            row,state=problem.solve()
            row.update(task=task,original_probe_index=index)
            if hand is None:
                loaded[i]=len(states)
            states.append(state)
            meta['records'].append(row)
            save(a.out,meta,states)
            print(i,deg,hand,row['total_potential_J'],row['grad_inf_scaled'],flush=True)
        meta['requested_trajectory_complete']=True
        meta['all_stationary']=all(r['stationary'] for r in meta['records'])
        meta['all_gradient_checks_passed']=(all(r['gradient_check_passed'] for r in meta['records'])
                                            if a.gradient_check else None)
        meta['all_checked_without_resolved_negative']=(all(r['coupled_stability'] and
                 r['coupled_stability'][-1]['spectrum'].get('nonnegative_within_resolution',False)
                 for r in meta['records']) if a.stability else None)
        save(a.out,meta,states)
    finally:
        os.close(fd)


if __name__=='__main__':
    main()
