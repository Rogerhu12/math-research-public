"""Choose the first ordinary secant trial with current contact and two original shell derivatives."""
from hashlib import sha256
import inspect
import sys
from pathlib import Path
from time import monotonic
from unittest.mock import patch

import numpy as np


def checksum(module):
    return sha256(Path(module.__file__).read_bytes()).hexdigest()


def ranked_scales(control,rule,older,previous,delta_x,delta_d,base,old_size,ratio,guard,audit):
    from contact_F15_30deg_fine_4f20805d import raw
    from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule

    original=(old_size,.5*old_size)
    upper=min(1.,ratio)
    if (type(control) is not LoadedControl or type(rule) is not ShellRule or rule.name!='g5t512'
            or control.W.shape not in ((639,632),(639,633)) or not 0.<old_size<upper
            or raw(older[0]) not in rule.values or raw(previous[0]) not in rule.values):
        return original
    ox,od,_=older
    x,d,_=previous
    if not control.soft and (np.any(od) or np.any(d)):
        return original
    started=monotonic()
    before=rule.traversals
    # The unprojected shell gradients belong to these same measured physical fields.
    _,go,_=rule(ox)
    us,gp,_=rule(x)
    first=float(gp@delta_x)
    curvature=float((gp-go)@delta_x)
    if rule.traversals!=before or not np.isfinite([first,curvature,us]).all() or curvature<0.:
        return original
    observed=base[2]
    if (not observed['proper_pose'] or observed['operator_identity']!=control.operator_identity
            or observed['source_rule']!=rule.name or observed['constraint_residual']>=1.e-7):
        return original
    candidates=[]
    for scale in (old_size,.5*(old_size+upper),upper):
        guard()
        tx=x+scale*delta_x
        td=d+scale*delta_d
        try:
            ec=float(control.cp.value(tx,control.theta,td,control.p.penalty)[0])
        except (ArithmeticError,ValueError):
            return original
        spring=.5*control.stiffness*float(td@td) if control.soft else 0.
        shell=us+scale*first+.5*scale**2*curvature
        total=shell+ec+spring
        if not np.isfinite([ec,spring,shell,total]).all() or ec<0. or spring<0.:
            return original
        candidates.append(dict(scale=float(scale),x=raw(tx),d=raw(td),contact_Nmm=ec,spring_Nmm=spring,
                               shell_prediction_Nmm=float(shell),model_total_Nmm=float(total)))
    best=min(candidates,key=lambda item:item['model_total_Nmm'])
    eps=64.*np.finfo(float).eps*max(1.,abs(base[0]),*(abs(v['model_total_Nmm']) for v in candidates))
    chosen=best['scale'] if best['model_total_Nmm']+eps<min(base[0],candidates[0]['model_total_Nmm']) else old_size
    audit['contact_on_chord']=dict(operator=control.operator_identity,rule=rule.name,
        current_source_x=raw(x),older_source_x=raw(ox),current_source_g=raw(gp),older_source_g=raw(go),
        first_shell_work_Nmm=first,shell_secant_curvature_Nmm=curvature,model_only_trials=candidates,
        original_scale=float(old_size),first_actual_trial_scale=float(chosen),adjacent_angle_ratio=float(ratio),
        material_traversals=rule.traversals-before,ranking_seconds=monotonic()-started)
    # The caller debits all actual trials from its existing eight-read allowance.
    # If this proposed first scale fails, both original backtracking scales follow.
    return original if chosen==old_size else (chosen,*original)


def install_chord(stack):
    import contact_639_chronological_chord_and_halfturn_4f20805d as history
    import contact_source_predict_correct_4f20805d as objective
    if checksum(history)!='0103ea71ddfa5fe64203ed480f4fa98e0b86305c3b91620d1f9e5749bbad4ada':
        return
    if checksum(objective)!='63fde1f4b2b64c24c1277cbde94dffcaf826dcf879f5e51b9025087ae676ce63':
        return
    body=inspect.getsource(history.chord)
    anchor='    for scale in (size,.5*size):'
    if body.count(anchor)!=1:
        return
    filename=history.chord.__code__.co_filename
    def remaining_trials():
        # The original chronological gradient callback owns this call's read allowance.
        caller=sys._getframe(2)
        if caller.f_code.co_name!='gradient' or caller.f_code.co_filename!=filename:
            return 0
        return caller.f_locals.get('budget',0)
    replacement=('    scales=(size,.5*size)\n    if remaining_trials()>=3:\n'
                 '        scales=ranked_scales(control,rule,older,previous,vx,vd,base,size,'
                 'increments[1]/increments[0],guard,audit)\n    for scale in scales:')
    scope=dict(history.chord.__globals__,ranked_scales=ranked_scales,remaining_trials=remaining_trials)
    exec(compile(body.replace(anchor,replacement),history.__file__+'::current_contact_on_chord','exec'),scope)
    stack.enter_context(patch.object(history,'chord',scope['chord']))
