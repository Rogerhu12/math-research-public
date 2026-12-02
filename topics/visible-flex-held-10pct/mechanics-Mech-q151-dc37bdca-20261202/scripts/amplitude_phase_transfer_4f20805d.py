"""Embed saved equilibria into a nested phase snapshot space at identical quadrature."""
import argparse
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from amplitude_paths_4f20805d import PathSolver,provenance
from free_paths_readback_4f20805d import choose_root,verified_rows
from free_shell_4f20805d import FreeShell
from phase_enrichment_4f20805d import phase_angles,sampler_audit
from q151_ritz import L,R


def extra_map(old,new):
    if old.basis.shape!=new.basis.shape or not set(old.angles)<=set(new.angles):
        raise ValueError('phase transfer requires identical spherical coordinates and nested exact snapshots')
    transform=np.zeros((len(new.enrichment),len(old.enrichment)))
    for i,label in enumerate(old.enrichment):
        left=old.enrichment_coeff[label]
        right=new.enrichment_coeff[label]
        raw=np.zeros(len(new.enrichment))
        raw[:len(right)]=right
        transform[:,i]=(raw-transform[:,:i]@left[:-1])/left[-1]
    return transform


def fit_error(left,right):
    diff=right-left
    return float(np.max(abs(diff))),float(np.linalg.norm(diff)/max(1.,np.linalg.norm(left)))


def trial(s,solver,x,angle,target,gradient):
    offset,rows,_,_,_,_,D,_=solver.control(angle,target is not None)
    C=offset[0]+rows[0]@x
    g=D.T@gradient
    if target is None and C<=1e-7:
        g[0]=min(0.,g[0])
    direction=-D@g
    slope=float(gradient@direction)
    curvature=float(direction@s.hessian_action(x)(direction))
    before=s.energy_gradient(x)[0]
    attempt=0.
    if slope<0:
        attempt=-slope/curvature if curvature>0 else 1.
        delta_C=rows[0]@direction
        if target is None and delta_C<0:
            attempt=min(attempt,max(0.,C)/(-delta_C))
    step=attempt
    actual=0.
    while step>1e-12:
        after=s.energy_gradient(x+step*direction)[0]
        if after<before and after<=before+1e-4*step*slope:
            actual=(before-after)/1000
            break
        step*=.5
    else:
        step=0.
    actual_x=x+step*direction
    after_C,after_S=offset+rows@actual_x
    return dict(trial_S_mm=float(after_S),trial_C_mm=float(after_C),
                trial_constraint_residual_mm=float(max(abs(after_S),abs(after_C-target) if target is not None else max(0.,-after_C))),
                trial_frame_residual=float(np.max(abs(s.gauge@actual_x))),
                projected_gradient_inf=float(np.max(abs(g))),projected_gradient_l2=float(np.linalg.norm(g)),
                curvature_along_descent=curvature,trial_step=step,admissible_descent_J=actual)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--path',type=Path,required=True)
    p.add_argument('--checkpoint-dir',type=Path,required=True)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir')
    p.add_argument('--receipt',type=Path)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--to-step',type=float,default=5.)
    p.add_argument('--indices',help='CSV indices in the original receipt')
    p.add_argument('--projected-force',action='store_true')
    p.add_argument('--relax-sections',action='store_true',help='also independently correct selected fixed-C sections with a complete transverse Hessian')
    p.add_argument('--maxiter',type=int,default=800)
    p.add_argument('--save-mapped',type=Path,help='optional NPZ directory for accepted-map states')
    args=p.parse_args()
    doc=json.loads(args.path.read_text())
    if doc.get('kind') not in ('amplitude','cycle') or not doc.get('states'):
        raise ValueError('a saved free amplitude or phase path is required')
    if args.relax_sections and doc['kind']!='amplitude':
        raise ValueError('individual sectional corrections require a fixed-C receipt; reproduce cycles by continuation')
    src=provenance(args.cache,(Path(__file__).name,'amplitude_paths_4f20805d.py','phase_enrichment_4f20805d.py','free_paths_readback_4f20805d.py'))
    original=doc['provenance']
    if original['input_sha256']!=src['input_sha256']:
        raise ValueError('original material geometry differs')
    for f in ('free_shell_4f20805d.py','q151_ritz.py','q151_geometry.py','ritz_tangent.py'):
        if src['script_sha256'][f]!=original['script_sha256'][f]:
            raise ValueError('original affine basis changed: '+f)
    signed=original['settings'].get('phase_snapshot_angles_deg')
    if signed is not None and signed!=doc['raw_angles_deg']:
        raise ValueError('source phase list differs from signed settings')
    if doc.get('checkpoint_signature'):
        values=[original['input_sha256'],original['script_sha256'],original['parameter_sha256'],original['settings'],original['numpy']]
        if hashlib.sha256(json.dumps(values,sort_keys=True).encode()).hexdigest()!=doc['checkpoint_signature']:
            raise ValueError('source checkpoint signature does not match numerical contract')
    root=choose_root(args.checkpoint_dir,args.path,doc)
    entries=verified_rows(args.path,root,doc,json.loads(args.receipt.read_text()) if args.receipt else None)
    indices=list(range(len(entries))) if not args.indices else list(dict.fromkeys(map(int,args.indices.split(','))))
    if not indices or min(indices)<0 or max(indices)>=len(entries):
        raise ValueError('invalid saved path ordinals')
    grid=[doc[n] for n in ('nr','nt','K','M')]
    options=dict(scale=doc['scale'],grid_dir=args.grid_dir)
    old=FreeShell(args.cache,*grid,doc['h_mm'],angles=doc['raw_angles_deg'],**options)
    new=FreeShell(args.cache,*grid,doc['h_mm'],angles=phase_angles(args.to_step),**options)
    if old.size!=doc['n_coeff'] or abs(old.natural_C-doc['C0_mm'])>1e-9:
        raise ValueError('original coefficient dimension or material ring could not be reproduced')
    transform=extra_map(old,new)
    metric_err=float(np.linalg.norm(transform.T@transform-np.eye(transform.shape[1]),ord=2))
    oldcheck=sampler_audit(old,require=False)
    newcheck=sampler_audit(new,require=False)
    allow=oldcheck['passed'] and newcheck['passed'] and metric_err<1e-7
    solver=PathSolver(new,SimpleNamespace(maxiter=args.maxiter,stationarity=doc['stationarity_gate'])) if allow and (args.projected_force or args.relax_sections) else None
    result=dict(schema='q151-nested-phase-space-transfer-v1',source=src,grid=grid,
        source_path=args.path.name,source_path_sha256=hashlib.sha256(args.path.read_bytes()).hexdigest(),
        source_checkpoint_signature=doc.get('checkpoint_signature'),source_provenance=original,
        official_receipt_sha256=hashlib.sha256(args.receipt.read_bytes()).hexdigest() if args.receipt else None,
        old_ncoeff=old.size,new_ncoeff=new.size,old_phase_angles_deg=list(old.angles),
        new_phase_angles_deg=list(new.angles),gram_isometry_error_2=metric_err,
        original_sampler=oldcheck,richer_sampler=newcheck,richer_space_enabled=bool(allow),
        requested_projected_force=args.projected_force,requested_fixed_C_correction=args.relax_sections,
        states=[],scope='Exact embedding of the saved state into a nested fixed affine space. A failed independent sampler disables richer-space corrections; the mapped-state identity remains measurable.')
    uq=np.array([.071,.517,1.901,3.271,5.922])
    charts=[]
    for side in (1,-1):
        for chart,end in (('shoulder',L),('cap',R)):
            q=end*np.array([.013,.227,.613,.911])
            charts.append((old.sample(chart,q,uq,side),new.sample(chart,q,uq,side)))
    args.out.parent.mkdir(parents=True,exist_ok=True)
    if args.save_mapped and allow:
        args.save_mapped.mkdir(parents=True,exist_ok=True)
    for i in indices:
        entry=entries[i]
        row=entry['row']
        with np.load(entry['path'],allow_pickle=False) as z:
            x=z['x']
        mapped=np.r_[x[:old.basis.size],transform@x[old.basis.size:]]
        left=old.basis.apply(x);right=new.basis.apply(mapped)
        maxabs,rel=fit_error(left,right)
        probe=[fit_error(a.basis.apply(x),b.basis.apply(mapped)) for a,b in charts]
        independent_rel=max(v[1] for v in probe)
        oldE=old.energy_gradient(x)[0]/1000
        Et,grad=new.energy_gradient(mapped)
        angle=row['degree']
        offset,rows=new.projected_equator(np.deg2rad(angle))
        C,S=offset+rows@mapped
        mismatch=max(abs(C-row['C_mm']),abs(S-row['S_mm']))
        frame_error=float(np.max(abs(new.gauge@mapped)))
        physical_ok=(frame_error<1e-8 and rel<1e-8 and independent_rel<1e-8 and mismatch<1e-8 and
                     abs(Et/1000-oldE)<max(1e-12,1e-9*abs(oldE)) and
                     abs(oldE-row['total_J'])<max(1e-12,1e-9*abs(oldE)))
        obs=dict(ordinal=i,branch=entry['group'],alpha_deg=angle,source_x_sha256=entry['x_sha256'],
                 source_npz_sha256=entry['npz_sha256'],mapped_x_sha256=hashlib.sha256(mapped.tobytes()).hexdigest(),
                 total_J=Et/1000,original_solver_J=row['total_J'],native_jet_max_abs=maxabs,
                 native_jet_relative=rel,independent_jet_max_abs=max(v[0] for v in probe),
                 independent_jet_relative=independent_rel,control_residual_mm=mismatch,
                 frame_residual=frame_error,original_stationary=row['stationary'],original_negative_modes=row.get('negative_modes'),
                 original_projected_gradient_inf=row['projected_gradient'],
                 mapped_field_identity=bool(physical_ok))
        if physical_ok and solver is not None:
            obs['richer']=trial(new,solver,mapped,angle,row.get('target_mm'),grad)
        corrected=None
        if physical_ok and args.relax_sections and solver is not None:
            corrected,record=solver.solve(mapped,angle,row['target_mm'],True)
            diff=new.basis.apply(corrected-mapped)[0]
            obs['independent_fixed_C_correction']=dict(state=record,
                positional_change_rms_mm=float(np.sqrt(np.sum(new.weights*np.sum(diff*diff,axis=-1))/new.area)),
                corrected_x_sha256=hashlib.sha256(corrected.tobytes()).hexdigest(),
                released_energy_J=Et/1000-record['total_J'])
        if physical_ok and args.save_mapped and allow:
            np.savez_compressed(args.save_mapped/f'state-{i}.npz',x=mapped,source_x_sha256=entry['x_sha256'],
                                original_angles_deg=old.angles,new_angles_deg=new.angles,
                                **({'corrected_x':corrected} if corrected is not None else {}))
        result['states'].append(obs)
    result['all_mapped_fields_verified']=all(q['mapped_field_identity'] for q in result['states'])
    result['status']='valid_richer_transfer' if allow and result['all_mapped_fields_verified'] else 'diagnostic_only'
    tmp=args.out.with_suffix('.tmp')
    tmp.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    tmp.replace(args.out)


if __name__=='__main__':
    main()
