"""Localize a radial fold on a stationary free q151 amplitude section.

The high-amplitude minimum and its adjacent saddle coalesce when the radial
reaction and its slope both vanish. A root is a local candidate. Confirmation
needs section inertia, opposite sides of the event and adjacent discretizations.
"""
import argparse
import hashlib
import os
import tempfile
import zipfile
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.optimize import brentq, least_squares, minimize_scalar

from amplitude_paths_4f20805d import PathSolver, provenance
from free_shell_4f20805d import E, NU, FreeShell
from phase_enrichment_4f20805d import LEGACY_PATH_SHA, phase_angles, sampler_audit, unchanged_legacy_solver


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir')
    p.add_argument('--family-step-deg',type=float,default=15.)
    p.add_argument('--grid',default='8,48,5,5')
    p.add_argument('--angle',type=float,default=90)
    p.add_argument('--seed-h',type=float,default=.2)
    p.add_argument('--seed-c',type=float,default=.84)
    p.add_argument('--c-bounds',default='.38,1.03')
    p.add_argument('--h-bounds',default='.035,1.3')
    p.add_argument('--delta-c',type=float,default=.006)
    p.add_argument('--bracket-fraction',type=float,default=.01)
    p.add_argument('--maxiter',type=int,default=550)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--checkpoint-dir',type=Path,help='resume verified numerical sections from this scratch directory')
    args=p.parse_args()
    if args.angle%180==0:
        raise ValueError('natural A is a zero-energy global minimum for all h>0 at this angle')
    source=provenance(args.cache,(Path(__file__).name,'amplitude_paths_4f20805d.py','phase_enrichment_4f20805d.py'))
    grid=tuple(map(int,args.grid.split(',')))
    lower_c,upper_c=map(float,args.c_bounds.split(','))
    lower_h,upper_h=map(float,args.h_bounds.split(','))
    s=FreeShell(args.cache,*grid,args.seed_h,angles=phase_angles(args.family_step_deg),grid_dir=args.grid_dir)
    source['family_step_deg']=args.family_step_deg
    source['raw_angles_deg']=list(s.angles)
    source['independent_phase_basis']=sampler_audit(s)
    path=PathSolver(s,SimpleNamespace(maxiter=args.maxiter,stationarity=2e-5))
    settings={k:v for k,v in vars(args).items() if k not in ('cache','grid_dir','out','checkpoint_dir')}
    settings['phase_snapshot_angles_deg']=list(s.angles)
    history={}
    store=None
    if args.checkpoint_dir:
        identity=json.dumps([settings,source['script_sha256'],source['input_sha256']],sort_keys=True)
        store=args.checkpoint_dir/hashlib.sha256(identity.encode()).hexdigest()[:20]
        store.mkdir(parents=True,exist_ok=True)
        saved_states=[]
        stored={f.name:f for f in store.glob('*.npz')}
        if args.family_step_deg==15. and unchanged_legacy_solver(PathSolver):
            legacy_settings={k:v for k,v in settings.items() if k not in ('family_step_deg','phase_snapshot_angles_deg')}
            oldscripts={k:v for k,v in source['script_sha256'].items() if k!='phase_enrichment_4f20805d.py'}
            oldscripts['amplitude_paths_4f20805d.py']=LEGACY_PATH_SHA
            oldscripts[Path(__file__).name]='1f6af1f39673f49261adcd54fc67363782c1263adecea8f964bae42993fe30a2'
            legacy_id=json.dumps([legacy_settings,oldscripts,source['input_sha256']],sort_keys=True)
            legacy_dir=args.checkpoint_dir/hashlib.sha256(legacy_id.encode()).hexdigest()[:20]
            if legacy_dir.is_dir():
                source['legacy_checkpoint_source']=dict(signature=legacy_dir.name,script_sha256=oldscripts)
                for f in legacy_dir.glob('*.npz'):
                    stored.setdefault(f.name,f)
        for file in sorted(stored.values()):
            try:
                with np.load(file,allow_pickle=False) as z:
                    key=tuple(json.loads(str(z['key'])))
                    rec=json.loads(str(z['record']))
                    vec=z['x']
                    serial=int(z['order']) if 'order' in z else 0
                if vec.shape==(s.size,) and rec['stationary'] and np.all(np.isfinite(vec)):
                    saved_states.append((serial,key,vec,rec))
            except (OSError,ValueError,EOFError,KeyError,zipfile.BadZipFile):
                continue
        for _,key,vec,rec in sorted(saved_states,key=lambda row:(row[0],row[1])):
            history[key]=(vec,rec)
    restored=len(history)
    if restored:
        print(f'restored {restored} fixed sections on {grid}',flush=True)
    def state(h,c,tangent=False):
        key=(round(h,12),round(c,12),bool(tangent))
        if key in history:
            return history[key][1]
        # Keep the natural preconditioner fixed throughout this local root
        # search; the physical energy and complete HVP use the actual wall.
        s.h=float(h)
        s.Cm=s.s.Cm=E*h/(2*(1-NU**2))
        s.Cb=s.s.Cb=E*h**3/(24*(1-NU**2))
        initial=s.phase_seed(args.angle)
        if history:
            near=min(history,key=lambda k:abs(np.log(k[0]/h))+.8*abs(k[1]-c))
            initial=history[near][0]
        x,rec=path.solve(initial,args.angle,s.natural_C*c,tangent)
        ratio=h/args.seed_h
        reference_bound=path.whitened_natural_min*min(ratio,ratio**3)
        rec['actual_reference_dual_upper']=(rec['projected_gradient_2']/np.sqrt(reference_bound)
                                            if reference_bound>0 else None)
        if not rec['stationary'] or rec['constraint_residual_mm']>1e-8 or rec['registration_min_eigen_mm2']<=0:
            raise RuntimeError(f'fixed-section stationarity failure h={h:g} c={c:g}')
        history[key]=(x,rec)
        if store:
            ident=hashlib.sha256(json.dumps(key).encode()).hexdigest()[:24]
            with tempfile.NamedTemporaryFile(dir=store,suffix='.tmp',delete=False) as f:
                name=f.name
                try:
                    np.savez_compressed(f,x=x,key=json.dumps(key),order=len(history),record=json.dumps(rec,allow_nan=False))
                except BaseException:
                    Path(name).unlink(missing_ok=True)
                    raise
            os.replace(name,store/(ident+'.npz'))
        if len(history)%24==0:
            print(f'fold alpha={args.angle:g} grid={grid} samples={len(history)} h={h:.8g} C/C0={c:.8g}',flush=True)
        return rec

    def reaction(h,c):
        return state(h,c)['amplitude_reaction_N']
    def objective(v,delta):
        h,c=v
        f=reaction(h,c)
        slope=(reaction(h,c+delta)-reaction(h,c-delta))/(2*delta)
        return np.array([f,slope])/h
    roots=[]
    attempts=[]
    guess=np.array([args.seed_h,args.seed_c])
    for delta in (args.delta_c,args.delta_c/2):
        candidates=[guess]
        for factor,shift in ((.65,0.),(1.45,0.),(.45,-.045),(.85,.06),(1.8,-.08)):
            candidates.append(np.clip(guess*[factor,1.]+[0.,shift],
                                      [lower_h*1.01,lower_c+.01],[upper_h*.99,upper_c-.01]))
        best=None
        for start in candidates:
            try:
                attempt=least_squares(lambda v:objective(v,delta),start,
                                      bounds=([lower_h,lower_c],[upper_h,upper_c]),
                                      x_scale=[.2,.4],diff_step=8e-4,ftol=2e-10,xtol=2e-9,
                                      gtol=3e-8,max_nfev=30)
                norm=float(np.linalg.norm(attempt.fun))
                attempts.append(dict(delta=delta,start=start.tolist(),end=attempt.x.tolist(),
                                     normalized_residual=norm,evaluations=int(attempt.nfev)))
                if best is None or norm<best[0]:
                    best=(norm,attempt)
                if norm<3e-4 and not np.any(attempt.active_mask):
                    break
            except (RuntimeError,np.linalg.LinAlgError,ValueError) as exc:
                attempts.append(dict(delta=delta,start=start.tolist(),error=str(exc)))
        if best is None or best[0]>.02:
            # Preserve the bounded search and all failed seeds. A missing
            # branch at the tested thicknesses is an open result.
            args.out.parent.mkdir(parents=True,exist_ok=True)
            args.out.write_text(json.dumps(dict(schema='q151-local-radial-fold-v1',
                angle_deg=args.angle,grid=list(grid),bracket_verified=False,
                status='no resolved local fold',attempts=attempts,
                samples=len(history),**source,tested_h_bounds=[lower_h,upper_h],
                tested_c_bounds=[lower_c,upper_c]),indent=2,allow_nan=False)+'\n')
            return
        ans=best[1]
        h,c=ans.x
        rec=state(h,c,True)
        roots.append(dict(delta_C_over_C0=delta,h_mm=float(h),C_over_C0=float(c),
                          least_squares_norm=float(np.linalg.norm(ans.fun)),evaluations=int(ans.nfev),
                          state=rec))
        guess=ans.x
    # Remove the centered-difference truncation with the actual section
    # Schur complement. Secants here are used only to scale the Newton step.
    h=roots[-1]['h_mm']
    c=roots[-1]['C_over_C0']+(roots[-1]['C_over_C0']-roots[0]['C_over_C0'])/3
    corrections=[]
    for _ in range(3):
        rec=state(h,c,True)
        corrections.append(dict(h_mm=float(h),C_over_C0=float(c),state=rec))
        radial=rec['radial_stiffness_N_per_mm']
        if radial is None:
            break
        margin=.5*abs(reaction(h*(1+args.bracket_fraction),c)-reaction(h*(1-args.bracket_fraction),c))
        force_tolerance=min(3e-6,max(1e-12,.01*margin))
        if abs(rec['amplitude_reaction_N'])<force_tolerance and abs(radial)<3e-6:
            break
        dh,dc=.001*h,args.delta_c/2
        def numerical_k(hh):
            return (reaction(hh,c+dc)-reaction(hh,c-dc))/(2*dc*s.natural_C)
        dr_dh=(reaction(h+dh,c)-reaction(h-dh,c))/(2*dh)
        dk_dh=(numerical_k(h+dh)-numerical_k(h-dh))/(2*dh)
        dk_dc=(reaction(h,c+dc)-2*reaction(h,c)+reaction(h,c-dc))/(dc**2*s.natural_C)
        J=np.array([[dr_dh,radial*s.natural_C],[dk_dh,dk_dc]])
        update=np.linalg.solve(J,[rec['amplitude_reaction_N'],radial])
        if abs(update[0])>.03*h or abs(update[1])>.03:
            break
        h,c=np.array([h,c])-update
    exact=corrections[-1]
    h,c=exact['h_mm'],exact['C_over_C0']
    bracket=[]
    for factor in (1-args.bracket_fraction,1+args.bracket_fraction):
        hh=h*factor
        bounds=(max(lower_c,c-.13),min(upper_c,c+.13))
        am=minimize_scalar(lambda v:reaction(hh,v),bounds=bounds,method='bounded',
                           options=dict(xatol=1e-5,maxiter=32))
        cm=float(am.x)
        found=[]
        for edge in (lower_c,upper_c):
            cm_force=reaction(hh,cm)
            # Search outwards: a second low-amplitude branch can make both
            # distant interval endpoints have the same force sign.
            for probe in np.linspace(cm,edge,9)[1:]:
                if cm_force*reaction(hh,probe)<0:
                    l,r=sorted((cm,probe))
                    cf=brentq(lambda v:reaction(hh,v),l,r,xtol=3e-7)
                    found.append(dict(C_over_C0=cf,state=state(hh,cf,True)))
                    break
        bracket.append(dict(h_mm=hh,min_reaction_C_over_C0=cm,min_reaction_N=float(am.fun),
                            scanned_bounds=list(bounds),sign_probes=[lower_c,upper_c],
                            stationary_roots=found))
    stable,missing=bracket
    ordered=sorted(stable['stationary_roots'],key=lambda r:r['C_over_C0'])
    folded=exact['state']
    root_verified=(folded['hessian_min']>1e-7 and abs(folded['amplitude_reaction_N'])<2e-5 and
                   abs(folded['radial_stiffness_N_per_mm'])<2e-5)
    force_margin=min(abs(stable['min_reaction_N']),abs(missing['min_reaction_N']))
    relative_root_force=abs(folded['amplitude_reaction_N'])/max(1e-30,force_margin)
    expected=(root_verified and relative_root_force<.1 and len(ordered)==2 and all(r['state']['hessian_min']>1e-7 for r in ordered)
              and ordered[0]['state']['radial_stiffness_N_per_mm']<0
              and ordered[1]['state']['radial_stiffness_N_per_mm']>0 and
              stable['min_reaction_N']<0<missing['min_reaction_N'] and not missing['stationary_roots'])
    receipt=dict(schema='q151-local-radial-fold-v1',grid=list(grid),angle_deg=args.angle,
                 scale_case='H150',C0_mm=s.natural_C,centered_difference_roots=roots,
                 analytic_corrections=corrections,fold=exact,side_checks=bracket,root_search_attempts=attempts,
                 relative_step_change_h=abs(roots[-1]['h_mm']/roots[0]['h_mm']-1),
                 bracket_verified=bool(expected),root_force_to_nearest_side_margin=relative_root_force,
                 local_section_samples=len(history),
                 **source,
                 parameters=settings,restored_sections=restored,
                 scope='Local branch and finite-dimensional inertia; mesh acceptance requires adjacent independent runs.')
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(receipt,indent=2,allow_nan=False)+'\n')
    print(json.dumps(dict(h_mm=h,C_over_C0=c,verified=bool(expected),states=len(history))),flush=True)


if __name__=='__main__':
    main()
