"""Correct five measured half-amplitude fields in their common material-displacement space."""
import amplitude_half_field_signed_grid_4f20805d as bootstrap
if __name__=='__main__':
    import py_compile
    from pathlib import Path as _SourcePath
    for _source in ('amplitude_joint_material_half_space_4f20805d.py','amplitude_joint_material_half_metric_4f20805d.py',
                    'amplitude_joint_material_half_read_4f20805d.py',_SourcePath(__file__).name):
        py_compile.compile(str(_SourcePath(__file__).with_name(_source)),doraise=True)
    bootstrap.install(__file__)

import argparse
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace
import numpy as np

import amplitude_H060_half_fields_joint_material_work_4f20805d as survey
import amplitude_joint_material_half_space_4f20805d as union
import amplitude_joint_material_half_metric_4f20805d as metric
from amplitude_joint_material_half_read_4f20805d import CheckedRule
import amplitude_multithickness_source_corrector_4f20805d as corrector
from amplitude_fixed_sample_disk_cache_4f20805d import FrozenSampleCache
from fold_source_checkpoint_4f20805d import sampled_jets

radial,nested,require=survey.radial,survey.nested,survey.require


def signed(a,name,sha):
    doc=a.base/name
    require(radial.sha(doc)==sha,'Changed source '+str(name))
    return json.loads(doc.read_bytes())


def load_parent(a,p,tmp,rules,inputs,xs):
    src=p['work']
    run,attempt,case,_,_=src['producer'].split('/')
    path=Path('results/runs')/run/('extension-'+attempt+'-'+case)
    manifest=signed(a,path/'run.json',src['manifest_sha256'])
    require(manifest['source_sha']==src['source_sha'] and manifest['solver_step']=='success','Wrong measured force source')
    baseline=signed(a,src['parent_plan'],src['parent_plan_sha256'])
    argv=manifest['job']['args']
    require(argv[argv.index('--plan-sha')+1]==src['parent_plan_sha256'] and
            all(p[k]==baseline[k] for k in ('degrees','first_point','legacy_plan_sha256','captured_native_grid')),
            'Changed original survey request or physical parents')
    def read(name):
        return signed(a,path/'output'/name,manifest['outputs'][name]['sha256'])
    summary=read('half_amplitude_phase_work_summary.json')
    original=read('survey_identity.json')
    old=original['inputs']
    require(inputs['original']['old_reference_sha256']==old['original']['old_reference_sha256'] and
            all(inputs[k]==old[k] for k in ('dictionary_sha256','canonical_reference_sha256',
                'original_native_physical_rows_sha256','canonical_native_physical_rows_sha256')) and
            summary['contract']==original['contract'],'Changed two signed natural spaces')
    N=[f'source_work/G{r.meta["order"]}.npz' for r in rules]
    local,proof=survey.half.spectra.fetch_members(a,src['producer'],N,tmp)
    out={}
    for name,r in zip(N,rules,strict=True):
        label='G'+str(r.meta['order'])
        docs=read(label+'_five_field_work.json')['fields']
        proof_rule=summary['source_rules'][label]
        require(proof_rule['rule']==r.meta and manifest['outputs'][name]['sha256']==proof_rule['sha256'],
                'Changed source quadrature or archived force')
        with np.load(local/name,allow_pickle=False) as z:
            require(str(z['contract'])==nested.signature(dict(contract=summary['contract'],rule=r.meta)) and
                    int(z['done'])==(328 if label=='G3' else 556),'Incomplete previous force')
            fields=[]
            for i,(x,degree) in enumerate(zip(xs,survey.ANGLES,strict=True)):
                d=docs[str(degree)]
                go=z['old_gradient'][i].copy();gc=z['canonical_gradient'][i].copy()
                require(d['legacy_field']['field']['x_sha256']==radial.digest(x) and
                        d['old_gradient_sha256']==radial.digest(go) and
                        d['canonical_gradient_at_original_field_sha256']==radial.digest(gc) and
                        summary['fields'][str(degree)]['two_rule_rejection'],'Wrong actual initial field or force')
                fields.append((go,gc,d))
            out[label]=fields
    return out,proof


def restore(a,identity,tmp):
    if not a.resume:return
    run,attempt,case,_,_=a.resume.split('/')
    m=json.loads((a.base/'results/runs'/run/('extension-'+attempt+'-'+case)/'run.json').read_bytes())
    names=[k for k in m['outputs'] if k.startswith(('fields/','natural_cross/')) or k=='material_coordinates.npz']
    src,_=survey.half.spectra.fetch_members(a,a.resume,['joint_identity.json',*names],tmp)
    require(json.loads((src/'joint_identity.json').read_bytes())['contract']==identity,
            'Resumed coefficients belong to another joint material space')
    for name in names:
        target=a.out/survey.history.safe(name)
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(src/name,target)


def source_at(q,solver,oldsolver,csolver,row,x,previous=None):
    obs,data=q.fields(x) if previous is None else previous
    sol=solver.s
    _,_,_,_,_,Lold,Dold,_=oldsolver.control(row['degree'],True)
    measure=corrector.local.assess(sol,solver,Dold,Lold,row,x,data['gradient'],obs)
    Dc=csolver.control(row['degree'],True)[6]
    cm=float(np.max(abs(Dc.T@data['canonical'])))
    measured=measure['projected_inf']
    retained=measure.pop('old_L1_reference_projected_inf')
    measure['legacy_L2_retained_projected_inf']=retained
    measure['legacy_L2_affine_lift_reactions_N']=measure.pop('old_L1_affine_lift_reactions_N')
    # The canonical variation is tested on the actual joint shape, without imputing canonical coefficients.
    measure.update(canonical_fixed_projected_inf=cm,archive=data['record'],
                  all_three_stationarity_pass=bool(max(measured,retained,cm)<=radial.GATE and
                    measure['constraint_pose_pass'] and measure['registration_min_eigen_mm2']>0 and
                    measure['min_area_ratio']>0))
    return measure


def comparisons(a,b):
    names=('total_J','membrane_J','bending_J','C_mm','S_mm','C_reaction_N','S_constraint_reaction_N',
           'torque_Nm','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs')
    result={}
    for k in names:
        for d in (a,b):
            if k=='maximum_surface_abs' and k not in d:
                d[k]=max(d['quadrature_exterior_abs'],d['quadrature_interior_abs'])
        if k not in a or k not in b:continue
        first,second=float(a[k]),float(b[k])
        delta=abs(first-second)
        ratio=delta/abs(second) if second else None
        result[k]=dict(first=first,second=second,abs_difference=delta,relative_to_second=ratio,
                       passes_2pct=(bool(ratio<=.02) if ratio is not None else None),zero_denominator=(second==0))
    return result


def point(a,folder,idx,degree,contract,shell,solver,oldsolver,csolver,rules,records,x,parent_states):
    row=records['row']
    require(row['degree']==degree and abs(row['target_mm']-.5*shell.natural_C)<1e-8,'Different half section')
    y=np.r_[x,np.zeros(shell.size-x.size)]
    require(np.max(abs(sampled_jets(shell,y)-sampled_jets(shell.legacy,x)))<1e-8,'Original field transfer changed six jets')
    for label in ('G3','G5'):
        go,gcan,info=parent_states[label][idx]
        require(metric.relative(go[:shell.basis.size],gcan[:shell.basis.size])<=2e-8,'Different common bulk force on old field')
    node=nested.signature(dict(space=contract,original=radial.digest(x),degree=degree,target=row['target_mm']))
    folder.mkdir(parents=True,exist_ok=True)
    if (folder/'result.json').exists():
        doc=json.loads((folder/'result.json').read_bytes())
        require(doc['contract']==node and radial.sha(a.out/doc['field']['member'])==doc['field']['npz_sha256'], 'Changed previously assessed field')
        for record in doc['source'].values():
            if record['archive'].get('inherited_original_field'):
                require(doc['same_original_x'] and record['archive']['work_parent_contract']==contract and
                        record['archive']['field_sha256']==radial.digest(y),'Changed inherited force')
            else:
                require(radial.sha(a.out/record['archive']['file'])==record['archive']['sha256'],'Changed saved source force')
        return doc
    qs=[CheckedRule(shell,r,folder/'source',node,a) for r in rules]
    go,gc,_=parent_states['G3'][idx]
    g0=np.r_[go,gc[shell.basis.size+shell.canonical_indices]]
    pre=dict(identity=radial.digest(y),observables=records['original']['G3'],gradient=g0)
    rec=dict(contract=node,original=records['source'],actual_previous_parent=records['source']['field'],history=[])
    a.current_G3_layout=nested.signature(rules[0].meta)
    # H0 is used as the cancelling offset in the native deformed preconditioner.
    # Only the original source gradients enter its objective and convergence test.
    z,rec=corrector.correct(a,folder,rec,y,row,solver,oldsolver,qs[0],shell._reference,pre)
    if rec['status']=='G3_iteration_budget':
        raise TimeoutError('Saved a nonstationary real iterate at the G3 step budget')
    measured={}
    for q,lab in zip(qs,('G3','G5'),strict=True):
        previous=None
        if np.array_equal(y,z):
            oldg,cang,info=parent_states[lab][idx]
            g=np.r_[oldg,cang[shell.basis.size+shell.canonical_indices]]
            previous=(dict(records['original'][lab]),dict(gradient=g,canonical=cang,record=dict(
                inherited_original_field=True,work_parent_contract=contract,field_sha256=radial.digest(y),
                old_gradient_sha256=info['old_gradient_sha256'],
                canonical_gradient_sha256=info['canonical_gradient_at_original_field_sha256'],
                joined_gradient_sha256=radial.digest(g))))
        measured[lab]=source_at(q,solver,oldsolver,csolver,row,z,previous)
    doc=dict(contract=node,degree=degree,controls=row,field=rec['field'],parent=records['source'],
             source_G3_status=rec['status'],G3_correction_iterations=rec['field']['iteration'],
             source=measured,source_stationarity_pass=all(v['all_three_stationarity_pass'] for v in measured.values()),
             source_rules_observables=comparisons(measured['G3'],measured['G5']),
             old_to_new_at_G5=comparisons(records['original']['G5'],measured['G5']),
             initial_field_sha256=radial.digest(y),same_original_x=bool(np.array_equal(y,z)),
             G3_correction_used_saved_initial_old_and_canonical_forces=True,
             deformation_stability_assessed=False,other_amplitude_points_recomputed=0)
    radial.save(folder/'result.json',doc)
    return doc


def run(a,p,tmp):
    for name,sha in p['operators'].items():
        require(radial.sha(a.base/'scripts'/name)==sha,'Changed physical source '+name)
    old,osolver,can,csolver,_,rules,records,xs,inputs=survey.spaces(a,p,tmp)
    parents,proof=load_parent(a,p,tmp,rules,inputs,xs)
    shell,reg=union.build(old,can)
    identity=dict(request=a.plan_sha,old_H=inputs['original']['old_reference_sha256'],canonical_H=inputs['canonical_reference_sha256'],
                  source_work=proof['receipt_sha256'],selected=shell.canonical_indices.tolist(),
                  old_field_shas=[radial.digest(x) for x in xs],source_rules=[r.meta for r in rules],
                  chart=inputs['dictionary_sha256'],native_columns=[radial.digest(x) for x in shell.basis.extra])
    contract=nested.signature(identity)
    restore(a,contract,tmp)
    coordinates=a.out/'material_coordinates.npz'
    if coordinates.exists():
        with np.load(coordinates,allow_pickle=False) as z:
            require(np.array_equal(z['selected'],shell.canonical_indices) and str(z['contract'])==contract and
                    z['canonical_to_extra'].shape==shell.canonical_transform.shape and np.isfinite(z['canonical_to_extra']).all(),
                    'Restored material coordinate map has changed')
            shell.canonical_transform=z['canonical_to_extra'].copy()
        reg['restored_registered_transform']=True
    else:
        metric.sweeps.write_npz(coordinates,contract=contract,selected=shell.canonical_indices,canonical_to_extra=shell.canonical_transform)
    radial.save(a.out/'joint_identity.json',dict(contract=contract,inputs=identity,registration=reg,
        material_coordinates_file=coordinates.name,material_coordinates_sha256=radial.sha(coordinates),
        scope='All held legacy coefficients and physically resolved canonical additions. Six-jet reconstruction of omitted columns is measured on the registered grids.',
        infinitesimal_unresolved_difference_combinations_tested=False))
    cache=None
    try:
        try:
            cache=FrozenSampleCache(shell,{'joint_sha256':contract},a.out/'geometry_cache.json',parent=tmp)
            cache.original=shell.uncached_sample
            shell.sample_cache=cache
        except OSError as exc:
            radial.save(a.out/'geometry_cache_fallback.json',dict(reason=str(exc)))
        metric_record=metric.reference(a,shell,osolver,rules[0],contract)
        radial.save(a.out/'joint_natural.json',metric_record)
        solver=radial.PathSolver(shell,SimpleNamespace(stationarity=radial.GATE,maxiter=0))
        final=a.deadline
        rows={}
        pending=[]
        points=[(i,t) for i,t in enumerate(survey.ANGLES)
                if not (a.out/'fields'/f'a{t}'/'result.json').exists()]
        # A partial correction does not consume the budget for all remaining independent fields.
        for i,degree in enumerate(survey.ANGLES):
            left=sum(1 for j,_ in points if j>=i)
            a.deadline=time.monotonic()+max(0.,final-time.monotonic())/max(1,left)
            try:
                if time.monotonic()>=final:raise TimeoutError('Overall time limit')
                d=point(a,a.out/'fields'/f'a{degree}',i,degree,contract,shell,solver,osolver,csolver,
                        rules,records[i],xs[i],parents)
                rows[str(degree)]=dict(x_sha256=d['field']['x_sha256'],source_stationarity_pass=d['source_stationarity_pass'],
                    G3_correction_iterations=d['G3_correction_iterations'],same_original_x=d['same_original_x'],
                    result_sha256=radial.sha(a.out/'fields'/f'a{degree}'/'result.json'))
            except TimeoutError as exc:
                pending.append(dict(degree=degree,status='saved_numeric_budget',reason=str(exc)))
            finally:
                a.deadline=final
            radial.save(a.out/'joint_results.json',dict(contract=contract,fields=rows,pending=pending,
                all_five_assessed=len(rows)==5,all_five_stationary=len(rows)==5 and all(v['source_stationarity_pass'] for v in rows.values()),
                full_deformed_stability_established=False))
        if pending:raise TimeoutError('Saved unfinished independent field corrections/readbacks')
    finally:
        shell.sample_cache=None
        if cache is not None:cache.close()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for arg in ('grid-dir','cache','out','plan'):
        parser.add_argument('--'+arg,type=Path,required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--max-steps',type=int,default=60)
    parser.add_argument('--minutes',type=float,default=269)
    parser.add_argument('--resume')
    a=parser.parse_args()
    if not a.plan.is_absolute():a.plan=a.base/a.plan
    p=survey.half.signed(a.base,a.plan,a.plan_sha)
    require(0<a.minutes<360 and 0<a.max_steps<=200,'Invalid time/iteration budget')
    a.out.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir,prefix='joined-material-fields-') as tmp:
            run(a,p,Path(tmp))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(plan_sha256=a.plan_sha,kind=type(exc).__name__,reason=str(exc)))
        if not isinstance(exc,TimeoutError):
            raise
if __name__=='__main__':
    main()
