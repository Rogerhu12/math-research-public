"""Audit derivatives and independent sampler transfer on each phase snapshot basis."""
import argparse
import json
from pathlib import Path
import numpy as np
from amplitude_paths_4f20805d import provenance
from free_shell_4f20805d import FreeShell
from phase_enrichment_4f20805d import phase_angles,sampler_audit


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir')
    p.add_argument('--grid',default='6,48,3,3')
    p.add_argument('--steps',default='15,5,2.5')
    p.add_argument('--h',type=float,default=.2)
    p.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    grid=list(map(int,args.grid.split(',')))
    result=dict(schema='q151-independent-enrichment-transfer-v1',grid=grid,h_mm=args.h,
        **provenance(args.cache,(Path(__file__).name,'phase_enrichment_4f20805d.py','amplitude_paths_4f20805d.py')),
        seed=124,difference_step=1e-5,levels=[])
    for step in map(float,args.steps.split(',')):
        s=FreeShell(args.cache,*grid,args.h,angles=phase_angles(step),grid_dir=args.grid_dir)
        rng=np.random.default_rng(124)
        v=rng.normal(size=s.size)
        v/=np.linalg.norm(v)
        x=.3*s.phase_seed(45)+rng.normal(size=s.size)*.001
        eps=result['difference_step']
        _,g=s.energy_gradient(x)
        fp,gp=s.energy_gradient(x+eps*v)
        fm,gm=s.energy_gradient(x-eps*v)
        fd=(fp-fm)/(2*eps)
        fdh=(gp-gm)/(2*eps)
        rec=sampler_audit(s,require=False)
        rec.update(phase_step_deg=step,n_coeff=s.size,
            analytic_energy_gradient_relative=abs(fd-g@v)/max(abs(fd),abs(g@v),1.e-14),
            analytic_hessian_action_relative=float(np.linalg.norm(fdh-s.hessian_action(x)(v))/np.linalg.norm(fdh)),
            min_new_jet_norm=min(s.enrichment_coeff[l][-1] for l in s.enrichment))
        result['levels'].append(rec)
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
