"""Refine only absolute strain-peak sampling at the saved K33 fold: exact 256-even union with 256 new odd azimuths."""
import argparse
from copy import copy
import json
from pathlib import Path
import shutil
import tempfile
import time

import numpy as np

import amplitude_G5_meridian_profiles_4f20805d as profiles
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as sources
import amplitude_radial_equilibrium_4f20805d as radial
from amplitude_local_meridian_basis_4f20805d import physical_trace
from amplitude_radial_profile_4f20805d import RemainingRule
import fold_source_center_4f20805d as fold
import fold_source_checkpoint_4f20805d as cp
from fold_source_K33_from_G5_4f20805d import portable
import fold_theta256_saved_arrays_4f20805d as axes

require=fold.require
NAMES=('mid_abs','exterior_abs','interior_abs')
TRACE_NAMES=('mid','exterior','interior')


def official(a,record):
    run,attempt,case,_,_=record['producer'].split('/')
    path=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    require(radial.sha(path)==record['receipt_sha256'],'Different signed source run')
    doc=json.loads(path.read_bytes())
    require(doc['run_id']==run and doc['attempt']==attempt and doc['case']==case,
            'Source run identity differs')
    return doc


def restore(a,request,tmp):
    p=request['parent']
    official(a,p)
    member='states/'+p['npz_sha256']+'.npz'
    folder,proof=sources.fetch_members(a,p['producer'],['progress.json',member],tmp)
    require(proof['receipt_sha256']==p['receipt_sha256'] and
            proof['members']['progress.json']==p['document_sha256'] and
            proof['members'][member]==p['npz_sha256'],'Different actual K33 saved field')
    path=folder/member
    x,m,e=cp.load_state(path,p['npz_sha256'],fold.SCHEMA,a.plan_sha)
    doc=json.loads((folder/'progress.json').read_bytes())
    require(doc['checkpoint_file']==member and doc['checkpoint_sha256']==p['npz_sha256'] and
            doc['x_sha256']==m['x_sha256']==p['x_sha256'] and m['K']==33 and m['order']==5 and
            m['angle_deg']==90 and m['mode']=='fold' and m['h_mm']==p['h_mm'] and m['C_mm']==p['C_mm'],
            'Different field, wall, angle or original material amplitude')
    fold.trusted_parent(m)
    a.from_state,a.from_sha=portable(a,a.fold_plan,(path,x,m,e,proof),'K33_G5_peak',True)
    model,template,offset,rows,lift,D,loaded,h,C,metadata=fold.prepare(a,a.fold_plan)
    require(radial.digest(loaded)==p['x_sha256'] and h==p['h_mm'] and C==p['C_mm'] and
            max(abs(offset+rows@loaded-[C,0.]))<1e-8 and max(abs(model.gauge@loaded))<1e-8,
            'Peak-only restoration changed the saved physical field')
    fold.wall(model,h)
    radial.save(a.out/'parent_restoration.json',dict(parent=p,proof=proof,x_sha256=radial.digest(loaded),
        C_S_mm=(offset+rows@loaded).tolist(),original_ring_q=model.grid.q[model.rings].tolist(),
        current_fold_metadata=metadata,old_deformed_H_recovered=False,
        old_deformed_H_reassembled=False,new_equilibrium=False))
    return model,template,loaded,m


def previous(a,request,tmp,x,m):
    p=request['baseline_256']
    official(a,p)
    names=['fold_theta256_fixed_field.json','existing_128_256_traces.json']
    folder,proof=sources.fetch_members(a,p['producer'],names,tmp)
    require(proof['receipt_sha256']==p['receipt_sha256'] and
            all(proof['members'][name]==p['members_sha256'][name] for name in names),
            'Different accepted 256-angle observations or traces')
    doc=json.loads((folder/names[0]).read_bytes())
    alltr=json.loads((folder/names[1]).read_bytes())
    require(doc['complete'] and doc['same_field_center_equations_and_section_pass'] and
            doc['x_sha256']==radial.digest(x)==m['x_sha256'] and doc['h_mm']==m['h_mm'] and
            doc['C_mm']==m['C_mm'] and doc['angular_grid_points']==256 and
            doc['parent']==request['parent'],'The baseline is not the same signed physical field')
    traces=alltr['original_equator_and_ring_128_and_256'][1]
    require(len(traces)==4 and {t['angular_points'] for t in traces}=={256} and
            {(t['trace'],t['side']) for t in traces}==
            {(label,side) for label in ('equator','original_ring') for side in (-1,1)},
            'Incomplete original two-sided 256 traces')
    return doc,traces,proof


def load_partial(a,tmp,contract):
    if not a.resume:return
    run,attempt,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different peak-sampling code')
    names=['odd256_peak_progress.json']
    if 'fold_theta512_peaks.json' in mf['outputs']:names.append('fold_theta512_peaks.json')
    folder,_=sources.fetch_members(a,a.resume,names,tmp)
    doc=json.loads((folder/names[0]).read_bytes())
    require(doc['contract']==contract,'Different resumed physical field or sampling nodes')
    for name in names:shutil.copy2(folder/name,a.out/name)


def run(a,request,tmp):
    model,template,x,m=restore(a,request,tmp)
    old,oldtr,oldproof=previous(a,request,tmp,x,m)
    original,_,exact=axes.angular_pair(model,template.rule,m['axes'])
    u256=np.arange(256)*2*np.pi/256
    u512=np.arange(512)*2*np.pi/512
    require(np.array_equal(u256[::2],original.u) and np.array_equal(u512[::2],u256),
            'The new 512 orbit does not exactly contain all 256 saved azimuths')
    odd=copy(original)
    odd.u=u512[1::2].copy()
    odd.wu=np.full(256,2*np.pi/256)
    odd.meta=dict(original.meta,nt=256,u_sha256=radial.digest(odd.u),
        angular_weights_sha256=radial.digest(odd.wu),peak_only_subset='odd_of_512',
        corresponding_even_256_sha256=radial.digest(u256),full_512_sha256=radial.digest(u512))
    total=0
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            q,weights,u,wu=odd.integration(chart,side)
            count=max(1,2048//len(u))
            total+=(len(q)+count-1)//count
    require(total>0,'Empty source peak rule')
    operators={Path(v.__file__).name:radial.sha(Path(v.__file__)) for v in (profiles,radial,fold,cp,axes)}
    contract=nested.signature(dict(request=a.request_sha,script=radial.sha(Path(__file__)),
        source=m['source_sha256'],operators=operators,field=m['x_sha256'],rule=odd.meta,source_work_blocks=total,
        original_radial_nodes=exact,baseline=request['baseline_256']))
    load_partial(a,tmp,contract)
    path=a.out/'odd256_peak_progress.json'
    if path.exists():
        rec=json.loads(path.read_bytes())
        require(rec['contract']==contract and rec['total_blocks']==total and 0<=rec['completed_blocks']<=total,
                'Different saved peak-only progress')
        if rec.get('complete'):
            require(radial.sha(a.out/'fold_theta512_peaks.json')==rec['result_sha256'],
                    'Completed peak result changed')
            return
    else:
        rec=dict(schema='q151-thin-K33-odd256-peak-progress-v1',contract=contract,
            completed_blocks=0,total_blocks=total,peak={name:dict(value=0.,location=None) for name in NAMES},
            minimum_area_ratio=None,chart_sides=[],complete=False)
        radial.save(path,rec)
    require(set(rec['peak'])==set(NAMES) and all(np.isfinite(v['value']) and v['value']>=0
            for v in rec['peak'].values()),'Invalid saved peak values')
    done=rec['completed_blocks']
    chart_sides={tuple(t) for t in rec['chart_sides']}
    area=rec['minimum_area_ratio']
    def persist():
        rec.update(completed_blocks=done,minimum_area_ratio=area,
                   chart_sides=[list(t) for t in sorted(chart_sides)])
        radial.save(path,rec)
    for block,j0,sign in radial.SplitQuadrature(model,RemainingRule(odd,done),False).blocks():
        if time.monotonic()>=a.deadline:
            persist()
            raise TimeoutError('Peak read stopped at a recoverable source-block boundary')
        y=block.jets(x)
        _,jac,eps,kappa=block.forms_at(y)
        minimum=float(np.min(jac/j0))
        require(np.isfinite(minimum) and minimum>0,'Singular chart in actual strain reading')
        area=minimum if area is None else min(area,minimum)
        chart='shoulder' if block.grid.dq[0]<0 else 'cap'
        side=int(block.grid.side[0])
        chart_sides.add((chart,side))
        for name,tensor in zip(NAMES,(eps,eps-sign*model.h*kappa/2,eps+sign*model.h*kappa/2),strict=True):
            values=profiles.strain_abs(block.s,tensor)
            require(np.isfinite(values).all(),'Nonfinite physical principal strain')
            iq,iu=np.unravel_index(np.argmax(values),values.shape)
            value=float(values[iq,iu])
            if value>rec['peak'][name]['value']:
                rec['peak'][name]=dict(value=value,location=dict(chart=chart,side=side,
                    source_q=float(block.grid.q[iq]),azimuth_deg=float(np.rad2deg(block.grid.u[iu])),
                    source_block=done,subset='odd_of_512'))
        done+=1
        if done%32==0 or done==total:persist()
    require(done==total and chart_sides=={(c,s) for c in ('shoulder','cap') for s in (-1,1)},
            'Incomplete signed G5 physical coverage')
    # Four traces are small independent reads. No old full-grid energy, gradient or tangent is repeated.
    newtr=physical_trace(model,x,512)
    require(len(newtr)==4 and {t['angular_points'] for t in newtr}=={512} and
            {(t['trace'],t['side']) for t in newtr}==
            {(label,side) for label in ('equator','original_ring') for side in (-1,1)},
            'Incomplete actual equator and material-ring trace')
    oldvalues=old['true_256_observations']
    joined={}
    for name,label in zip(NAMES,TRACE_NAMES,strict=True):
        coarse=float(oldvalues[name])
        oddpeak=rec['peak'][name]
        new=max(coarse,oddpeak['value'])
        trace_old=max(t['peaks'][label]['value'] for t in oldtr)
        trace_new=max(t['peaks'][label]['value'] for t in newtr)
        full_old=max(coarse,trace_old)
        full_new=max(new,trace_new)
        err=abs(new-coarse)
        delta=abs(full_new-full_old)
        joined[name]=dict(saved_256_source_peak=coarse,new_odd256_peak=oddpeak,
            union_512_source_peak=new,old_trace_peak=trace_old,new_trace_peak=trace_new,
            combined_256_with_traces=full_old,combined_512_with_traces=full_new,
            source_only_relative_to_fine=err/abs(new) if new else None,
            combined_absolute_difference=delta,
            combined_relative_to_fine=delta/abs(full_new) if full_new else None,
            passes_adjacent_2pct=bool(delta<=.02*abs(full_new)) if full_new else None)
    result=dict(schema='q151-K33-G5-same-field-256-to-512-absolute-strain-peaks-v1',complete=True,
        source_contract=contract,parent=request['parent'],baseline=request['baseline_256'],
        baseline_proof=oldproof,exact_original_axes=exact,
        x_sha256=radial.digest(x),h_mm=model.h,C_mm=m['C_mm'],C_over_C0=m['C_over_C0'],
        original_material_ring_q=m['original_ring_q'],source_gauss_order=5,
        original_even_256_grid_sha256=radial.digest(u256),new_odd_256_grid_sha256=radial.digest(odd.u),
        complete_512_grid_sha256=radial.digest(u512),new_source_blocks=done,
        minimum_area_ratio=min(area,oldvalues['min_area_ratio']),
        comparisons=joined,new_equator_and_original_ring_512=newtr,
        maximum_surface_abs=max(joined[k]['combined_512_with_traces'] for k in ('exterior_abs','interior_abs')),
        all_required_absolute_peaks_adjacent_pass=all(v['passes_adjacent_2pct'] is True for v in joined.values()),
        new_equilibria=0,new_deformed_Hessians=0,target_512_energy_integrals=0,target_512_gradient_integrals=0,
        portability_replay_may_read_original_first_order=True,
        accepted_256_center_and_section_unchanged=True,
        displacement_space_converged=False,source_side_brackets_verified=False,
        scope='Only the absolute membrane and separate physical-face peak sampling is refined. Exact old G5 radial nodes and the same physical field are held fixed. The 256 old full-grid peaks are reused and 256 new odd azimuths are read; the four true traces are read at 512. Finite sampled maxima and adjacent differences are not proofs of continuous maxima or a converged fold thickness.')
    radial.save(a.out/'fold_theta512_peaks.json',result)
    rec.update(complete=True,result_sha256=radial.sha(a.out/'fold_theta512_peaks.json'))
    persist()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','request'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--request-sha',required=True)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--minutes',type=float,default=240.)
    p.add_argument('--resume')
    a=p.parse_args()
    if not a.request.is_absolute():a.request=a.base/a.request
    require(radial.sha(a.request)==a.request_sha and np.isfinite(a.minutes) and a.minutes>0,
            'Different request or invalid time budget')
    request=json.loads(a.request.read_bytes())
    a.plan_sha=request['fold_plan_sha256']
    require(radial.sha(a.base/request['fold_plan'])==a.plan_sha,'Different original physical fold plan')
    a.fold_plan=json.loads((a.base/request['fold_plan']).read_bytes())
    a.angle,a.K,a.order,a.mode=90,33,5,'fold'
    a.from_block_index=a.from_block_sha=a.h_mm=a.c_fraction=None
    a.inner_target,a.force_target_N,a.curvature_target=1e-8,1e-7,3e-6
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as folder:
            tmp=Path(folder)
            a.fresh_native_grid=tmp/'native'
            a.fresh_native_grid.mkdir()
            run(a,request,tmp)
    except TimeoutError as e:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',message=str(e)))
    except Exception as e:
        radial.save(a.out/'incomplete.json',dict(status='incomplete',exception=type(e).__name__,message=str(e)))
        raise


if __name__=='__main__':
    main()
