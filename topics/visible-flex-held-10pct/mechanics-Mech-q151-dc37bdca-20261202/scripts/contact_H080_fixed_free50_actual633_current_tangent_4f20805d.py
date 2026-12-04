"""Continue the 0.8 mm fixed/free fingertip refinement from its signed 633-coordinate G5 budget iterate."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import sys
import traceback
from zipfile import ZipFile

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np

BASE=Path(__file__).resolve().parents[1]


def require(condition,message):
    if not condition:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def raw(array):
    return sha256(np.ascontiguousarray(array).tobytes()).hexdigest()


def write(path,obj):
    path.parent.mkdir(exist_ok=True,parents=True)
    stage=path.with_suffix(path.suffix+'.tmp')
    stage.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
    stage.replace(path)


def verify(q,r,z):
    require((r['run_id'],r['case'],r['source_sha'],r['script_sha256'],r['solver_step']) ==
            (str(q['run']),q['case'],q['source_sha'],q['producer_sha256'],'failure') and
            q['original_args']==r['job']['args'], 'Different real fingertip refinement')
    def read(name):
        data=z.read(name)
        require(sha256(data).hexdigest()==q['members'][name]==r['outputs'][name]['sha256'] and
                len(data)==r['outputs'][name]['bytes'], 'Different member '+name)
        return data
    summary,ptr,capture,failure=[json.loads(read(n)) for n in
              ('fingertip_summary.json','field/progress.json','captured_native_replay.json','failure_small.json')]
    c=ptr['model_contract'];obs=ptr['observed']
    require(summary['stage']=='accepted actual G5 field' and failure['error']=='TimeoutError' and
            'contact_selected_phase_gradient_polish' in failure['traceback'] and
            summary['plan_sha256']==q['original_plan_sha256'] and summary['producer_sha256']==q['producer_sha256'] and
            summary['current']==obs and summary['new_contract']==c and
            (summary['theta_deg'],summary['shell_coordinates'],summary['shell_allowed'],summary['complete_allowed'])==
            (50,639,633,633) and summary['old']['source_rule']==summary['first']['source_rule']=='g5t512' and
            summary['original_pad']==[48,1536] and summary['target_pad']==[96,3072] and
            c['penalty']==128. and c['fixed_gap'] and c['spring_travel_coordinates']==0 and ptr['origin']['index']==10 and
            ptr['origin']['theta_deg']==50. and
            summary['capture_files']==capture['native_array_count']==84 and
            summary['native_replay_sha256']==q['members']['captured_native_replay.json'] and
            summary['old']['x_sha256']==summary['first']['x_sha256'] and summary['initial_shell_traversals']==0,
            'Different integration axis, source gradient, two spring displacements or latest budget stage')
    native={k:summary['frame_sha256'][v] for k,v in (('A','A_free'),('W','W_free'),('H0','H0'))}
    require(all(c[k]==h for k,h in native.items()) and isinstance(c['new_reference_weight_hashes'],list)
            and c['old_reference_weight_hashes']==q['old_weights'] and c['new_reference_weight_hashes']==q['fine_weights']
            and (len(c['old_reference_weight_hashes']),len(c['new_reference_weight_hashes']))==(13,25),
            'Different common native frame or moving-pad weights')
    f='field/'+ptr['file'];require(q['members'][f]==ptr['state_sha256'],'Different accepted state member')
    with np.load(BytesIO(read(f)),allow_pickle=False) as d:
        x=d['x'].copy();travel=d['d'].copy();xm=json.loads(d['metadata'].item())
    f='field/saved_g5_'+ptr['x_sha256']+'.npz'
    with np.load(BytesIO(read(f)),allow_pickle=False) as d:
        gs=d['gradient'].copy();gm=json.loads(d['metadata'].item())
    contract_sha=sha256(json.dumps(c,sort_keys=True).encode()).hexdigest()
    require((x.shape,travel.shape,gs.shape)==((639,),(2,),(639,)) and
            gm['owner']==contract_sha and raw(x)==gm['x']==ptr['x_sha256']==xm['x_sha256']==obs['x_sha256'] and
            raw(travel)==ptr['d_sha256']==xm['d_sha256']==obs['d_sha256'] and
            raw(gs)==gm['g']==summary['accepted_gradient_sha256'] and ptr['origin']==xm['origin'] and
            c==xm['model_contract'] and obs==xm['observed'] and ptr['rule']==xm['rule']=='g5t512' and
            not np.any(travel) and np.array_equal(travel,obs['finger_travel_mm']) and abs(gm['Nmm']-1000.*obs['shell_J'])<2e-10,
            'The signed current material gradient and moves do not belong to the same fine-pad iterate')
    result=dict(run=q['run'],case=q['case'],source_sha=q['source_sha'],artifact_id=q['artifact_id'],
       zip_sha256=q['zip_sha256'],run_sha256=q['receipt_sha256'],member_hashes=q['members'],
       actual_original=summary['old'],same_field_finer_fingertips=summary['first'],last_budget_state=obs,
       captured_native_arrays=84,old_allowed_spectrum=summary['former_spectrum'],old_finger_vectors=summary['old_vectors'],
       actual_frame=native,contract_sha256=contract_sha,allowed_operator_sha256=obs['operator_identity'],
       snapshot_sha256=ptr['state_sha256'],x_sha256=raw(x),travel_sha256=raw(travel),material_gradient_sha256=raw(gs),
       scope='The current iterate exceeds the full 2e-5 residual gate. This comparison is at fixed displacement space and fixed penalty. The corrected fine-grid fields, peaks and spectrum are pending.')
    return result,x,travel,gs,gm


def main(a):
    require(digest(a.registration)==a.registration_sha256,'Different actual budget registration')
    q=json.loads(a.registration.read_bytes())
    if a.verify_only:
        require(digest(a.run_json)==q['receipt_sha256'] and a.zip.stat().st_size==q['zip_bytes'] and
                digest(a.zip)==q['zip_sha256'],'Different received official archive')
        with ZipFile(a.zip) as z:result,*_=verify(q,json.loads(a.run_json.read_bytes()),z)
        write(a.out/'accepted_fingertip_budget.json',result)
        return 0
    import contact_H080_fixed_free50_phase_finer_fingers_4f20805d as original
    import contact_resume_4f20805d as recovery
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    from contact_source_fixed_tile_cache_4f20805d import attach
    require(digest(Path(original.__file__))==q['producer_sha256'] and
            digest(Path(attach.__code__.co_filename))==q['sample_cache_sha256'], 'Different signed source and sampling operator')
    r,z=branch_archive(q,a.grid_dir/'partial')
    with z:result,x,d,gs,gm=verify(q,r,z)
    write(a.out/'accepted_fingertip_budget.json',result)
    freeze=recovery.freeze;undo=[];work={}
    def install_search(folder,model):
        frozen,files=freeze(folder,model)
        # Import the two numerical routines only after the authentic six model files exist.
        sys.path.insert(0,str(frozen))
        try:
            import contact_selected_phase_gradient_polish_4f20805d as gradient_search
            import contact_material_family_source_field_4f20805d as solver
            from contact_measured_force_phase_continue_4f20805d import save_gradient
        finally:sys.path.pop(0)
        require(digest(Path(solver.__file__))==q['terminal_solver_sha256'],'Different true deformed Newton implementation')
        original_snapshot=solver.snapshot
        def actual_current(control,rule,xx,dd,v,keep,event,guard):
            require((control.W.shape,control.soft,control.p.end)==((639,633),False,'free') and
                    control.operator_identity==result['allowed_operator_sha256'] and
                    raw(xx)==raw(x) and raw(dd)==raw(d) and rule.name=='g5t512' and rule.traversals==0 and
                    raw(rule.values[raw(xx)][1])==raw(gs) and v[1].shape==(633,) and
                    v[2]['proper_pose'] and v[2]['constraint_residual']<1e-7,'Different accepted fine-pad point')
            columns=('projected_inf','projected_l2','finger_N','finger_travel_mm','finger_J','contact_J','shell_J',
                     'membrane_J','bending_J','total_potential_J','amplitude_ratio','upper_drive_torque_Nm','lower_drive_torque_Nm')
            require(all(np.allclose(v[2][k],result['last_budget_state'][k],rtol=2e-7,atol=2e-8) for k in columns),
                    'The fixed pad forces and saved G5 material do not replay')
            work['rule']=rule
            work['cache']=attach(rule.stream.stream,a.grid_dir,a.kernel_cache_mib,
                                 dict(operator=control.operator_identity,plan=a.registration_sha256),guard)
            write(a.out/'accepted_fine_pad_replay.json',dict(actual=v[2],gradient_shape=list(v[1].shape),material_traversals=rule.traversals))
            event(dict(kind='enter_true_current_tangent',x=raw(xx),d=raw(dd),residual=v[2]['projected_inf']))
            return xx,dd,v
        def checkpoint(folder,xx,dd,origin,model,rule_name,observed):
            rule=work.get('rule')
            require(rule is not None and raw(xx) in rule.values and observed['operator_identity']==result['allowed_operator_sha256'],
                    'No signed current material derivative at the accepted Newton point')
            u,g,parts=rule.values[raw(xx)]
            latest=save_gradient(folder,xx,u,g,parts,result['contract_sha256'])
            ptr=original_snapshot(folder,xx,dd,origin,model,rule_name,observed)
            for item in folder.glob('saved_g5_*.npz'):
                if item!=latest:item.unlink()
            write(a.out/'advanced_accepted_field.json',dict(snapshot=ptr['state_sha256'],x=raw(xx),d=raw(dd),gs=raw(g),observed=observed))
            return ptr
        undo.extend([(gradient_search,'correct',gradient_search.correct),(solver,'snapshot',solver.snapshot)])
        gradient_search.correct=actual_current;solver.snapshot=checkpoint
        return frozen,files
    args=argparse.Namespace(plan=BASE/q['original_plan'],plan_sha256=q['original_plan_sha256'],
         resume=a.registration,resume_sha256=a.registration_sha256,out=a.out,grid_dir=a.grid_dir,cache=a.cache,
         kernel_cache_mib=0.,tile_rings=a.tile_rings,minutes=a.minutes,read_initial_only=False,check_native_only=False)
    recovery.freeze=install_search
    try:return original.run(args)
    finally:
        recovery.freeze=freeze
        for mod,k,v in reversed(undo):setattr(mod,k,v)
        if 'cache' in work:write(a.out/'immutable_sample_cache.json',work['cache'])


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('registration','out'):p.add_argument('--'+n,type=Path,required=True)
    p.add_argument('--registration-sha256',required=True)
    for n in ('cache','grid-dir','zip','run-json'):p.add_argument('--'+n,type=Path)
    p.add_argument('--verify-only',action='store_true');p.add_argument('--kernel-cache-mib',type=float,default=14000.)
    p.add_argument('--minutes',type=float,default=270.);p.add_argument('--tile-rings',type=int,default=4)
    a=p.parse_args()
    try:raise SystemExit(main(a))
    except Exception as exc:
        write(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc()[-3800:]))
        raise
