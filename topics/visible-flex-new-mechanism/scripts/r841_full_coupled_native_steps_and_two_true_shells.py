"""Real four-grid trials and full-column physical solves for the two true transverse and radial moment coordinates."""
import hashlib
import json
import os
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree
import r775_complete_position_qualification as qualify
import r775_same_position_primitive as gram
import r775_true_annulus_data as native
import r796_complete_sparse_position_operator as tree
import r802_whole_material_qualification as shells
import r805_whole_paired_gram_derivative as sparse
import r811_eight_marked_length_roots as marked
import r811_finite_amplitudes_on_the_three_original_material_grids as warm
import r835_actual_four_grid_trials_and_complete_registered_shells as parent_world
import r841_true_three_latitude_reference_fields as gauge
from r821_true_material_closure_and_implicit_columns import ClosureUnavailable
from r841_full_three_gram_operator_and_true_circle_residuals import Material

SOURCES=('r841_true_three_latitude_reference_fields.py','r841_same_position_registered_and_unregistered_velocities.py',
         'r841_complete_circle_fits_and_actual_registered_ray_seeds.py','r841_full_three_gram_operator_and_true_circle_residuals.py',
         'r841_full_coupled_native_steps_and_two_true_shells.py')
physics=parent_world.physics
four_grid_observation=parent_world.four_grid_observation
common_phase_set=parent_world.common_phase_set


def require_new_child_journal(material):
    if getattr(material,'bound_r841_identity',None)==material.p.identity:return
    doc=json.loads((material.p.root/'input-identity.json').read_bytes())
    for name in SOURCES:
        if doc['sha256'].get(name)!=hashlib.sha256((Path(__file__).parent/name).read_bytes()).hexdigest():
            raise ValueError('Different R841 interpreter in the paid child journal.')
    material.bound_r841_identity=material.p.identity


def shell(material,phase,d,ref,q):
    p=material.p;key=[phase,d,material.level,material.array_id(q),ref]
    b,x=material.rings.split(d,q)
    if not np.any(x[:-1]):
        def original():
            report=parent_world.shell(material.original,phase,d,ref,b)
            return dict(report,identical_R835_parent=report['q'],q=material.array_id(q))
        return p.get('r841_identical_parent_shell_with_every_original_physical_read',key,original)
    spec,sm,ex=material.raw.field(phase,d,'qualification',ref);g=sm['source']
    pair={}
    for side,name in ((1,'plus'),(-1,'minus')):
        pair[name]=p.get('r841_actual_complete_native_half_six_jets',key+[side],
                        lambda:material.rings.position(phase,d,ref,q,sm,spec,ex,side,True))
    sh=p.get('r841_true_rigid_cores_annuli_and_both_physical_seams',key,
                  lambda:shells.entire(material.build,phase,pair['plus'],pair['minus'],g['source'],g['sigma']))
    # The geometry fingerprint also distinguishes independent field
    # representations while allowing byte-identical native results to be read.
    P=sh['P'];tree=None;parts=[]
    for lo in range(0,len(P),256):
        hi=min(len(P),lo+256);k=key+[lo,hi]
        name='r841_every_ordered_normal_ball_pair_at_its_real_material_points'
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
    return p.get('r841_true_full_shell_curvature_pairs_holds_and_material_seams',key,summary)


def factor(material,phase,degree,purpose,ref,q,reading):
    p=material.p;n=len(q);nr=len(reading['raw'])
    key=[phase,degree,material.level,purpose,ref,material.array_id(q)]
    tag='r841_full_original_and_every_positive_registered_coordinate_spectrum'
    if p.filename(tag,key).is_file():return p.get(tag,key,None)
    v=np.sin(.715*(np.arange(n)+.41))+.013
    ng=gauge.count(degree);v[:-ng]/=np.linalg.norm(v[:-ng]);v[-ng:]/=np.linalg.norm(v[-ng:]);v/=np.linalg.norm(v)
    g=material.raw.field(phase,degree,purpose,ref)[1]['source']
    cover=np.zeros(nr,np.uint8);pred=np.empty(nr);parts=[]
    for lo in range(0,len(g['ell']),6):
        for left in range(0,len(g['sigma']),55):
            cuts=[lo,min(lo+6,len(g['ell'])),left,min(left+55,len(g['sigma']))]
            rec=material.tile(phase,degree,purpose,ref,q,reading,cuts);rows=rec['rows']
            sk=key+cuts;cover[rows]+=1
            pred[rows]=p.get('r841_complete_direction_in_all_actual_rows',sk,
                             lambda:sparse.from_csr(rec)@v[rec['columns']])
            name='r841_true_all_column_Householder_leaf';p.get(name,sk,lambda:tree.leaf(rec))
            i=len(parts);parts.append((i,i+1,name,sk))
    if np.any(cover!=1):raise ValueError('Every genuine Gram and fixed-position row must occur exactly once.')
    checks=[]
    for eps in (2.e-6,1.e-6):
        def test():
            try:
                f=[material.reading(phase,degree,purpose,ref,q+sign*eps*v)['raw'] for sign in (-1.,1.)]
            except (ClosureUnavailable,marked.BranchUnavailable) as exc:
                return dict(available=False,failure=str(exc))
            fd=(f[1]-f[0])/(2*eps);err=float(np.max(abs(fd-pred))/max(1.,np.max(abs(fd)),np.max(abs(pred))))
            return dict(available=bool(err<=5.e-5),relative=err,step=eps,plus=f[1],minus=f[0],
                        finite=fd,analytic=pred,direction=v)
        checks.append(p.get('r841_two_actual_signed_full_material_direction_checks',key+[eps],test))
    if not all(z['available'] for z in checks):
        return p.get(tag,key,lambda:dict(available=False,failure='two_material_scales_or_perturbation_branch',
                                        comparisons=[z.get('relative') for z in checks]))
    while len(parts)>1:
        following=[]
        for i in range(0,len(parts),2):
            a=parts[i]
            if i+1==len(parts):following.append(a);continue
            b=parts[i+1];stage='r841_full_physical_QR_merge';sk=key+[a[0],a[1],b[1]]
            if not p.filename(stage,sk).is_file():
                x=p.get(a[2],a[3],None);y=p.get(b[2],b[3],None)
                p.get(stage,sk,lambda:tree.combine(x,y))
            following.append((a[0],b[1],stage,sk))
        parts=following
    root=p.get(parts[0][2],parts[0][3],None)
    return p.get(tag,key,lambda:dict(available=True,**tree.finalize(root,n)))


def finite_step(material,phase,degree,q):
    """One resumable complete step. Physical gates and descendants are independently visible.

    Retain every attempted physical state in the native payment journal.
    On returning accepted q the outer continuation stores it before another call.
    """
    if (os.environ.get('GITHUB_ACTIONS')!='true' or
        os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public'):
        raise ValueError('Actual R841 computation requires the public Actions allocation.')
    require_new_child_journal(material)
    p=material.p;key=[phase,degree,material.level,material.array_id(q)]
    finish='r841_one_complete_material_step_or_physical_observation'
    if p.filename(finish,key).is_file():return p.get(finish,key,None)
    vals=four_grid_observation(material,phase,degree,q);rows=vals['positions']
    peaks=[a['maximum'] for a in rows];old=np.asarray([a['rms'] for a in rows])
    if vals['finite_Gram_candidate']:
        observations=[shell(material,phase,degree,ref,q) for ref in (1,2)]
        return p.get(finish,key,lambda:dict(reason='four_finite_Gram_grids_checked',
                     original_q=q,all_metric_peaks=peaks,
                     measured_two_shells=[{k:v for k,v in z.items() if k not in ('hull','source_hull','full_six')}
                                           for z in observations],global_phase_qualification_pending=True))
    selected=int(np.argmax(old));purpose,ref=warm.GRIDS[selected]
    try:
        fac=factor(material,phase,degree,purpose,ref,q,rows[selected])
    except (ClosureUnavailable,marked.BranchUnavailable) as err:
        reason=str(err)
        return p.get(finish,key,lambda:dict(reason='unavailable_parameter_branch_on_the_current_finite_input',
                     detail=reason,original_q=q,raw_parent_available=not np.any(q[-gauge.count(degree):])))
    if not fac['available']:return p.get(finish,key,lambda:dict(reason=fac['failure'],original_q=q))
    for damping in (.0002,.004,.04):
        def direction():
            s=fac['full_spectrum'];k=max(1.e-14,damping*s[0])
            v=-fac['scale']*(fac['full_Vt'].T@(s*fac['projected']/(s**2+k**2)))
            return v*min(1.,.65/max(1.e-25,np.max(abs(v))))
        v=p.get('r841_full_spectrum_direction',key+[damping],direction)
        for j in range(13):
            y=q+2.**(-j)*v
            def trial():
                try:
                    observed=four_grid_observation(material,phase,degree,y)['positions']
                except (ClosureUnavailable,marked.BranchUnavailable) as err:
                    return dict(accepted=False,q=y,error=str(err))
                ms=np.asarray([a['rms'] for a in observed]);mh=np.asarray([a['maximum'] for a in observed])
                ok=ms.max()<old.max() and np.all(ms[[0,3]]<=old[[0,3]]*(1.+1.e-5)) and mh.max()<=1.03*max(peaks)
                return dict(accepted=bool(ok),q=y,actual_four_rms=ms,actual_four_peaks=mh)
            obs=p.get('r841_trial_on_all_four_real_material_grids',key+[damping,j,material.array_id(y)],trial)
            if obs['accepted']:
                return p.get(finish,key,lambda:dict(reason='accepted_actual_finite_step',original_q=q,
                              accepted_q=y,actual_four_rms=obs['actual_four_rms'],actual_four_peaks=obs['actual_four_peaks']))
    return p.get(finish,key,lambda:dict(reason='all_true_backtracks_exhausted',original_q=q,all_metric_peaks=peaks))
