"""Resume the actual W1 field using its archived source matrix and full-dimensional congruence refinement."""
import json
from pathlib import Path
import shutil
import tempfile
import traceback
from types import FunctionType,SimpleNamespace

import amplitude_H010_W1_exact_native_environment_4f20805d as environment

def bound(function,**patch):
    return FunctionType(function.__code__,dict(function.__globals__,**patch),function.__name__,function.__defaults__,function.__closure__)

def take(a,p,prior,tmp,shell,rule,sig):
    import numpy as np
    from fold_source_checkpoint_4f20805d import atomic_json, reference_probes
    from amplitude_H010_registered_local_source_basis_4f20805d import checkpoints,radial,require
    import amplitude_nested_spectrum_4f20805d as fetch
    st=prior['source'];ref=prior['reference']
    run,attempt,case,_,_=st['producer'].split('/')
    manifest=environment.signed(a.base,'results/runs/'+run+'/extension-'+attempt+'-'+case+'/run.json',st['manifest_sha256'])
    require(manifest['source_sha']==st['source_commit'] and manifest['script_sha256']==st['script_sha256'] and
            manifest['solver_step']==st['solver_step']=='failure','Different earlier stopped W1 computation')
    prefix='reference_matrices/'+ref['identity']+'/'
    names=[n for n in manifest['outputs'] if n.startswith(prefix)]
    folder,proof=fetch.fetch_members(a,st['producer'],names+['identity.json','W1_physical_failure.json'],tmp)
    require(proof['members']['identity.json']==p['prior_identity_sha256'] and proof['receipt_sha256']==st['manifest_sha256'] and
            proof['members'][prefix+'index.json']==ref['index_sha256'] and len(names)==ref['shards']+1,
            'Different measured W1 natural index')
    orig=json.loads((folder/'identity.json').read_bytes())
    current=json.loads((a.out/'identity.json').read_bytes())
    require(orig['contract']==ref['identity'] and current['contract']==sig and orig['source']==current['source'] and
            orig['source_rules']==current['source_rules'] and orig['source_phase']==current['source_phase'] and
            rule.meta==orig['source_rules'][0],'Different registered material coordinates, source rules or active carrier')
    fields=('retained_dof','new_dof','added_cubic_dof','original_ring_q','source_span_indices','positive_knots',
            'additional_carriers','signed_x_sha256','zero_embedded_x_sha256','retained_indices_sha256','same_trial_phase_labels_and_masks')
    require(all(orig['actual_transfer'][k]==current['actual_transfer'][k] for k in fields),
            'Different retained physical field or added basis')
    stopped=json.loads((folder/'W1_physical_failure.json').read_bytes())
    require(stopped['reason']==prior['failure']['reason'] and stopped['exception']=='ValueError','Different earlier physical stop')
    mats,audit=checkpoints.take_metric(folder,ref['identity'],shell.size)
    H=mats['direct']
    require(shell.size==ref['dimension']==2937 and len(mats)==1 and ref['G3_blocks']==audit['blocks']==654 and
            ref['sha256']==radial.digest(H)==audit['physical_matrix_sha256'] and np.array_equal(H,H.T) and
            audit['source']==rule.meta and audit['maximum_HVP_relative']<=2e-8,'Wrong physical matrix, symmetry or original checks')
    test=a.out/'restored_W1_reference.json'
    probes=reference_probes(shell.size)
    if test.is_file():
        verification=json.loads(test.read_bytes())
        require(verification['contract']==sig and verification['field_transfer']==current['actual_transfer']['zero_embedded_x_sha256']
                and verification['matrix_sha256']==ref['sha256'] and max(verification['source_action_relative'])<=2e-8,
                'Different earlier source-action check')
    else:
        z=np.zeros(shell.size)
        op=np.zeros_like(probes)
        for block,_,_ in radial.SplitQuadrature(shell,rule,False).blocks():
            action=block.hessian_action(z)
            for i,v in enumerate(probes.T):op[:,i]+=action(v)
        err=np.linalg.norm(H@probes-op,axis=0)/np.maximum(1.,np.linalg.norm(op,axis=0))
        require(np.isfinite(err).all() and np.max(err)<=2e-8,'Recovered matrix failed the three physical source actions')
        verification=dict(contract=sig,field_transfer=current['actual_transfer']['zero_embedded_x_sha256'],
            source_state_producer=st['producer'],matrix_sha256=ref['sha256'],matrix_index_sha256=ref['index_sha256'],
            source_action_relative=err.tolist(),new_source_H_assemblies=0,checked_complete_G3_blocks=ref['G3_blocks'])
        atomic_json(test,verification)
    return H,dict(audit,reused_immutable_physical_W1=True,restored_reference=verification)

def compute(a,p):
    import amplitude_H010_actual_K57_free_local_meridian_4f20805d as original
    import amplitude_H010_W1_full_rank_whitening_4f20805d as wide
    previous=environment.signed(a.base,p['prior_environment_request'],p['prior_environment_request_sha256'])
    assertion=environment.signed(a.base,p['physical_failure_receipt'],p['physical_failure_receipt_sha256'])
    original_plan=environment.signed(a.base,previous['original_plan'],previous['original_plan_sha256'])
    if not all(environment.digest(a.base/k)==v for k,v in p['sources'].items()):
        raise ValueError('Different original physical code, recovery or congruence solver')
    accepted=json.loads((a.out/'native_material_environment.json').read_bytes())
    if not accepted['matched'] or accepted['request_sha256']!=a.plan_sha:
        raise ValueError('The original four native material arrays were not recovered')
    a.deadline=a.absolute_deadline
    physical_resume=bound(original.resume,__file__=__file__)
    def restore(args,tmp,sig):
        physical_resume(args,tmp,sig)
        if not args.resume:return
        import amplitude_nested_spectrum_4f20805d as fetch
        run,attempt,case,_,_=args.resume.split('/')
        m=json.loads((a.base/f'results/runs/{run}/extension-{attempt}-{case}/run.json').read_bytes())
        files=[n for n in ('restored_W1_reference.json','full_metric_whitening.json','whitening_progress.json') if n in m['outputs']]
        root,_=fetch.fetch_members(a,args.resume,files,tmp)
        if 'whitening_progress.json' in files:
            receipt=json.loads((root/'whitening_progress.json').read_bytes())
            extra=receipt['file']
            if receipt['contract']!=sig or not extra.startswith('W1_whitening_') or Path(extra).name!=extra:
                raise ValueError('Different full-dimensional whitening checkpoint')
            fetch.fetch_members(a,args.resume,[extra],tmp)
            files.append(extra)
        for n in files:shutil.copyfile(root/n,a.out/n)
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as td:
            tmp=Path(td)
            ctx={}
            def read(args,shell,rule,sig):
                ctx.update(contract=sig,sha256=assertion['reference']['sha256'])
                return take(args,p,assertion,tmp,shell,rule,sig)
            def whiten(shell,H,oldsolver):
                return wide.refine(shell,H,oldsolver,a,ctx)
            enriched=SimpleNamespace(**dict(vars(original.enriched),metric=read,install_metric=whiten))
            bound(original.run,__file__=__file__,enriched=enriched,resume=restore)(a,original_plan,tmp)
    except TimeoutError as exc:
        environment.persist(a.out/'incomplete.json',dict(status='resumable_budget',reason=str(exc)))
    except Exception as exc:
        environment.persist(a.out/'W1_physical_failure.json',dict(status='failed',reason=str(exc),exception=type(exc).__name__,
              frames=[dict(file=Path(x.filename).name,line=x.lineno,function=x.name) for x in traceback.extract_tb(exc.__traceback__)[-12:]]))
        raise

if __name__=='__main__':
    bound(environment.main,__file__=__file__,launch=bound(environment.launch,__file__=__file__),compute=compute)()
