"""Continue and test free q151 amplitude and phase-controlled equilibria.

For an amplitude scan we start independently at the full rotated shape and at
the revolution end and retain both histories. The phase cycle always starts
at natural A. C=0 is a shared control origin with undefined lobe orientation.
"""
import argparse
import csv
import json
import hashlib
import os
import shutil
import sys
import subprocess
import tempfile
import zipfile
from pathlib import Path
import time

import numpy as np
from scipy.linalg import eigh, null_space
from scipy.optimize import minimize

from free_shell_4f20805d import FreeShell
from phase_enrichment_4f20805d import LEGACY_PATH_SHA, phase_angles, sampler_audit, unchanged_legacy_solver


def provenance(cache, names):
    """Snapshot the actual source files before a local or Actions solve."""
    scripts=Path(__file__).resolve().parent
    def digest(file):
        with Path(file).open('rb') as stream:
            return hashlib.file_digest(stream,'sha256').hexdigest()
    try:
        revision=subprocess.check_output(['git','-C',str(scripts),'rev-parse','HEAD'],
                                         stderr=subprocess.DEVNULL,text=True).strip()
    except (subprocess.CalledProcessError,FileNotFoundError):
        revision=None
    shared=('free_shell_4f20805d.py','q151_ritz.py','q151_geometry.py','ritz_tangent.py')
    return dict(source_revision=revision,run_id=os.environ.get('GITHUB_RUN_ID','local-4f20805d'),
                script_sha256={name:digest(scripts/name) for name in dict.fromkeys((*names,*shared))},
                input_sha256={name:digest(Path(cache)/name) for name in
                              ('15391484434/tensor.npz','15391678210/cap-field.npz','joined/cartesian-cap-basis.npz')})


class PathSolver:
    def __init__(self, shell, options):
        self.s, self.options = shell, options
        self.W = shell.whitener(shell.gauge)
        self.whitened_natural_min = shell.last_whitened_min
        normalized=shell.gauge/np.linalg.norm(shell.gauge,axis=1)[:,None]
        self.frame_projection=np.eye(shell.size)-normalized.T@np.linalg.solve(normalized@normalized.T,normalized)
        self._last_control=None

    def control(self,degree,fixed):
        # One cached chart bounds memory over a full phase cycle. For a
        # fixed orientation the affine constraint Jacobian and every
        # perturbation direction are exactly unchanged across C and h.
        key=(degree,fixed)
        if self._last_control is None or self._last_control[0]!=key:
            offset,rows=self.s.projected_equator(np.deg2rad(degree))
            indices=[0,1] if fixed else [1]
            J=rows[indices]
            A=J@self.W
            correction=self.W@np.linalg.pinv(A)
            D=self.W@null_space(A)
            norm=None
            if not fixed:
                r=rows[0]@D
                norm=np.linalg.norm(r)
                D=D@np.column_stack((r/norm,null_space(r[None,:])))
            self._last_control=key,(offset,rows,indices,J,A,correction,D,norm)
        return self._last_control[1]

    def solve(self, seed, degree, target=None, spectrum=False, depth=0):
        s,W=self.s,self.W
        offset,rows,controlled,J,A,correction,D,norm=self.control(degree,target is not None)
        rhs=np.array([0.] if target is None else [target,0.])-offset[controlled]
        seed=self.frame_projection@seed
        x0=seed+correction@(rhs-J@seed)
        bounds=None
        if target is None:
            amplitude = float(offset[0]+rows[0]@x0)
            if amplitude < 0:
                x0 -= D[:,0]*(amplitude/norm)
                amplitude = 0.
            bounds = [(-amplitude/norm,None)] + [(None,None)]*(D.shape[1]-1)

        def fg(z):
            energy, g = s.energy_gradient(x0+D@z)
            return energy, D.T@g

        ans = minimize(fg,np.zeros(D.shape[1]),jac=True,method='L-BFGS-B',bounds=bounds,
                       options=dict(maxiter=self.options.maxiter,ftol=1.e-15,gtol=1.e-8,
                                    maxcor=30,maxls=45))
        x = x0+D@ans.x
        C,S = offset+rows@x
        active = target is None and C<=1.e-7
        energy,g = s.energy_gradient(x)
        # A zero-amplitude boundary with zero radial reaction has a half-space
        # critical cone. The quadratic form is even, so its sign must be
        # tested on the whole S=0 tangent, including the amplitude direction.
        boundary_force = float(g@D[:,0]/norm) if active else None
        strict_boundary = active and boundary_force > 1.e-7
        test = D[:,1:] if strict_boundary else D
        def infgrad(force):
            grad = D.T@force
            if active:
                grad[0] = min(0.,grad[0])
            return float(np.max(np.abs(grad),initial=0.))
        residual = infgrad(g)
        need_tangent = spectrum or residual>self.options.stationarity
        eigmin, eigmax, negative, eigenvector = None,None,None,None
        radial_stiffness = None
        polished = 0
        if need_tangent:
            # Newton correction and inertia are both calculated on the full
            # space allowed by the active material constraints and body frame.
            for _ in range(4):
                action = s.hessian_action(x)
                H = np.column_stack([test.T@action(v) for v in test.T])
                val,vec = eigh((H+H.T)/2)
                eigmin,eigmax = float(val[0]),float(val[-1])
                negative = int(np.sum(val < -1e-7))
                eigenvector = test@vec[:,0]
                if residual<=self.options.stationarity or negative or polished==3:
                    break
                dx = -test @ (vec @ ((vec.T @ (test.T@g))/np.maximum(val,1.e-9)))
                dc = rows[0]@dx
                limit = min(1.,C/(-dc)) if target is None and dc<0 else 1.
                if limit<1.e-8:
                    break
                for step in limit*(.5**np.arange(12)):
                    trial=x+step*dx
                    et, gt=s.energy_gradient(trial)
                    if et<=energy+5.e-12*max(1.,abs(energy)) and infgrad(gt)<residual:
                        x, energy, g, residual = trial,et,gt,infgrad(gt)
                        C,S=offset+rows@x
                        polished+=1
                        break
                else:
                    break
        if target is not None and need_tangent and eigmin > 1.e-7:
            # Differentiate the fixed-section minimum with respect to C. Its
            # second derivative is the Schur complement of the section Hessian.
            radial = correction[:,0]
            hr = action(radial)
            coupling = vec.T @ (test.T @ hr)
            radial_stiffness = float(radial@hr-np.sum(coupling**2/val))
        # A symmetric initial shape can remain on a fully stationary saddle.
        # Test both signs of an unstable mode and relax off the symmetry set.
        if negative and depth<2:
            seeds=[]
            spacing=.03*max(1.,np.sqrt(energy))
            for sign in (-1.,1.):
                trial=x+sign*spacing*eigenvector
                admitted = target is not None or offset[0]+rows[0]@trial>=-1.e-9
                if admitted:
                    candidate=self.solve(trial,degree,target,True,depth+1)
                    seeds.append(candidate)
            if seeds:
                alt=min(seeds,key=lambda p:p[1]['total_J'])
                if alt[1]['total_J']*1000 < energy-1.e-9:
                    return alt

        reactions = rows if target is not None or active else rows[1:2]
        jj = reactions@W
        lag = -np.linalg.solve(jj@jj.T,jj@(W.T@g))
        slope = float(-lag[0]) if len(lag)==2 else 0.
        tangential = float(lag[-1])
        dc_dalpha, ds_dalpha = 2*S,-2*C
        tau = (lag[0]*dc_dalpha if len(lag)==2 else 0.)+tangential*ds_dalpha
        projected=D.T@g
        if active:
            projected[0]=min(projected[0],0.)
        obs = s.strains(x)
        obs.update(degree=float(degree),C_mm=float(C),S_mm=float(S),
                   target_mm=float(target) if target is not None else None,
                   C_over_C0=float(C/s.natural_C),amplitude_reaction_N=slope,
                   angular_reaction_Nmm=float(tau),torque_Nm=float(tau/1000),
                   boundary_active=bool(active),boundary_radial_force_N=boundary_force,
                   strict_complementarity=bool(strict_boundary) if active else None,
                   radial_stiffness_N_per_mm=radial_stiffness,projected_gradient=residual,
                   projected_gradient_2=float(np.linalg.norm(projected)),
                   constraint_residual_mm=float(max(abs(S),abs(C-target) if target is not None else max(0,-C))),
                   frame_residual=float(np.max(np.abs(s.gauge@x))),
                   hessian_min=eigmin,hessian_max=eigmax,negative_modes=negative,
                   iterations=int(ans.nit),polish_steps=polished,unstable_restarts=depth,
                   optimizer_status=str(ans.message),stationary=bool(residual<=self.options.stationarity))
        return x,obs


def arguments():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',required=True)
    p.add_argument('--checkpoint-dir',type=Path,help='persistent scratch directory for resumable equilibrium states')
    p.add_argument('--grid-dir')
    p.add_argument('--family-step-deg',type=float,default=15.,help='spacing of exact geometry snapshots in the fixed trial space')
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--case',default='H150:.6')
    p.add_argument('--level',default='pilot',choices=('pilot','coarse','medium','fine'))
    p.add_argument('--grid',help='override nr,nt,K,M')
    p.add_argument('--kind',choices=('amplitude','cycle','all'),required=True)
    p.add_argument('--angles',default='0,30,45,60,90')
    p.add_argument('--intervals',type=int,default=12)
    p.add_argument('--step-deg',type=float,default=10)
    p.add_argument('--stability',choices=('none','endpoints','all'),default='endpoints')
    p.add_argument('--maxiter',type=int,default=800)
    p.add_argument('--stationarity',type=float,default=2.e-5)
    p.add_argument('--histories',choices=('both','forward'),default='both')
    return p.parse_args()


def main():
    args=arguments()
    params_path=Path(__file__).resolve().parents[1]/'parameters/amplitude_4f20805d.json'
    params=json.loads(params_path.read_text())
    source=provenance(args.cache,(Path(__file__).name,'phase_enrichment_4f20805d.py'))
    source['parameter_sha256']=hashlib.sha256(params_path.read_bytes()).hexdigest()
    nr,nt,K,M=(map(int,args.grid.split(',')) if args.grid else params['levels'][args.level])
    size,h=args.case.split(':')
    if size not in ('H150','D150') or float(h)<=0 or args.intervals<2 or not 0<args.step_deg<=180:
        raise ValueError('invalid dimension, wall or continuation spacing')
    start=time.monotonic()
    scale=1. if size=='H150' else params['D150_over_H150']
    shell=FreeShell(args.cache,nr,nt,K,M,float(h),scale=scale,angles=phase_angles(args.family_step_deg),grid_dir=args.grid_dir)
    shell.independent_phase_basis=sampler_audit(shell)
    solver=PathSolver(shell,args)
    cases=('amplitude','cycle') if args.kind=='all' else (args.kind,)
    for kind in cases:
        run_kind(args,kind,shell,solver,source,start)


def run_kind(args,kind,shell,solver,source,start):
    nr,nt,K,M=shell.grid.nr,shell.grid.nt,shell.K,shell.M
    size,h=args.case.split(':')
    scale=shell.scale
    args.out.mkdir(parents=True,exist_ok=True)
    tag=f'4f20805d-{kind}-{size}-h{float(h):g}-s{nr}u{nt}k{K}m{M}'
    angles=list(map(float,args.angles.split(',')))
    if kind=='amplitude':
        tag+='-a'+'_'.join(f'{a:g}' for a in angles)+f'-n{args.intervals}'
    else:
        tag+=f'-step{args.step_deg:g}'
    if args.family_step_deg!=15.:
        tag+=f'-family{args.family_step_deg:g}'
    dest=args.out/(tag+'.json')
    summary=dict(schema='q151-free-path-4f20805d-v1',size=size,h_mm=float(h),scale=scale,
                 nr=nr,nt=nt,K=K,M=M,n_coeff=shell.size,frame_rank=6,
                 C0_mm=shell.natural_C,kind=kind,stationarity_gate=args.stationarity,
                 intervals=args.intervals,step_deg=args.step_deg,raw_angles_deg=list(shell.angles),
                 family_step_deg=args.family_step_deg,independent_phase_basis=shell.independent_phase_basis,
                 family_frame_residuals={f'{a:g}':float(np.max(abs(shell.gauge@shell.phase_seed(a)))) for a in shell.angles},
                 exact_natural_zero_J=0.,reference='natural q151 A',states=[])
    settings={k:v for k,v in vars(args).items() if k not in ('out','cache','grid_dir','checkpoint_dir')}
    settings['kind']=kind
    settings['phase_snapshot_angles_deg']=list(shell.angles)
    summary['provenance']=dict(**source,python=sys.version.split()[0],numpy=np.__version__,settings=settings)
    identity=json.dumps([source['input_sha256'],source['script_sha256'],source['parameter_sha256'],
                         settings,np.__version__],sort_keys=True)
    signature=hashlib.sha256(identity.encode()).hexdigest()
    summary['checkpoint_signature']=signature
    cp=(args.checkpoint_dir or args.out)/(tag+'-checkpoints')/signature[:16]
    cp.mkdir(parents=True,exist_ok=True)
    legacy_cp=None
    if args.family_step_deg==15. and unchanged_legacy_solver(PathSolver):
        oldsettings={k:v for k,v in settings.items() if k not in ('family_step_deg','phase_snapshot_angles_deg')}
        oldscripts={k:v for k,v in source['script_sha256'].items() if k!='phase_enrichment_4f20805d.py'}
        oldscripts['amplitude_paths_4f20805d.py']=LEGACY_PATH_SHA
        oldidentity=json.dumps([source['input_sha256'],oldscripts,source['parameter_sha256'],oldsettings,np.__version__],sort_keys=True)
        oldsign=hashlib.sha256(oldidentity.encode()).hexdigest()
        candidate=cp.parent/oldsign[:16]
        if candidate.is_dir():
            legacy_cp=candidate
            summary['legacy_checkpoint_source']=dict(signature=oldsign,script_sha256=oldscripts)
    summary['legacy_restored_states']=0
    if dest.exists():
        old=json.loads(dest.read_text())
        if old.get('checkpoint_signature')!=signature:
            dest=args.out/(tag+'-'+signature[:12]+'.json')
    summary['status']='in_progress'
    summary['restored_states']=0
    def write_summary():
        summary['runtime_s']=time.monotonic()-start
        tmp=dest.with_suffix('.json.tmp')
        tmp.write_text(json.dumps(summary,separators=(',',':'),allow_nan=False)+'\n')
        tmp.replace(dest)
    def point(seed,a,target,test,branch,index,parent,prior_C=None):
        statefile=cp/f'{branch}-{a:g}-{index}.npz'
        cached=False
        readfile=statefile
        if not readfile.exists() and legacy_cp is not None:
            readfile=legacy_cp/statefile.name
        if readfile.exists():
            try:
                with np.load(readfile,allow_pickle=False) as z:
                    obs=json.loads(str(z['record']))
                    x=z['x']
                    cached=(str(z['parent'])==parent and x.shape==(shell.size,) and
                            np.all(np.isfinite(x)) and obs['stationary'] and not obs['negative_modes'])
            except (OSError,ValueError,EOFError,KeyError,zipfile.BadZipFile):
                cached=False
        if cached:
            if readfile!=statefile:
                with tempfile.NamedTemporaryFile(dir=cp,suffix='.tmp',delete=False) as f:
                    tmp=f.name
                    with readfile.open('rb') as old:
                        shutil.copyfileobj(old,f)
                os.replace(tmp,statefile)
                summary['legacy_restored_states']+=1
            summary['restored_states']+=1
        else:
            x,obs=solver.solve(seed,a,target,test)
            if (target is None and args.stability=='endpoints' and not test and prior_C is not None
                    and abs(obs['C_mm']-prior_C)>.12*shell.natural_C):
                x,obs=solver.solve(seed,a,None,True)
            obs.update(branch=branch,index=int(index))
            with tempfile.NamedTemporaryFile(dir=cp,suffix='.tmp',delete=False) as f:
                name=f.name
                try:
                    np.savez_compressed(f,x=x,parent=parent,record=json.dumps(obs,allow_nan=False))
                except BaseException:
                    Path(name).unlink(missing_ok=True)
                    raise
            os.replace(name,statefile)
        summary['states'].append(obs)
        if not cached:
            write_summary()
            print(f'{tag} {branch} alpha {a:g} C {obs["C_mm"]:.6f} U {obs["total_J"]:.8g} residual {obs["projected_gradient"]:.3g}',flush=True)
        return x,obs,hashlib.sha256(x.tobytes()).hexdigest()

    if kind=='amplitude':
        for a in angles:
            targets=shell.natural_C*np.linspace(1.,0.,args.intervals+1)
            histories=[('from-full',targets,shell.phase_seed(a))]
            if args.histories=='both':
                histories.append(('from-revolution',targets[::-1],shell.enrichment_seed('revolution_minus_natural')))
            for name,path,x in histories:
                parent=f'initial-{name}-{a:g}'
                for i,target in enumerate(path):
                    test=args.stability=='all' or (args.stability=='endpoints' and i in (0,len(path)-1))
                    x,obs,parent=point(x,a,float(target),test,name,i,parent)
    else:
        count=int(np.ceil(180./args.step_deg))
        degs=np.linspace(0.,180.,count+1)
        x=np.zeros(shell.size)
        parent='natural-A'
        for name,path in [('forward',degs),('return',degs[::-1])]:
            prior=None
            for i,a in enumerate(path):
                test=args.stability=='all' or (args.stability=='endpoints' and abs(a%90.)<1e-10)
                x,obs,parent=point(x,a,None,test,name,i,parent,prior)
                prior=obs['C_mm']
    summary['status']='complete_solver_grid'
    write_summary()
    with dest.with_suffix('.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(summary['states'][0]))
        writer.writeheader();writer.writerows(summary['states'])


if __name__=='__main__':
    main()
