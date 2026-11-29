"""True R796 material grids and finite full-shell qualification from the same two Cartesian spline refinements."""
import numpy as np
from scipy.spatial import cKDTree

import r775_complete_position_qualification as physical
import r775_periodic_material_controls as controls
import r775_same_position_primitive as gram
import r775_true_annulus_data as native
import r796_complete_cartesian_position as position
import r796_darboux_position_lift as lift


def grid(build,degree,level,purpose,specs):
    e,s=controls.actual_cuts(build,degree)
    e=np.unique(np.r_[e,*lift.OUTER,*lift.INNER,*(x['knots'] for x in specs)])
    mid=2.+build.ring.LU/2;half=build.ring.length/2.
    s=np.unique(np.r_[s,mid,*(mid+sg*np.asarray(lift.ANGULAR) for sg in (-1.,1.))])
    shift={'train':.50,'validation':.319,'qualification':.173}[purpose]
    e=controls.split_grid(e,.032/level,shift)
    s=controls.split_grid(s,.031/level,shift)
    # Nominate the exact material coordinates, especially the 1e-8 true collar.
    for x in (0.,native.HC,2*native.HC,3*native.HC,4*native.HC,*lift.OUTER,*lift.INNER,native.ANCHOR):
        e[abs(e-x)<32*np.finfo(float).eps]=x
    s[abs(s-half)<32*np.finfo(float).eps]=half
    return np.unique(e),np.unique(s)


def qualify(job,phase,degree,q,key):
    p=job.p;build=job.build;hulls=job.s['hulls'];alljets=[];reports=[]
    for ref in (1,2):
        spec,sample=job.field(phase,degree,'qualification',ref)
        g=sample['source'];ell,ss=g['ell'],g['sigma'];sk=key+[ref]
        def actual():
            j=position.evaluate(sample,spec,degree,q,True)
            held=(ell<=native.HC)|(ell>=native.FREE);forced=gram.forced_mask(sample)
            return dict(jets=j,ell=ell,sigma=ss,
                        hard_errors=[float(np.linalg.norm((a-b)[held],axis=-1).max(initial=0.))
                                     for a,b in zip(j,g['ref'],strict=True)],
                        forced_errors=[float(np.linalg.norm((a-b)[forced],axis=-1).max(initial=0.))
                                       for a,b in zip(j,g['ref'],strict=True)])
        data=p.get('r796_true_position_and_all_five_derivatives',sk,actual)
        alljets.append(data['jets'])
        sign=np.array([1.,-1.,-1.]);j=data['jets']
        def periodic():
            expected=j[:,:,0]*sign;expected[0,:,1:]+=2.*build.target(phase).origin
            return dict(ell=ell,both_at_half=j[:,:,[0,-1]],maximum=np.linalg.norm(j[:,:,-1]-expected,axis=-1).max(axis=1))
        period=p.get('r796_true_halfturn_endpoint_jets',sk,periodic)
        shell=p.get('r796_actual_closed_shell_curvature_hull',sk,
                    lambda:physical.complete_shell(build,phase,j,g['source'],ss))
        P,N=shell['P'],shell['N'];tree=cKDTree(P);parts=[]
        for lo in range(0,len(P),256):
            hi=min(lo+256,len(P))
            parts.append(p.get('r796_actual_ordered_normal_ball_pairs',sk+[lo,hi],
                               lambda:physical.chords_chunk(tree,P,N,1/10.4,lo,hi)))
        worst=max(parts,key=lambda t:t['worst']);bad=sum(x['bad'] for x in parts)
        hull=p.get('r796_complete_accepted_hull',sk,lambda:shell['hull'])
        poses=[hull,shell['source_hull'],*(p.get('r796_complete_accepted_hull',k+[ref],None) for k in hulls)]
        D=p.get('r796_all_retained_pose_diameter',sk+[hulls],lambda:float(physical.physics.diameter(np.vstack(poses))))
        finite=(shell['disk_metric_max']<=1.e-6 and shell['max_abs_curvature']<=10.4 and not bad and
                .67>=.2*D and 1/10.4>=.03*D and (phase!=1. or shell['given_far_z']-.251>=.3*D)
                and max(data['hard_errors']+data['forced_errors'])<=1.e-6 and max(period['maximum'])<=1.e-6)
        reports.append(dict(refinement=ref,finite_sample_gates=bool(finite),diameter=D,metric=shell['disk_metric_max'],
                            curvature=shell['max_abs_curvature'],tested_radius=1/10.4,
                            max_normal_excess=worst['worst'],normal_witness=worst['witness'],violating_pairs=bad,
                            checked_pairs=sum(v['pairs'] for v in parts),all_six_hard=data['hard_errors'],
                            all_six_forced=data['forced_errors'],all_six_halfturn=period['maximum'].tolist(),
                            lower_held=.67,lower_full_support=shell['given_far_z']-.251 if phase==1 else None))
    if alljets[0].shape!=alljets[1].shape:raise ValueError('different comparison material')
    delta=np.linalg.norm(alljets[0]-alljets[1],axis=-1).max(axis=(1,2))
    return dict(two_real_full_physical_shells=reports,same_material_refinement_differences=delta.tolist(),
                all_material_and_phase_certificate=False,README_complete=False)


def common_ratios(records):
    """Use retained hull diameters and the already measured difference on every common material label."""
    if not records:
        return dict(common_D_upper=None,checks=[],all_retained_pass=True,retained_phases=[])
    diameters=[max(r['physical']['two_real_full_physical_shells'][j]['diameter'] for r in records)
               for j in range(2)]
    # Within either numerical representative the last measured union hull
    # contains every retained phase and the original. A mixed-representative
    # chord changes one endpoint by at most delta, including the second cap
    # and the other half after their common fixed orthogonal maps. The rigid
    # disks, axis and cylinder are identical in both refinements.
    delta=max(r['physical']['same_material_refinement_differences'][0] for r in records)
    D=max(max(diameters),min(diameters)+delta)
    checks=[]
    for row in records:
        for v in row['physical']['two_real_full_physical_shells']:
            h=v['lower_held'];tau=v['tested_radius'];support=v['lower_full_support']
            good=h>=.2*D and tau>=.03*D and (support is None or support>=.3*D)
            checks.append(dict(phase=row['phase'],degree=row['degree'],q=row['q'],refinement=v['refinement'],
                               held=h,normal_radius=tau,actual_endpoint_support=support,passed=bool(good)))
    return dict(common_D_upper=D,per_refinement_union_diameters=diameters,
                maximum_matched_position_difference=delta,checks=checks,
                all_retained_pass=all(v['passed'] for v in checks),
                retained_phases=sorted(set(r['phase'] for r in records)))
