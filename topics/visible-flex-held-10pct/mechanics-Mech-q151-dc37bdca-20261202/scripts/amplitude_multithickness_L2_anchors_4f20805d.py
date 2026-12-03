"""Continue the signed same-thickness zero and 30-degree phase parents in the common 48-ring L2 space."""
import argparse
import gc
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace

import numpy as np

import amplitude_multithickness_source_corrector_4f20805d as corrector
import amplitude_H060_signed_L2_path_segments_4f20805d as paths
import amplitude_multithickness_source_geometry_4f20805d as geo
import amplitude_multithickness_registered_sweeps_4f20805d as sweeps
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectrum
import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_real_L1_to_L2_three_anchors_4f20805d as local
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

require=geo.require


def resume(a,contract,tmp):
    if not a.resume:
        return
    run,att,case,_,_=a.resume.split('/')
    path=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
    mf=json.loads(path.read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different thickness producer')
    outputs=mf['outputs']
    names={n for n in outputs if n=='source.json' or n.endswith('/cursor.json') or
           n.endswith('/first_block_validation.json') or n.endswith('/progress.json') or
           n.endswith('/point_result.json') or (n.startswith('reference_matrices/') and n.endswith('/index.json'))}
    require('source.json' in names,'No signed thickness parent inputs in archive')
    base,proof=spectrum.fetch_members(a,a.resume,sorted(names),tmp)
    require(json.loads((base/'source.json').read_bytes())['contract']==contract,'Different thickness continuation')
    more=set()
    for n in names:
        doc=json.loads((base/n).read_bytes())
        if n.endswith('/cursor.json'):
            more.add(str(Path(n).parent/doc['file']))
        if n.endswith('/progress.json'):
            more.add(doc['field']['member'])
            more.add(doc['sample_witness']['file'])
        if n.startswith('reference_matrices/') and n.endswith('/index.json'):
            for entry in doc['matrices'].values():
                for shard in entry['upper_parts']:
                    more.add(str(Path(n).parent/shard['file']))
    if more:
        base,_=spectrum.fetch_members(a,a.resume,sorted(more),tmp)
    for n in names|more:
        dest=a.out/n
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(base/n,dest)
    radial.save(a.out/'restored.json',dict(producer=a.resume,receipt_sha256=proof['receipt_sha256'],
        numerical_members=len(more),contract=contract))


def metrics(a,model,q,hs,sig):
    saved=sweeps.take_metric(a.out,sig,model.size)
    if saved:
        matrices,audit=saved
        if len(hs)==1:
            return matrices['direct'],None,audit
        return matrices['membrane'],matrices['bending'],audit
    if len(hs)==1:
        H,audit=local.natural_reference(q,model,a.grid_dir,sig)
        audit=dict(contract=sig,one_direct_thickness_mm=hs[0],**audit)
        sweeps.retain_metric(a.out,sig,{'direct':H},audit)
        return H,None,audit
    gm,gb,audit=geo.natural_components(a,model,q,hs,sig)
    sweeps.retain_metric(a.out,sig,{'membrane':gm,'bending':gb},audit)
    return gm,gb,audit


def make_solvers(prototype,h,cm,cb):
    model=geo.material(prototype,h)
    model._reference=cm if cb is None else h*cm+h**3*cb
    lower=model.parent
    lower._reference=model._reference[np.ix_(model.parent_indices,model.parent_indices)].copy()
    opts=SimpleNamespace(stationarity=radial.GATE,maxiter=0)
    return model,radial.PathSolver(model,opts),radial.PathSolver(lower,opts)


def row_status(model,coarse_solver,solver,item,z,stage):
    raw=stage['observables']
    g=stage['gradient']
    row=item['row']
    _,_,_,_,_,lift,D,_=coarse_solver.control(row['degree'],row['target_mm'] is not None)
    v=local.assess(model,solver,D,lift,row,z,g,raw)
    ok=bool(v['stationarity_pass'] and v['constraint_pose_pass'] and
            v['old_L1_reference_projected_inf']<=radial.GATE and
            v['min_area_ratio']>0 and v['registration_min_eigen_mm2']>0)
    return v,ok


def work(a,p,tmp):
    old,_,prototype,basis=geo.hierarchy(a,p)
    rules=[radial.RadialRule(old._geom,*r) for r in radial.RULES]
    hs=sorted({c['h_mm'] for c in p['cases']})
    require(len(hs)==len(p['cases']) and len(p['cases']) in (1,2,3,4),
            'Each grouped material must have a distinct signed thickness')
    points={}
    for case in p['cases']:
        h=case['h_mm']
        directory=tmp/case['case_label']
        directory.mkdir()
        inputs=geo.original_rows(a,case,directory)
        native=geo.material(old,h)
        for label,(orig,x,source) in inputs.items():
            name=case['case_label']+'-'+label
            row=dict(degree=orig['degree'],target_mm=orig['target_mm'])
            reproduction=radial.transfer(native,x,orig)
            y,transfer=nested.transfer(native,prototype,x,row)
            points[name]=dict(x=y,h=h,row=row,source=source,transfer=transfer,
                original_replay=reproduction,case=case['case_label'],control=label)
    modules=(geo,sweeps,sweeps.bank,sweeps.registration,corrector,corrector.base,paths,local,local.mer,local.deeper,radial,nested)
    operators={Path(v.__file__).name:radial.sha(Path(v.__file__)) for v in modules}
    structure={k:basis[k] for k in ('original_globally_free_radial_K','retained_meridian_columns',
        'new_meridian_columns','retained_local_splines','inserted_shoulder_knot_indices','appended_complement_indices')}
    structure['parent_coefficient_indices']=prototype.parent_indices.tolist()
    rule_structure=[dict(order=r.meta['order'],nt=r.meta['nt'],cap_panels=r.meta['cap_panels'],
        original_knots=r.meta['original_shoulder_knots_sha256'],
        edges={k:v['edges_sha256'] for k,v in r.meta['axes'].items()}) for r in rules]
    numeric_layout=sweeps.bank.layout(prototype)
    numeric=[nested.signature(dict(layout=numeric_layout,physical_rule=r.meta,structure=structure)) for r in rules]
    contract=nested.signature(dict(entry=radial.sha(Path(__file__)),plan=a.plan_sha,operators=operators,
        material_scale=old.scale,baselayout=structure,rules=rule_structure,
        states={n:v['source'] for n,v in points.items()}))
    resume(a,contract,tmp)
    radial.save(a.out/'source.json',dict(contract=contract,plan_sha256=a.plan_sha,operators=operators,
        basis=basis,scale=old.scale,material_ring_q=old.grid.q[old.rings].tolist(),
        numerical_axes=numeric,physical_rule_structure=rule_structure,
        original={n:dict(source=v['source'],replay=v['original_replay'],transfer=v['transfer']) for n,v in points.items()}))
    shared=radial.SplitQuadrature(prototype,rules[0],not a.stream)
    metric_sig=nested.signature(dict(numeric_layout=numeric[0],operators=operators,
        material_components=['direct',hs[0]] if len(hs)==1 else ['membrane','bending']))
    cm,cb,metric=metrics(a,prototype,shared,hs,metric_sig)
    radial.save(a.out/'natural_metric.json',metric)
    initial_sig=nested.signature(dict(physics=contract,axes=numeric[0],
        raw_fields={n:radial.digest(v['x']) for n,v in points.items()}))
    initial=sweeps.raw_read(a.out/'G3_originals'/initial_sig,initial_sig,shared,points,a.deadline)
    a.current_G3_layout=numeric[0]
    evaluated={}
    for h in hs:
        model,solver,retained=make_solvers(prototype,h,cm,cb)
        q=sweeps.MaterialRule(shared,model)
        native=cartesian_tangent(model,np.zeros(model.size))
        native=(native+native.T)/2
        for name,item in points.items():
            if item['h']!=h:
                continue
            folder=a.out/'points'/name
            folder.mkdir(parents=True,exist_ok=True)
            row=item['row']
            y=corrector.seed(model,solver,row,item['x'])
            origin=dict(kind='original_same_thickness',x_sha256=item['source']['x_sha256'])
            cs=nested.signature(dict(contract=contract,name=name,original=item['source'],
                                       embedded=radial.digest(item['x']),start=radial.digest(y),row=row))
            before,initial_valid=row_status(model,retained,solver,item,item['x'],initial[name])
            rec=dict(contract=cs,original=item['source'],actual_previous_parent=origin,history=[],
                     G3_numeric_layout=numeric[0],
                     initial_G3=before,initial_source_stationarity=initial_valid)
            z,rec=corrector.correct(a,folder,rec,y,row,solver,retained,q,native,initial[name])
            if 'B_registered_rms_mm' not in rec['G3']:
                if radial.digest(z)==initial[name]['identity']:
                    rr={k:v for k,v in initial[name]['observables'].items() if k.startswith('B_')}
                else:
                    if not q.good_registration or q.good_registration[0]!=radial.digest(z):
                        # A hard stop can separate the original corrector's atomic
                        # G3 progress write from persistence of the Kabsch moments.
                        q.evaluate(z)
                    rr=q.good_registration[1]
                rec['G3'].update(rr)
                radial.save(folder/'progress.json',rec)
            evaluated[name]=dict(x=z,h=h,rec=rec,row=row)
        del native,q,model,solver,retained
        gc.collect()
    del shared
    gc.collect()
    sq=radial.SplitQuadrature(prototype,rules[1],False)
    existing={}
    pending={}
    for name,v in evaluated.items():
        path=a.out/'points'/name/'point_result.json'
        if path.is_file():
            previous=json.loads(path.read_bytes())
            require(previous['contract']==contract and previous['node_contract']==v['rec']['contract'],
                    'Different signed current material checkpoint')
            if (previous['field']==v['rec']['field'] and previous['G5_numeric_layout']==numeric[1]
                    and previous['G3']==v['rec']['G3']):
                existing[name]=previous
                continue
        pending[name]=v
    fine_sig=nested.signature(dict(contract=contract,source_G5=numeric[1],
        fields={n:radial.digest(v['x']) for n,v in pending.items()}))
    final=sweeps.raw_read(a.out/'G5_fields'/fine_sig,fine_sig,sq,pending,a.deadline) if pending else {}
    small={}
    documents={}
    current=None
    for name,v in sorted(evaluated.items(),key=lambda item:item[1]['h']):
        rec=v['rec']
        dest=a.out/'points'/name/'point_result.json'
        if name in existing:
            result=existing[name]
        else:
            if v['h']!=current:
                if current is not None:
                    del model,solver,retained
                    gc.collect()
                current=v['h']
                model,solver,retained=make_solvers(prototype,current,cm,cb)
            hi,valid=row_status(model,retained,solver,v,v['x'],final[name])
            lo=rec['G3']
            diff=paths.separate(lo,hi,v['row'])
            den=abs(hi['B_registered_rms_mm'])
            delta=abs(hi['B_registered_rms_mm']-lo['B_registered_rms_mm'])
            result=dict(schema='q151-multithickness-L2-source-anchor-v1',contract=contract,node_contract=rec['contract'],
                label=name,h_mm=v['h'],size=p['cases'][0]['size'],scale=model.scale,C0_mm=model.natural_C,
                n_coeff=model.size,material_ring_q=model.grid.q[model.rings].tolist(),control=v['row'],
                actual_original=rec['original'],actual_previous_parent=rec['actual_previous_parent'],field=rec['field'],
                G3_status=rec['status'],G3_numeric_layout=rec['G3_numeric_layout'],G5_numeric_layout=numeric[1],
                accepted_correction_steps=sum('accepted_step' in e for e in rec['history']),
                initial_G3=rec['initial_G3'],G3=lo,G5=hi,
                source_stationarity_both=bool(rec['G3_valid'] and valid),quadrature=diff,
                registered_B_G3_G5=dict(absolute_mm=delta,relative_to_fine=delta/den if den else None),
                adjacent_displacement_space_verified=False,constrained_spectrum_checked=False)
            radial.save(dest,result)
        diff=result['quadrature']
        documents[name]=result
        small[name]=dict(result=str(dest.relative_to(a.out)),sha256=radial.sha(dest),field=rec['field'],
            G3_status=result['G3_status'],same_field_G5_reused=name in existing,
            source_stationarity_both=result['source_stationarity_both'],
            G3_G5_each_physical_face_2pct=diff['each_physical_face_2pct'],
            G3_G5_energy_and_force_2pct=diff['energy_force_amplitude_2pct'],
            G3_G5_membrane_and_cross_surface_peak_2pct=diff['membrane_and_cross_surface_peak_2pct'])
    pairs={}
    for c in p['cases']:
        prefix=c['case_label']
        names=[prefix+'-'+k for k in ('zero90','well30')]
        pair={}
        for rule in ('G3','G5'):
            U=[documents[n][rule]['total_J'] for n in names]
            pair[rule+'_well_to_zero_energy_J']=float(U[0]-U[1])
        pair['two_actual_source_stationarity_gates']=all(small[n]['source_stationarity_both'] for n in names)
        pairs[prefix]=pair
    radial.save(a.out/'anchor_summary.json',dict(schema='q151-signed-thickness-L2-anchors-v1',
        contract=contract,points=small,zero_and_30_degree_phase_well=pairs,
        eligible_for_numerical_continuation=[n for n,v in small.items() if v['G3_status']=='G3_iteration_budget'],
        unresolved_numerical_or_physical_states=[n for n,v in small.items() if not v['source_stationarity_both']],
        complete_source_stationarity_all=all(v['source_stationarity_both'] for v in small.values()),
        whole_paths_or_thickness_convergence_inferred=False,requested_equilibrium_candidates=len(points)))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--minutes',type=float,default=245.)
    parser.add_argument('--max-steps',type=int,default=60)
    parser.add_argument('--resume')
    parser.add_argument('--stream',action='store_true')
    a=parser.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and np.isfinite(a.minutes) and a.minutes>0 and a.max_steps>0,
            'Wrong signed material plan or solve budget')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp:
            work(a,json.loads(a.plan.read_bytes()),Path(temp))
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',type=type(exc).__name__,reason=str(exc)))
        raise


if __name__=='__main__':
    main()
