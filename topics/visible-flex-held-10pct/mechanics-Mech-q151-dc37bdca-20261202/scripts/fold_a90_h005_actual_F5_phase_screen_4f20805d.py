"""Read the full five-degree material family on two physical 0.005 mm fields at original 64-ring controls."""
import json
import shutil
from pathlib import Path

import numpy as np

import fold_actual_64ring_M7_wall_phase_inputs_4f20805d as signed
import fold_true_material_phase_directions_4f20805d as phase
import fold_wall_complete_material_virtual_work_4f20805d as work

radial,fold,require=signed.radial,signed.fold,signed.require


def restore(a,tmp):
    if not a.resume:
        return
    run,attempt,case,_,_=a.resume.split('/')
    path=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    m=json.loads(path.read_bytes())
    require(str(m['run_id'])==run and m['script_sha256']==radial.sha(Path(__file__)) and
            m['job']['args'][m['job']['args'].index('--request-sha')+1]==a.request_sha,
            'Different virtual-work resume producer')
    names=[]
    for n in m['outputs']:
        parts=Path(n).parts
        if n in ('phase_natural_coordinates.npz','phase_chart.json') or (
            len(parts)==3 and parts[0]=='work_prefixes' and len(parts[1])==64 and
            all(c in '0123456789abcdef' for c in parts[1]) and parts[2] in ('G3_physical_work.npz','G5_physical_work.npz')):
            names.append(n)
    if names:
        folder,proof=signed.fetch(a,a.resume,names,tmp)
        for n in names:
            require(proof['members'][n]==m['outputs'][n]['sha256'],'Wrong restored physical work prefix')
            target=a.out/n;target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(folder/n,target)


def run(a,p,tmp):
    require(all(radial.sha(a.base/n)==s for n,s in p['operators'].items()),'Changed physical operator')
    f=a.base/p['signed_M7_readback']
    require(radial.sha(f)==p['signed_M7_readback_sha256'],'Different measured M7 roots')
    oldplan=json.loads(f.read_bytes())
    a.plan_sha=oldplan['model_plan_sha256']
    fp=a.base/oldplan['model_plan']
    require(radial.sha(fp)==a.plan_sha and oldplan['h_mm']==p['h_mm']==.005 and oldplan['degree']==90
            and oldplan['K']==65 and oldplan['M']==7, 'Wrong angular or thickness history')
    a.fold_plan=json.loads(fp.read_bytes())
    require(a.fold_plan['original_grid']==[64,128,25,5] and a.fold_plan['seed_h_mm']==.024 and
            all(radial.sha(a.base/n)==s for n,s in oldplan['operators'].items()),'Wrong signed parent geometry')
    a.source_kernels=fold.source_id(a,a.fold_plan)
    restore(a,tmp)
    source=signed.original_fields(a,p,oldplan,tmp)
    setup,embedded=signed.models(a,p,oldplan,source,tmp)
    m7,m9,_,_,_,D,raw,rules=setup
    tests,geometry=phase.extend(m9)
    n=len(phase.DEGREES)
    states={r:np.r_[v,np.zeros(n)] for r,v in embedded.items()}
    contract=signed.branch.nested.signature(dict(request=a.request_sha,raw_grid=raw,
        natural_M9=p['actual_M9_reference']['matrix_sha256'],units=radial.digest(tests.phase_units),
        nested_M9_x={r:radial.digest(x) for r,x in states.items()},
        native_extra=[radial.digest(c) for c in tests.basis.extra],native_gauge=radial.digest(tests.gauge),
        observations=radial.digest(tests.observables),retained_chart=radial.digest(D)))
    coords=a.out/'phase_natural_coordinates.npz'
    meta=a.out/'phase_chart.json'
    chart=json.loads(meta.read_bytes()) if meta.exists() else None
    reuse=chart is not None and coords.is_file() and chart['contract']==contract and radial.sha(coords)==chart['coordinates_file_sha256']
    if reuse:
        with np.load(coords,allow_pickle=False) as z:
            V=z['directions'];ok=z['resolved']
            require(str(z['contract'])==contract and V.shape==(tests.size,n+1) and ok.shape==(n+1,) and
                    ok.dtype==np.dtype(bool) and np.isfinite(V).all() and np.array_equal(z['units'],tests.phase_units),
                    'Malformed material phase coordinate checkpoint')
        columns,reference=chart['columns'],chart['reference']
    else:
        V,ok,columns,reference,border,gram=phase.coordinates(m9,tests,D,geometry)
        work.checkpoint(coords,contract=contract,directions=V,resolved=ok,units=tests.phase_units,
                        native_border=border,feasible_gram=gram)
        radial.save(meta,dict(contract=contract,coordinates_file_sha256=radial.sha(coords),reference=reference,
                              geometry=geometry,columns=columns))
    sourceh=p['h_mm']
    fold.wall(tests,sourceh)
    summary=dict(request=a.request_sha,actual_parent=oldplan['actual_pair']['producer'],h_mm=sourceh,
        fixed_original_ring=m9.grid.q[m9.rings].tolist(),K=65,measured_parent_M=7,embedded_trial_M=9,
        all_true_material_degrees=list(phase.DEGREES),material_control='original double harmonic at 90 degrees, six body rows',
        coordinate_qualification=meta.name,coordinates_sha256=radial.sha(coords),native_reference_reused_from_checkpoint=reuse,
        variational_release_of_C_measured_by_new_test=False,full_added_phase_span_stationarity_qualified=False,
        new_equilibria=0,new_deformed_Hessians=0,by_rule={})
    for order,rule in sorted(rules.items()):
        material_sig=signed.branch.nested.signature(dict(contract=contract,axis=rule.meta,wall=sourceh,
                           directions=radial.digest(V),entry=radial.sha(Path(__file__))))
        acc=work.accumulate(a,rule,tests,states,V,ok,material_sig)
        result,record=work.assess(tests,m9,D,m9.angular_parent_indices,source,states,order,V,ok,columns,acc)
        row={}
        for role,doc in result.items():
            name=f'G{order}_{role}_material_virtual_work.json'
            radial.save(a.out/name,doc)
            resolved=[t for t in doc['columns'] if t['natural_reference_identified']]
            worst=max(resolved,key=lambda t:abs(t['virtual_work'])-t['observed_uncertainty'],default=None)
            row[role]=dict(file=name,sha256=radial.sha(a.out/name),old_x_sha256=doc['original_M7_x_sha256'],
                old_actual_energies_J=doc['energy_replay_J'],retained_force_replay=doc['retained_M7_max_physical_force_replay'],
                individual_naturally_resolved=len(resolved),T_g_fixed_M9_inf=doc['extended_M9_fixed_section_inf'],
                rejects_original_x=doc['any_individual_resolved_engineering_descent'],largest_resolved_signed_test=worst)
        summary['by_rule']['G'+str(order)]=dict(roles=row,material_pass=record)
        radial.save(a.out/'thin_wall_F5_material_screen.json',summary)


if __name__=='__main__':
    signed.branch.bound(signed.branch.main,__file__=__file__,run=run)()
