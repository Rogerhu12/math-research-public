"""Restore the two H150 unit metrics through their physical source actions before correcting five measured states."""
from pathlib import Path
from types import SimpleNamespace, MethodType
import time

import numpy as np

from amplitude_H150_actual_half_material_corrections_4f20805d import (
    measured, screen, joint, natural, require, radial, source, recover_rows)


def geometry_replay(a,prototype,old_b,now,previous):
    """Separate immutable source tensors and coordinates from reproducible numerical layouts."""
    current=now['legacy_reference']
    signed=previous['legacy_reference']
    anchored=('producer','identity','manifest_sha256','document_sha256','square_matrix_sha256','original_numerical_axes')
    record=dict(legacy_reference={k:current[k]==signed[k] for k in anchored},
                actual_size=prototype.scale,reference_h_mm=prototype.canonical.h,
                canonical_chart_equal=now['chart']==previous['chart'],
                canonical_unit_tensors_equal=now['canonical_unit_tensor_sha256']==previous['canonical_unit_tensor_sha256'],
                full_selected_indices=prototype.canonical_indices.tolist(),
                current_numeric_axes=current['current_numerical_axes'],screen_numeric_axes=signed['current_numerical_axes'],
                current_equals_screen_numeric_axes=current['current_numerical_axes']==signed['current_numerical_axes'],
                rule_replay=[now['G3_grid'],now['G5_grid']],
                source_native_sixjet_maximum=np.max(now['registration']['native_reconstruction_by_column_and_jet'],axis=0).tolist(),
                saved_native_sixjet_maximum=np.max(previous['registration']['native_reconstruction_by_column_and_jet'],axis=0).tolist())
    for name,v in [('on_current_runner',current),('on_original_screen',signed)]:
        errors=v['portable_complete_natural_HVP_relative']
        verified=v['exact_original_G3_layout'] or (set(errors)=={'0.1','0.8'} and
            all(len(root)==3 and all(np.isfinite(e) and e<=2e-8 for e in root) for root in errors.values()))
        record[name]=dict(exact_original_G3_layout=v['exact_original_G3_layout'],real_three_action_checks=errors,
                          source_squares_verified=bool(verified and v['recovered_source_blocks']==328
                                                       and v['new_complete_natural_matrices_assembled']==0))
    radial.save(a.out/'signed_source_coordinate_replay.json',record)
    require(old_b is not None and prototype.scale==1. and prototype.canonical.h==.6 and
            record['full_selected_indices']==list(range(15,39)) and all(record['legacy_reference'].values()) and
            record['canonical_chart_equal'] and record['canonical_unit_tensors_equal'] and
            record['on_original_screen']['source_squares_verified'] and record['on_current_runner']['source_squares_verified'] and
            max(record['source_native_sixjet_maximum']+record['saved_native_sixjet_maximum'])<1e-7,
            'Physical dictionary or signed source tensors do not replay; see the per-input comparison')
    return record


def initial_force_replay(shell,solver,result,pool,keys,parents):
    records={}
    for lab in ('G3','G5'):
        for i,k in enumerate(keys):
            item,original=pool[k],result['points'][k][lab]
            g,gcan,_=parents[lab][i]
            loc=radial.assess(shell.legacy,solver,item['row'],item['x'],g)
            constrained=solver.control(item['row']['degree'],True)
            reproduced=shell.canonical_transform.T@np.r_[g[shell.basis.size:],gcan[shell.basis.size+shell.canonical_indices]]
            cols_error=float(np.max(abs(reproduced-gcan[shell.basis.size:])/np.maximum(1.,abs(gcan[shell.basis.size:]))))
            s_force=float(constrained[5][:,1]@g)
            require(loc['constraint_pose_pass'] and loc['stationarity_pass'] and
                    max(abs(loc['C_mm']-original['old_C_mm']),abs(loc['S_mm']-original['old_S_mm']))<1e-8 and
                    abs(loc['C_reaction_N']-original['old_C_reaction_N'])<1e-7 and
                    abs(loc['torque_Nm']-original['old_torque_Nm'])<1e-8 and
                    cols_error<=1e-7,'Original source virtual work, fixed controls or registered material frame differ')
            records.setdefault(k,{})[lab]=dict(legacy_gradient_sha256=radial.digest(g),canonical_at_legacy_sha256=radial.digest(gcan),
                current_g_inf=loc['projected_inf'],current_g_l2=loc['projected_l2'],
                screen_g_inf=original['legacy_projected_inf'],screen_g_l2=original['legacy_projected_l2'],
                source_control_reactions_N=[loc['C_reaction_N'],s_force],signed_source_S_reaction_N=original['old_S_reaction_N'],
                source_torque_Nm=loc['torque_Nm'],
                all_39_virtual_work_relative=cols_error,original_24_max=original['added_projected_inf'])
    return records


def run(a,p,tmp):
    require(all(radial.sha(a.base/n)==v for n,v in p['operators'].items()),'Changed half-amplitude corrector')
    previous=p['previous_stop']
    rid,attempt,case,_,_=previous['producer'].split('/')
    root=Path('results/runs')/rid/('extension-'+attempt+'-'+case)
    manifest=screen.read_file(a.base,root/'run.json',previous['manifest_sha256'])
    require(str(manifest['run_id'])==rid and manifest['case']==case and manifest['solver_step']=='failure' and
            manifest['script_sha256']==previous['implementation_sha256'] and previous['plan_sha256'] in manifest['job']['args'] and
            manifest['outputs']['incomplete.json']['sha256']==previous['incomplete_sha256'] and
            not any(k.startswith('fields/') for k in manifest['outputs']), 'Different incoming coordinate check or physical progress')
    base=screen.read_file(a.base,*p['screen_plan'])
    require(all(radial.sha(a.base/n)==v for n,v in base['operators'].items()),'Changed screen or source geometry')
    files,prev,result=source(a,p,tmp)
    h=p['h_mm']
    require(h in (.1,.2,.4,.8),'Different registered material wall')
    prototype,rules,(old_m,old_b),(can_m,can_b),structure,geometry=screen.geometry(a,base,tmp)
    geometry_replay(a,prototype,old_b,geometry,prev['geometry'])
    pool={}
    for group in base['groups']:
        if group['h']==h:
            items=screen.load_group(a,group,prototype.legacy,rules,structure,tmp)
            require(not set(pool)&set(items),'Repeated source field')
            pool.update(items)
    keys,parents,border=recover_rows(files,prev,result,pool,rules,h)
    # Both cross tensors and both ambient blocks were measured independently of h.
    # Replay their original three complete actions separately before weighting them.
    gm,check_m=screen.assembled(old_m,can_m,border,0,prototype.canonical_indices)
    gb,check_b=screen.assembled(old_b,can_b,border,1,prototype.canonical_indices)
    H=h*gm+h**3*gb
    Hc=h*can_m+h**3*can_b
    del gm,gb,can_m,can_b,border
    model,old_solver,lower=screen.path.shared.make_solvers(prototype.legacy,h,old_m,old_b)
    del lower,old_m,old_b
    material=screen.path.geom.material
    shell=material(prototype,h)
    can=material(prototype.canonical,h)
    # canonical F15 sampling traverses the separately named legacy_parent.
    can.parent.legacy_parent=material(can.parent.legacy_parent,h)
    shell.legacy=model;shell.canonical=can
    can.whitener=MethodType(joint.union.JoinedShell.whitener,can)
    can_norm=natural.install(can,Hc,prototype.canonical.whitener(prototype.canonical.gauge))
    radial.save(a.out/'actual_initial_forces_replayed.json',initial_force_replay(shell,old_solver,result,pool,keys,parents))
    norm=natural.extend(shell,H,old_solver)
    check=radial.SplitQuadrature(shell,joint.metric.pieces.ChartBlock(rules[0],'shoulder',1,slice(0,1)),False)
    b,_,_=next(check.blocks())
    require(b.h==h and b.Cm==model.Cm and b.Cb==model.Cb and b.s.Cm==model.Cm and b.s.Cb==model.Cb,
            'Physical source block uses another wall thickness')
    opts=SimpleNamespace(stationarity=radial.GATE,maxiter=0)
    solver=radial.PathSolver(shell,opts);csolver=radial.PathSolver(can,opts)
    contract=screen.signature(dict(request=a.plan_sha,screen=prev['contract'],roster={k:prev['fields'][k] for k in keys},
                 rules=[r.meta for r in rules],h_mm=h,members=p['members'],selected=shell.canonical_indices.tolist()))
    joint.restore(a,contract,tmp)
    radial.save(a.out/'joint_identity.json',dict(contract=contract,field_source=p['producer'],source_contract=prev['contract'],
             roster=keys,h_mm=h,physical_dimension=3009,fixed_amplitude_directions=3001,
             membrane_actions=check_m,bending_actions=check_b,old_matrix_sha256=radial.digest(model._reference),
             joint_matrix_sha256=radial.digest(H),canonical_matrix_sha256=radial.digest(Hc),
             joint_frame=norm,canonical_frame=can_norm,old_source_traversals_repeated=0))
    cache=None;final=a.deadline;out={};pending=[]
    try:
        try:
            cache=measured.StridePreservingSampleCache(shell,{'H150_half_actual':contract},a.out/'geometry_cache.json',parent=tmp)
            cache.original=shell.uncached_sample;shell.sample_cache=cache
        except OSError as exc:
            radial.save(a.out/'cache_unavailable.json',dict(reason=str(exc)))
        for i,k in enumerate(keys):
            item=pool[k];degree=int(item['row']['degree']);folder=a.out/'fields'/f'a{degree}'
            remaining=sum(not (a.out/'fields'/f'a{int(pool[j]["row"]["degree"])}'/'result.json').exists() for j in keys[i:])
            a.deadline=time.monotonic()+max(0.,final-time.monotonic())/max(1,remaining)
            origin=dict(field=item['d']['field'],point_sha256=item['point_sha256'],producer=item['producer'])
            try:
                row=joint.point(a,folder,i,degree,contract,shell,solver,old_solver,csolver,rules,
                        dict(row=item['row'],original=item['d'],source=origin),item['x'],parents)
                out[k]=dict(x=row['field']['x_sha256'],document_sha256=radial.sha(folder/'result.json'),
                         G3_status=row['source_G3_status'],stationary_at_both_rules=row['source_stationarity_pass'],
                         old_to_new_G5=row['old_to_new_at_G5'],G3_to_G5=row['source_rules_observables'])
            except TimeoutError as exc:
                pending.append(dict(point=k,reason=str(exc)))
            finally:a.deadline=final
            radial.save(a.out/'joint_results.json',dict(contract=contract,assessed=out,pending=pending,
                     all_five_stationary=len(out)==5 and all(v['stationary_at_both_rules'] for v in out.values()),
                     deformed_stability_assessed=False))
        if pending:raise TimeoutError('Stored unfinished fixed-amplitude H150 field corrections')
    finally:
        shell.sample_cache=None
        if cache is not None:cache.close()


if __name__=='__main__':
    measured.native.bind(joint.main,run=run)()
