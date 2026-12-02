"""Compare a short phase-control loading window under snapshot/step refinements."""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from amplitude_paths_4f20805d import PathSolver,provenance
from phase_enrichment_4f20805d import phase_angles,sampler_audit
from free_shell_4f20805d import FreeShell


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir')
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--h',type=float,default=.2)
    p.add_argument('--grid',default='6,48,3,3')
    p.add_argument('--levels',default='15:5,5:5,5:2.5',help='snapshot spacing:imposed step in degrees')
    p.add_argument('--turn-degree',type=float,default=45.)
    args=p.parse_args()
    grid=list(map(int,args.grid.split(',')))
    source=provenance(args.cache,(Path(__file__).name,'amplitude_paths_4f20805d.py','phase_enrichment_4f20805d.py'))
    result=dict(schema='q151-phase-window-comparison-v1',grid=grid,h_mm=args.h,turn_degree=args.turn_degree,
                **source,levels=[],scope='Short diagnostic loading window beginning at natural A.')
    for pair in args.levels.split(','):
        snapshot,step=map(float,pair.split(':'))
        n=round(args.turn_degree/step)
        if n<1 or abs(n*step-args.turn_degree)>1e-8:
            raise ValueError('the imposed step must evenly span the diagnostic phase window')
        s=FreeShell(args.cache,*grid,args.h,angles=phase_angles(snapshot),grid_dir=args.grid_dir)
        audit=sampler_audit(s)
        solver=PathSolver(s,SimpleNamespace(stationarity=2e-5,maxiter=800))
        angles=np.linspace(0,args.turn_degree,n+1)
        x=np.zeros(s.size)
        tape=[]
        for branch,degs in [('forward',angles),('return',angles[::-1])]:
            prior=None
            for i,a in enumerate(degs):
                test=i in (0,len(degs)-1)
                seed=x
                x,row=solver.solve(seed,float(a),None,test)
                if prior is not None and abs(row['C_over_C0']-prior)>.12 and not test:
                    x,row=solver.solve(seed,float(a),None,True)
                prior=row['C_over_C0']
                record={k:row[k] for k in ('degree','C_mm','C_over_C0','total_J','membrane_J','bending_J',
                    'mid_abs','surface_abs','torque_Nm','projected_gradient','stationary','hessian_min','negative_modes')}
                tape.append(dict(branch=branch,**record))
        result['levels'].append(dict(family_step_deg=snapshot,load_step_deg=step,
            reference_whitener_min=solver.whitened_natural_min,independent_phase_basis=audit,states=tape))
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
