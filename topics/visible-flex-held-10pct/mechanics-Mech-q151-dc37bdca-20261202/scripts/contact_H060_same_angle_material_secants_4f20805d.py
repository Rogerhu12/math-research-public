"""Search in the physical tangent using old shell gradients and current-angle contact forces."""
import numpy as np
from contact_F15_30deg_fine_4f20805d import check,raw
from contact_H060_measured_chronological_chord_4f20805d import previous_shell_gradient


def physical_inverse(gradient,pairs,base_inverse):
    """Apply inverse BFGS in physical displacement coordinates with a constrained base inverse."""
    q=gradient.copy()
    coefficients=[]
    for s,y,sy in reversed(pairs):
        a=float(s@q)/sy
        q-=a*y
        coefficients.append(a)
    direction=base_inverse(q)
    for (s,y,sy),a in zip(pairs,reversed(coefficients)):
        direction+=s*(a-float(y@direction)/sy)
    return direction


def positive_pair(s,y):
    value=float(s@y)
    resolution=1.e-12*float(np.linalg.norm(s)*np.linalg.norm(y))
    return (s,y,value) if np.isfinite(value) and value>resolution else None


def contact_and_shell_gradient(control,rule,x,d):
    """Use an already measured shell derivative. A missing derivative leaves the ordinary corrector available."""
    gs=previous_shell_gradient(rule,x)
    if gs is None:return None
    _,gc,_,_,_=control.cp.value(x,control.theta,d,control.p.penalty)
    return gs+gc,raw(gs)


def bounded_correction(control,rule,previous,current,d,keep,guard,emit,*,max_reads,steps=4):
    """Try current-angle secant directions. Only accepted true G5 fields reach the parent solver."""
    from contact_H060_phase_path_gradient_4f20805d import precondition
    check(control.W.shape==(4131,4125) and len(control.A)==6 and not control.soft and control.p.end=='free'
          and rule.name=='g5t512' and np.array_equal(d,np.zeros(2)), 'Expected the measured 0.6 mm fixed/free source chart')
    x=current
    if max_reads<1 or np.array_equal(x,previous):return x,d,0
    guard()
    past=contact_and_shell_gradient(control,rule,previous,d)
    now=contact_and_shell_gradient(control,rule,x,d)
    if past is None or now is None:return x,d,0
    s=x-previous
    if np.max(abs(control.rows@s))>2.e-7:return x,d,0
    pair=positive_pair(s,now[0]-past[0])
    if pair is None:return x,d,0
    pairs=[pair]
    start=rule.traversals
    val=control.read(rule,x,d)
    check(rule.traversals==start and np.allclose(control.W.T@now[0],val[1],rtol=2.e-7,atol=2.e-8),
          'Current physical source or contact gradient did not reproduce its allowed work')
    if control.allowed(val[2]):return x,d,0
    pre=precondition(control,x,d,emit,guard)
    base=lambda v:control.W@pre(control.W.T@v)
    log=dict(kind='measured_physical_secants',operator=control.operator_identity,rule=rule.name,
             theta_degrees=float(np.rad2deg(control.theta)),earlier=raw(previous),current=raw(x),
             prior_shell_gradients=[past[1],now[1]],initial_curvature_Nmm=pair[2],trials=[])
    # Limit each trial to the scale of a physical move already realized by this branch.
    radius=2.*float(np.linalg.norm(s))
    accepted=0
    for i in range(steps):
        guard()
        direction=-physical_inverse(now[0],pairs,base)
        norm=float(np.linalg.norm(direction))
        if not np.isfinite(norm) or norm==0:break
        if norm>radius:direction*=radius/norm
        slope=float(now[0]@direction)
        if not np.isfinite(slope) or slope>=0:break
        chosen=False
        for alpha in (1.,.5,.25):
            if rule.traversals-start>=max_reads:break
            guard()
            tx=x+alpha*direction
            if np.array_equal(tx,x):break
            try:trial=control.read(rule,tx,d)
            except ValueError as exc:
                if str(exc)!='Degenerate or nonfinite fine-rule field':raise
                log['trials'].append(dict(iteration=i,alpha=alpha,degenerate=True))
                continue
            ok=bool(trial[2]['proper_pose'] and trial[2]['constraint_residual']<1.e-7 and np.isfinite(trial[1]).all()
                    and trial[0]<=val[0]+1.e-4*alpha*slope)
            log['trials'].append(dict(iteration=i,alpha=alpha,x=raw(tx),energy_J=trial[0]/1000.,
                                      actual_residual=trial[2]['projected_inf'],accepted=ok))
            if not ok:continue
            keep(tx,d,trial[2]);chosen=True;accepted+=1
            nxt=contact_and_shell_gradient(control,rule,tx,d)
            check(nxt is not None and np.allclose(control.W.T@nxt[0],trial[1],rtol=2.e-7,atol=2.e-8),
                  'Accepted field did not reproduce the full current-angle gradient')
            secant=positive_pair(tx-x,nxt[0]-now[0])
            if secant is not None:pairs.append(secant)
            x,val,now=tx,trial,nxt
            break
        if not chosen or control.allowed(val[2]):break
    log.update(accepted_steps=accepted,source_traversals=rule.traversals-start,final_x=raw(x))
    emit(log)
    return x,d,accepted


def advance(control,predictor,fine,previous,native,theta_deg,index,flags,known,save,guard,
            restored=None,finish=None,*,stability_events,gradient_trials=8):
    """Use part of the existing ordinary point trial allowance and keep the chronological selector."""
    import contact_held_source_event_continuation_4f20805d as events
    import contact_H060_measured_chronological_chord_4f20805d as chronology
    from contact_F15_30deg_fine_4f20805d import save as save_json
    history=save.__self__;basic=events.gradient_first
    def during(current_control,rule,x,d,keep,checked,budget):
        def ordinary(px=x,pd=d,n=budget):return basic(current_control,rule,px,pd,keep,checked,n)
        px,pd,node=previous
        if (budget<2 or flags or index<2 or index>144 or rule.history is not history or current_control is not control
                or rule.name!='g5t512' or control.soft or np.any(d) or not np.array_equal(d,pd)
                or np.array_equal(x,native[0]) or node.get('selected_seed')=='same_control_native'
                or node.get('selected_spectrum_classification')=='resolved_negative'):
            return ordinary()
        if np.array_equal(x,px):
            if str(index-2) not in history.doc['nodes']:return ordinary()
            older,od,prior=history.restore(index-2)
            if (not np.array_equal(od,pd) or node['source_predecessor']!=prior['endpoint']
                    or (theta_deg-node['theta_deg'])*(node['theta_deg']-prior['theta_deg'])<=0):
                return ordinary()
        else:
            pending=history.candidates(index).get('source_predecessor')
            if (not pending or pending[2]['completed'] or not np.array_equal(pending[0],x)
                    or pending[2]['operator_identity']!=control.operator_identity or pending[2]['seed_x']!=raw(px)):
                return ordinary()
            older=px
        if previous_shell_gradient(rule,older) is None or previous_shell_gradient(rule,x) is None:return ordinary()
        start=rule.traversals
        initial=control.read(rule,x,d)[2]
        check(rule.traversals==start,'Current retained shell field was traversed again')
        info=[]
        def log(data):
            info.append(data)
            save_json(history.out/('source_secant_%03d.json'%index),dict(index=index,seed=raw(x),events=info))
        tx,td,accepted=bounded_correction(control,rule,older,x,d,keep,checked,log,max_reads=min(4,budget))
        used=rule.traversals-start
        check(0<=used<=min(4,budget),'Unexpected number of source traversals')
        fx,fd,trace=ordinary(tx,td,budget-used)
        if accepted:
            trace['initial']=initial
            trace['audit'].update(initial_gradient_inf=initial['projected_inf'],initial_potential_J=initial['total_potential_J'])
            trace['audit']['accepted_steps']+=accepted
        trace['audit']['physical_secant']=dict(accepted=accepted,source_traversals=used,events=info)
        trace['audit']['trial_source_evaluations']+=used
        trace['audit']['max_trial_reads']=budget
        return fx,fd,trace
    events.gradient_first=during
    try:
        return chronology.advance(control,predictor,fine,previous,native,theta_deg,index,flags,known,save,guard,
                                  restored,finish,stability_events=stability_events,gradient_trials=gradient_trials)
    finally:events.gradient_first=basic


def check_recorded_shell_pair(archive):
    from hashlib import sha256
    from io import BytesIO
    from zipfile import ZipFile
    import json
    sha='fa27889e784da81feac8f8cf32d598001cf15fdac1e72325dfc22c61e759a2fa'
    check(sha256(archive.read_bytes()).hexdigest()==sha,'Different 0 to 10 degree partial archive')
    with ZipFile(archive) as z:
        root=json.loads(z.read('source_path_progress.json'))
        pending=root['candidates']['2/source_predecessor'];five=root['candidates']['1/source_predecessor']
        check(not pending['completed'] and five['completed'] and pending['seed_x']==five['x_sha256']
              and pending['rule']==five['rule']=='g5t512','Different chronological shell pair')
        def arrays(name):
            data=z.read('path_objects/'+name);check(sha256(data).hexdigest()==name.split('.')[0],'Different saved path object')
            with np.load(BytesIO(data),allow_pickle=False) as f:return {k:f[k].copy() for k in f.files}
        def field(item):
            point=arrays(item['state']);gx=arrays(root['same_field_material']['g5t512'][item['x_sha256']])
            x,g=point['x'],gx['gradient'];m=json.loads(gx['metadata'].item())
            check(raw(x)==m['x_sha256']==item['x_sha256'] and raw(g)==m['gradient_sha256'] and
                  m['model']==root['physical_model'] and m['rule']=='g5t512' and x.shape==g.shape==(4131,)
                  and np.array_equal(point['d'],np.zeros(2)),'Different source gradient, field or fixed travel')
            return x,g
        x0,g0=field(five);x1,g1=field(pending)
    s=x1-x0;y=g1-g0;pair=positive_pair(s,y);check(pair is not None,'Nonpositive measured shell secant')
    # This two-dimensional subspace uses only recorded physical displacements. It does not reconstruct the full W.
    W=np.column_stack((x0/np.linalg.norm(x0),s/np.linalg.norm(s)))
    P=np.diag([.8,1.3]);v=np.array([0.,np.linalg.norm(s)])
    yw=W.T@y;rho=1./pair[2];unit=np.eye(2);left=unit-rho*np.outer(v,yw)
    explicit=left@P@left.T+rho*np.outer(v,v)
    base=lambda force:W@(P@(W.T@force))
    errors=[]
    for g in (g0,g1,y):
        answer=physical_inverse(g,[pair],base)
        exact=W@(explicit@(W.T@g))
        errors.append(float(np.linalg.norm(answer-exact)/max(np.linalg.norm(exact),np.finfo(float).tiny)))
    sec=float(np.linalg.norm(physical_inverse(y,[pair],base)-s)/np.linalg.norm(s))
    check(max(*errors,sec)<1e-12,'Projected inverse BFGS identity failed on the recorded physical slice')
    return dict(run=47363289643,zip_sha256=sha,old_x=raw(x0),unfinished_x=raw(x1),shell_gradients=[raw(g0),raw(g1)],
                source_rule='g5t512',source_work_before_Nmm=float(s@g0),source_work_after_Nmm=float(s@g1),
                shell_secant_work_Nmm=pair[2],measured_slice_dimension=2,
                physical_vs_reduced_inverse_relative_errors=errors,secant_identity_relative_error=sec,
                scope='Checks the physical-coordinate update on two directions from the actual saved shell fields. The two current-angle fingertip contributions and the full 4125-direction correction are measured only by a real continuation.')


if __name__=='__main__':
    import argparse
    import json
    from pathlib import Path
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--check-path-archive',required=True,type=Path);p.add_argument('--out',required=True,type=Path)
    a=p.parse_args()
    a.out.write_text(json.dumps(check_recorded_shell_pair(a.check_path_archive),indent=2,allow_nan=False)+'\n')
