"""Resume the two shoulder-only fields using the signed 4,173-coordinate source metric."""
from copy import copy
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import os
import time
import json
import shutil

import amplitude_archived_canonical_material_frame_4f20805d as binding
import amplitude_measured_local_peak_relaxation_4f20805d as measured

radial, require = measured.radial, measured.require


def install_grid(a, envelope, tmp):
    original=envelope['initial_producer']
    run,attempt,case,_,_=original.split('/')
    mf=measured.signed(a.base,'results/runs/'+run+'/extension-'+attempt+'-'+case+'/run.json',envelope['manifest_sha256'])
    failed=envelope['stopped_recovery']
    run2,at2,case2,_,_=failed['producer'].split('/')
    stopped_dir=a.base/'results'/'runs'/run2/('extension-'+at2+'-'+case2)
    previous=measured.signed(stopped_dir,'run.json',failed['manifest_sha256'])
    stopped=measured.signed(stopped_dir,'output/incomplete.json',previous['outputs']['incomplete.json']['sha256'])
    require(previous['source_sha']==failed['source_sha'] and previous['solver_step']=='failure'
            and stopped['reason']=='Unknown complete physical source metric', 'Different previous stop')
    native=envelope['native_grid']
    name=native['member']
    require(mf['source_sha']==envelope['source_commit'] and mf['outputs'][name]==native['metadata'],
            'Archived physical grid does not belong to the original 4173 calculation')
    root,proof=measured.original.spectra.fetch_members(a,original,[name],tmp)
    path=root/name
    require(proof['receipt_sha256']==envelope['manifest_sha256'] and
            radial.sha(path)==native['metadata']['sha256'],'Archived physical grid changed')
    a.grid_dir=a.grid_dir/'actual_4173_native'
    a.grid_dir.mkdir(exist_ok=True)
    target=a.grid_dir/Path(name).name
    shutil.copyfile(path,target)
    require(radial.sha(target)==native['metadata']['sha256'],'Grid installation failed')


def validate_metric(a,bank,model,matrices,actual_layout,envelope,identity):
    """Replay three physical directions for each signed constitutive matrix without forming a Hessian."""
    parent_id=envelope['metric_identity']
    receipt=a.out/'reference_transport.json'
    contract=measured.nested.signature(dict(original=parent_id,target=identity,rule=bank.rule.meta,
        physical_layout=actual_layout,components=envelope['unit_components_sha256']))
    if receipt.exists():
        done=json.loads(receipt.read_bytes())
        if done['contract']==contract and done['blocks']==328 and max(done['errors'].values())<=2e-8:
            return done
    n=model.size
    j=np.arange(1,n+1)
    probes=np.column_stack([np.sin(.63*j),np.cos(.417*j),np.sin(.731*j)*np.cos(.153*j)])
    probes/=np.linalg.norm(probes,axis=0)
    prefix=a.out/'reference_transport'/contract
    prefix.mkdir(exist_ok=True,parents=True)
    pointer=prefix/'cursor.json'
    zero=np.zeros(n)
    keys=('membrane','bending')
    parts=((measured.border.E/(2*(1-measured.border.NU**2)),0.),
           (0.,measured.border.E/(24*(1-measured.border.NU**2))))
    current=np.zeros((2,n,3))
    first=0
    if pointer.exists():
        row=json.loads(pointer.read_bytes())
        f=prefix/row['file']
        first=row['blocks']
        require(row['contract']==contract and 0<first<=328 and radial.sha(f)==row['sha256'],
                'Different natural-action checkpoint')
        with np.load(f,allow_pickle=False) as z:
            require(z['actions'].shape==current.shape and np.isfinite(z['actions']).all(),'Incomplete stored actions')
            current[:]=z['actions']
    source=radial.SplitQuadrature(model,measured.border.RemainingRule(bank.rule,first),False) if first else bank
    complete=first
    if first<328:
        for b,_,_ in source.blocks():
            complete+=1
            for k,(cm,cb) in enumerate(parts):
                unit=copy(b)
                unit.Cm,unit.Cb=cm,cb
                op=unit.hessian_action(zero)
                for i in range(3):
                    current[k,:,i]+=op(probes[:,i])
            if complete%16==0 or complete==328 or time.monotonic()>=a.deadline:
                path=prefix/f'actions-{complete}.npz'
                measured.border.sweeps.write_npz(path,actions=current)
                measured.write(pointer,dict(contract=contract,blocks=complete,file=path.name,sha256=radial.sha(path)))
                if first and complete!=first:
                    (prefix/f'actions-{first}.npz').unlink(missing_ok=True)
                first=complete
                if complete<328 and time.monotonic()>=a.deadline:
                    raise TimeoutError('Saved the physical natural-action prefix')
    require(complete==328,'Wrong number of source action blocks')
    errors={}
    for k,key in enumerate(keys):
        direct=matrices[key]@probes
        for i in range(3):
            errors[key+'-'+str(i)]=float(np.linalg.norm(direct[:,i]-current[k,:,i])/max(1.,np.linalg.norm(current[k,:,i])))
    result=dict(contract=contract,blocks=complete,exact_archived_identity=parent_id,actual_identity=identity,
        original_components_sha256=envelope['unit_components_sha256'],errors=errors,
        probe_sha256=radial.digest(probes),raw_native_exact=True,new_natural_matrix_integrations=0)
    measured.write(receipt,result)
    require(max(errors.values())<=2e-8,'Archived natural actions disagree with current physical coordinates')
    return result


def reference_at_layout(args,bank,model,cm,cb,identity,envelope,tmp):
    original=envelope['metric_identity']
    require(model.size==4173 and cb is not None,'Wrong full shoulder matrix or dimensions')
    actual=measured.paths.sweeps.bank.layout(model)
    raw={k:v['sha256'] for k,v in actual['native_grid'].items()}
    require(raw==envelope['native_grid']['raw13'],'Installed native grid differs from the signed generator')
    expected=envelope['unit_components_sha256']
    # The original signed metric stays available from its own archive even after a later resume changes layout.
    olddir=args.out/'reference_matrices'/original
    if not (olddir/'index.json').exists():
        src=envelope['initial_producer']
        run,attempt,case,_,_=src.split('/')
        mf=measured.signed(args.base,'results/runs/'+run+'/extension-'+attempt+'-'+case+'/run.json',envelope['manifest_sha256'])
        names=[n for n in mf['outputs'] if n.startswith('reference_matrices/'+original+'/')]
        root,_=measured.original.spectra.fetch_members(args,src,names,tmp)
        shutil.copytree(root/'reference_matrices'/original,olddir,dirs_exist_ok=True)
    saved=measured.border.sweeps.take_metric(args.out,original,model.size)
    require(saved is not None and saved[1]['component_sha256']==expected and saved[1]['source_blocks']==328 and
            saved[1]['source_rule']==bank.rule.meta and
            all(radial.digest(v)==expected[k] for k,v in saved[0].items()) and
            saved[1]['exact_old_matrix_sha256']=={'membrane':radial.digest(cm),'bending':radial.digest(cb)},
            'Changed original natural matrix or physical G3 rule')
    measured.write(args.out/'native_metric_identity.json',dict(archived=original,actual=identity,
        identical=(identity==original),native_13_sha256=raw,source=envelope['initial_producer']))
    if identity==original:
        return saved
    key=envelope['accepted_full_case']
    path=args.out/'points'/key
    solved=json.loads((path/'result.json').read_bytes())
    field=solved['actual_field']
    progress=json.loads((path/'progress.json').read_bytes())
    require(field==progress['field'] and radial.sha(path/'result.json')==
            envelope['registered_members']['points/'+key+'/result.json'],'Archived full field changed')
    x=measured.nested.checked_x(args.out/field['member'],field['x_sha256'],progress['contract'])
    measured.paths.corrector.verify_witness(SimpleNamespace(out=args.out),progress,model,solved['control'],x)
    transport=validate_metric(args,bank,model,saved[0],actual,envelope,identity)
    # Register identical numeric matrix payloads with an explicit new coordinate-layout index.
    target=olddir.parent/identity
    target.mkdir(exist_ok=True)
    index=json.loads((olddir/'index.json').read_bytes())
    for parts in index['matrices'].values():
        for part in parts['upper_parts']:
            f=target/part['file']
            if not f.exists(): os.link(olddir/part['file'],f)
            require(radial.sha(f)==part['sha256'],'Changed transported natural block')
    audit={**saved[1],'physical_action_replay':transport,'registered_full_field_witness':progress['resume_six_jet_relative']}
    index.update(identity=identity,audit=audit)
    measured.write(target/'index.json',index)
    # The original source remains immutable in the signed parent artifact. Keep one
    # set of payloads in the new output after the new index and each file were checked.
    shutil.rmtree(olddir)
    return saved[0],audit


def resume_fields(a, envelope, tmp):
    install_grid(a,envelope,tmp)
    plan_path, original_hash = envelope['physical_plan']
    plan = measured.signed(a.base, plan_path, original_hash)
    require(radial.sha(Path(__file__)) == envelope['resume_program_sha256'] and
            radial.sha(Path(measured.__file__)) == envelope['physical_program_sha256'],
            'Changed shoulder recovery or core physics')
    new_plan_hash = a.plan_sha
    source = envelope['initial_producer']
    a.resume = a.resume or source
    a.plan_sha = original_hash

    def restore(args, contract, directory):
        run, attempt, case, _, _ = args.resume.split('/')
        file = args.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
        mf = json.loads(file.read_bytes())
        original = args.resume == source
        expected = envelope['physical_program_sha256'] if original else envelope['resume_program_sha256']
        prior_args = mf['job']['args']
        require(mf['script_sha256'] == expected and str(mf['run_id']) == run and mf['case'] == case and
                prior_args[prior_args.index('--plan-sha')+1] == (original_hash if original else new_plan_hash),
                'Wrong previous execution or section bank')
        if original:
            require(radial.sha(file) == envelope['manifest_sha256'] and mf['solver_step'] == 'failure' and
                    mf['source_sha'] == envelope['source_commit'] and
                    all(mf['outputs'][k]['sha256'] == v for k,v in envelope['registered_members'].items()),
                    'Different material, initial stop or accepted full-amplitude state')
        outputs = mf['outputs']
        selected = {n for n in outputs if n in ('source.json','physical_metric.json','summary.json',
                      'shoulder_only_reference.json') or n.startswith('reference_matrices/') or
                      n.startswith('shoulder_preconditioners/') or n in ('reference_transport.json','native_metric_identity.json') or
                      n.endswith(('/progress.json','/cursor.json','/result.json','/first_block_validation.json',
                                  '/corrector_resume_cache.json','/corrector_resume_cache.npz'))}
        # Only these source caches enter the resumed numerical work; the legacy 4,173 native
        # preconditioner was for the completed field and is never passed to a 4,107 model.
        root, _ = measured.original.spectra.fetch_members(args,args.resume,sorted(selected),directory)
        require(json.loads((root/'source.json').read_bytes())['contract'] == contract,
                'Physical source signature differs from the accepted 4,173-coordinate reference')
        related = set()
        for name in selected:
            if name.endswith('/progress.json'):
                pr = json.loads((root/name).read_bytes())
                related.update((pr['field']['member'],pr['sample_witness']['file']))
            if name.endswith('/cursor.json'):
                cursor = json.loads((root/name).read_bytes())
                related.add(str(Path(name).parent/cursor['file']))
        if related:
            measured.original.spectra.fetch_members(args,args.resume,sorted(related),directory)
        for name in selected | related:
            dest = args.out/name
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(root/name,dest)

    def reference(args, bank, model, cm, cb, identity):
        return reference_at_layout(args,bank,model,cm,cb,identity,envelope,tmp)

    def preconditioner(args, model, physics):
        scoped = copy(args)
        scoped.out = args.out/'shoulder_preconditioners'/physics
        require(model.size == 4107 and model.h in (.2,.8),'Unexpected active shoulder-only model')
        return measured.native_preconditioner(scoped,model,physics)

    correct = binding.bind(measured.correct_fields,native_preconditioner=preconditioner)

    def fields(args, model, rules, nold, components, items, bank, sig, ident, solver, states, final, count):
        if model.size == 4173:
            name = envelope['accepted_full_case']
            require(set(items) == {name},'Changed completed full-case roster')
            old = json.loads((args.out/'summary.json').read_bytes())
            label = old['final'][name]
            doc_file = args.out/label['result']
            doc = json.loads(doc_file.read_bytes())
            require(old['contract'] == sig and label['sha256'] == radial.sha(doc_file) ==
                    envelope['registered_members'][label['result']] and label['source_stationarity'] and
                    all(doc['complete_and_retained_stationarity'].values()) and
                    doc['parent_point_sha256'] == items[name]['point'] and doc['actual_field'] == label['field'] and
                    radial.sha(args.out/label['field']['member']) == label['field']['npz_sha256'],
                    'Incorrect retained completed full-amplitude field')
            states[name] = old['G3_states'][name]
            final[name] = label
            return
        require(model.size == 4107 and set(items) == set(envelope['remaining_labels']),
                'Wrong unknown shoulder-only fields')
        correct(args,model,rules,nold,components,items,bank,sig,ident,solver,states,final,count)

    def bank(model, rule, cache):
        # The completed full field and its full source reference need no second geometry sweep.
        return measured.radial.SplitQuadrature(model,rule,cache and model.size != 4173)

    binding.bind(measured.run,restore=restore,radial=binding.proxy(radial,SplitQuadrature=bank),
                 border=binding.proxy(measured.border,enlarged=reference),correct_fields=fields)(a,plan,tmp)


if __name__ == '__main__':
    binding.bind(measured.main,run=resume_fields)()
