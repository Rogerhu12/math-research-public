"""Reuse the measured 12-column natural border at .2 mm without importing the outgoing displacement."""
import json

import numpy as np
from contact_F15_30deg_fine_4f20805d import check,digest,raw,save
from contact_F15_append_direct_midphases_4f20805d import normalized_source_probes,representation


def measured_frame(old,fine,H0,A0,W0,donor,folder,owner,guard):
    from q151_ritz import D
    fr=donor['frame']
    base=831
    check(old.size==base and fine.size==843 and (old.h,old.K,old.M)==(.2,16,8)
          and A0.shape==(6,831) and W0.shape==(831,825) and H0.shape==(831,831)
          and fr['W'].shape==(843,837) and fr['H0'].shape==(843,843) and fr['A'].shape==(6,843),
          'Different source chart or gauge dimensions')
    # Both histories used the very same 825 allowed columns. The source matrices retain
    # their individual floating-point identities and the returning block is copied verbatim.
    W=fr['W']
    check(np.array_equal(W[:base,:825],W0) and not np.any(W[base:,:825]) and
          np.linalg.matrix_rank(W[base:,825:])==12, 'The returning tangent is not an exact subspace')
    H=fr['H0'].copy()
    old_difference=float(np.linalg.norm(H[:base,:base]-H0)/np.linalg.norm(H0))
    check(old_difference<2e-9,'Different measured natural shell')
    H[:base,:base]=H0
    A=np.column_stack((A0,fr['A'][:,base:]))
    current=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side==1))[:,None])
    rows=np.linalg.norm(current-A,axis=1)/np.linalg.norm(A,axis=1)
    aw=float(np.max(abs((current/np.linalg.norm(current,axis=1)[:,None])@W)))
    check(max(rows)<2e-10 and aw<1e-7,'The two material patches impose different controls')
    owner=dict(owner,donor_A=raw(fr['A']),donor_H0=raw(fr['H0']),donor_W=raw(W))
    expected=dict(owner=owner,A=raw(A),H0=raw(H),W=raw(W))
    p=folder/'phase_frame.json'
    if p.exists():
        saved=json.loads(p.read_bytes())
        check(all(saved[k]==v for k,v in expected.items()),'Different measured frame on resume')
    else:
        native=representation(old,fine,fine._geom);off=normalized_source_probes(old,fine,fine._geom)
        check(native['all_normalized_native_columns_pass'] and off['passed'],
              'Direct material-phase columns disagree with independent six-jet sampling')
        action=fine.hessian_action(np.zeros(843));errors=[]
        for i in list(range(831,843))+[-1,-2]:
            guard()
            v=np.zeros(843)
            if i>=0:v[i]=1.
            else:
                v=np.cos(np.arange(1,844)*(.619 if i==-1 else 1.117));v/=np.linalg.norm(v)
            exact=action(v);err=float(np.linalg.norm(exact-H@v)/np.linalg.norm(exact))
            check(err<2e-8,'A retained natural-border action failed')
            errors.append(dict(direction=i,relative_l2=err))
        save(p,dict(expected,return_original_raw_H0=raw(H0),return_original_A=raw(A0),return_original_W=raw(W0),
             old_natural_matrix_relative=old_difference,current_control_row_relative=rows.tolist(),current_AW_inf=aw,
             normalized_native_relative=native['normalized_native_column_relative'],independent_source=off['columns'],
             natural_action_checks=errors,additional_directions=12,old_allowed_kept=825,
             scope='Only reference geometry, constraints and the preconditioner are shared between the two histories.'))
    fine._reference=H
    return A,W,digest(p)


def current_contact_guard(cp,plan,folder):
    from contact_F15_30deg_fine_4f20805d import BASE
    from contact_inactive_native_band_4f20805d import install
    paths=plan['return_pad']
    def signed(key):
        p=BASE/paths[key]['path'];check(digest(p)==paths[key]['sha256'],'Different original return-pad registration')
        return json.loads(p.read_bytes())
    r=signed('replay');limits=signed('plan')['inactive_native_band']
    w=r['raw_checks']['reference_weight_hashes']
    check(r['failed']==[] and r['effective_failed']==[] and r['same_weight_bytes'] and
          all(v['matches'] for v in r['raw_checks'].values()) and w['current']==w['signed'],
          'Wrong returning contact-weight identities')
    current=[raw(b.weights) for b in cp.bands]
    expected=w['signed']
    check(len(expected)==len(current)==25 and current[1:]==expected[1:],'A waist integration weight differs')
    if current==expected:return None
    # The zero-weight and positive-weight union is tested with the entire current 843-coordinate field.
    return install(cp,limits['current_native_weight_sha256'],limits['signed_native_weight_sha256'],
                   current,expected,raw,lambda e:save(folder/'inactive_band_failure.json',e))


def read_two_parents(planfile, plan_sha, archives):
    from contact_F15_30deg_fine_4f20805d import BASE
    from contact_measured_fine_pad_terminal_4f20805d import measured_fine_pad
    from contact_H020_true_phase_finepad_terminal_4f20805d import measured_parent
    check(digest(planfile)==plan_sha,'Different plan')
    plan=json.loads(planfile.read_bytes())
    source=BASE/plan['parameters_source'];outreg=BASE/plan['outgoing_reference']['path']
    check(digest(source)==plan['parameters_source_sha256'] and json.loads(source.read_bytes())['anchor']==plan['anchor']
          and digest(outreg)==plan['outgoing_reference']['sha256'],'Different archived branches')
    returning=measured_fine_pad(plan['anchor'],archives)
    outgoing=measured_parent(json.loads(outreg.read_bytes()),archives)
    result={}
    for key in ('H0','A','W'):
        a=returning['frame'][key];b=outgoing['frame'][key];block=b[:a.shape[0],:a.shape[1]]
        delta=block-a
        result[key]=dict(return_shape=list(a.shape),out_shape=list(b.shape),return_sha256=raw(a),
                         out_sha256=raw(b),out_retained_sha256=raw(block),equal_bytes=np.array_equal(a,block),
                         relative_l2=float(np.linalg.norm(delta)/np.linalg.norm(a)),max_absolute=float(np.max(abs(delta))))
    check(result['W']['equal_bytes'] and not outgoing['frame']['W'][831:,:825].any()
          and result['A']['relative_l2']<2e-10 and result['H0']['relative_l2']<2e-9,'Different physical retained frame')
    keys=('x_sha256','d_sha256','finger_N','finger_travel_mm','projected_inf','drive_torque_Nm','total_potential_J','amplitude_ratio')
    a=returning['signed_read']['fine_envelope'];b=outgoing['surface']
    check(a.keys()==b.keys(),'Fine-grid output measures do not match')
    return dict(plan=plan_sha,returning_source=plan['anchor'],outgoing_source=json.loads(outreg.read_bytes()),
                frames=result,common_face_grid=[48,512],existing_face_quantities=list(a),
                returning_F15={k:returning['final'][k] for k in keys},returning_original_spectrum=returning['original_spectrum'],
                outgoing_F15_plus12={k:outgoing['final'][k] for k in keys},outgoing_spectrum=outgoing['spectrum'],
                scope='These are archived measurements in different displacement spaces. The returning field still needs its own material-phase test.')


if __name__=='__main__':
    import argparse
    from pathlib import Path
    parser=argparse.ArgumentParser(description='Read the two measured 295-degree parents and compare the common reference blocks.')
    for key in ('plan','archives','out'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    args=parser.parse_args()
    save(args.out,read_two_parents(args.plan,args.plan_sha256,args.archives))
