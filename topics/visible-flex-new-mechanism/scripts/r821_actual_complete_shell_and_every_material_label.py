"""Physical consumer of a single actual R821 position on both genuine semiannuli.

This is a finite measurement. Source/target chord pairs, curvatures and both
real seams use the same physical position. Previous poses are explicitly
included in the diameter comparison whenever the caller supplies a phase set.
"""
import numpy as np
from scipy.spatial import cKDTree

import r732_disk_qualification as physics
import r775_complete_position_qualification as qualify
import r775_same_position_primitive as gram
import r775_true_annulus_data as native
import r802_whole_material_qualification as shells
import r811_finite_amplitudes_on_the_three_original_material_grids as warm
import r817_complete_material_shape_and_active_inequalities as prior_world


def original_six(material,phase,d,ref,q):
    p=material.p;key=[phase,d,material.level,material.array_id(q),ref]
    spec,sm,ex=material.raw.field(phase,d,'qualification',ref);g=sm['source']
    b,x=material.rings.split(d,q)
    parent_key=[phase,d,material.level,material.array_id(b),ref]
    parent_name='r817_actual_both_halves_all_native_five_derivatives'
    def both():
        if not np.any(x) and p.filename(parent_name,parent_key).is_file():
            old=p.get(parent_name,parent_key,None)
            return dict(plus=old['plus'],minus=old['minus'],parent_member=[parent_name,parent_key])
        out={}
        for side,n in ((1,'plus'),(-1,'minus')):
            out[n]=p.get('r821_single_finite_shell_half_and_all_material_derivatives',key+[side],
                    lambda:material.rings.position(phase,d,ref,q,sm,spec,ex,side,True))
        return out
    pair=p.get('r821_both_true_material_halves_all_six_jets',key,both)
    return g,sm,pair


def shell(material,phase,d,ref,q):
    p=material.p;key=[phase,d,material.level,material.array_id(q),ref]
    b,x=material.rings.split(d,q);old=[phase,d,material.level,material.array_id(b),ref]
    if not np.any(x):
        def inherited():
            prior=material.old_job
            # When the screw is zero its own reader descends to the verified
            # R811, R805 or R796 object that originally paid for the shell.
            report=prior_world.assess(prior,phase,d,b)['two_real_full_physical_shells'][ref-1]
            sh,jets,*_=prior_world.get_geometry(prior,phase,d,b,ref,report)
            legacy='inherited_exact_R796' in report
            return dict(phase=phase,degree=d,refinement=ref,q=material.array_id(q),metric=report['metric'],
                 curvature=report['curvature'],hard=report['all_six_hard'] if legacy else report['hard'],
                 forced=report['all_six_forced'] if legacy else report['forced'],
                 weld=report['all_six_halfturn'] if legacy else np.stack((report['first_weld'],report['second_weld'])),
                 bad_pairs=report['violating_pairs'] if legacy else report['bad_pairs'],
                 checked_pairs=report['checked_pairs'],worst_pair=report['normal_witness'] if legacy else report['worst_pair'],
                 hull=sh['hull'],source_hull=sh['source_hull'],tested_radius=report['tested_radius'],
                 lower_held=report['lower_held'],lower_full_support=report['lower_full_support'],full_six=jets,
                 identical_parent=old,continuous_bounds=False)
        return p.get('r821_identical_parent_physical_shell_and_all_prior_ball_results',key,inherited)
    g,sm,pair=original_six(material,phase,d,ref,q)
    sh=p.get('r821_true_rigid_cores_annuli_and_both_physical_seams',key,
                  lambda:shells.entire(material.build,phase,pair['plus'],pair['minus'],g['source'],g['sigma']))
    # The geometry fingerprint also distinguishes independent field
    # representations while allowing byte-identical native results to be read.
    P=sh['P'];tree=None;parts=[]
    for lo in range(0,len(P),256):
        hi=min(len(P),lo+256);k=key+[lo,hi]
        name='r821_every_ordered_normal_ball_pair_at_its_real_material_points'
        if p.filename(name,k).is_file():parts.append(p.get(name,k,None));continue
        if tree is None:tree=cKDTree(P)
        parts.append(p.get(name,k,lambda:qualify.chords_chunk(tree,P,sh['N'],1./10.4,lo,hi)))
    def summary():
        held=(g['ell']<=native.HC)|(g['ell']>=native.FREE);forced=gram.forced_mask(sm)
        def trace(j,m):
            return np.linalg.norm((j-g['ref'])[:,m],axis=-1).reshape(6,-1).max(axis=1,initial=0.)
        observed=[pair['plus'],pair['minus']]
        return dict(phase=phase,degree=d,refinement=ref,q=material.array_id(q),
                 metric=sh['max_metric'],curvature=sh['max_curvature'],
                 hard=np.stack([trace(j,held) for j in observed]),forced=np.stack([trace(j,forced) for j in observed]),
                 weld=np.stack((sh['first_weld'],sh['second_weld'])),
                 bad_pairs=sum(z['bad'] for z in parts),checked_pairs=sum(z['pairs'] for z in parts),
                 worst_pair=max(parts,key=lambda z:z['worst']),hull=sh['hull'],source_hull=sh['source_hull'],
                 tested_radius=1./10.4,lower_held=.67,lower_full_support=sh['far']-.251 if phase==1. else None,
                 full_six=sh['full_six'],continuous_bounds=False)
    return p.get('r821_true_full_shell_curvature_pairs_holds_and_material_seams',key,summary)


def common_phase_set(material,rows,keep):
    """rows contains one report for every supplied retained phase on this ref.

    keep describes the caller's exact required phase set. No phase is silently
    replaced and every old ratio is tested using the same measured common D.
    """
    reports=list(rows);required=list(keep)
    if (not reports or len(required)!=len(set(required)) or sorted(z['phase'] for z in reports)!=sorted(required)
            or len({z['refinement'] for z in reports})!=1):
        raise ValueError('Every required phase/refinement must have one real physical shell.')
    key=[[z['phase'],z['degree'],z['q'],z['refinement']] for z in reports]
    def collect():
        D=float(physics.diameter(np.vstack([p for z in reports for p in (z['source_hull'],z['hull'])])))
        by_phase=[]
        for z in reports:
            gap=max(np.max(z['hard']),np.max(z['forced']),np.max(z['weld']))
            ok=(z['metric']<=1.e-6 and z['curvature']<=10.4 and z['bad_pairs']==0 and gap<=1.e-6
                and z['lower_held']>=.2*D and z['tested_radius']>=.03*D and
                (z['lower_full_support'] is None or z['lower_full_support']>=.3*D))
            by_phase.append(dict(phase=z['phase'],finite_at_common_d=bool(ok),gap=float(gap)))
        return dict(diameter=D,phases=by_phase,all_supplied_finite=all(z['finite_at_common_d'] for z in by_phase),
                    full_endpoint_present=(1. in required),continuous_whole_shell_and_time=False)
    return material.p.get('r821_common_diameter_and_every_retained_pose_geometry',key,collect)


def four_grid_observation(material,phase,d,q):
    vals=[material.reading(phase,d,use,ref,q) for use,ref in warm.GRIDS]
    return dict(grids=warm.GRIDS,positions=vals,
                finite_Gram_candidate=max(a['maximum'] for a in vals)<=1.e-7)
