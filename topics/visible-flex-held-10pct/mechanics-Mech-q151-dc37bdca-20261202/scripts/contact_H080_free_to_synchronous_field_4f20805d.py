"""Read the actual lower-pole yaw constraint and its reaction at one signed H.8 free-lower source field."""
import argparse
import json
import os
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace

for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np
from scipy.linalg import null_space,svdvals,lstsq
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_H080_K16_signed_compliant_4f20805d import measured_parent
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays


def original_history(q,member_hashes,index,folder):
    run,pack=archive(q,folder)
    with pack as z:
        check(all(run['outputs'][name]['sha256']==val for name,val in member_hashes.items()),
              'Signed original physical members changed')
        cycle=json.loads(member(z,run,'cycle.json'));arrays=raw_arrays(z,run,'states.npz')
    check(json.loads(arrays['metadata'].item())==cycle and arrays['x'].shape==(145,627)
          and arrays['d'].shape==(145,2) and len(cycle['states'])==145
          and np.array_equal(arrays['theta_deg'],[v['theta_deg'] for v in cycle['states']]),'Different retained history')
    row=cycle['states'][index];x=arrays['x'][index].copy();d=arrays['d'][index].copy()
    check(row['theta_deg']==270. and row['direction']=='increasing' and row['stationary'] and row['proper_pose']
          and np.array_equal(d,[f['center_travel_mm'] for f in row['fingers']]),'Different signed original 270-degree state')
    return cycle,row,x,d


def physical_jets(shell,dx):
    values=shell.basis.apply(dx)
    return np.linalg.norm(values,axis=-1).max(axis=(1,2)).tolist()


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different registered fixture comparison')
    p=json.loads(a.plan.read_bytes());folder=a.grid_dir/'registered-hand-archives';folder.mkdir(parents=True,exist_ok=True)
    parent_plan=BASE/p['free_source_plan'];check(digest(parent_plan)==p['free_source_plan_sha256'],'Different actual source plan')
    q=json.loads(parent_plan.read_bytes())['anchor'];check(q['summary_sha256']==p['free_source_summary_sha256'] and
          digest(measured_parent.__code__.co_filename)==p['free_source_loader_sha256'],'Different measured K16 field or live loader')
    signed=measured_parent(q,folder)
    x,d=signed['x'],signed['d'];frame=signed['frame'];source=signed['contract'];original=signed['root_model']
    src=signed['final'];head=signed['spectrum']
    item=BASE/p['sync_received'];check(digest(item)==p['sync_received_sha256'],'Different original synchronous receipt')
    received=json.loads(item.read_bytes());sync_id=p['sync_archive']
    check(all(sync_id[k]==v for k,v in received['original_native_and_readback'].items()) and
          received['sampled_whole_cycle_sensor_extrema']['min_true_two_component_amplitude_ratio'][:3]==[54,270,'increasing'],
          'Different actual synchronous history or minimum')
    cf,rf,xf,df=original_history(q['original_source'],{},54,folder)
    cs,rs,xs,ds=original_history(sync_id,received['original_input_identity'],54,folder)
    check(raw(xs)==p['sync_native_x_sha256'] and rs['projected_amplitude_ratio']==p['sync_native_amplitude'] and
          np.array_equal(ds,p['sync_native_travels_mm']) and raw(xf)==p['free_native_x_sha256'],'Different pair of native histories')
    pf,ps=cf['parameters'],cs['parameters']
    names=('h','K','M','nr','nt','radius','finger_stiffness','gtol','gap','penalty','contact_radial',
           'contact_angular','hessian_step')
    check(all(pf[k]==ps[k] for k in names) and (pf['h'],pf['gap'],pf['end'],ps['end'])==(.8,'compliant','free','sync')
          and cf['model_source_sha256']==cs['model_source_sha256']==original['model']
          and np.array_equal(cf['rest_centers_mm'],cs['rest_centers_mm']) and
          source['contact_radial']==pf['contact_radial'] and source['contact_angular']==pf['contact_angular']
          and source['penalty']==pf['penalty'] and source['finger_stiffness']==pf['finger_stiffness'],
          'The two original experiments differ in another physical control')
    spec=json.loads(DEFAULT.read_bytes());manifest=BASE/spec['frozen_model_manifest']
    check(digest(manifest)==spec['frozen_model_manifest_sha256'],'Different frozen geometry manifest')
    model=json.loads(manifest.read_bytes());check(model['source_fields_sha256']==original['geometry'],'Different signed geometry')
    for n,h in original['geometry'].items():check(digest(a.cache/n)==h,'Different geometric coefficients')
    a.out.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory(prefix='q151-hand-common-fixture-') as work:
        from contact_resume_4f20805d import freeze
        previous=[Path(k).stem for k in original['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(work),model);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Experiment,Contact
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_F15_ritz_order_map_4f20805d import coordinate_indices
        actual=loaded_sources(frozen,original['model'],(FreeShell,Experiment,Contact,Q151Geometry),previous)
        check(actual['actual_files_match_signed'],'Different active mechanical definitions')
        g=Q151Geometry.from_cache(a.cache)
        def shell(K):
            sh=FreeShell(a.cache,pf['nr'],pf['nt'],K,pf['M'],pf['h'],grid_dir=a.grid_dir);sh._geom=g;return sh
        old,fine=shell(12),shell(16)
        # Signed natural stiffness is identical for the two fixtures on this shell space.
        fine._reference=frame['H0']
        ex=Experiment(fine,None,SimpleNamespace(**ps))
        As=ex.constraint_rows;Af=frame['A'];V=frame['W'];canonical=ex.W
        check(As.shape==(7,831) and Af.shape==(6,831) and V.shape==(831,825) and canonical.shape==(831,824),
              'Wrong free or synchronous upper/lower physical controls')
        upper_error=float(max(np.linalg.norm(As[:6]-Af,axis=1)/np.linalg.norm(Af,axis=1)))
        check(upper_error<2.e-10,'The first six physical controls differ')
        bottom=As[-1];unit=bottom/np.linalg.norm(bottom);row=unit@V
        check(np.linalg.norm(row)>0,'The lower controller is redundant')
        Q=null_space(row[None,:])
        check(Q.shape==(825,824),'The additional physical row removes a different number of directions')
        Vsync=V@Q
        ortho=float(np.linalg.norm(Q.T@Q-np.eye(824),2))
        rowerr=float(max(abs(row@Q)))
        check(ortho<2.e-10 and rowerr<1.e-8,'Different induced complete lower-locked tangent')
        T=lstsq(V,canonical,cond=None,lapack_driver='gelsy')[0]
        sigma=svdvals(T)
        inclusion=float(np.linalg.norm(V@T-canonical)/np.linalg.norm(canonical))
        check(inclusion<2.e-9 and len(sigma)==824 and sigma[-1]>0,'Reduced canonical chart is not represented by the free chart')
        gx=frame['shell_gradient']+frame['contact_gradient'];gd=frame['contact_travel_gradient']+frame['spring_gradient']
        induced=np.r_[Vsync.T@gx,gd];direct=np.r_[canonical.T@gx,gd];free=np.r_[V.T@gx,gd]
        check(np.max(abs(free-frame['projected_total']))<2.e-8 and
              abs(np.max(abs(free))-src['projected_inf'])<2.e-8,'Different complete original 827-direction source derivative')
        sn=As/np.linalg.norm(As,axis=1)[:,None];si=float(np.max(abs(sn@x)));pose=ex.pose_branch(x,True)
        lower_error=float(unit@x);c=-(row*lower_error)/(row@row);xp=x+V@c
        moved=not np.array_equal(xp,x)
        dx=xp-x;kept,added=coordinate_indices(old,fine)
        zf=np.zeros_like(x);zf[kept]=xf;zs=np.zeros_like(x);zs[kept]=xs
        w,ref=ex.pose_weights[-1]
        correlation=float(np.sum(w*(ref[...,0]**2+ref[...,1]**2))*pose['lower_yaw_correlation'])
        la=np.linalg.lstsq(sn.T,gx,rcond=None)[0]/np.linalg.norm(As,axis=1)
        low=float(la[-1]*correlation/1000.)
        allowed=(si<1.e-7 and pose['proper_pose'] and max(abs(direct))<=pf['gtol'] and max(abs(induced))<=pf['gtol'])
        mu=float(head['active_side_lowest']);cut=float(head['tolerance'])
        lower=float(mu*min(1.,sigma[-1]**2))
        result=dict(schema='q151-actual-free-pole-to-synchronous-subspace-v1',producer_sha256=digest(__file__),
              plan_sha256=a.plan_sha256,source=q,original_sync=sync_id,source_x_sha256=raw(x),fingers_sha256=raw(d),
              native=dict(free_x=raw(xf),sync_x=raw(xs),free_d=df.tolist(),sync_d=ds.tolist(),
                        raw_shape_equal=np.array_equal(xf,xs),raw_fingers_equal=np.array_equal(df,ds),
                        maximum_six_native_jet_differences=physical_jets(old,xf-xs),
                        shell_source_to_original_free_six_jet_differences=physical_jets(fine,x-zf),
                        shell_source_to_original_sync_six_jet_differences=physical_jets(fine,x-zs),
                        source_vs_original_sync_finger_difference_mm=(d-ds).tolist(),
                        original_free_amplitude=rf['projected_amplitude_ratio'],original_sync_amplitude=rs['projected_amplitude_ratio'],
                        original_sync_stability=rs.get('stability_status')),
              chart=dict(free_shell_directions=825,sync_shell_directions=824,independent_travels=2,
                        free_full=827,sync_full=826,upper_rows_relative_difference=upper_error,
                        lower_row_norm=float(np.linalg.norm(bottom)),bottom_yaw_row_times_source_x=float(bottom@x),
                        bottom_normalized_constraint=lower_error,maximum_all_seven_normalized=si,
                        induced_orthogonality_error=ortho,induced_lower_row_error=rowerr,
                        registered_free_to_standard_sync_map_relative=inclusion,
                        canonical_map_minimum_singular_value=float(sigma[-1]),
                        canonical_map_maximum_singular_value=float(sigma[0])),
              same_actual_field=dict(free_gradient_inf=float(max(abs(free))),induced_sync_gradient_inf=float(max(abs(induced))),
                        canonical_sync_gradient_inf=float(max(abs(direct))),proper_pose=bool(pose['proper_pose']),
                        lower_yaw_correlation=float(pose['lower_yaw_correlation']),
                        total_torque_Nm=src['drive_torque_Nm'],lower_reaction_torque_at_trial_Nm=low,
                        upper_reaction_torque_at_trial_Nm=src['drive_torque_Nm']-low,
                        satisfies_sync_constraints_and_stationarity_at_engineering_tolerances=bool(allowed),
                        original_source_active_lambda=mu,source_cut=cut,
                        computed_induced_subspace_lower=float(mu*min(1.,max(0.,1.-ortho))),
                        canonical_subspace_lower_estimate_from_measured_coordinate_inclusion=lower,
                        canonical_subspace_lower_estimate_exceeds_original_cut=bool(lower>cut),
                        scope='Curvature of the same physical shell, pads and two springs at the unchanged free-pole field, restricted to the tested synchronous tangent. The canonical coordinate inclusion is measured in finite precision. A loaded synchronous equilibrium additionally requires its own seven constraints and stationary residual on that same field.'),
              required_projection=dict(changes_raw_field=bool(moved),projected_x=raw(xp),coefficient_infinity=float(np.max(abs(dx))),
                        free_coordinate_shift_l2=float(np.linalg.norm(c)),maximum_six_native_jet_changes=physical_jets(fine,dx),
                        corrected_bottom_normalized=float(unit@xp),all_seven_after=float(np.max(abs(sn@xp))),
                        fine_residual_or_spectrum_transferred_to_changed_field=False),
              new_source_integrals=0,new_equilibria=0,source_history_assigned_to_sync=False,
              scope='The original synchronous and free histories are separate measured states. This reading compares their geometry and checks a same-field fixture restriction; independent source continuation establishes a historical branch.')
        save(a.out/'free_to_synchronous_field.json',result)
        if moved:
            np.savez_compressed(a.out/'projected_sync_candidate.npz',x=xp,d=d,parent=raw(x),A=raw(As))
    return 0


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','plan'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True);return run(p.parse_args())
if __name__=='__main__':sys.exit(main())
