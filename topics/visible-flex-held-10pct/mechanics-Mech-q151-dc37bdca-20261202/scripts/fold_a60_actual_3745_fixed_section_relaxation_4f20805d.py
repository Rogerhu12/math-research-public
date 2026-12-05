"""Relax the measured single-chord field at its own 60-degree fixed thickness, C and S."""
from copy import copy
import json
from pathlib import Path
import shutil
from types import MethodType

import numpy as np

import amplitude_private_mapped_samples_4f20805d as transport
import fold_a60_common_chord_measured_section_frame_4f20805d as setup
from amplitude_archived_canonical_material_frame_4f20805d import bind

original,radial,require,step=setup.original,setup.radial,setup.require,setup.step


def restore(a,contract,tmp):
    if not a.resume:
        return
    rid,att,case,_,_=a.resume.split('/')
    path=a.base/'results/runs'/rid/('extension-'+att+'-'+case)/'run.json'
    m=json.loads(path.read_bytes())
    require(str(m['run_id'])==rid and str(m['attempt'])==att and m['case']==case and
            m['script_sha256']==radial.sha(Path(__file__)) and a.plan_sha in m['job']['args'],
            'Different fixed-section continuation')
    names=[n for n in m['outputs'] if n=='section_identity.json' or n.startswith(('G3/','G5/'))]
    folder,proof=original.prior.fetch.fetch_members(a,a.resume,names,tmp)
    require(proof['receipt_sha256']==radial.sha(path) and json.loads((folder/'section_identity.json').read_bytes())['contract']==contract,
            'Different fixed-C,S field or material direction registration')
    for name in names:
        if name=='section_identity.json':
            continue
        require((name.startswith('G3/') or name.startswith('G5/')) and '..' not in Path(name).parts and
                proof['members'][name]==m['outputs'][name]['sha256'],'Changed optimizer or quadrature prefix')
        target=a.out/name
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(folder/name,target)


def variable_width_state(width):
    """Archive secants in the actually resolved tangent coordinates."""
    def write(a,contract,frame,coordinates,witness,iteration,x,g,values,corrections,trace):
        path=a.out/'states'/(radial.digest(x)+'-'+radial.digest(g)[:16]+'-'+frame[:12]+'.npz')
        ss=np.asarray([v[0] for v in corrections],dtype=float).reshape(-1,width)
        yy=np.asarray([v[1] for v in corrections],dtype=float).reshape(-1,width)
        step.write_npz(path,x=x,g=g,s=ss,y=yy,material_jets=witness(x))
        record=dict(contract=contract,iteration=iteration,frame=frame,physical_coordinates=coordinates,
                    x_sha256=radial.digest(x),gradient_sha256=radial.digest(g),member=str(path.relative_to(a.out)),
                    npz_sha256=radial.sha(path),G3_values=values,steps=trace)
        step.atomic_json(a.out/'progress.json',record)
        return record
    return write


def assess(x,g,values,D,L,chord,state,model):
    f=D.T@g
    c,s=model.projected_equator(np.pi/3)
    cs=c+s@x
    reactions=L.T@g
    return dict(**values,x_sha256=radial.digest(x),gradient_sha256=radial.digest(g),
        fixed_section_inf=float(np.max(abs(f))),fixed_section_l2=float(np.linalg.norm(f)),
        original_3712_inf=float(np.max(abs(f[:3712]))),common_24_inf=float(np.max(abs(f[3712:3736]))),
        original_single_chord_work=float(chord@g),actual_C_S_mm=cs.tolist(),
        control_reactions_N=reactions.tolist(),torque_Nm=float(2*cs[0]*reactions[1]/1000),
        gauge_inf=float(np.max(abs(model.gauge@x))),
        registration_min_eigen_mm2=float(model.strains(x)['registration_min_eigen_mm2']),
        exact_chord_coordinate=float(x[-1]))


def inherited(row):
    obs=dict(zip(step.KEYS,[*row['actual_energy_J'],*row['source_peaks'],row['area_ratio']],strict=True))
    obs['total_J']=row['actual_total_J']
    return obs


def run(a,p,tmp):
    require(all(radial.sha(a.base/n)==s for n,s in p['operators'].items()),'Changed fixed-section operators')
    state,model,x0,D,L,chord,coordinates,work,initial,info,audit=setup.build(a,p,tmp)
    rank=D.shape[1]
    contract=original.signature([a.plan_sha,p['actual_work']['producer'],work['contract'],state['h'],state['C'],rank])
    restore(a,contract,tmp)
    ident=dict(contract=contract,required_actual_source=p['actual_work'],controls=work['control'],
        model_count=3745,representation=info,original_parent=work['source'],material_labels=audit['added_physical_labels'],
        old11_full_true_displacements_all_replayed=audit['all_35_pass_on_native_and_independent_samples'],
        source_35_original_label_error=audit['old_native_true_seed_11_reconstruction_by_jet'],
        old_observed_natural_HVP=audit['completed_HVP_errors'],complete_deformed_stability_assessed=False,
        new_fold_or_hc_assessed=False,initial_3745_field_sha256=radial.digest(x0))
    radial.save(a.out/'section_identity.json',ident)
    factor,new_curvature,preconditioner=setup.search_factor(a,p,tmp,D,state,work)
    radial.save(a.out/'search_preconditioner.json',preconditioner)
    original.fold.wall(model,state['h'])
    off,rows=model.projected_equator(np.pi/3)
    def feasible(x):
        return bool(np.isfinite(x).all() and np.max(abs(off+rows@x-[state['C'],0.]))<1e-8 and
                    np.max(abs(model.gauge@x))<1e-8 and model.strains(x)['registration_min_eigen_mm2']>0.)
    def witness(x):
        return original.cp.sampled_jets(model,x)
    require(feasible(x0),'Original fixed field failed the physical control or area checks')
    cache=None
    unmodified=model.sample
    try:
        cache=transport.MappedSampleCache(model,dict(contract=contract,physical_coordinates=coordinates,
                  h_mm=state['h']),audit_path=a.out/'mapped_source_cache.json',parent=a.grid_dir)
        cache.original=unmodified
        model.sample=MethodType(lambda owner,chart,q,u,side:cache.sample(owner,chart,q,u,side),model)
    except OSError as exc:
        radial.save(a.out/'cache_unavailable.json',dict(reason=str(exc)))
    try:
        frame=radial.digest(np.ascontiguousarray(D))
        actual_coordinate=original.signature([coordinates,radial.digest(model.gauge),radial.digest(model.observables),
                                               radial.digest(x0),radial.digest(model.basis.extra[-1])])
        x=x0.copy()
        stages={}
        relax=bind(step.relax,record_state=variable_width_state(rank))
        for order in (3,5):
            tag='G'+str(order)
            stage=copy(a)
            stage.out=a.out/tag
            stage.out.mkdir(exist_ok=True)
            stage.max_steps=120
            sweep=step.RuleSweep(stage,model,state['rules'][order],tag+'-'+actual_coordinate,
                                 contract+actual_coordinate+tag,0)
            old=work['levels'][tag]
            if np.array_equal(x,x0) and info['common_source_contract_equal']:
                value,g=inherited(old),initial[order]
            else:
                value,g=sweep.read(x)
                if np.array_equal(x,x0):
                    baseline=inherited(old)
                    require(abs(value['total_J']-baseline['total_J'])<=1e-18+1e-7*abs(baseline['total_J']) and
                            np.max(abs(g-initial[order]))<=1e-9+1e-7*np.max(abs(initial[order])),
                            'Actual initial field changed on the recovered numerical frame')
            x,g,value,st,status=relax(stage,contract+tag,frame,actual_coordinate,witness,D,x,g,value,
                                                factor,new_curvature,sweep,feasible,a.inner_target)
            current=assess(x,g,value,D,L,chord,state,model)
            stages[tag]=dict(status=status,actual_state=st,observables=current)
            radial.save(a.out/'fixed_section_result.json',dict(contract=contract,stages=stages,
                    both_sources_stationary=False,new_fold_or_hc_measured=False))
            if status!='stationary':
                if status=='iteration_budget':
                    raise TimeoutError('Actual fixed-section optimizer state saved')
                return
        repeat=stages['G3']['observables']['x_sha256']!=radial.digest(x)
        if repeat:
            earlier=copy(a)
            earlier.out=a.out/'G3'
            coarse=step.RuleSweep(earlier,model,state['rules'][3],'G3-'+actual_coordinate,
                                  contract+actual_coordinate+'G3',0)
            value,g=coarse.read(x)
            stages['G3_at_G5_field']=dict(observables=assess(x,g,value,D,L,chord,state,model))
        lo=stages['G3_at_G5_field' if repeat else 'G3']['observables']
        hi=stages['G5']['observables']
        keys=list(step.KEYS[:5])+['total_J','torque_Nm']
        def compare(baseline):
            result={}
            for k in keys:
                d=abs(hi[k]-baseline[k])
                result[k]=dict(old=baseline[k],new=hi[k],absolute=d,relative_to_abs_new=(d/abs(hi[k]) if hi[k] else None))
            return result
        prior=work['levels']['G5']
        before=inherited(prior)
        before['torque_Nm']=2*state['C']*prior['retained_single_chord_C_S_reactions_N'][1]/1000
        passed=max(lo['fixed_section_inf'],hi['fixed_section_inf'])<=a.inner_target
        released=max(abs(lo['original_single_chord_work']),abs(hi['original_single_chord_work']))
        radial.save(a.out/'fixed_section_result.json',dict(contract=contract,stages=stages,
            optimized_directions=rank,physical_space_dimension=3745,full_3745_rank_resolved=info['chord_residual_resolved'],
            both_sources_stationary_on_optimized_chart=bool(passed),both_sources_stationary_in_resolved_extended_space=
            bool(info['chord_residual_resolved'] and passed),unprojected_original_normalized_chord_work_max=released,
            source_G3_G5_same_state=compare(lo),original_to_relaxed_G5=compare(before),C_S_reference=work['control'],
            original_C_S_reactions_N=prior['retained_single_chord_C_S_reactions_N'],
            current_C_S_reactions_N=hi['control_reactions_N'],new_fold_or_hc_measured=False,
            deformed_stability_assessed=False))
    finally:
        model.sample=unmodified
        if cache is not None:
            cache.close()


if __name__=='__main__':
    import py_compile
    for name in (__file__,setup.__file__):
        py_compile.compile(name,doraise=True)
    bind(setup.read.main,run=run)()
