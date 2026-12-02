"""Substep observed rapid intervals of an orientation-only loading history."""
import argparse
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from amplitude_paths_4f20805d import PathSolver, provenance
from free_shell_4f20805d import FreeShell
from phase_enrichment_4f20805d import LEGACY_PATH_SHA, unchanged_legacy_solver


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cycle',type=Path,required=True)
    p.add_argument('--checkpoint-dir',type=Path,required=True)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir')
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--threshold',type=float,default=.12,help='minimum coarse change in C/C0 to examine')
    p.add_argument('--subdivisions',default='2,4,8',help='independent substep counts on each interval')
    p.add_argument('--lower-degree',type=float,default=0.)
    p.add_argument('--upper-degree',type=float,default=180.)
    args=p.parse_args()
    data=json.loads(args.cycle.read_text())
    if data['kind']!='cycle' or data.get('status')!='complete_solver_grid':
        raise ValueError('complete cycle receipt required')
    divisions=sorted(set(map(int,args.subdivisions.split(','))))
    if not divisions or min(divisions)<2 or args.threshold<=0:
        raise ValueError('invalid substep or interval settings')
    source=provenance(args.cache,(Path(__file__).name,'amplitude_paths_4f20805d.py','phase_enrichment_4f20805d.py'))
    if source['input_sha256']!=data['provenance']['input_sha256']:
        raise ValueError('physical inputs differ from original path')
    for name,old in data['provenance']['script_sha256'].items():
        if name=='amplitude_paths_4f20805d.py' and old==LEGACY_PATH_SHA and unchanged_legacy_solver(PathSolver):
            continue
        if source['script_sha256'].get(name)!=old:
            raise ValueError(f'original solver script changed: {name}')
    grid=[data[n] for n in ('nr','nt','K','M')]
    s=FreeShell(args.cache,*grid,data['h_mm'],scale=data['scale'],grid_dir=args.grid_dir,
                angles=data['raw_angles_deg'])
    if abs(s.natural_C/data['C0_mm']-1)>1e-11:
        raise ValueError('material control reconstruction mismatch')
    solver=PathSolver(s,SimpleNamespace(maxiter=int(data['provenance']['settings']['maxiter']),
                                        stationarity=data['stationarity_gate']))
    signature=data['checkpoint_signature']
    tag=args.cycle.stem.removesuffix('-'+signature[:12])
    cp=args.checkpoint_dir/(tag+'-checkpoints')/signature[:16]
    output=dict(schema='q151-phase-local-substeps-v1',size=data['size'],h_mm=data['h_mm'],
        grid=grid,cycle_source_sha256=hashlib.sha256(args.cycle.read_bytes()).hexdigest(),
        provenance=source,interval_fraction_threshold=args.threshold,subdivision_counts=divisions,
        intervals=[],status='in_progress',
        scope='Every refinement follows the same original preceding equilibrium and tests the full admissible Hessian at each substep. A persistent nonzero step amplitude is necessary to identify a jump.')
    args.out.parent.mkdir(parents=True,exist_ok=True)
    def save():
        tmp=args.out.with_suffix('.tmp')
        tmp.write_text(json.dumps(output,indent=2,allow_nan=False)+'\n')
        tmp.replace(args.out)
    for branch in ('forward','return'):
        states=sorted((r for r in data['states'] if r['branch']==branch),key=lambda r:r['index'])
        for before,after in zip(states,states[1:]):
            lo,hi=before['degree'],after['degree']
            if min(lo,hi)<args.lower_degree or max(lo,hi)>args.upper_degree:
                continue
            if abs(before['C_over_C0']-after['C_over_C0'])<args.threshold:
                continue
            with np.load(cp/f'{branch}-{lo:g}-{before["index"]}.npz',allow_pickle=False) as z:
                x0=z['x']
                rec=json.loads(str(z['record']))
                if rec['index']!=before['index'] or abs(rec['total_J']-before['total_J'])>1e-13:
                    raise ValueError('original cached state differs from cycle receipt')
            result=dict(branch=branch,from_degree=lo,to_degree=hi,coarse_C_change=after['C_over_C0']-before['C_over_C0'],
                        coarse_replayed_endpoint=after,levels=[])
            output['intervals'].append(result)
            for n in divisions:
                x=x0
                tape=[before]
                for angle in np.linspace(lo,hi,n+1)[1:]:
                    x,row=solver.solve(x,float(angle),None,True)
                    tape.append(row)
                pairs=list(zip(tape,tape[1:]))
                a,b=max(pairs,key=lambda pair:abs(pair[1]['C_over_C0']-pair[0]['C_over_C0']))
                work=float(sum(.5*(a['torque_Nm']+b['torque_Nm'])*np.deg2rad(b['degree']-a['degree']) for a,b in pairs))
                result['levels'].append(dict(divisions=n,spacing_deg=abs(hi-lo)/n,
                    largest_abs_delta_C_fraction=abs(b['C_over_C0']-a['C_over_C0']),
                    largest_change_bracket_deg=[a['degree'],b['degree']],work_J=work,
                    endpoint_C_fraction_difference=tape[-1]['C_over_C0']-after['C_over_C0'],
                    endpoint_energy_difference_J=tape[-1]['total_J']-after['total_J'],
                    all_stationary=all(r['stationary'] for r in tape),
                    new_tangents_stable=all(r.get('negative_modes')==0 and r['hessian_min']>= -1.e-7 for r in tape[1:]),
                    states=tape))
                save()
    output['status']='complete_solver_grid'
    save()


if __name__=='__main__':
    main()
