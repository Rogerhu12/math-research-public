"""Complete physical R821 Jacobian, two checks, exact row receipts and candidate GN steps.

The caller supplies the paid R817 native material view and an actual retained
parent vector extended by twelve zeros. All scientific calls require Actions.
"""
import hashlib
import json
import os
from pathlib import Path

import numpy as np
import r796_complete_sparse_position_operator as tree
import r805_whole_paired_gram_derivative as sparse
import r811_eight_marked_length_roots as marked
import r811_finite_amplitudes_on_the_three_original_material_grids as warm
import r821_actual_complete_shell_and_every_material_label as shell
import r821_true_material_closure_and_implicit_columns as true
from r821_full_material_gram_and_zero_layer_inheritance import Material


SOURCES=('r821_true_material_closure_and_implicit_columns.py','r821_periodic_tensor_primitives_and_all_position_jets.py',
         'r821_closed_rings_on_the_original_two_material_halves.py','r821_full_material_gram_and_zero_layer_inheritance.py',
         'r821_actual_complete_shell_and_every_material_label.py','r821_paid_complete_columns_and_real_step_trials.py')


def require_new_child_journal(material):
    if getattr(material,'bound_r821_identity',None)==material.p.identity:return
    doc=json.loads((material.p.root/'input-identity.json').read_bytes())
    home=Path(__file__).parent
    for name in SOURCES:
        if doc['sha256'].get(name)!=hashlib.sha256((home/name).read_bytes()).hexdigest():
            raise ValueError('R821 requires a separately source-bound child payment journal.')
    material.bound_r821_identity=material.p.identity


def factor(material,phase,degree,purpose,ref,q,reading):
    p=material.p;n=len(q);nr=len(reading['raw'])
    key=[phase,degree,material.level,purpose,ref,material.array_id(q)]
    tag='r821_all_original_and_twelve_new_columns_full_real_spectrum'
    if p.filename(tag,key).is_file():return p.get(tag,key,None)
    v=np.sin(.715*(np.arange(n)+.41))+.013
    # The new twelve must be visible in the independent perturbation as well.
    v[:-12]/=np.linalg.norm(v[:-12]);v[-12:]/=np.linalg.norm(v[-12:]);v/=np.linalg.norm(v)
    g=material.raw.field(phase,degree,purpose,ref)[1]['source']
    cover=np.zeros(nr,np.uint8);pred=np.empty(nr);parts=[]
    for lo in range(0,len(g['ell']),6):
        for left in range(0,len(g['sigma']),55):
            cuts=[lo,min(lo+6,len(g['ell'])),left,min(left+55,len(g['sigma']))]
            rec=material.tile(phase,degree,purpose,ref,q,reading,cuts);rows=rec['rows']
            sk=key+cuts;cover[rows]+=1
            pred[rows]=p.get('r821_complete_direction_in_all_actual_rows',sk,
                             lambda:sparse.from_csr(rec)@v[rec['columns']])
            name='r821_true_all_column_Householder_leaf';p.get(name,sk,lambda:tree.leaf(rec))
            i=len(parts);parts.append((i,i+1,name,sk))
    if np.any(cover!=1):raise ValueError('Every genuine Gram and fixed-position row must occur exactly once.')
    checks=[]
    for eps in (2.e-6,1.e-6):
        def test():
            try:
                f=[material.reading(phase,degree,purpose,ref,q+sign*eps*v)['raw'] for sign in (-1.,1.)]
            except (true.ClosureUnavailable,marked.BranchUnavailable) as exc:
                return dict(available=False,failure=str(exc))
            fd=(f[1]-f[0])/(2*eps);err=float(np.max(abs(fd-pred))/max(1.,np.max(abs(fd)),np.max(abs(pred))))
            return dict(available=bool(err<=5.e-5),relative=err,step=eps,plus=f[1],minus=f[0],
                        finite=fd,analytic=pred,direction=v)
        checks.append(p.get('r821_two_actual_signed_full_material_direction_checks',key+[eps],test))
    if not all(z['available'] for z in checks):
        return p.get(tag,key,lambda:dict(available=False,failure='two_material_scales_or_perturbation_branch',
                                        comparisons=[z.get('relative') for z in checks]))
    while len(parts)>1:
        following=[]
        for i in range(0,len(parts),2):
            a=parts[i]
            if i+1==len(parts):following.append(a);continue
            b=parts[i+1];stage='r821_full_physical_QR_merge';sk=key+[a[0],a[1],b[1]]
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
        raise ValueError('Actual R821 computation requires the public Actions allocation.')
    require_new_child_journal(material)
    p=material.p;key=[phase,degree,material.level,material.array_id(q)]
    finish='r821_one_complete_material_step_or_physical_observation'
    if p.filename(finish,key).is_file():return p.get(finish,key,None)
    vals=shell.four_grid_observation(material,phase,degree,q);rows=vals['positions']
    peaks=[a['maximum'] for a in rows];old=np.asarray([a['rms'] for a in rows])
    if vals['finite_Gram_candidate']:
        observations=[shell.shell(material,phase,degree,ref,q) for ref in (1,2)]
        return p.get(finish,key,lambda:dict(reason='four_finite_Gram_grids_checked',
                     original_q=q,all_metric_peaks=peaks,
                     measured_two_shells=[{k:v for k,v in z.items() if k not in ('hull','source_hull','full_six')}
                                           for z in observations],global_phase_qualification_pending=True))
    selected=int(np.argmax(old));purpose,ref=warm.GRIDS[selected]
    try:
        fac=factor(material,phase,degree,purpose,ref,q,rows[selected])
    except (true.ClosureUnavailable,marked.BranchUnavailable) as err:
        reason=str(err)
        return p.get(finish,key,lambda:dict(reason='unavailable_parameter_branch_on_the_current_finite_input',
                     detail=reason,original_q=q,raw_parent_available=not np.any(q[-12:])))
    if not fac['available']:return p.get(finish,key,lambda:dict(reason=fac['failure'],original_q=q))
    for damping in (.0002,.004,.04):
        def direction():
            s=fac['full_spectrum'];k=max(1.e-14,damping*s[0])
            v=-fac['scale']*(fac['full_Vt'].T@(s*fac['projected']/(s**2+k**2)))
            return v*min(1.,.65/max(1.e-25,np.max(abs(v))))
        v=p.get('r821_full_spectrum_direction',key+[damping],direction)
        for j in range(13):
            y=q+2.**(-j)*v
            def trial():
                try:
                    observed=shell.four_grid_observation(material,phase,degree,y)['positions']
                except (true.ClosureUnavailable,marked.BranchUnavailable) as err:
                    return dict(accepted=False,q=y,error=str(err))
                ms=np.asarray([a['rms'] for a in observed]);mh=np.asarray([a['maximum'] for a in observed])
                ok=ms.max()<old.max() and np.all(ms[[0,3]]<=old[[0,3]]*(1.+1.e-5)) and mh.max()<=1.03*max(peaks)
                return dict(accepted=bool(ok),q=y,actual_four_rms=ms,actual_four_peaks=mh)
            obs=p.get('r821_trial_on_all_four_real_material_grids',key+[damping,j,material.array_id(y)],trial)
            if obs['accepted']:
                return p.get(finish,key,lambda:dict(reason='accepted_actual_finite_step',original_q=q,
                              accepted_q=y,actual_four_rms=obs['actual_four_rms'],actual_four_peaks=obs['actual_four_peaks']))
    return p.get(finish,key,lambda:dict(reason='all_true_backtracks_exhausted',original_q=q,all_metric_peaks=peaks))
