"""Audit phase-family representation before changing the production trial space."""
import argparse
import gc
import json
from pathlib import Path
import numpy as np
from scipy.linalg import null_space
from amplitude_paths_4f20805d import provenance
from free_shell_4f20805d import FreeShell


def physical(s,y):
    _,_,e,k=s.forms_at(y)
    return np.array([s.s.invariant(e,s.Cm)[0].sum(),s.s.invariant(k,s.Cb)[0].sum()])/1000


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir')
    p.add_argument('--grid',default='8,48,5,5')
    p.add_argument('--steps',default='15,5,2.5')
    p.add_argument('--h',type=float,default=.2)
    p.add_argument('--angles',default='0,2.5,5,7.5,10,12.5,15,27.5,30,37.5,45')
    p.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    nr,nt,K,M=map(int,args.grid.split(','))
    source=provenance(args.cache,(Path(__file__).name,'amplitude_paths_4f20805d.py'))
    result=dict(schema='q151-phase-space-representation-v1',h_mm=args.h,
                grid=[nr,nt,K,M],levels=[],source=source,
                scope='Constrained linear least squares of exact jets in the entire existing trial space. These are representation diagnostics, not equilibria or contact torque convergence.')
    for step in map(float,args.steps.split(',')):
        if abs(180/step-round(180/step))>1e-10:
            raise ValueError('phase spacing must evenly divide the 180-degree material period')
        s=FreeShell(args.cache,nr,nt,K,M,args.h,angles=np.arange(step,180.,step),grid_dir=args.grid_dir)
        weight=np.sqrt(s.weights/s.area)[None,:,:,None]
        def flat(field):
            return (field*weight).ravel()
        design=np.empty((s.grid.y0.size,s.size))
        for i in range(s.size):
            ei=np.zeros(s.size)
            ei[i]=1
            design[:,i]=flat(s.basis.apply(ei))
        constraints=np.vstack((s.gauge,s.observables))
        lens=np.linalg.norm(constraints,axis=1)
        J=constraints/lens[:,None]
        correction=np.linalg.pinv(J)
        N=null_space(J)
        Z=design@N
        U,singular,V=np.linalg.svd(Z,full_matrices=False)
        significant=singular>1e-12*singular[0]
        pinv=(V[significant,:].T/singular[significant])@U[:,significant].T
        del Z,U,V
        lev=dict(phase_step_deg=step,coefficient_count=s.size,exact_enrichment_rank=len(s.enrichment),
                 section_singular_min=float(singular[-1]),section_singular_max=float(singular[0]),
                 omitted_tiny_jet_metric_modes=int(np.sum(~significant)),samples=[])
        def weighted_error(dx,y):
            err=s.basis.apply(dx)-y
            rms=np.sqrt(np.sum(s.weights*np.sum(err[0]**2,axis=-1))/s.area)
            return float(rms),float(np.linalg.norm(flat(err)))
        for a in map(float,args.angles.split(',')):
            rad=np.deg2rad(a)
            y,dy=s.grid.phase(rad)
            field=y-s.grid.y0
            vec=flat(field)
            harmonic=np.array([s.natural_C*np.cos(2*rad),s.natural_C*np.sin(2*rad)])
            rhs=np.r_[np.zeros(6),harmonic-s.natural_observables]/lens
            x0=correction@rhs
            coeff=x0+N@(pinv@(vec-design@x0))
            energy=physical(s,y)
            projected=physical(s,s.jets(coeff))
            rms,jerr=weighted_error(coeff,field)
            seedrms,seedj=weighted_error(s.phase_seed(a),field)
            dtarget=np.r_[np.zeros(6),2*s.natural_C*np.array([-np.sin(2*rad),np.cos(2*rad)])]/lens
            c0=correction@dtarget
            tangent=c0+N@(pinv@(flat(dy)-design@c0))
            drms,dj=weighted_error(tangent,dy)
            lev['samples'].append(dict(angle_deg=a,registered_C_error_mm=float(np.linalg.norm(s.natural_observables+s.observables@coeff-harmonic)),
                best_position_rms_mm=rms,best_weighted_sixjet_rms=jerr,
                best_tangent_position_rms_mm_per_rad=drms,best_tangent_weighted_sixjet_rms_per_rad=dj,
                interpolated_seed_position_rms_mm=seedrms,interpolated_seed_weighted_sixjet_rms=seedj,
                exact_membrane_J=energy[0],exact_bending_J=energy[1],
                fitted_membrane_J=projected[0],fitted_bending_J=projected[1],
                fitted_minus_exact_energy_J=float((projected-energy).sum())))
        result['levels'].append(lev)
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
        del s,design,pinv
        gc.collect()


if __name__=='__main__':
    main()
