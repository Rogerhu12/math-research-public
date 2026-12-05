"""Predict an ordinary 639-coordinate first-return node from its own two accepted predecessors."""
from hashlib import sha256
import json

import numpy as np

from contact_F15_30deg_fine_4f20805d import check, raw
from contact_H060_measured_chronological_chord_4f20805d import scalar_prediction
from contact_held_own_history_halfturn_candidate_4f20805d import offer, source_indices
from contact_source_path_history_4f20805d import History


def bind_material(history, owner, rule, x):
    key = raw(x)
    if key in rule.values:
        return True
    path = history.out / 'materials' / ('saved_g5_' + key + '.npz')
    if not path.exists():
        return False
    with np.load(path, allow_pickle=False) as saved:
        gradient = saved['gradient'].copy()
        meta = json.loads(saved['metadata'].item())
    check(meta['owner'] == owner and meta['x'] == key and meta['g'] == raw(gradient) and
          gradient.shape == x.shape == (639,), 'Different material derivative or coordinate owner')
    rule.bind_signed(x, meta['Nmm'], gradient, meta['material'])
    return True


def chord(control, rule, previous, older, x, d, record, guard, load):
    px, pd, last = previous
    ox, od, old = older
    audit = dict(accepted=False, older=old['endpoint'], latest=last['endpoint'], trials=[])
    if (not np.array_equal(x, px) or not np.array_equal(d, pd) or
            last['source_predecessor'] != old['endpoint'] or
            not all(p['stationary_on_fine_rule'] and p['sampled_stationary_chain_from_declared_anchor']
                    for p in (last, old)) or
            last['selected_seed'] != 'source_predecessor' or
            any(p.get('selected_spectrum_classification') == 'resolved_negative' for p in (last, old))):
        return x, d, None, audit
    last_area = np.asarray(last['actual']['finger_area_mm2'])
    old_area = np.asarray(old['actual']['finger_area_mm2'])
    increments = (last['theta_deg'] - old['theta_deg'], float(np.rad2deg(control.theta)) - last['theta_deg'])
    if increments[0]*increments[1] <= 0. or not np.array_equal(last_area > 0., old_area > 0.):
        return x, d, None, audit
    check((raw(px), raw(pd), raw(ox), raw(od)) ==
          (last['actual']['x_sha256'], last['actual']['d_sha256'], old['actual']['x_sha256'], old['actual']['d_sha256']),
          'Different chronological shell or finger state')
    if not load(ox) or not load(px):
        return x, d, None, audit
    guard()
    before = rule.traversals
    vx = px-ox
    vd = pd-od
    if not control.soft:
        check(not np.any(od) and not np.any(pd), 'Fixed finger travel changed')
    if not (np.any(vx) or np.any(vd)):
        return x, d, None, audit

    def derivative(xx, dd):
        _, gs, _ = rule(xx)
        _, gc, gd, _, _ = control.cp.value(xx, control.theta, dd, control.p.penalty)
        travel_work = float((gd + control.stiffness*dd) @ vd) if control.soft else 0.
        return float((gs+gc) @ vx), travel_work
    first = derivative(ox,od)
    last_work = derivative(px,pd)
    base = control.read(rule, px, pd)
    check(rule.traversals == before, 'Historical shell gradient was reintegrated')
    audit.update(older_shell_and_travel_work_Nmm=first, latest_shell_and_travel_work_Nmm=last_work,
                 control_rad=float(control.theta), operator=control.operator_identity,
                 source_rule=rule.name, actual_seed_J=float(base[0]/1000.))
    choice = scalar_prediction(sum(first), sum(last_work), increments[1]/increments[0])
    if choice is None or control.allowed(base[2]):
        return x, d, None, audit
    size, audit['proposal'] = choice
    for scale in (size,.5*size):
        guard()
        tx, td = px+scale*vx, pd+scale*vd
        if np.array_equal(tx,px) and np.array_equal(td,pd):
            break
        try:
            E,g,observed = control.read(rule,tx,td)
        except ValueError as err:
            if str(err) != 'Degenerate or nonfinite fine-rule field':
                raise
            audit['trials'].append(dict(scale=scale,degenerate=True))
            continue
        valid = bool(np.isfinite(E) and np.isfinite(g).all() and observed['proper_pose'] and
                     observed['constraint_residual'] < 1.e-7 and E < base[0] and
                     E <= base[0]+1.e-4*scale*sum(last_work))
        audit['trials'].append(dict(scale=scale,accepted=valid,potential_J=E/1000.,projected_inf=observed['projected_inf']))
        if valid:
            record(tx,td,observed)
            audit.update(accepted=True,actual_x=raw(tx),actual_d=raw(td))
            return tx,td,base[2],audit
    return x,d,None,audit


class ChronologicalSearch:
    """Wrap one serial fixture history. The matrix is optional and is retained only in process memory."""
    def __init__(self, ordinary, emit):
        self.ordinary = ordinary
        self.emit = emit
        self.matrix = None

    def advance(self, control, predictor, fine, previous, native, theta_deg, index, flags, known, save, guard,
                restored=None, finish=None, *, stability_events, gradient_trials=8):
        from contact_held_639_recent_material_search_4f20805d import install
        import contact_held_source_event_continuation_4f20805d as events
        history = getattr(finish,'__self__',None)
        check(isinstance(history,History) and fine.name=='g5t512' and predictor.name=='g3t256' and
              control.W.shape in ((639,632),(639,633)), 'Different loaded temporal history')
        owner = sha256(json.dumps(history.model,sort_keys=True).encode()).hexdigest()
        check(history.model['W']==raw(control.W) and history.model['A']==raw(control.A) and
              history.model['source_rule']==fine.name and history.model['spring_coordinates']==2*int(control.soft),
              'Different shell chart or held controls')
        def bind(xx):
            return bind_material(history,owner,fine,xx)
        def index_operator(i):
            if i==index:
                return control.operator_identity
            row=history.restore(i)[2]
            return type(control)(control.shell,control.ex,control.cp,control.W,control.p,
                                 np.deg2rad(row['theta_deg']),owner).operator_identity
        if source_indices(index):
            offer(history,index,control,fine,bind,index_operator,save,self.emit,guard)
            restored=history.candidates(index)
        current_events=stability_events(index,'source_predecessor',previous,previous[0],previous[1],previous[2]['actual'],flags)
        ordinary_node=not flags and not current_events
        old_matrix=self.matrix
        if old_matrix is not None:
            rec=old_matrix[0]
            if (not ordinary_node or rec['owner']!=owner or rec['index']!=index-1 or
                    rec['terminal_x']!=raw(previous[0]) or rec['terminal_d']!=raw(previous[1]) or
                    rec['control']!=previous[2]['operator_identity'] or rec['index']<1 or
                    previous[2]['selected_seed']!='source_predecessor' or
                    previous[2].get('selected_spectrum_classification')=='resolved_negative' or
                    str(index-2) not in history.doc['nodes']):
                old_matrix=None
            else:
                older=history.restore(index-2)[2]
                diff=(theta_deg-previous[2]['theta_deg'])*(previous[2]['theta_deg']-older['theta_deg'])
                if diff<=0. or not np.array_equal(np.asarray(previous[2]['actual']['finger_area_mm2'])>0.,
                                                 np.asarray(older['actual']['finger_area_mm2'])>0.):
                    old_matrix=None
        captured={}
        def remember(x,d,origin,operator,calibration,matrix,rule):
            if ordinary_node:
                captured[(raw(x),raw(d))]=(dict(owner=owner,index=index,terminal_x=raw(x),terminal_d=raw(d),
                    linearization_x=origin,control=operator,calibration=calibration,source_rule=rule,
                    matrix_raw_sha256=raw(matrix)),matrix)
        original_solve=control.solve_candidate
        ordinary_gradient=events.gradient_first
        def gradient(ctrl,rule,x,d,record,deadline,budget):
            tx,td,initial,audit=x,d,None,dict(accepted=False,trials=[])
            if (index>=2 and ordinary_node and budget>=2 and not (restored and restored.get('source_predecessor')) and
                    str(index-2) in history.doc['nodes']):
                tx,td,initial,audit=chord(ctrl,rule,previous,history.restore(index-2),x,d,record,deadline,bind)
            used=len(audit['trials'])
            fx,fd,trace=ordinary_gradient(ctrl,rule,tx,td,record,deadline,max(0,budget-used))
            if initial is not None:
                trace['initial']=initial
                trace['audit'].update(initial_gradient_inf=initial['projected_inf'],initial_potential_J=initial['total_potential_J'])
                trace['audit']['accepted_steps']+=1
            trace['audit']['chronological_chord']=audit
            trace['audit']['max_trial_reads']=budget
            trace['audit']['trial_source_evaluations']+=used
            return fx,fd,trace
        install(control,self.emit,old_matrix,remember)
        events.gradient_first=gradient
        try:
            result=self.ordinary(control,predictor,fine,previous,native,theta_deg,index,flags,known,save,guard,
                                 restored,finish,stability_events=stability_events,gradient_trials=gradient_trials)
        finally:
            control.solve_candidate=original_solve
            events.gradient_first=ordinary_gradient
        rx,rd,row=result
        self.matrix=captured.get((raw(rx),raw(rd))) if (row['stationary_on_fine_rule'] and
                         row['selected_seed']=='source_predecessor') else None
        return result
