"""Use an eligible previous G5 material tangent for an early trial at the current held control."""
from contextvars import ContextVar
from hashlib import sha256
from pathlib import Path
from time import monotonic
from unittest.mock import patch

import numpy as np

from contact_F15_30deg_fine_4f20805d import raw


def file_sha(module):
    return sha256(Path(module.__file__).read_bytes()).hexdigest()


def early_gradient(original, owner, control, fine, x, d, save, guard, budget):
    if (owner is None or owner[0] is not control or budget < 1 or fine.name != 'g5t512'
            or control.W.shape not in ((639,632),(639,633)) or raw(x) not in fine.values):
        return original(control,fine,x,d,save,guard,budget)
    _, record, matrix, emit, output = owner
    from contact_F15_30deg_fine_4f20805d import save as save_json
    started=monotonic()
    guard()
    before = fine.traversals
    current = control.read(fine,x,d)
    if (fine.traversals != before or control.allowed(current[2]) or
            not current[2]['proper_pose'] or current[2]['constraint_residual'] >= 1e-7 or
            not np.isfinite(current[0]) or not np.isfinite(current[1]).all()):
        return original(control,fine,x,d,save,guard,budget)
    from contact_loaded_tangent_4f20805d import assemble_loaded
    from contact_phase_fine_trust_4f20805d import direction
    contact,contact_g,_,meta = assemble_loaded(control.cp,x,control.theta,d,control.p.penalty,
                                               control.W,spring_stiffness=control.stiffness,guard=guard)
    n = control.W.shape[1]
    if contact.shape != (len(current[1]),len(current[1])) or matrix.shape != (n,n):
        raise ValueError('Different current held tangent or previous G5 search space')
    _,shell_g,_=fine(x)
    expected_g=contact_g.copy()
    expected_g[:n]+=control.W.T@shell_g
    if (fine.stream.old is not control.shell or not np.isfinite(contact).all() or not np.isfinite(matrix).all() or
            not np.allclose(expected_g,current[1],rtol=2e-7,atol=2e-8)):
        return original(control,fine,x,d,save,guard,budget)
    H = np.array(contact,copy=True)
    H[:n,:n] += matrix
    audit=dict(parent_index=record['index'],parent_operator=record['control'],
        parent_terminal_x=record['terminal_x'],parent_terminal_d=record['terminal_d'],
        parent_material_x=record['linearization_x'],material_sha256=record['matrix_raw_sha256'],
        current_operator=control.operator_identity,source_rule=fine.name,
        current_x=raw(x),current_d=raw(d),current_J=float(current[0]/1000),
        current_projected_inf=current[2]['projected_inf'],active_set_sha256=meta['active_set_sha256'],
        original_gradient_first_trial_slots=budget,material_traversals_before=before,trials=[])
    out=output/('early_previous_G5_search_%03d.json' % (record['index']+1))
    def report(stage):
        audit.update(stage=stage,wall_seconds=monotonic()-started,material_traversals_now=fine.traversals)
        save_json(out,audit)
    report('eligible actual G5 material matrix and current contact')
    try:
        step,shift=direction(H,current[1],2.)
    except np.linalg.LinAlgError:
        report('recorded search matrix failed to factor; ordinary gradient predictor')
        return original(control,fine,x,d,save,guard,budget)
    except ValueError as err:
        if str(err)!='Expected a finite descent direction':raise
        report('direction unavailable; ordinary gradient predictor')
        return original(control,fine,x,d,save,guard,budget)
    audit.update(trust_radius=2.,regularization=float(shift))
    slope=float(current[1] @ step)
    if not np.isfinite(step).all() or not np.isfinite(slope) or slope>=0:
        report('direction not a descent; ordinary gradient predictor')
        return original(control,fine,x,d,save,guard,budget)
    quadratic=float(step @ (H @ step))
    accepted=None
    for alpha in (1.,.5)[:min(2,budget)]:
        guard()
        tx,td=control.trial(x,d,alpha*step)
        start=fine.traversals
        try:
            result=control.read(fine,tx,td)
        except ValueError as error:
            if str(error)!='Degenerate or nonfinite fine-rule field':
                raise
            audit['trials'].append(dict(alpha=alpha,degenerate=True,material_traversals=fine.traversals-start))
            report('actual trial degenerate')
            continue
        energy,gradient,observed=result
        predicted=-(alpha*slope+.5*alpha**2*quadratic)
        gain=(current[0]-energy)/predicted if np.isfinite(predicted) and predicted>0 else None
        armijo=bool(np.isfinite(energy) and np.isfinite(gradient).all() and observed['proper_pose'] and
                    observed['constraint_residual']<1e-7 and energy<current[0] and energy<=current[0]+1e-4*alpha*slope)
        good=bool(armijo and (control.allowed(observed) or (gain is not None and gain>=.15 and
                  observed['projected_inf']<current[2]['projected_inf'])))
        audit['trials'].append(dict(alpha=alpha,armijo=armijo,selected=good,potential_J=energy/1000.,
            projected_inf=observed['projected_inf'],gain_ratio=gain,material_traversals=fine.traversals-start))
        report('actual trial read')
        if good:
            save(tx,td,observed)
            accepted=(tx,td,result)
            break
    used=len(audit['trials'])
    remaining=budget-used if accepted is None else 0
    if accepted is None:
        fx,fd,trace=original(control,fine,x,d,save,guard,remaining)
    else:
        fx,fd,chosen=accepted
        trace=dict(current=chosen,initial=current[2],audit=dict(max_trial_reads=budget,
            initial_gradient_inf=current[2]['projected_inf'],trial_source_evaluations=0,
            accepted_steps=1,rejected_invalid_trial=False,final_gradient_inf=chosen[2]['projected_inf'],
            initial_potential_J=current[0]/1000.,final_potential_J=chosen[0]/1000.,stationary=control.allowed(chosen[2])))
    audit.update(entered_original_gradient_first=accepted is None,ordinary_gradient_slots_visited=trace['audit']['trial_source_evaluations'],
                 ordinary_gradient_slots_not_dispatched=(budget-used if accepted is not None else 0),
                 material_traversals_after=fine.traversals)
    trace['audit'].update(early_previous_G5=audit,max_trial_reads=budget)
    trace['audit']['trial_source_evaluations']+=used
    report('measured trial sequence complete')
    emit(dict(kind='early_previous_G5_control_trial',**audit))
    return fx,fd,trace


def install(stack, output):
    import contact_held_639_recent_material_search_4f20805d as recent
    import contact_held_source_event_continuation_4f20805d as events
    import contact_639_previous_accepted_G5_material_4f20805d as carry
    import contact_phase_fine_trust_4f20805d as trust
    if (file_sha(recent),file_sha(events),file_sha(carry),file_sha(trust))!=('1f61f4c689676a5f630a6c1df490ff1a6b46ce6fea7ef5b2bbb9c42b9c802ad0','f27992ce87a62ccca5d6ce10d877414f0ec427cd8ce5279f183954881a0a3b2a','ce53d910fc058e14a5c025b76ae781423334eae7ed8ab1df36583eab53af8630','2bc104bf1ad538264fac8eb68cf0803c2d363c541fc61e753a72257dca464a6a'):
        raise ValueError('Different physical source-search dependencies')
    original_gradient=events.gradient_first
    original_install=recent.install
    active=ContextVar('ordinary_previous_G5_before_gradient',default=None)
    token=active.set(None)
    stack.callback(active.reset,token)
    def capture(control,emit,previous,remember):
        result=original_install(control,emit,previous,remember)
        active.set(None)
        if previous is not None:
            meta,matrix=previous
            if (meta['source_rule']=='g5t512' and 'calibration' in meta and meta['index']>=1 and
                    np.ndim(matrix)==2 and matrix.shape==(control.W.shape[1],)*2 and
                    raw(matrix)==meta['matrix_raw_sha256']):
                active.set((control,meta,matrix,emit,output))
        return result
    def gradient(control,fine,x,d,save,guard,budget):
        return early_gradient(original_gradient,active.get(),control,fine,x,d,save,guard,budget)
    stack.enter_context(patch.object(recent,'install',capture))
    stack.enter_context(patch.object(events,'gradient_first',gradient))


def record_independent_calls(read, history, material_owner, model, h):
    """Retain actual shell derivatives where the original physical read already requests an independent rule."""
    import json
    import os
    from contact_source_predict_correct_4f20805d import ShellRule
    from contact_F15_30deg_fine_4f20805d import check,save as save_json
    def encoded(x):
        return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)
    def wrapped(index):
        x,d,point=history.restore(index)
        before_call=ShellRule.__call__
        audit=[]
        def evaluate(rule,field):
            if rule.name not in ('g3t512','g5t256'):
                return before_call(rule,field)
            check(np.array_equal(field,x),'Independent read changed the measured physical field')
            key=raw(field)
            # The signed chart and operator describe this field in the body frame. The applied
            # angle and both finger coordinates remain with LoadedControl.read at each new visit.
            provenance=dict(material_owner=material_owner,chart=model['chart_source'],capture=model['material_capture'],
                            h_mm=float(h),rule=rule.name,x_sha256=key,shape=list(field.shape),unit='N mm')
            folder=history.out/'independent_material'/rule.name
            folder.mkdir(parents=True,exist_ok=True)
            path=folder/(key+'.npz')
            origin='current scheduled source traversal'
            if path.is_file():
                with np.load(path,allow_pickle=False) as f:
                    info=f['metadata'].item()
                    check(sha256(info.encode()).hexdigest()==f['metadata_sha256'].item(),'Independent-source header changed')
                    head=json.loads(info)
                    gradient=f['gradient'].copy()
                check(head['provenance']==provenance and raw(gradient)==head['raw_gradient'] and
                      gradient.shape==field.shape and np.isfinite(gradient).all() and np.isfinite(head['Nmm']),
                      'Independent-source material or quadrature changed')
                rule.bind_signed(field,head['Nmm'],gradient,head['fields'])
                origin='stored full shell energy and gradient at the same material field'
            before=rule.traversals
            energy,gradient,details=before_call(rule,field)
            check(gradient.shape==field.shape and np.isfinite(gradient).all() and np.isfinite(energy),
                  'Invalid own independent-rule shell derivative')
            if not path.exists():
                info=encoded(dict(provenance=provenance,raw_gradient=raw(gradient),Nmm=float(energy),fields=details,
                              origin_operator=point['operator_identity'],origin_endpoint=point['endpoint'],
                              origin_angle_deg=point['theta_deg'],origin_d=raw(d)))
                tmp=path.with_suffix('.partial')
                with tmp.open('wb') as sink:
                    np.savez(sink,metadata=info,metadata_sha256=sha256(info.encode()).hexdigest(),gradient=gradient)
                os.replace(tmp,path)
            audit.append(dict(source=rule.name,origin=origin,operator=point['operator_identity'],
                        endpoint=point['endpoint'],x=key,d=raw(d),material_traversals=rule.traversals-before,
                        member=str(path.relative_to(history.out)),raw_gradient=raw(gradient)))
            return energy,gradient,details
        try:
            with patch.object(ShellRule,'__call__',evaluate):return read(index)
        finally:
            if audit:
                save_json(history.out/('independent_material_calls_%03d.json'%index),audit)
    return wrapped
