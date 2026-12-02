"""Resolve sampled fixed-C reaction sign changes, retaining each loading history."""
import argparse
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.optimize import brentq
from amplitude_paths_4f20805d import PathSolver, provenance
from free_shell_4f20805d import FreeShell


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--amplitude',type=Path,required=True)
    p.add_argument('--checkpoint-dir',type=Path,required=True)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir')
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--angles',help='optional subset of completed angle histories')
    p.add_argument('--bisect-step',type=float,default=1e-7,help='root tolerance in C/C0')
    args=p.parse_args()
    data=json.loads(args.amplitude.read_text())
    if data['kind']!='amplitude' or data.get('status')!='complete_solver_grid':
        raise ValueError('complete amplitude-path receipt required')
    source=provenance(args.cache,(Path(__file__).name,'amplitude_paths_4f20805d.py'))
    if source['input_sha256']!=data['provenance']['input_sha256']:
        raise ValueError('physical inputs differ from the computed continuation')
    grid=[data[n] for n in ('nr','nt','K','M')]
    s=FreeShell(args.cache,*grid,data['h_mm'],scale=data['scale'],grid_dir=args.grid_dir,
                angles=data['raw_angles_deg'])
    for name,old in data['provenance']['script_sha256'].items():
        if source['script_sha256'].get(name)!=old:
            raise ValueError(f'original solver script changed: {name}')
    if abs(s.natural_C/data['C0_mm']-1)>1e-11:
        raise ValueError('material control reconstruction mismatch')
    path=PathSolver(s,SimpleNamespace(maxiter=int(data['provenance']['settings']['maxiter']),
                                      stationarity=data['stationarity_gate']))
    signature=data['checkpoint_signature']
    tag=args.amplitude.stem.removesuffix('-'+signature[:12])
    cp=args.checkpoint_dir/(tag+'-checkpoints')/signature[:16]
    want=set(map(float,args.angles.split(','))) if args.angles else None
    groups={}
    for r in data['states']:
        if want is None or r['degree'] in want:
            groups.setdefault((r['degree'],r['branch']),[]).append(r)
    out=dict(schema='q151-equilibrium-radial-extrema-v1',size=data['size'],h_mm=data['h_mm'],
             grid=grid,amplitude_source_sha256=hashlib.sha256(args.amplitude.read_bytes()).hexdigest(),
             fraction_root_tolerance=args.bisect_step,provenance=source,groups=[])
    args.out.parent.mkdir(parents=True,exist_ok=True)
    for (angle,branch),rows in sorted(groups.items()):
        rows=sorted(rows,key=lambda r:r['C_mm'])
        roots=[]
        def saved(row):
            f=cp/f'{branch}-{angle:g}-{row["index"]}.npz'
            with np.load(f,allow_pickle=False) as z:
                rec=json.loads(str(z['record']))
                if abs(rec['total_J']-row['total_J'])>1e-13 or rec['index']!=row['index']:
                    raise ValueError('state and path receipt differ')
                return z['x']
        for lo,hi in zip(rows,rows[1:]):
            lower,upper=lo['C_over_C0'],hi['C_over_C0']
            fl,fu=lo['amplitude_reaction_N'],hi['amplitude_reaction_N']
            if fl*fu>=0 or min(abs(fl),abs(fu))<1e-8:
                continue
            xl,xu=saved(lo),saved(hi)
            cache={lower:(xl,lo),upper:(xu,hi)}
            def evaluate(c,full=False):
                if c in cache and not full:
                    return cache[c]
                if c in cache:
                    initial=cache[c][0]
                else:
                    left=max(k for k in cache if k<c)
                    right=min(k for k in cache if k>c)
                    t=(c-left)/(right-left)
                    initial=(1-t)*cache[left][0]+t*cache[right][0]
                x,rec=path.solve(initial,angle,c*s.natural_C,full)
                if not rec['stationary']:
                    raise RuntimeError(f'unresolved fixed section at angle {angle}, fraction {c}')
                cache[c]=(x,rec)
                return x,rec
            cf=brentq(lambda c:evaluate(c)[1]['amplitude_reaction_N'],lower,upper,
                      xtol=args.bisect_step,rtol=1e-12,maxiter=55)
            x,rec=evaluate(cf,True)
            # Independent section seed from each end guards against mistaking
            # a switch between distinct fixed-C solutions for a smooth saddle.
            checks=[]
            for initial in (xl,xu):
                alt,other=path.solve(initial,angle,cf*s.natural_C,False)
                disp=s.basis.apply(alt-x)[0]
                rms=float(np.sqrt(np.sum(s.weights*np.sum(disp*disp,axis=-1))/s.area))
                checks.append(dict(energy_difference_J=other['total_J']-rec['total_J'],
                                   state_rms_difference_mm=rms,stationary=other['stationary']))
            is_min=fl<0<fu
            stiffness=rec.get('radial_stiffness_N_per_mm')
            same=(all(q['stationary'] and abs(q['energy_difference_J'])<=max(1e-10,1.e-6*rec['total_J'])
                      and q['state_rms_difference_mm']<=1.e-3 for q in checks))
            kind='minimum' if is_min else 'maximum'
            sign_ok=stiffness is not None and (stiffness>1e-7 if is_min else stiffness< -1e-7)
            roots.append(dict(fraction=cf,kind=kind,initial_bracket=[lower,upper],state=rec,
                              two_sided_checks=checks,distinct_seed_agreement=same,
                              section_positive=bool(rec['hessian_min']>1e-7),
                              radial_stiffness_sign_matches_sweep=bool(sign_ok),
                              absolute_force_fraction_of_bracket=abs(rec['amplitude_reaction_N'])/min(abs(fl),abs(fu))))
        out['groups'].append(dict(degree=angle,branch=branch,roots=roots))
        args.out.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
