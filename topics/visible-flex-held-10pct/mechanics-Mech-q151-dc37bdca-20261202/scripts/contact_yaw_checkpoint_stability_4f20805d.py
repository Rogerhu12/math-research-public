"""Continue a real strict-yaw checkpoint with the full coupled stability test.

This is a set of individually sourced probes, not continuation from natural A.
An already stationary source state goes directly to the complete Hessian test.
"""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import sys

import numpy as np


FIELDS=('x','d','Q','upper','tilt')


def digest(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def checked_pair(args):
    files=(args.yaw_cycle,args.yaw_states)
    actual=[digest(f) for f in files]
    if args.parent_receipt is not None:
        if not args.receipt_sha256 or digest(args.parent_receipt)!=args.receipt_sha256:
            raise ValueError('parent receipt requires its exact recorded SHA-256')
        doc=json.loads(args.parent_receipt.read_text())
        observed=[]
        for path,sha in zip(files,actual):
            hits=[name for name,e in doc['outputs'].items() if Path(name).name==path.name
                  and e['sha256']==sha and e['bytes']==path.stat().st_size]
            if len(hits)!=1:
                raise ValueError(f'expected one size- and hash-verified archive member for {path.name}')
            observed.append(hits[0])
        provenance=dict(receipt_sha256=args.receipt_sha256,run_id=doc.get('run_id'),
                        case=doc.get('case'),source_commit=doc.get('source_sha'),members=observed)
    else:
        if actual!=[args.yaw_cycle_sha256,args.yaw_states_sha256]:
            raise ValueError('supply both exact parent member SHA-256 values or the hashed parent receipt')
        provenance=dict(checked_against_explicit_member_hashes=True)
    return dict(yaw_cycle_sha256=actual[0],yaw_states_sha256=actual[1],**provenance)


def read_arrays(z,n,N,prefix=''):
    dims=dict(x=(n,),d=(2,),Q=(3,3),upper=(3,),tilt=(2,))
    arrays={k:z[prefix+k].copy() for k in FIELDS}
    if any(arrays[k].shape!=(N,*dims[k]) or not np.isfinite(arrays[k]).all() for k in FIELDS):
        raise ValueError('checkpoint numerical array shape or finiteness differs')
    return [{k:arrays[k][i] for k in FIELDS} for i in range(N)]


def checkpoint(out,meta,final,attempts,vectors):
    n=meta['shell_size']
    dims=dict(x=(n,),d=(2,),Q=(3,3),upper=(3,),tilt=(2,))
    fields={}
    for prefix,states in (('final_',final),('perturb_',attempts)):
        for k in FIELDS:
            fields[prefix+k]=np.asarray([a[k] for a in states]).reshape((-1,*dims[k]))
    tmp=out/'yaw-stability-states.npz.tmp'
    with tmp.open('wb') as f:
        np.savez_compressed(f,metadata=json.dumps(meta,allow_nan=False),**fields,**vectors)
    tmp.replace(out/'yaw-stability-states.npz')
    tmp=out/'yaw-stability.json.tmp'
    tmp.write_text(json.dumps(meta,indent=2,allow_nan=False)+'\n')
    tmp.replace(out/'yaw-stability.json')


def restore(out,meta,chosen):
    path=out/'yaw-stability-states.npz'
    if not path.exists():
        if (out/'yaw-stability.json').exists():
            raise ValueError('partial probe summary lacks numerical restart')
        return [],[],{}
    with np.load(path,allow_pickle=False) as z:
        old=json.loads(z['metadata'].item())
        if old['identity']!=meta['identity'] or old['shell_size']!=meta['shell_size']:
            raise ValueError('different spectrum parent, source, or settings in existing output')
        N=len(old['probes'])
        if [q['parent_record'] for q in old['probes']]!=chosen[:N]:
            raise ValueError('spectrum restart is not the requested record prefix')
        final=read_arrays(z,meta['shell_size'],N,'final_')
        attempts=read_arrays(z,meta['shell_size'],len(old['perturbations']),'perturb_')
        vectors={k:z[k].copy() for k in z.files if k.startswith('mode_')}
    meta['probes'],meta['perturbations']=old['probes'],old['perturbations']
    return final,attempts,vectors


def replay(problem,source,row):
    start,actual=problem.evaluate(problem.z0,True)
    expected=problem.sh.jets(source['x'])[0]@source['Q'].T+source['upper']-source['Q']@problem.fr.center
    observed=problem.sh.jets(actual['x'])[0]@actual['Q'].T+actual['upper']-actual['Q']@problem.fr.center
    delta=observed-expected
    w=problem.sh.weights/problem.sh.area
    errors=dict(coefficient_inf_native=float(np.max(abs(actual['x']-source['x']))),
                lab_material_rms_mm=float(np.sqrt(np.einsum('ru,ruc,ruc->',w,delta,delta))),
                lab_rotation_frobenius=float(np.linalg.norm(actual['Q']-source['Q'])),
                upper_centroid_mm=float(np.linalg.norm(actual['upper']-source['upper'])),
                finger_travel_mm=float(np.linalg.norm(actual['d']-source['d'])))
    energies={key:float(start[key]-row[key]) for key in
              ('total_potential_J','membrane_J','bending_J','contact_J','finger_J')}
    if (errors['coefficient_inf_native']>2.e-9*max(1.,float(np.max(abs(source['x']))))
        or errors['lab_material_rms_mm']>2.e-8 or errors['lab_rotation_frobenius']>2.e-10
        or errors['upper_centroid_mm']>1.e-9 or errors['finger_travel_mm']>1.e-10
        or max(abs(v) for v in energies.values())>max(5.e-10,5.e-9*abs(row['total_potential_J']))):
        raise ValueError(f'physical replay of stored strict state failed: {errors}, {energies}')
    return dict(errors=errors,energy_errors_J=energies,initial_total_J=start['total_potential_J'],
                recalculated_gradient_inf_scaled=start['grad_inf_scaled'],
                stored_gradient_inf_scaled=row['grad_inf_scaled'],passed=True)


def probe(problem,parent_row,source,i,meta,attempts,vectors):
    args=problem.opt
    initial=replay(problem,source,parent_row)
    z=problem.z0.copy()
    E,G=problem.evaluate(z)
    relaxed_before=False
    pre_iterations=0
    pre_message=None
    if np.max(abs(G))>args.gtol:
        result,pre_iterations=problem.descend(z)
        z=result.x.copy()
        E,G=problem.evaluate(z)
        pre_message=str(result.message)
        relaxed_before=True
    history=[]
    for k in range(args.escape_rounds+1):
        spec,v=problem.least(z)
        stage=dict(round=k,total_J=float(E/1000),gradient_inf_scaled=float(np.max(abs(G))),spectrum=spec,
                   stationarity_pass=bool(np.max(abs(G))<=args.gtol))
        history.append(stage)
        if v is not None:
            vname=f'mode_{i}_{k}'
            vectors[vname]=v.copy()
            stage['eigenvector_npz_key']=vname
            n,nf=problem.n,2 if problem.soft else 0
            stage['scaled_coordinate_fractions']={name:float(block@block) for name,block in
                (('internal',v[:n]),('finger',v[n:n+nf]),('translation',v[n+nf:n+nf+3]),
                 ('tilt_or_rotation',v[n+nf+3:]))}
        if not spec.get('negative_resolved',False) or k==args.escape_rounds:
            break
        branches=[]
        for sign in (-1.,1.):
            before=z+sign*args.escape_length*v
            startE=problem.evaluate(before)[0]
            branch,nit=problem.descend(before)
            rr,ss=problem.evaluate(branch.x,True)
            pos=len(attempts)
            attempts.append(ss)
            meta['perturbations'].append(dict(parent_record=i,round=k,sign=sign,source_mode=vname,
                    perturbation_scaled_length=args.escape_length,seed_total_J=float(startE/1000),
                    iterations=nit,optimizer_message=str(branch.message),endpoint=rr))
            branches.append((float(rr['total_potential_J']*1000),pos,branch.x.copy()))
        stage['perturbation_archive_indices']=[entry[1] for entry in branches]
        best=min(branches,key=lambda entry:entry[0])
        if best[0]>=E-1.e-10:
            stage['selected_perturbation_index']=None
            break
        stage['selected_perturbation_index']=best[1]
        z=best[2]
        E,G=problem.evaluate(z)
    final,state=problem.evaluate(z,True)
    checks=problem.directional_check(z) if args.gradient_check else []
    final_ok=final['grad_inf_scaled']<=args.gtol
    stable=bool(final_ok and history[-1]['spectrum'].get('nonnegative_within_resolution',False))
    return dict(parent_record=i,parent_task=parent_row['task'],parent_stationary=parent_row['stationary'],
                true_seed_replay=initial,relaxed_before_spectrum=relaxed_before,
                pre_spectrum_iterations=pre_iterations,pre_spectrum_optimizer=pre_message,
                spectrum_history=history,final_stationary=bool(final_ok),final_native_no_resolved_negative=stable,
                final_gradient_checks=checks,final=final),state


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--yaw-cycle',type=Path,required=True)
    p.add_argument('--yaw-states',type=Path,required=True)
    p.add_argument('--yaw-cycle-sha256')
    p.add_argument('--yaw-states-sha256')
    p.add_argument('--parent-receipt',type=Path)
    p.add_argument('--receipt-sha256')
    p.add_argument('--producer-cycle',type=Path,required=True)
    p.add_argument('--frozen-free-shell',type=Path)
    p.add_argument('--source-dir',type=Path,help='exact production scripts directory; default adjacent checked files')
    p.add_argument('--cache',required=True)
    p.add_argument('--grid-dir')
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--records',default='0')
    p.add_argument('--gtol',type=float,default=2.e-5)
    p.add_argument('--maxiter',type=int,default=1500)
    p.add_argument('--restarts',type=int,default=2)
    p.add_argument('--hessian-step',type=float,default=2.e-5)
    p.add_argument('--eigen-maxiter',type=int,default=500)
    p.add_argument('--escape-length',type=float,default=.3)
    p.add_argument('--escape-rounds',type=int,default=3)
    p.add_argument('--gradient-check',action='store_true')
    a=p.parse_args()
    if min(a.gtol,a.maxiter,a.hessian_step,a.eigen_maxiter,a.escape_length)<=0 or min(a.restarts,a.escape_rounds)<0:
        p.error('invalid stationarity, iteration or perturbation parameter')
    if a.out.resolve() in (a.yaw_cycle.resolve().parent,a.yaw_states.resolve().parent):
        p.error('use a separate output directory for the checkpoint probes')
    provenance=checked_pair(a)
    parent=json.loads(a.yaw_cycle.read_text())
    if parent.get('version')!=1:
        raise ValueError('unsupported strict-yaw checkpoint version')
    expected=parent['identity']
    if digest(a.producer_cycle)!=expected['cycle_sha256']:
        raise ValueError('original physical input cycle hash differs from the strict parent')
    native=json.loads(a.producer_cycle.read_text())
    source_dir=(a.source_dir or Path(__file__).resolve().parent).resolve()
    sources={name:digest(source_dir/name) for name in expected['solver_sources_sha256']}
    if sources!=expected['solver_sources_sha256']:
        raise ValueError('production solver source differs: pass the original checked-out scripts directory')
    sys.path.insert(0,str(source_dir))
    from contact_yaw_relax_4f20805d import Contact, Equilibrium, Frames, Isometry, model_class, phase_angles
    Shell,model=model_class(native,source_dir,a.frozen_free_shell)
    if model!=expected['shell_sources_sha256']:
        raise ValueError('native shell/geometry source differs from strict parent')
    par=parent['parameters']
    for key in ('nr','nt','K','M','h','gap','end','finger_stiffness','radius'):
        if par[key]!=native['parameters'][key]:
            raise ValueError('original physical model mismatch: '+key)
    a.lever_mm=expected['settings']['lever_mm']
    sh=Shell(a.cache,par['nr'],par['nt'],par['K'],par['M'],par['h'],
             angles=phase_angles(par.get('family_step_deg',15.)),grid_dir=a.grid_dir)
    if (sh.size!=parent['shell_size'] or ('raw_angles_deg' in native and
            list(sh.angles)!=native['raw_angles_deg'])):
        raise ValueError('native shell coefficient count or phase-enrichment list mismatch')
    cp=Contact(sh,par['contact_radial'],par['contact_angular'],par['radius'])
    if not np.allclose(cp.rest_centers,native['rest_centers_mm'],rtol=0,atol=1.e-10):
        raise ValueError('physical finger centers mismatch')
    frames=Frames(sh,par['end']=='sync')
    iso=Isometry(sh)
    records=parent['records']
    with np.load(a.yaw_states,allow_pickle=False) as z:
        if json.loads(z['metadata'].item())!=parent:
            raise ValueError('strict cycle and coefficient archive metadata differ')
        saved=read_arrays(z,sh.size,len(records))
    chosen=(list(range(len(records))) if a.records=='all' else list(map(int,a.records.split(','))))
    if not chosen or len(set(chosen))!=len(chosen) or min(chosen)<0 or max(chosen)>=len(records):
        p.error('expected distinct in-range parent record indices')
    settings={k:getattr(a,k) for k in ('gtol','maxiter','restarts','hessian_step','eigen_maxiter',
                                        'escape_length','escape_rounds','gradient_check','lever_mm')}
    identity=dict(parent=provenance,production_sources_sha256=sources,shell_sources_sha256=model,
                  program_sha256=digest(Path(__file__)),selected_records=chosen,settings=settings)
    meta=dict(version=1,identity=identity,physical_parameters=par,shell_size=sh.size,
              scope='independent full-coupled stability probes and optional descent from exact strict parent records',
              source_parent_mode=expected['settings']['mode'],probes=[],perturbations=[])
    a.out.mkdir(parents=True,exist_ok=True)
    fd=os.open(a.out,os.O_RDONLY)
    try:
        fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        final,attempts,vectors=restore(a.out,meta,chosen)
        for i in chosen[len(final):]:
            task=records[i]['task']
            problem=Equilibrium(frames,cp,iso,par,a,saved[i],np.deg2rad(task['angle_deg']),task['hand'])
            summary,state=probe(problem,records[i],saved[i],i,meta,attempts,vectors)
            meta['probes'].append(summary)
            final.append(state)
            checkpoint(a.out,meta,final,attempts,vectors)
            print(i,summary['final']['total_potential_J'],summary['final']['grad_inf_scaled'],
                  summary['final_native_no_resolved_negative'],flush=True)
        meta['all_requested_probes_processed']=True
        checkpoint(a.out,meta,final,attempts,vectors)
    finally:
        os.close(fd)


if __name__=='__main__':
    main()
