"""Continue the actual original-64-ring K49/G5 fold to K65, then verify its own G3/G5 source centers."""
import argparse
from copy import copy
import json
from pathlib import Path
import shutil
import tempfile
import time

import numpy as np

import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as sources
import amplitude_radial_equilibrium_4f20805d as radial
import fold_source_center_4f20805d as fold
import fold_source_checkpoint_4f20805d as cp
from fold_source_K33_from_G5_4f20805d import portable

require=fold.require
STAGES=('G3','G5')


def embedded(a,state,proof):
    """Zero-extend an accepted K49 field into K65 and sign it only as an unassessed G3 seed."""
    old_x,old_meta,old_evidence=cp.load_state(state,radial.sha(state),fold.SCHEMA,a.plan_sha)
    fold.trusted_parent(old_meta)
    require(old_meta['K']==49 and old_meta['order']==5,'A solved original K49/G5 center is required')
    plan=a.fold_plan
    seed=fold.FreeShell(a.cache,*plan['original_grid'],plan['seed_h_mm'],grid_dir=a.fresh_native_grid)
    old=fold.nested_shell(seed,49)
    old._geom=fold.Q151Geometry.from_cache(a.cache)
    rich=fold.nested_shell(old,65)
    # The parent was separately restored or physically replayed by the existing portable reader.
    raw=cp.grid_identity(rich)
    require(raw==old_meta['native_grid'],'New seed and checked K49 parent have different quadrature')
    fold.wall(rich,plan['seed_h_mm'])
    y,transfer=nested.transfer(old,rich,old_x,{'degree':90.})
    idx=cp.indices_for_parent(rich,49)
    added=np.ones(rich.size,dtype=bool)
    added[idx]=False
    require(np.array_equal(y[idx],old_x) and np.count_nonzero(y[added])==0 and
            rich.size-old.size==16*33,'A retained coefficient changed or a new one was nonzero')
    off,A=rich.projected_equator(np.deg2rad(90.))
    gauges=np.asarray(old_evidence['gauge'])
    Q=np.linalg.qr(gauges.T,mode='reduced')[0]
    Qr=np.linalg.qr(rich.gauge[:,idx].T,mode='reduced')[0]
    gauge_sub=float(np.linalg.norm(Q-Qr@(Qr.T@Q),ord=2))
    gauge_row=cp.max_relative(rich.gauge[:,idx],gauges)
    marker=cp.max_relative(A[:,idx],old_evidence['control_rows'])
    off_gap=float(np.max(abs(off-old_evidence['offset'])))
    jets=cp.sampled_jets(rich,y)
    six=[cp.max_relative(a,b) for a,b in zip(old_evidence['jets'],jets,strict=True)]
    # Independent native natural-Hessian actions on three retained and three
    # target probes. The source Hessian of K49 is neither assembled nor reevaluated.
    action=rich.hessian_action(np.zeros(rich.size))
    rep=np.zeros((rich.size,3))
    rep[idx]=cp.reference_probes(old.size)
    old_actions=np.column_stack([action(z)[idx] for z in rep.T])
    ref_error=cp.max_relative(old_actions,old_evidence['reference_actions'])
    target_actions=np.column_stack([action(z) for z in cp.reference_probes(rich.size).T])
    err=float(np.max(abs(off+A@y-[old_meta['C_mm'],0.])))
    pose=float(np.max(abs(rich.gauge@y)))
    require(max(six)<=1e-9 and gauge_sub<=1e-9 and gauge_row<=1e-9 and marker<=1e-10 and
            off_gap<=1e-9 and ref_error<=1e-9 and err<1e-8 and pose<1e-8,
            'Physical material ring, frame, source jets, or retained natural stiffness changed')
    evidence=dict(gauge=rich.gauge,control_rows=A,offset=off,reference_actions=target_actions,jets=jets)
    identity=nested.signature(dict(parent=radial.sha(state),request=a.request_sha,embedded=radial.digest(y),
                                  status='unassessed_K65_G3_seed'))
    meta=dict(schema=fold.SCHEMA,plan_sha256=a.plan_sha,source_sha256=old_meta['source_sha256'],
        native_grid=raw,M=5,K=65,order=3,angle_deg=90.,mode='fold',status='unassessed_K65_G3_seed',
        h_mm=old_meta['h_mm'],C_mm=old_meta['C_mm'],C_over_C0=old_meta['C_over_C0'],
        original_ring_q=rich.grid.q[rich.rings].tolist(),natural_C_mm=rich.natural_C,
        solver_tolerances=old_meta['solver_tolerances'],reference_seed_h_mm=plan['seed_h_mm'],
        latest_observation=None,trace=[],run_identity=identity,parent=proof)
    path=cp.save_state(a.out/'embedded_K65_initial',y,meta,evidence)
    checksum=radial.sha(path)
    y2,m2,_=cp.load_state(path,checksum,fold.SCHEMA,a.plan_sha)
    require(np.array_equal(y,y2) and m2['latest_observation'] is None and m2['status']==meta['status'],
            'Unassessed K65 identity changed')
    record=dict(actual_K49_parent=proof,physical_nesting=transfer,retained_exact_coefficients=old.size,
        added_zero_coefficients=int(np.count_nonzero(added)),old_frame_allowed_projector_error=gauge_sub,
        old_gauge_rows_relative=gauge_row,old_ring_rows_relative=marker,old_ring_offset_abs_mm=off_gap,
        old_six_jet_evidence_relative=six,old_natural_three_HVP_relative=ref_error,
        control_error_mm=err,gauge_inf=pose,h_mm=old_meta['h_mm'],C_mm=old_meta['C_mm'],
        embedded_x_sha256=radial.digest(y),embedded_npz_sha256=checksum,
        target_seed_stationarity_claimed=False,source_equilibria_recomputed=0,source_Hessian_assemblies=0)
    radial.save(a.out/'actual_K49_to_unassessed_K65_transfer.json',record)
    return path,checksum


def original(a,request,tmp):
    p=request['parent']
    require(radial.sha(a.base/request['previous_driver'])==request['previous_driver_sha256'],
            'The signed K49 continuation source changed')
    run,attempt,case,_,_=p['producer'].split('/')
    official=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    require(radial.sha(official)==p['receipt_sha256'],'Different actual K49 source manifest')
    mf=json.loads(official.read_bytes())
    name=p['state_member']
    docs=(p['document'],p['rule_pair'],name)
    folder,proof=sources.fetch_members(a,p['producer'],docs,tmp)
    require(proof['receipt_sha256']==p['receipt_sha256'] and
            proof['members']==dict(zip(docs,[p['document_sha256'],p['rule_pair_sha256'],p['npz_sha256']],strict=True))
            and mf['outputs'][name]['npy_raw_payload_sha256']['x.npy']==p['x_sha256'],
            'Different K49 checkpoint identity')
    state=folder/name
    x,m,e=cp.load_state(state,p['npz_sha256'],fold.SCHEMA,a.plan_sha)
    progress=json.loads((folder/p['document']).read_bytes())
    pair=json.loads((folder/p['rule_pair']).read_bytes())
    require(pair['source_rule_center_qualified'] and pair['both_center_equations_solved'] and
            pair['centers']['G5']['checkpoint_file']==name and pair['centers']['G5']['x_sha256']==p['x_sha256']
            and 'G5/'+progress['checkpoint_file']==name and progress['checkpoint_sha256']==p['npz_sha256']
            and progress['x_sha256']==m['x_sha256']==p['x_sha256'] and m['K']==49 and m['order']==5 and
            m['mode']=='fold' and m['angle_deg']==90 and m['h_mm']==p['h_mm'] and m['C_mm']==p['C_mm'],
            'The original K49 field or controlled shape differs')
    fold.trusted_parent(m)
    portable_state,sha=portable(a,a.fold_plan,(state,x,m,e,proof),'original_K49_G5',True)
    verified=dict(proof=proof,original_state_sha256=p['npz_sha256'],portable_state_sha256=sha,
                  unchanged_original_x_sha256=m['x_sha256'])
    a.from_state,a.from_sha=embedded(a,portable_state,verified)
    return m,verified


def resumed(a,tmp,contract):
    if not a.resume:return
    run,attempt,case,_,_=a.resume.split('/')
    path=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    manifest=json.loads(path.read_bytes())
    require(manifest['script_sha256']==radial.sha(Path(__file__)),'Different K65 continuation entry')
    folder,_=sources.fetch_members(a,a.resume,['continuation_identity.json'],tmp)
    identity=json.loads((folder/'continuation_identity.json').read_bytes())
    require(identity['contract']==contract,'Different actual parent or requested physical continuation')
    names=[name for name in manifest['outputs'] if name.startswith(('G3/','G5/')) or
           name in ('pending_source_G3.json','pending_source_G5.json')]
    if names:
        root,proof=sources.fetch_members(a,a.resume,names,tmp)
        for name in names:
            dst=a.out/name
            dst.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(root/name,dst)
        recovered_pending=[]
        for label in STAGES:
            stage=a.out/label
            marker=stage/'segment_parent.json'
            if (stage/'progress.json').is_file():
                continue
            pending_record=a.out/f'pending_source_{label}.json'
            source_marker=marker if marker.is_file() else pending_record
            if not source_marker.is_file():
                continue
            info=json.loads(source_marker.read_bytes())
            relative=Path(info['retained_segment'])
            require(len(relative.parts)==2 and relative.parts[0]=='retained_sources' and
                    relative.parts[1].startswith(label+'_segment') and
                    relative.parts[1][len(label+'_segment'):].isdigit(),
                    'Invalid retained source segment path')
            prefix=relative.as_posix()+'/'
            extra=[name for name in manifest['outputs'] if name.startswith(prefix)]
            require(prefix+'progress.json' in extra,'The interrupted new segment lost its retained source pointer')
            bank,bank_proof=sources.fetch_members(a,a.resume,extra,tmp)
            for name in extra:
                target=a.out/name
                target.parent.mkdir(parents=True,exist_ok=True)
                shutil.copy2(bank/name,target)
            stage.mkdir(parents=True,exist_ok=True)
            if not marker.is_file():
                shutil.copy2(source_marker,marker)
            recovered_pending.append(dict(stage=label,retained_segment=relative.as_posix(),
                                           files=len(extra),proof=bank_proof))
        radial.save(a.out/'restored_stage_files.json',dict(proof=proof,source_run=run,files=len(names),
            pending_segments=recovered_pending,
            scope='Only the original source work and fields are retained. A partial state is not relabeled as a solved parent.'))


def state(folder,a):
    pointer=folder/'progress.json'
    if not pointer.is_file():return None
    doc=json.loads(pointer.read_bytes())
    path=folder/doc['checkpoint_file']
    require(radial.sha(path)==doc['checkpoint_sha256'],'Changed saved stage coefficient payload')
    x,m,e=cp.load_state(path,doc['checkpoint_sha256'],fold.SCHEMA,a.plan_sha)
    require(m['K']==65 and m['mode']=='fold' and m['angle_deg']==90 and
            m['status']==doc['status'] and m['x_sha256']==doc['x_sha256'],
            'Different saved target space or progress pointer')
    return path,x,m,e,dict(restored_stage=str(folder.name),checkpoint_sha256=doc['checkpoint_sha256'])


def current(a,candidate,tag,replay):
    path,digest=portable(a,a.fold_plan,candidate,tag,replay)
    # The generic transfer helper's no-replay annotation names its original G5 workflow.
    # Here an interrupted K65 field is simply a signed, potentially nonstationary iterate.
    if not replay:
        p=a.out/(tag+'_parent_transfer.json')
        doc=json.loads(p.read_bytes())
        doc.pop('same_run_G5_validation_file',None)
        doc.update(physical_model_validation='original_K49_G5_parent_transfer.json',
                   partial_field_stationarity_asserted=False,
                   scope='Preserve the signed partial Cartesian coefficients and physical controls; the source solver must assess them.')
        radial.save(p,doc)
    return path,digest


def solve_stage(a,name,seed):
    out=a.out/name
    out.mkdir(exist_ok=True)
    previous=state(out,a)
    old_bank=None
    pending=None
    marker=out/'segment_parent.json'
    pending_record=a.out/f'pending_source_{name}.json'
    if not marker.is_file() and pending_record.is_file():
        marker=pending_record
    if previous is None and marker.is_file():
        info=json.loads(marker.read_bytes())
        rel=Path(info['retained_segment'])
        require(len(rel.parts)==2 and rel.parts[0]=='retained_sources' and
                rel.parts[1].startswith(name+'_segment') and
                rel.parts[1][len(name+'_segment'):].isdigit(),'Invalid pending segment path')
        pending=a.out/rel
        require(radial.sha(pending/'progress.json')==info['original_progress_sha256'],
                'The retained source pointer changed before the new segment saved a field')
        previous=state(pending,a)
        require(previous is not None and radial.sha(previous[0])==info['original_checkpoint_sha256'] and
                previous[2]['x_sha256']==info['original_x_sha256'] and
                previous[2]['status']==info['original_status'],'Different pending physical field')
        old_bank=pending/'source_block_receipts.json'
        bank_sha=radial.sha(old_bank) if old_bank.is_file() else None
        require(bank_sha==info['retained_block_index_sha256'],'Different pending immutable block bank')
    if previous is not None:
        require(previous[2]['order']==int(name[1:]),'Saved source order differs')
        if previous[2]['status']=='solved':
            fold.trusted_parent(previous[2])
            return previous
        require(previous[2]['status'] in ('assembling_source_section','assessed_source_section','outer_iteration_budget'),
                'Prior target field stopped for a physical reason, not a resumable numerical budget')
        if pending is not None:
            # Continue the same retained source after interruption before the first new pointer.
            chosen=previous
        else:
            # A continuation seed has a new run identity. Keep its old progress and
            # all block-index files immutable, and write the new segment elsewhere.
            root=a.out/'retained_sources'
            root.mkdir(exist_ok=True)
            serial=1
            bank=root/f'{name}_segment{serial:03d}'
            while bank.exists():
                serial+=1
                bank=root/f'{name}_segment{serial:03d}'
            relative_state=previous[0].relative_to(out)
            old_index=out/'source_block_receipts.json'
            info=dict(
                retained_segment=str(bank.relative_to(a.out)),
                original_progress_sha256=radial.sha(out/'progress.json'),
                original_checkpoint_sha256=radial.sha(previous[0]),
                original_x_sha256=previous[2]['x_sha256'],
                original_status=previous[2]['status'],
                retained_block_index_sha256=radial.sha(old_index) if old_index.is_file() else None,
                old_progress_and_block_indices_writable=False,
                new_solver_output=str(out.relative_to(a.out)))
            # Write intent before the atomic directory rename. If interrupted
            # before any canonical pointer is saved, the exact old bank remains recoverable.
            radial.save(a.out/f'pending_source_{name}.json',info)
            out.rename(bank)
            out.mkdir()
            chosen=(bank/relative_state,*previous[1:])
            old_bank=bank/'source_block_receipts.json'
            radial.save(out/'segment_parent.json',info)
        path,digest=current(a,chosen,name+'_partial',False)
    else:
        chosen=seed
        path,digest=current(a,chosen,name+'_seed',True)
    child=copy(a)
    child.out=out
    child.order=int(name[1:])
    child.from_state,child.from_sha=path,digest
    block_index=old_bank
    child.from_block_index=block_index if block_index is not None and block_index.is_file() else None
    child.from_block_sha=radial.sha(child.from_block_index) if child.from_block_index is not None else None
    try:
        fold.run(child,a.fold_plan)
    finally:
        fold.save_block_manifest(out)
    return state(out,a)


def center(candidate,root):
    p,x,m,e,proof=candidate
    o=m['latest_observation']
    return dict(status=m['status'],checkpoint_file=str(p.relative_to(root)),
        checkpoint_sha256=radial.sha(p),x_sha256=m['x_sha256'],h_mm=m['h_mm'],C_mm=m['C_mm'],
        C_over_C0=m['C_over_C0'],order=m['order'],K=m['K'],
        original_ring_q=m['original_ring_q'],observation=o)


def compare(a,b,names):
    result={}
    for k in names:
        lo,hi=float(a[k]),float(b[k])
        delta=abs(hi-lo)
        result[k]=dict(coarse=lo,fine=hi,absolute_difference=delta,
                       relative_to_abs_fine=delta/abs(hi) if hi else None,
                       passes_2pct=bool(delta<=.02*abs(hi)) if hi else None)
    return result


def run(a,request,tmp):
    original_meta,proof=original(a,request,tmp)
    first_path=a.from_state
    first_sha=a.from_sha
    ox,om,oe=cp.load_state(first_path,first_sha,fold.SCHEMA,a.plan_sha)
    initial=(first_path,ox,om,oe,proof)
    contract=nested.signature(dict(request=a.request_sha,script=radial.sha(Path(__file__)),
        physical_source=original_meta['source_sha256'],original_parent=request['parent'],
        model_plan=a.plan_sha,target_K=65,source_orders=[3,5],original_grid=a.fold_plan['original_grid'],
        source_rule_angular_points=128))
    resumed(a,tmp,contract)
    radial.save(a.out/'continuation_identity.json',dict(contract=contract,request_sha256=a.request_sha,
        source_script_sha256=radial.sha(Path(__file__)),original=proof,target_K=65,
        unchanged_native_material_ring=True,original_native_equilibria_recomputed=False))
    stages={}
    g3=solve_stage(a,'G3',initial)
    if g3 is None:
        raise ValueError('The G3 stage produced no recoverable physical field')
    stages['G3']=center(g3,a.out)
    if g3[2]['status']!='solved':
        radial.save(a.out/'rule_pair.json',dict(schema='q151-actual-K49-to-K65-source-centers-v1',
            contract=contract,centers=stages,both_center_equations_solved=False,spatial_convergence_verified=False,
            source_side_brackets_verified=False))
        return
    fold.trusted_parent(g3[2])
    g5=solve_stage(a,'G5',g3)
    require(g5 is not None,'The G5 stage produced no recoverable physical field')
    stages['G5']=center(g5,a.out)
    common=('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')
    comparisons=None
    spatial=None
    solved=g5[2]['status']=='solved'
    if solved:
        fold.trusted_parent(g5[2])
        comparisons=compare(g3[2]['latest_observation'],g5[2]['latest_observation'],common)
        comparisons.update(compare(g3[2],g5[2],('h_mm','C_mm')))
        spatial=compare(original_meta['latest_observation'],g5[2]['latest_observation'],common)
        spatial.update(compare(original_meta,g5[2],('h_mm','C_mm')))
    out=dict(schema='q151-actual-K49-to-K65-source-centers-v1',contract=contract,
        original=request['parent'],source_plan_sha256=a.plan_sha,request_sha256=a.request_sha,
        centers=stages,both_center_equations_solved=solved,source_rule_G3_G5=comparisons,
        original_K49_to_actual_K65_G5=spatial,
        critical_thickness_spatial_adjacent_2pct=(spatial['h_mm']['passes_2pct'] if spatial is not None else None),
        critical_thickness_certified=False,
        center_energy_and_strain_at_their_own_thickness={k:spatial[k] for k in common} if spatial is not None else None,
        source_rule_center_qualified=bool(solved and all(v['passes_2pct'] is True for v in comparisons.values())),
        all_sampled_center_observables_and_h_adjacent_2pct=bool(solved and all(v['passes_2pct'] is True for v in spatial.values())),
        source_rule_critical_h_adjacent_2pct=(comparisons['h_mm']['passes_2pct'] if comparisons is not None else None),
        complete_target_fixed_sections_computed=all(
            t['observation'] is not None and t['observation'].get('x_sha256')==t['x_sha256'] and
            t['observation'].get('all_fixed_coefficients')==2152 and
            t['observation'].get('fixed_section_lambda_min') is not None for t in stages.values()),
        target_space_angular_peak_axis_verified=False,source_side_brackets_verified=False,
        spatial_convergence_verified=False,original_native_equilibria_recomputed=False,
        scope='Both real source centers use the original 64-ring material controls and the same 128-angle source rule as their K49/G5 parent. The critical-thickness adjacent test only compares h. Observables at the two changing critical thicknesses are additional center measurements. All old displacement directions are retained in K65. The target angular peak read and actual lower/upper thickness branches are independent remaining checks; no continuum proof or converged physical critical thickness is claimed.')
    radial.save(a.out/'rule_pair.json',out)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','request'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--request-sha',required=True)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--minutes',type=float,default=255.)
    p.add_argument('--resume')
    a=p.parse_args()
    if not a.request.is_absolute():a.request=a.base/a.request
    require(radial.sha(a.request)==a.request_sha and np.isfinite(a.minutes) and a.minutes>0,
            'Different actual K49 parent request or invalid time budget')
    request=json.loads(a.request.read_bytes())
    require(request['target_K']==65 and request['source_orders']==[3,5] and request['source_angular_points']==128,
            'Different intended displacement or source axis')
    a.plan_sha=request['fold_plan_sha256']
    require(radial.sha(a.base/request['fold_plan'])==a.plan_sha,'Different original 64-ring source model')
    a.fold_plan=json.loads((a.base/request['fold_plan']).read_bytes())
    require(a.fold_plan['angle_deg']==90,'Different fold angle')
    a.angle,a.K,a.order,a.mode=90,65,3,'fold'
    a.from_block_index=a.from_block_sha=a.h_mm=a.c_fraction=None
    a.inner_target,a.force_target_N,a.curvature_target=1e-8,1e-7,3e-6
    a.outer_steps,a.inner_steps=12,8
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    fold.verify_one_ulp_replay()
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
    finally:
        for name in STAGES:
            path=a.out/name
            if path.is_dir():fold.save_block_manifest(path)


if __name__=='__main__':
    main()
