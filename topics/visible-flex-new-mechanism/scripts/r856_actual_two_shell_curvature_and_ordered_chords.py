"""Actual whole-shell observations on the returned position and both original R850 finite representations."""
import numpy as np
from scipy.spatial import cKDTree
import r775_complete_position_qualification as qualify
import r775_same_position_primitive as gram
import r775_true_annulus_data as native
import r802_whole_material_qualification as shells
import r850_all_coupled_columns_and_true_shell_trials as parent_world

def shell(material,phase,d,ref,q):
    p=material.p;key=[phase,d,material.level,material.array_id(q),ref]
    b,x=material.rings.split(d,q)
    if not np.any(x):
        def original():
            report=parent_world.shell(material.original,phase,d,ref,b)
            return dict(report,identical_R850_parent=report['q'],q=material.array_id(q))
        return p.get('r856_identical_parent_shell_with_every_original_physical_read',key,original)
    spec,sm,ex=material.raw.field(phase,d,'qualification',ref);g=sm['source']
    pair={}
    for side,name in ((1,'plus'),(-1,'minus')):
        pair[name]=p.get('r856_actual_complete_native_half_six_jets',key+[side],
                        lambda:material.rings.position(phase,d,ref,q,sm,spec,ex,side,True))
    sh=p.get('r856_true_rigid_cores_annuli_and_both_physical_seams',key,
                  lambda:shells.entire(material.build,phase,pair['plus'],pair['minus'],g['source'],g['sigma']))
    # The geometry fingerprint also distinguishes independent field
    # representations while allowing byte-identical native results to be read.
    P=sh['P'];tree=None;parts=[]
    for lo in range(0,len(P),256):
        hi=min(len(P),lo+256);k=key+[lo,hi]
        name='r856_every_ordered_normal_ball_pair_at_its_real_material_points'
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
    return p.get('r856_true_full_shell_curvature_pairs_holds_and_material_seams',key,summary)

