"""Select the least measured paired work within a complete new H020 candidate group."""
from contextlib import contextmanager
from hashlib import sha256
from math import fsum, isfinite
from pathlib import Path
from types import FunctionType
from unittest.mock import patch
import json

SCHEMA = 'q151-H020-minimum-measured-paired-work-selector-v1'
POLICY = 'selection_policy.json'
RESULT = 'selection_result.json'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def encoded(value):
    return (json.dumps(value, separators=(',', ':'), allow_nan=False) + '\n').encode()


def save(path, value):
    data = encoded(value)
    check(len(data) < 100000, 'Selector evidence exceeds the small-file limit')
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix('.tmp')
    temporary.write_bytes(data)
    temporary.replace(path)


def reference(path, root):
    data = path.read_bytes()
    return [path.relative_to(root).as_posix(), len(data), sha256(data).hexdigest()]


def registration(p, initial, previous, epoch, marker):
    check(initial['archive_read_complete'] and initial['epoch_source']['stored'] == marker and
          len(initial['accepted_updates']) >= 7 and
          previous['accepted_updates'][:len(initial['accepted_updates'])] == initial['accepted_updates'] and
          not initial.get('group_selector'), 'Different selector boundary or accepted prefix')
    inherited = sorted((trial['points_member'] for row in initial['paired_search']
                        if row['namespace'] == epoch for trial in row['trials']), key=lambda r:r[0])
    check(len({r[0] for r in inherited}) == len(inherited), 'Repeated inherited candidate group')
    identity = dict(schema=SCHEMA, producer=p['entry'], implementation=p['group_selector'],
                    initial_receipt=p['selector_origin'], namespace=epoch,
                    inherited_points_sha256=sha256(encoded(inherited)).hexdigest(),
                    choice='minimum measured paired difference among original eligible candidates',
                    tie_break='lowest original candidate index',
                    inherited_policy='original first eligible candidate; no historical re-selection')
    if p['received'] != p['selector_origin']:
        check(previous.get('group_selector', {}).get('identity') == identity,
              'Different continued selection epoch')
    return identity, {r[0]:r for r in inherited}


def policy(identity, iteration, group, points):
    return dict(selector=identity, iteration=iteration, group=group, points_member=points)


class Selector:
    def __init__(self, root, identity, inherited):
        self.root, self.identity, self.inherited = root, identity, inherited

    def group(self, loc, points, iteration, group):
        ref = reference(points, self.root)
        old = self.inherited.get(ref[0])
        if old is not None:
            check(ref == old and not (loc / POLICY).exists() and not (loc / RESULT).exists(),
                  'Changed original candidate group or its selection policy')
            return None
        item = policy(self.identity, iteration, group, ref)
        path = loc / POLICY
        if path.exists():
            check(json.loads(path.read_bytes()) == item, 'Changed persisted new-group selector')
        else:
            check(not (loc / 'work.npz').exists() and
                  not any(loc.glob('decision_*.json')) and not (loc / RESULT).exists(),
                  'Numerical work predates its explicit new selection policy')
            save(path, item)
        return reference(path, self.root)

    def finish(self, loc, policy_ref, points, standard, valid, candidates):
        check([n for n, *_ in candidates] == [n for n, ok in enumerate(valid) if ok],
              'A valid completed candidate was not evaluated')
        eligible = [row for row in candidates if row[1]['armijo_eligible']]
        selected = min(eligible, key=lambda row:(row[1]['difference_Nmm'], row[0])) if eligible else None
        for row in candidates:
            row[1]['selected'] = row[1]['accepted'] = row is selected
        item = dict(schema=SCHEMA, policy=policy_ref, points_member=reference(points, self.root),
                    native_work=reference(loc / 'work.npz', self.root),
                    completed_material_group=reference(standard, self.root),
                    valid=[bool(v) for v in valid],
                    candidates=[dict(index=row[0], observation=row[1]) for row in candidates],
                    selected_index=None if selected is None else selected[0],
                    added_material_tile_integrations_for_selection=0)
        # One atomic record describes the complete choice before installing its accepted state.
        save(loc / RESULT, item)
        for n, rec, *_ in candidates:
            save(loc / ('decision_' + str(n) + '.json'), rec)
        return selected


@contextmanager
def installed(native, selector):
    old = native.search
    check(old.__name__ == 'search', 'Different original paired search entry')
    scope = dict(old.__globals__, group_selector=selector)
    adapted = FunctionType(search.__code__, scope, search.__name__)
    with patch.object(native, 'search', adapted):
        yield


def audit(book, out, identity, inherited, legacy):
    count, complete, pending = 0, 0, 0
    for row in out['paired_search']:
        if row['namespace'] != identity['namespace']:
            continue
        for trial in row['trials']:
            points = trial['points_member']
            folder = points[0].rsplit('/', 1)[0] + '/'
            pfile, rfile = folder + POLICY, folder + RESULT
            if points[0] in inherited:
                check(points == inherited[points[0]] and pfile not in book.names and rfile not in book.names,
                      'Historical candidate selection was altered')
                continue
            group = int(folder.rstrip('/').rsplit('/', 1)[1])
            registered, pref = book.doc(pfile)
            check(registered == policy(identity, row['iteration'], group, points),
                  'Different actual per-group selector')
            trial['selection_policy'] = dict(source=pref, stored=registered)
            count += 1
            if rfile not in book.names:
                check(not trial.get('decisions'), 'Candidate decisions lack their complete selection record')
                pending += 1
                continue
            result, rref = book.doc(rfile)
            check(result['schema'] == SCHEMA and result['policy'] == pref and
                  result['points_member'] == points and result['native_work'] == trial['source']['member'] and
                  result['completed_material_group'] == trial['completed_material_group'] and
                  trial['source']['done'] == trial['source']['total'] == 2218 and
                  result['added_material_tile_integrations_for_selection'] == 0,
                  'Different completed material evidence for selection')
            _, work, _, _ = legacy.array_file(book, trial['source']['member'][0])
            valid = [bool(v) for v in work['valid']]
            check(result['valid'] == valid and
                  [r['index'] for r in result['candidates']] == [n for n, ok in enumerate(valid) if ok],
                  'Different actual valid-candidate set')
            decisions = {r['member'][0]:r for r in trial.get('decisions', [])}
            expected_decisions = {folder + 'decision_' + str(r['index']) + '.json' for r in result['candidates']}
            check(set(decisions) <= expected_decisions, 'Decision exists for an invalid material candidate')
            eligible = []
            for item in result['candidates']:
                n, rec = item['index'], item['observation']
                criteria = rec['selection_criteria']
                pieces = list(map(fsum, work['work'][n].T))
                slope = rec['selection_parent_slope_Nmm']
                bound = 1.e-4 * trial['alphas'][n] * slope
                wanted = bool(criteria['proper_pose'] and criteria['constraint_residual'] < 1.e-7 and
                              criteria['projected_finite'] and bound < 0 and rec['difference_Nmm'] <= bound)
                check(type(criteria['proper_pose']) is bool and type(criteria['projected_finite']) is bool and
                      isfinite(slope) and slope < 0 and rec['mode'] == 'paired source work' and
                      rec['selection_policy'] == pref and
                      [rec['x'], rec['d']] == trial['points'][n] and
                      [rec['parent_x'], rec['parent_d']] == row['parent'] and rec['alpha'] == trial['alphas'][n] and
                      rec['armijo_work_Nmm'] == bound and
                      [rec['membrane_difference_Nmm'], rec['bending_difference_Nmm']] == pieces and
                      rec['difference_Nmm'] == fsum([*pieces,rec['contact_difference_Nmm'],rec['spring_difference_Nmm']]) and
                      type(rec['armijo_eligible']) is bool and rec['armijo_eligible'] == wanted and
                      type(rec['selected']) is bool and rec['accepted'] is rec['selected'],
                      'Different original eligibility or measured paired work')
                if wanted:
                    eligible.append((rec['difference_Nmm'], n))
                name = folder + 'decision_' + str(n) + '.json'
                if name in decisions:
                    check(decisions[name]['observation'] == rec, 'Different installed selection decision')
            chosen = min(eligible)[1] if eligible else None
            check(result['selected_index'] == chosen and
                  all(r['observation']['selected'] == (r['index'] == chosen) for r in result['candidates']),
                  'Selected candidate is not the minimum measured eligible work')
            installed_all = len(decisions) == len(result['candidates'])
            if row['iteration'] < len(out['accepted_updates']) and chosen is not None:
                check(installed_all and
                      out['accepted_updates'][row['iteration']]['endpoint'] == trial['points'][chosen],
                      'An accepted state differs from its complete recorded selection')
            trial['selection_result'] = dict(source=rref, stored=result,
                                            all_decisions_installed=installed_all)
            complete += int(installed_all)
            pending += int(not installed_all)
    out['group_selector'] = dict(identity=identity, registered_groups=count,
                                  complete_selection_records=complete, pending_selection_records=pending,
                                  inherited_groups_keep_original_policy=True,
                                  added_material_tile_integrations_for_selection=0)


def search(a,proof,tools,folder,ctrl,high,x,d,state,keep,event,guard,frame,work,moves,current_g,packed,unpack,sweep):
    import contact_H020_soft_free295_shorter_steps_from_both_measured_4096_trials_4f20805d as old
    tensor,multipliers,contact=tools
    short=len(proof['accepted_updates']);root=a.out/SPECIAL
    check(len(moves)>=short and high.name=='g5t4096' and ctrl.W.shape==(1935,1929) and ctrl.stiffness==1 and
          (proof['current_x_d']==[raw(x),raw(d)] if len(moves)==short else
           moves[short]['parent']==proof['current_x_d']),'Different measured or resumed parent')
    for m,known in zip(moves[:short],proof['accepted_updates'],strict=True):
        path=a.out/known['record']['member']
        check(previous.reader.digest(path.read_bytes())==known['record']['sha256'] and m['endpoint']==
              [known['observation']['x'],known['observation']['d']],'Different accepted predecessor')
    while not ctrl.allowed(state[2]):
        guard();i=len(moves);g=state[1];parent=[raw(x),raw(d)]
        sub=root/str(i);sub.mkdir(parents=True,exist_ok=True)
        prev=inherited_groups(a,proof,ctrl,high,x,d,state,frame,work,i,guard,sweep,unpack,current_g)
        extra=[];visited=set();accepted=None
        for key,file,delta,points,observed in prev:
            for j,(alpha,point,tr) in enumerate(zip(key['alphas'],points,observed,strict=True)):
                visited.add(tuple(key['points'][j]))
                if tr is None:continue
                other,mat,decision=tr
                extra.append((alpha*delta,other[1]-g))
                if (decision is not None and not decision['accepted']) or accepted is not None:continue
                rec=old.trial_record(state,other,alpha,delta,point);diff=float(other[0]-state[0])
                rhs=1.e-4*alpha*float(g@delta);ok=bool(rec['accepted'] and diff<=rhs)
                rec.update(accepted=ok,difference_Nmm=diff,armijo_work_Nmm=rhs,
                    parent_x=parent[0],parent_d=parent[1],shell_gradient_sha256=raw(mat[1]),mode='registered continuation')
                save(sub/('inherited_'+float(alpha).hex()+'.json'),rec)
                if ok:
                    high.bind_signed(point[0],*mat)
                    publish_step(work,moves,frame,key,file,delta,g,rec,other,point,j,keep,packed)
                    accepted=(*point,other,raw(mat[1]))
        if accepted is not None:x,d,state,current_g=accepted;continue
        matrix=old.shell_matrix(ctrl,x,d,guard)
        for row in moves[-4:]:
            v,_=unpack(work/row['step_file'],row['step_key']);matrix=old.secant_update(matrix,v['s'],v['y'])
        path=sub/'direction.npz'
        owner=dict(parent=parent,projected=raw(g),material=current_g,frame=frame,origin=a.short_sha,iteration=i)
        if path.exists():
            delta=previous.read_bank(path,owner)['delta']
        else:
            delta,choice=select_basis(g,moves,work,unpack,extra,multipliers,matrix)
            save(sub/'choice.json',choice)
            previous.bank(path,owner,delta=delta)
        slope=float(g@delta);check(delta.shape==(1931,) and np.isfinite(slope) and slope<0,'No physical descent')
        alpha=1.
        for j in range(13):
            guard();alphas=[alpha,alpha/2]
            loc=sub/('%02d'%j);loc.mkdir(exist_ok=True);path=loc/'points.npz'
            base=dict(request=a.short_sha,frame=frame,parent=parent,gradient=current_g,projected=raw(g),
                      direction=raw(delta),alphas=alphas)
            base_owner=dict(source=a.measured,entry=a.paired_entry,parent=owner)
            if path.exists():
                anchor=metadata(path)['owner'];key=anchor['trial']
                ids=key['points']
                check(key==dict(base,points=ids) and anchor==dict(base_owner,trial=key),
                      'Different recorded material trial')
                actual=previous.read_bank(path,anchor)
                points=[(actual['x'+str(n)],actual['d'+str(n)]) for n in range(2)]
                check([[raw(xx),raw(dd)] for xx,dd in points]==ids and
                      all(xx.shape==x.shape and dd.shape==d.shape for xx,dd in points),'Different recorded trial coordinates')
            else:
                points=[ctrl.trial(x,d,t*delta) for t in alphas]
                ids=[[raw(xx),raw(dd)] for xx,dd in points];key=dict(base,points=ids);anchor=dict(base_owner,trial=key)
            if parent in ids or ids[0]==ids[1]:break
            if any(tuple(v) in visited for v in ids):alpha/=4.;continue
            visited.update(tuple(v) for v in ids)
            if not path.exists():
                previous.bank(path,anchor,x0=points[0][0],d0=points[0][1],x1=points[1][0],d1=points[1][1])
            policy_ref=group_selector.group(loc,path,i,j)
            group_file=work/('trials_%03d_%02d.npz'%(i,64+j))
            valid,pieces=paired_group(high,points,x,key,anchor,loc,group_file,guard,packed,unpack,sweep,tensor)
            cuts=[];evaluated=[]
            for n,(t,point) in enumerate(zip(alphas,points,strict=True)):
                if not valid[n]:continue
                tx,td=point;other=ctrl.read(high,tx,td);obs=other[2]
                check([obs['x_sha256'],obs['d_sha256']]==ids[n] and obs['operator_identity']==frame['operator'] and
                      obs['source_rule']==high.name,'Different measured trial in held space')
                cm,ends=contact(ctrl,x,tx,d,td)
                check(np.allclose(ends,[state[2]['contact_J']*1000,obs['contact_J']*1000],rtol=2e-7,atol=2e-12),
                      'Different contact integration at the measured ends')
                spring=float(.5*ctrl.stiffness*np.longdouble(td-d)@np.longdouble(td+d))
                change=fsum([*pieces[n],cm,spring]);bound=1.e-4*t*slope
                rec=old.trial_record(state,other,t,delta,point)
                ok=bool(obs['proper_pose'] and obs['constraint_residual']<1.e-7 and np.isfinite(other[1]).all()
                        and bound<0 and change<=bound)
                mat=high.values[ids[n][0]]
                rec.update(accepted=ok,parent_x=parent[0],parent_d=parent[1],mode='paired source work',
                           membrane_difference_Nmm=pieces[n][0],bending_difference_Nmm=pieces[n][1],
                           contact_difference_Nmm=cm,spring_difference_Nmm=spring,difference_Nmm=change,
                           ordinary_difference_Nmm=float(other[0]-state[0]),armijo_work_Nmm=bound,
                           shell_gradient_sha256=raw(mat[1]))
                if policy_ref is None:
                    save(loc/('decision_'+str(n)+'.json'),rec);event(dict(short_step=i,**rec))
                else:
                    rec.update(accepted=False,selected=False,armijo_eligible=ok,selection_policy=policy_ref,
                               selection_parent_slope_Nmm=slope,
                               selection_criteria=dict(proper_pose=bool(obs['proper_pose']),
                                   constraint_residual=obs['constraint_residual'],
                                   projected_finite=bool(np.isfinite(other[1]).all())))
                    evaluated.append((n,rec,other,point,raw(mat[1])))
                der=float(other[1]@delta);curv=(der-slope)/t
                if np.isfinite(curv) and curv>0:cuts.append(-slope/curv)
                if ok and policy_ref is None:
                    publish_step(work,moves,frame,key,group_file,delta,g,rec,other,point,n,keep,packed)
                    accepted=(*point,other,raw(mat[1]));break
            if policy_ref is not None:
                selected=group_selector.finish(loc,policy_ref,path,group_file,valid,evaluated)
                for n,rec,other,point,material in evaluated:
                    event(dict(short_step=i,**rec))
                if selected is not None:
                    n,rec,other,point,material=selected
                    publish_step(work,moves,frame,key,group_file,delta,g,rec,other,point,n,keep,packed)
                    accepted=(*point,other,material)
            if accepted:break
            alpha=min([alpha/4.]+cuts)
        if accepted is None:raise old.RetainedField('No distinct measured paired 4096 step at the saved field')
        x,d,state,current_g=accepted
    return x,d,state
