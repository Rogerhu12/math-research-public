"""Localize a radial fold on a stationary free q151 amplitude section.

The high-amplitude minimum and its adjacent saddle coalesce when the radial
reaction and its slope both vanish. A root is a local candidate. Confirmation
needs section inertia, opposite sides of the event and adjacent discretizations.
"""
import argparse
import hashlib
import json
import os
import subprocess
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.optimize import brentq, least_squares, minimize_scalar

from amplitude_paths_4f20805d import PathSolver
from free_shell_4f20805d import E, NU, FreeShell


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir')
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
    args=p.parse_args()
    if args.angle%180==0:
        raise ValueError('natural A is a zero-energy global minimum for all h>0 at this angle')
    grid=tuple(map(int,args.grid.split(',')))
    lower_c,upper_c=map(float,args.c_bounds.split(','))
    lower_h,upper_h=map(float,args.h_bounds.split(','))
    s=FreeShell(args.cache,*grid,args.seed_h,grid_dir=args.grid_dir)
    path=PathSolver(s,SimpleNamespace(maxiter=args.maxiter,stationarity=2e-5))
    history={}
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
        if not rec['stationary'] or rec['constraint_residual_mm']>1e-8:
            raise RuntimeError(f'fixed-section stationarity failure h={h:g} c={c:g}')
        history[key]=(x,rec)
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
                samples=len(history),tested_h_bounds=[lower_h,upper_h],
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
        if radial is None or abs(rec['amplitude_reaction_N'])<3e-6 and abs(radial)<3e-6:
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
    expected=(root_verified and len(ordered)==2 and all(r['state']['hessian_min']>1e-7 for r in ordered)
              and ordered[0]['state']['radial_stiffness_N_per_mm']<0
              and ordered[1]['state']['radial_stiffness_N_per_mm']>0 and
              stable['min_reaction_N']<0<missing['min_reaction_N'] and not missing['stationary_roots'])
    scripts=Path(__file__).resolve().parent
    def sha(file):
        return hashlib.sha256(Path(file).read_bytes()).hexdigest()
    receipt=dict(schema='q151-local-radial-fold-v1',grid=list(grid),angle_deg=args.angle,
                 scale_case='H150',C0_mm=s.natural_C,centered_difference_roots=roots,
                 analytic_corrections=corrections,fold=exact,side_checks=bracket,root_search_attempts=attempts,
                 relative_step_change_h=abs(roots[-1]['h_mm']/roots[0]['h_mm']-1),
                 bracket_verified=bool(expected),local_section_samples=len(history),
                 source_revision=subprocess.check_output(['git','-C',str(scripts),'rev-parse','HEAD'],text=True).strip(),
                 run_id=os.environ.get('GITHUB_RUN_ID','local-4f20805d'),
                 script_sha256={n:sha(scripts/n) for n in
                                ('amplitude_folds_4f20805d.py','amplitude_paths_4f20805d.py',
                                 'free_shell_4f20805d.py','q151_ritz.py','ritz_tangent.py')},
                 input_sha256={n:sha(args.cache/n) for n in
                               ('15391484434/tensor.npz','15391678210/cap-field.npz','joined/cartesian-cap-basis.npz')},
                 parameters={k:v for k,v in vars(args).items() if k not in ('cache','grid_dir','out')},
                 scope='Local branch and finite-dimensional inertia; mesh acceptance requires adjacent independent runs.')
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(receipt,indent=2,allow_nan=False)+'\n')
    print(json.dumps(dict(h_mm=h,C_over_C0=c,verified=bool(expected),states=len(history))),flush=True)


if __name__=='__main__':
    main()
