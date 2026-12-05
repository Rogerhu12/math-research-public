"""Validate both seven-row realizations on the retained return-310 field and finish its spectrum."""
import argparse
from contextlib import ExitStack
from copy import deepcopy
from hashlib import sha256
import inspect
import json
from pathlib import Path
import traceback
from types import FunctionType
from unittest.mock import patch

import contact_H080_sync_return310_original_patch_coefficients_for_terminal_spectrum_4f20805d as typed
import numpy as np

terminal = typed.terminal
check, raw, digest, write = typed.check, terminal.raw, typed.digest, typed.write
HERE = Path(__file__).resolve()
DETAILS = ('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')
CHANNELS = ('membrane_J','bending_J','shell_J','min_area_ratio','contact_J','finger_J','total_potential_J',
            'drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm','finger_N','finger_area_mm2',
            'finger_travel_mm','amplitude_ratio','C_over_C0','projected_C_mm','projected_S_mm',
            'projected_inf','projected_l2','upper_pose_min_correlation','lower_yaw_correlation')


def model_id(contract):
    return sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()


def identity(ctrl, contract, row_sha):
    key = dict(signed_model=model_id(contract),theta_radians=float(ctrl.theta).hex(),W=raw(ctrl.W),A=row_sha,
               gap=ctrl.p.gap,end=ctrl.p.end,penalty=ctrl.p.penalty,finger_stiffness=ctrl.stiffness)
    return sha256(json.dumps(key,separators=(',',':'),sort_keys=True).encode()).hexdigest()


def control(ctrl, contract):
    return type(ctrl)(ctrl.shell,ctrl.ex,ctrl.cp,ctrl.W,ctrl.p,ctrl.theta,model_id(contract))


def array(folder, ref):
    path = folder/ref['path']
    check(digest(path)==ref['npz_sha256'],'Different registered archive '+str(path))
    with np.load(path,allow_pickle=False) as z:
        val=z['values'].copy()
    check(list(val.shape)==ref['shape'] and raw(val)==ref['raw_sha256'],'Different actual derivative '+str(path))
    return val


def collect_rows(a, frame, data, reg, ancestor, bulk, kept, added, folder, guard):
    from scipy.linalg import solve
    from q151_ritz import D
    A,W,H,audit=frame(data,reg,ancestor,bulk,kept,added,folder,guard)
    baseline=a.rows_registration['accepted_parent_rows']
    active=a.out/'field'/'control_rows'
    active.mkdir(parents=True,exist_ok=True)
    check(A.shape==(7,3555) and len(kept)==2979 and len(added)==576 and W.shape==(3555,3548),
          'Unexpected parent row or allowed-frame size')
    full=np.column_stack((A,np.zeros((7,36))))
    capture=active/'actual_seven_rows.npz'
    tmp=capture.with_suffix('.partial')
    with tmp.open('wb') as fp:
        np.savez(fp,rows=full,retained_indices=kept,new_indices=added)
    tmp.replace(capture)
    doc=dict(original=baseline,current=audit,archive_bytes=capture.stat().st_size,archive_sha256=digest(capture),
             current_full_A_sha256=raw(full),retained_input_payload_sha256=raw(data['small_A']),
             stage='captured current physical control rows')
    write(active/'rows.json',doc)
    check(audit['parent_A_raw']==baseline['parent_A_raw'] and
          audit['retained_W']==baseline['retained_W']==raw(W) and audit['retained_H0']==baseline['retained_H0']==raw(H)
          and np.array_equal(A[:,kept],data['small_A']) and np.isfinite(full).all(),
          'Changed retained rows, original W or natural matrix')
    norm=np.linalg.norm(data['small_A'],axis=1)
    new=W[:,2972:]
    # Both hosts use the same 2979 archived columns and the same 576 nonsingular allowed columns.
    derived=solve(new[added].T,-(data['small_A']@new[kept]).T).T
    row_error=np.linalg.norm(A[:,added]-derived,axis=1)/norm
    upper,lower=(bulk.frame(((bulk.grid.d<=.1*D)&(bulk.grid.side==side))[:,None]) for side in (1,-1))
    actual=np.vstack((upper,lower[-1]))
    physical=np.linalg.norm(A-actual,axis=1)/norm
    residue=np.max(np.abs((A/norm[:,None])@W),axis=1)
    doc.update(upper_six_and_lower_yaw_relative=physical.tolist(),added_relative_to_common_allowed_rows=row_error.tolist(),
               residual_on_3548_columns=residue.tolist(),retained_array_bitwise=True,
               old_reported_added_relative_to_same_allowed_rows=baseline['added_rows_relative_to_signed_nullspace'],
               sum_of_reported_added_row_residuals_at_the_common_reference=float(np.max(row_error)+baseline['added_rows_relative_to_signed_nullspace']),
               original_full_A_bytes_available_in_baseline_archive=False,stage='measured physical rows and the common allowed columns')
    write(active/'rows.json',doc)
    check(np.all(physical<2e-10) and np.max(row_error)<2e-10 and np.max(residue)<1e-7
          and baseline['added_rows_relative_to_signed_nullspace']<2e-10 and baseline['normalized_rows_times_W']<1e-7,
          'Different held row actions on the original or additional material directions')
    return A,W,H,audit


def replay(ctrl, rule, x, d, fields, ref, gs=None, projected=None):
    check(raw(x)==ref['x_sha256'] and raw(d)==ref['d_sha256'] and np.array_equal(d,np.zeros(2))
          and rule.name==ref['source_rule'],'Different actual source location or sampling')
    gs=fields['shell_gradient'] if gs is None else gs
    expected=fields['projected_total'] if projected is None else projected
    before=rule.traversals
    rule.bind_signed(x,1000.*ref['shell_J'],gs,{k:ref[k] for k in DETAILS})
    _,g,obs=ctrl.read(rule,x,d)
    _,cg,gd,_,_=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)
    ok=(rule.traversals==before and np.allclose(cg,fields['contact_gradient'],rtol=2e-7,atol=2e-8)
        and np.allclose(gd,fields['contact_travel_gradient'],rtol=2e-7,atol=2e-8)
        and np.array_equal(d,fields['fixed_gap_travel']) and np.allclose(g,expected,rtol=2e-7,atol=2e-8)
        and obs['proper_pose'] and obs['constraint_residual']<1e-7 and ref['proper_pose']
        and ctrl.allowed(obs)==ctrl.allowed(ref)
        and all(np.allclose(obs[k],ref[k],rtol=2e-7,atol=2e-8) for k in CHANNELS))
    check(ok,'Different held field, full projected gradient, finger load, torque or seven controls at '+rule.name)
    return dict(rule=rule.name,x=raw(x),d=raw(d),shell_gradient=raw(gs),projected=raw(g),
                source_traversals=rule.traversals-before,stationary=ctrl.allowed(obs),observed=obs)


def finish(args,ctrl,old,make_rule,guard,frame_t,frame_p,x512,d512,fields512,x,d,fields,t,p,g2048,obs2048,
           origin,old_axes,contract,report,path,old_folder):
    folder=args.out/'field'; audit_file=folder/'control_rows'/'control_replay.json'
    old_contract=frame_p['model_contract']
    diffs=typed.differences(old_contract,contract,'contract')
    flags=dict(W_shape=ctrl.W.shape==(3591,3584),A_shape=ctrl.A.shape==(7,3591),
               fixture=not ctrl.soft and ctrl.p.end=='sync' and ctrl.p.gap=='fixed' and not np.any(d),
               old_rule=old.name=='g5t512',origin_equal=origin==frame_t['origin'],
               axes_equal=old_axes==[(3,512,16),(5,256,32)],reconstructed_W=raw(ctrl.W)==contract['W']==old_contract['W'],
               reconstructed_H0=raw(ctrl.shell._reference)==contract['H0']==old_contract['H0'],
               current_rows_match=raw(ctrl.A)==contract['A'],original_operator_replayed=identity(ctrl,old_contract,old_contract['A'])==frame_t['operator'],
               current_operator_replayed=identity(ctrl,contract,contract['A'])==ctrl.operator_identity)
    row_record=json.loads((folder/'control_rows'/'rows.json').read_bytes())
    audit=dict(previous_failure=args.rows_registration['failed_run'],old_contract=old_contract,current_contract=contract,
               differences=diffs,checks=flags,old_operator=frame_t['operator'],current_operator=ctrl.operator_identity,
               original_axes=old_axes,origin_differences=typed.differences(frame_t['origin'],origin),
               archived_rows=row_record,source_replays={},stage='compared both 512-source contracts')
    write(audit_file,audit)
    check(all(flags.values()) and row_record['current_full_A_sha256']==contract['A'] and
          raw(ctrl.A[:,:3555])==row_record['current']['current_A_raw'] and not np.any(ctrl.A[:,3555:]),
          'Actual 512/source fixture, raw matrix, control origin or its registered physical owner differs')
    if not diffs:
        check(ctrl.operator_identity==frame_t['operator'],'Different 512 operator under literally identical contracts')
        return False
    check([v['field'] for v in diffs]==['contract.A'],
          'Difference extends beyond the seven registered rows; see control_replay.json')
    with ExitStack() as streams:
        def get(order,nt,cap):
            r=make_rule(order,nt,cap,0.)
            streams.callback(r.stream.close)
            return r
        audit['source_replays']['512']=replay(ctrl,old,x512,d512,fields512,frame_t['final'])
        contract1024=deepcopy(p['model_contract'])
        check(contract1024['physical_parent']==old_contract and identity(ctrl,contract1024,old_contract['A'])==t['operator'],
              'Different original 1024 operator or pressure frame')
        contract1024['physical_parent']=contract
        ctrl1024=control(ctrl,contract1024)
        audit['source_replays']['1024']=replay(ctrl1024,get(5,1024,32),x,d,fields,t['final'])
        candidate=get(5,2048,32)
        term=json.loads((folder/'terminal.json').read_bytes())
        progress=json.loads((folder/'progress.json').read_bytes())
        check(digest(folder/'progress.json')==args.rows_registration['progress_sha256'] and
              digest(folder/'terminal.json')==args.rows_registration['terminal_sha256'] and
              progress['model_contract']['physical_parent']==old_contract and progress['observed']==term['final']
              and term['stage']=='accepted source, independent rules and peaks' and term['operator']==terminal.OPERATOR
              and term['endpoint_sha256']==progress['state_sha256']==terminal.ENDPOINT and term['face']['grid']==[96,512]
              and set(term['source_axes'])=={'g3t2048','g5t4096'},'Different original terminal or completed source axes')
        saved_model=progress['model_contract']
        check(identity(ctrl,saved_model,old_contract['A'])==terminal.OPERATOR and
              saved_model['old_operator']==t['operator'] and saved_model['endpoint']==t['endpoint_sha256'],
              'Different actual terminal model or numerical ancestor')
        model=deepcopy(saved_model)
        model['physical_parent']=contract
        # Keep old_operator as the actual archived ancestor of this very same terminal state.
        fresh=control(ctrl,model)
        fresh.refine_contact_switch=True
        from contact_source_fixed_tile_cache_4f20805d import attach
        stats=attach(candidate.stream,args.grid_dir,args.kernel_cache_mib,
                     dict(registration=args.plan_sha256,operator=fresh.operator_identity),guard)
        streams.callback(write,args.out/'fixed_tile_stats.json',stats)
        audit['actual_model']=model
        audit['operator_mapping']={'512':[frame_t['operator'],ctrl.operator_identity],
                                   '1024':[t['operator'],ctrl1024.operator_identity],
                                   '2048':[terminal.OPERATOR,fresh.operator_identity]}
        audit['source_replays']['2048_at_1024_endpoint']=replay(fresh,candidate,x,d,fields,obs2048,g2048,
                                                         fresh.W.T@(g2048+fields['contact_gradient']))
        endpoint=folder/progress['file']
        check(progress['file']==term['endpoint'] and digest(endpoint)==terminal.ENDPOINT,'Wrong accepted numerical member')
        with np.load(endpoint,allow_pickle=False) as arr:
            last=arr['x'].copy(); travel=arr['d'].copy(); meta=json.loads(arr['metadata'].item())
        check(raw(last)==terminal.X and raw(travel)==terminal.D and
              all(meta[k]==progress[k] for k in ('model_contract','origin','rule','observed','x_sha256','d_sha256')),
              'Different physical endpoint metadata')
        ff={k:array(folder,v) for k,v in term['gradient_arrays'].items()}
        audit['source_replays']['terminal_2048']=replay(fresh,candidate,last,travel,ff,term['final'])
        for name,order,nt,cap in [('g3t2048',3,2048,16),('g5t4096',5,4096,32)]:
            axis=term['source_axes'][name]; gg=array(folder/'independent'/name,axis['shell_gradient'])
            small=get(order,nt,cap)
            audit['source_replays'][name]=replay(fresh,small,last,travel,ff,axis['actual'],gg,fresh.W.T@(gg+ff['contact_gradient']))
            check(audit['source_replays'][name]['stationary']==axis['stationary']==True,'Different independent source gate')
        check(audit['source_replays']['terminal_2048']['stationary'] and fresh.operator_identity!=terminal.OPERATOR,
              'Different held equilibrium or indistinct registered realizations')
        audit['stage']='physical rows and complete registered source forces replayed'
        write(audit_file,audit)
        prior=terminal.terminal_spectrum
        owner_scoped=FunctionType(prior.__code__,dict(prior.__globals__,OPERATOR=fresh.operator_identity),
                                  prior.__name__,prior.__defaults__,prior.__closure__)
        spec,cal=owner_scoped(fresh,fresh.spectrum,folder,candidate,last,travel,guard)
        check(spec['dimension']==len(spec['sorted_eigenvalues'])==3584 and
              abs(spec['projected_inf']-term['final']['projected_inf'])<2e-8,'Different realized terminal spectrum')
        dest=folder/'realized_control_spectrum.json'
        write(dest,dict(owner=[terminal.X,terminal.D,fresh.operator_identity],physical_endpoint=terminal.ENDPOINT,
                        retained_original_operator=terminal.OPERATOR,actual_rows_sha256=raw(fresh.A),spectrum=spec,material_calibration=cal))
        head={k:spec[k] for k in ('dimension','classification','active_side_lowest','tolerance','projected_inf')}
        report.update(stage='complete',spectrum_head=head,classification=spec['classification'],spectrum_sha256=digest(dest),
                      actual_operator=fresh.operator_identity,original_operator=terminal.OPERATOR,
                      source_terminal_sha256=digest(folder/'terminal.json'),source_replay_sha256=digest(audit_file))
        write(path,report)
        (folder/'complete_terminal_material_tangent.npz').unlink(missing_ok=True)
    old_folder.mkdir(parents=True,exist_ok=True)
    write(old_folder/'terminal.json',frame_t)
    return True


def run(a):
    import contact_H080_sync_return310_M24_pressure36_4f20805d as producer
    # Frozen shell imports are performed by the original worker, after its own source recovery.
    check(digest(a.row_registration)==a.row_registration_sha256,'Changed control realization registration')
    a.rows_registration=json.loads(a.row_registration.read_bytes())
    for name,expected in a.rows_registration['implementations'].items():
        check(digest(HERE.with_name(name))==expected,'Different retained source '+name)
    base=terminal.original
    code=inspect.getsource(base.run)
    first='doc,_,_,_,frame_t,frame_p,s=receive('
    old='        checked(ctrl.W.shape==(3591,3584) and ctrl.A.shape==(7,3591)'
    check(code.count(first)==code.count(old)==1,'Changed original 512-field or control dispatch')
    code=code.replace(first,'doc,x512,d512,fields512,frame_t,frame_p,s=receive(')
    inject="""        if realization(a,ctrl,old,make_rule,guard,frame_t,frame_p,x512,d512,fields512,x,d,fields,t,p,g2048,obs2048,
                       origin,old_axes,contract,report,path,old_folder):
            return frame_t
"""
    environment=dict(base.run.__globals__,restore=lambda args,owner:base.restore(args,owner),realization=finish)
    exec(compile(code.replace(old,inject+old),str(HERE)+'::original_run','exec'),environment)
    original_frame=producer.original_frame
    with ExitStack() as stack:
        stack.enter_context(patch.object(producer,'original_frame',lambda *v:collect_rows(a,original_frame,*v)))
        stack.enter_context(patch.object(base,'run',environment['run']))
        stack.enter_context(patch.object(typed,'HERE',HERE))
        return typed.run(a)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out','resume','patch-registration','row-registration'):
        p.add_argument('--'+k,type=Path,required=True)
    for k in ('plan','resume','patch-registration','row-registration'):
        p.add_argument('--'+k+'-sha256',required=True)
    p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--kernel-cache-mib',type=float,default=14000.)
    p.add_argument('--tile-rings',type=int,default=4)
    args=p.parse_args()
    try:raise SystemExit(run(args))
    except Exception as exc:
        write(args.out/'failure_terminal_spectrum.json',dict(type=type(exc).__name__,message=str(exc),
              traceback=traceback.format_exc()[-4500:]))
        raise
