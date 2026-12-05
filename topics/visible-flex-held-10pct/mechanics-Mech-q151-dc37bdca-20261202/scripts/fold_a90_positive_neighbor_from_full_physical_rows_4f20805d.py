"""Use the measured center's Cartesian field, source derivatives and full eight constraint rows."""
from pathlib import Path
import inspect
import json

import numpy as np

import fold_a90_measured_neighbor_wall_sides_4f20805d as prior

branch,radial,require=prior.branch,prior.radial,prior.require


def record_frame(a,setup,state,cur,x,evidence,registration,actual,old_frame,old_tangent):
    model,off,rows,L,D,_,rules=setup
    obs=state['latest_observation']
    old_R=np.vstack((evidence['gauge'],evidence['control_rows']))
    R=np.vstack((model.gauge,rows))
    current=json.loads((a.out/'material_registration.json').read_bytes())
    keys=('retained','active_indices','added_physical_labels','old_seed_labels','natural_h_mm','natural_source')
    identities=dict(x=state['x_sha256']==cur['x_sha256']==radial.digest(x),
        source=state['source_sha256']==a.source_kernels, axes=state['axes']==rules[5].meta,
        contract=state['profile_contract']==actual['contract'],
        original_D=state['fixed_section_D_sha256']==cur['fixed_section_D_sha256'],
        original_L=state['one_mm_radial_lift_sha256']==cur['radial_lift_sha256'],
        source_chart=all(current[k]==old_frame[k] for k in keys),
        full_reference=old_frame['reference_sha256']==current['reference_sha256']==radial.digest(model._reference))
    report=dict(original_source=registration['archive_sha256'],actual_parent=cur['npz_sha256'],
        identities=identities, recorded_D=cur['fixed_section_D_sha256'],current_D=radial.digest(D),
        recorded_L=cur['radial_lift_sha256'],current_L=radial.digest(L[:,0]),
        recorded_reference=old_frame['reference_sha256'],current_reference=radial.digest(model._reference),
        original_response=old_tangent, projected_parent_g_inf=obs['projected_inf'])
    outfile=a.out/'own_center_coordinate_replay.json'
    radial.save(outfile,report)
    require(all(identities.values()), 'Center Cartesian source or registered natural matrix differs: '+
            ', '.join(key for key,valid in identities.items() if not valid))
    require(old_R.shape==R.shape==(8,3744) and D.shape==(3744,3736) and L.shape==(3744,2),
            'Different Cartesian trial dimension or number of constraints')
    old_Q,old_T=np.linalg.qr((old_R/np.linalg.norm(old_R,axis=1)[:,None]).T, mode='reduced')
    new_Q,new_T=np.linalg.qr((R/np.linalg.norm(R,axis=1)[:,None]).T, mode='reduced')
    old_rank=int(np.linalg.matrix_rank(old_T))
    new_rank=int(np.linalg.matrix_rank(new_T))
    project_error=max(np.linalg.norm(old_Q-new_Q@(new_Q.T@old_Q),ord=2),
                      np.linalg.norm(new_Q-old_Q@(old_Q.T@new_Q),ord=2))
    target=np.vstack((np.zeros((6,2)),np.eye(2)))
    d_error=float(np.max(abs(old_R@D)))
    l_error=float(np.max(abs(old_R@L-target)))
    report.update(archived_row_rank=old_rank,recovered_row_rank=new_rank,
        old_to_current_projector_error=float(project_error),old_rows_times_D_max=d_error,
        old_rows_times_L_error=l_error,whitening_infinity=float(a.reference_whitening_error),
        angular_row_error=prior.cp.max_relative(evidence['control_rows'],rows),
        normalized_body_row_error=prior.cp.max_relative(evidence['gauge'],model.gauge))
    radial.save(outfile,report)
    require(old_rank==new_rank==8 and project_error<=1e-9 and
            max(d_error,l_error)<1e-8 and a.reference_whitening_error<1e-5 and
            report['angular_row_error']<=1e-10 and report['normalized_body_row_error']<=1e-9,
            'The complete fixed-control Cartesian subspace or radial coordinate changed')
    return report


def recover(a,p,tmp,setup):
    # Keep the original authenticated archive, state, source rules, source Hessian and physical witness checks.
    # Only the comparison of D and L is expanded to allow a different basis of the same full kernel.
    body=inspect.getsource(prior.recover_center)
    anchor='        state_path = local / raw_state'
    old='''    require(meta["x_sha256"] == cur["x_sha256"] == radial.digest(x) and meta["source_sha256"] == a.source_kernels
            and meta["axes"] == rules[5].meta and meta["fixed_section_D_sha256"] == radial.digest(D)
            and meta["one_mm_radial_lift_sha256"] == radial.digest(L[:, 0])
            and meta["profile_contract"] == actual["contract"], "Different wall, source, controls or frame")'''
    finish='    return actual, state, (w, vh), dict(original_field=provenance, source_tangent=audit)'
    inserts={
        anchor:'''        old_frame=json.loads(z.read("material_registration.json"))
        original_result=json.loads(z.read("connected_fold.json"))
        original_tangent=original_result["measured_centers"]["G5"]["full_tangent"]
'''+anchor,
        old:'    frame_proof=record_frame(a,setup,meta,cur,x,evidence,registration,actual,old_frame,original_tangent)',
        finish:'''    require(audit["H_sha256"]==original_tangent["H_sha256"],
            "The Cartesian Hessian used for the measured center changed")
    frame_proof.update(physical_witness=provenance,current_response=audit,
        same_full_cartesian_H=True,original_relaxed_C_direction_sha256=original_tangent['radial_tangent_sha256'],
        current_relaxed_C_direction_sha256=radial.digest(w),current_wall_direction_sha256=radial.digest(vh))
    radial.save(a.out/'own_center_coordinate_replay.json',frame_proof)
    return actual,state,(w,vh),dict(original_field=provenance,source_tangent=audit,coordinate_replay=frame_proof)'''}
    for before,after in inserts.items():
        require(body.count(before)==1, 'Different physical center recovery interface')
        body=body.replace(before,after)
    env=dict(prior.recover_center.__globals__,record_frame=record_frame)
    exec(compile(body,prior.__file__+'::full_physical_rows','exec'),env)
    return env['recover_center'](a,p,tmp,setup)


def run(a,p,tmp):
    for path,sha in p['operators'].items():
        require(radial.sha(a.base/path)==sha, 'Changed registered wall operator '+path)
    physical=prior.center.physical.verified(a,p['original_plan'])
    fail=prior.center.physical.verified(a,p['observed_failure'])
    require(physical['side']==p['side'] and fail.get('reason')=='Different wall, source, controls or frame',
            'Different measured side or original startup failure')
    branch.bound(prior.run,__file__=__file__,recover_center=recover)(a,physical,tmp)


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
