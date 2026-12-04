"""Keep the signed independent spring coordinates during a measured native phase-frame replay."""
from pathlib import Path
import json
import numpy as np
from contact_F15_30deg_fine_4f20805d import check,digest,raw,save,snapshot
from contact_measured_phase_frame_equivalence_4f20805d import classify,observe,capture


def comparable(owner):
    return dict(coordinates=owner['old_grid'],phase=dict(added=sorted(owner['new_chart']),native_coefficients=owner['new_chart']),
                parent_matrices=owner['parent_matrices'],source_geometry=owner['geometry'],plan=owner['plan'])


def physical_checks(old,fine,geom,H,A,W,guard,out):
    from contact_F15_append_direct_midphases_4f20805d import normalized_source_probes
    from q151_ritz import D
    p=normalized_source_probes(old,fine,geom)
    info=dict(normalized_direct_six_jet_comparison={k:p[k] for k in ('columns','threshold','passed')},natural_actions=[])
    def emit():save(out/'physical_frame_audit.json',info)
    emit();check(p['passed'],'Current normalized direct shape functions fail the source six-jet comparison')
    grid=old.grid
    natural_checks=[]
    for chart,select in (('shoulder',grid.dq<0),('cap',grid.dq>=0)):
        for side in (1,-1):
            sq=np.zeros(6);den=np.zeros(6);peak=np.zeros(6)
            rows=np.flatnonzero(select&(grid.side==side))
            for first in range(0,len(rows),2):
                guard();idx=rows[first:first+2]
                truth=np.asarray(geom.jets(chart,grid.q[idx],grid.u,side=side,markers=True))*old.scale*150/geom.height
                delta=truth-grid.y0[:,idx];axes=(1,2,3)
                sq+=np.sum(delta**2,axis=axes);den+=np.sum(truth**2,axis=axes)
                peak=np.maximum(peak,np.max(abs(delta),axis=axes))
            relative=np.sqrt(sq/np.maximum(den,np.finfo(float).tiny))
            natural_checks.append(dict(chart=chart,side=side,rows=len(rows),u_nodes=grid.nt,
                                       max_abs_by_jet=peak.tolist(),relative_L2_by_jet=relative.tolist()))
            info['natural_direct_separate_jets']=natural_checks;emit()
            check(np.max(relative)<1e-7,'Current natural geometry does not reproduce the six source jets')
    n=fine.size
    check((old.size,n)==(627,639) and H.shape==(n,n) and A.shape[0] in (6,7) and A.shape[1]==n and W.shape==(n,n-len(A)),'Different source hand frame')
    action=fine.hessian_action(np.zeros(n))
    for j in list(range(n-12,n))+[-1,-2]:
        guard()
        if j>=0:
            v=np.zeros(n);v[j]=1.
        else:
            v=np.cos((.619 if j==-1 else 1.117)*(1+np.arange(n)));v/=np.linalg.norm(v)
        actual=action(v);reference=H@v
        error=np.linalg.norm(actual-reference);scale=np.linalg.norm(actual)
        relative=float(error/max(scale,np.finfo(float).tiny))
        info['natural_actions'].append(dict(direction=j,absolute_l2=float(error),applicable_norm=float(scale),relative=relative))
        emit();check(relative<2e-8,'Current physical natural stiffness action disagrees with the original full signed reference')
    top,bot=(fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side==sg))[:,None]) for sg in (1,-1))
    actual=top if len(A)==6 else np.vstack((top,bot[-1]));r=np.linalg.norm(actual-A,axis=1)/np.linalg.norm(A,axis=1)
    aw=float(np.max(abs((actual/np.linalg.norm(actual,axis=1)[:,None])@W)))
    info.update(physical_control_row_relative=r.tolist(),current_constraints_times_signed_W_inf=aw,
        signed_H0=raw(H),signed_A=raw(A),signed_W=raw(W))
    emit();check(float(max(r))<2e-10 and aw<1e-7,'Different measured physical control rows or admitted directions')


def bind_stationary_readback(folder,old_folder,ctrl,high,start,x,d,current,origin,contract,source_ref):
    from contact_F15_native_frame_replay_4f20805d import preserve_arrays
    from contact_F15_ritz_source_correct_4f20805d import compare_values
    endpoint=old_folder/'terminal.json'
    check(digest(endpoint)==source_ref['restored_terminal_sha256'],'Different measured source terminal')
    prior=json.loads(endpoint.read_bytes());old=prior['final'];now=current[2]
    check(prior['stage']=='real source field' and prior['full_allowed']==len(current[1])==635 and
          old['x_sha256']==raw(x) and old['d_sha256']==raw(d) and ctrl.allowed(now) and ctrl.allowed(old) and
          set(prior['source_axes'])=={'g3t512'} and prior['source_axes']['g3t512']['stationary'] and
          prior['source_axes']['g3t512']['actual']['x_sha256']==raw(x) and prior['source_axes']['g3t512']['actual']['d_sha256']==raw(d),
          'Different stationary source, independent previous read or hand')
    _,gc,gd,_,st=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)
    terms=dict(shell_gradient=high(x)[1],contact_gradient=gc,contact_travel_gradient=gd,spring_gradient=ctrl.stiffness*d)
    terms['projected_total']=np.r_[ctrl.W.T@(terms['shell_gradient']+gc),gd+terms['spring_gradient']]
    original={}
    for k,v in terms.items():
        ref=prior['gradient_arrays'][k];path=old_folder/ref['path']
        check(digest(path)==ref['npz_sha256'],'Different signed measured derivative '+k)
        with np.load(path,allow_pickle=False) as fp:before=fp['values'].copy()
        check(raw(before)==ref['raw_sha256'] and before.shape==v.shape,'Changed signed derivative '+k)
        diff=np.linalg.norm(v-before);nv=np.linalg.norm(before);rel=float(diff/max(nv,np.finfo(float).tiny))
        absolute=float(np.max(abs(v-before)))
        ok=(rel<1e-7 or diff<1e-11) if k=='shell_gradient' else np.allclose(v,before,rtol=2e-7,atol=2e-8)
        original[k]=dict(signed_sha256=raw(before),current_sha256=raw(v),absolute_inf=absolute,relative_l2=rel,passes=bool(ok))
    save(folder/'stationary_derivative_replay.json',original)
    check(all(v['passes'] for v in original.values()) and np.allclose(terms['projected_total'],current[1],atol=2e-8,rtol=2e-7),
          'The measured stationary field has changed in force or one spring')
    ptr=json.loads((folder/'progress.json').read_bytes())
    inherited=dict(prior['source_axes']['g3t512'],source_mode='previously measured at this same physical x,d in the original signed chart',
                   original_terminal_sha256=digest(endpoint),original_operator=prior['operator'])
    term=dict(stage='real source field',origin=origin,operator=ctrl.operator_identity,initial=start[2],final=now,
              initial_to_final=compare_values(start[2],now),endpoint=ptr['file'],endpoint_sha256=ptr['state_sha256'],
              gradient_arrays=preserve_arrays(folder,terms),full_allowed=len(current[1]),
              hand=dict(fingers=st['fingers'],fit=ctrl.ex.iso.evaluate(x,ctrl.theta,st)),source_axes={'g3t512':inherited})
    save(folder/'terminal.json',term)
