"""Record actual shell value/gradient and tangent calls without requesting extra source work."""
from collections import defaultdict
from contextlib import contextmanager
import json
from pathlib import Path
from time import perf_counter
from unittest.mock import patch


def save_material_refreshes(out):
    """Read the physical owner's closed trial log, keeping only actual tangent refreshes."""
    from collections import Counter, deque
    from hashlib import sha256

    path = Path(out) / 'current_trials.jsonl'
    if not path.is_file():
        return
    digest = sha256()
    nbytes = 0
    lines = 0
    invalid = 0
    total = 0
    first = []
    last = deque(maxlen=32)
    counts = Counter()
    previous = {}
    try:
        with path.open('rb') as handle:
            for raw_line in handle:
                digest.update(raw_line)
                nbytes += len(raw_line)
                lines += 1
                try:
                    row = json.loads(raw_line)
                except (ValueError, UnicodeError):
                    invalid += 1
                    previous.clear()
                    continue
                if not isinstance(row, dict) or not isinstance(row.get('path_index'), int):
                    continue
                index = row['path_index']
                if row.get('kind') == 'fine_direction':
                    previous[index] = (row, sha256(raw_line).hexdigest())
                    continue
                if row.get('kind') != 'fresh_material_tangent':
                    continue
                old, old_hash = previous.pop(index, ({}, None))
                iteration = row.get('iteration')
                reasons = []
                prior = None
                if iteration == 0:
                    reasons.append('first material tangent in this corrector call')
                elif old and old.get('iteration') == iteration - 1:
                    trials = old['trials']
                    accepted = [t for t in trials if t.get('accepted') is True]
                    alpha = accepted[0]['alpha'] if len(accepted) == 1 else None
                    rho = old.get('gain_ratio')
                    age = old['material_age']
                    prior = dict(iteration=old['iteration'], source_line_sha256=old_hash,
                                 x_before=old['x_sha256'], x_after=old.get('x_after'),
                                 d_before=old['d_sha256'], d_after=old.get('d_after'),
                                 material_x=old['material_linearization'], age_before=age,
                                 trust_radius=old['radius'], shift=old['shift'],
                                 projected_inf_before=old['gradient_inf'],
                                 accepted=old['accepted'], alpha=alpha, gain_ratio=rho,
                                 trial_count=len(trials), actual_delta_J=old.get('actual_delta_J'))
                    if old['accepted']:
                        if alpha is not None and alpha < .5:
                            reasons.append('accepted alpha below 0.5')
                        if rho is None:
                            reasons.append('predicted decrease nonpositive')
                        elif rho < .15:
                            reasons.append('actual/predicted decrease below 0.15')
                        if age + 1 >= 6:
                            reasons.append('six accepted uses reached')
                    elif age > 0:
                        reasons.append('all trials rejected using an aged material tangent')
                if not reasons:
                    reasons.append('cause not identified from adjacent recorded direction')
                for reason in reasons:
                    counts[reason] += 1
                entry = dict(index=index, iteration=iteration, line=lines,
                             source_line_sha256=sha256(raw_line).hexdigest(), x=row['x_sha256'],
                             material_tangent_seconds=row['elapsed_s'], prior_direction=prior,
                             reasons_from_original_corrector=reasons)
                total += 1
                if len(first) < 32:
                    first.append(entry)
                else:
                    last.append(entry)
        result = dict(source_name=path.name, source_bytes=nbytes, source_lines=lines,
                      source_sha256=digest.hexdigest(), invalid_lines=invalid,
                      total_refreshes=total, omitted_refreshes=total-len(first)-len(last),
                      reason_counts=dict(counts), refreshes=first+list(last),
                      scope='Only completed material tangent calls from this execution. Reasons follow the original 639-coordinate corrector at its recorded preceding direction. The reason counts can overlap.')
        dest = Path(out) / 'material_tangent_refreshes.json'
        tmp = dest.with_suffix('.tmp')
        tmp.write_text(json.dumps(result, separators=(',', ':'), allow_nan=False)+'\n')
        tmp.replace(dest)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print('MATERIAL_REFRESH_RECORD_UNAVAILABLE', str(exc), flush=True)


def install(stack, out):
    # These classes are already frozen and imported by the physical owner.
    from contact_639_chronological_chord_and_halfturn_4f20805d import ChronologicalSearch
    from contact_phase_shoulder_moments_4f20805d import ShoulderMomentTangent
    from contact_source_predict_correct_4f20805d import ShellRule, LoadedControl

    calls = defaultdict(dict)
    active = ['outside_chronological_search', None]
    rule_names = {}
    failures = []

    @contextmanager
    def scope(index, theta):
        before = tuple(active)
        active[:] = (index, theta)
        try:
            yield
        finally:
            active[:] = before

    def tally(kind, name, seconds, complete, hits=0, traversals=0):
        index, theta = active
        key = str(index) + ('/'+str(theta) if theta is not None else '')
        label = name+'/'+kind
        group = calls[key]
        row = group.setdefault(label, dict(completed_calls=0,completed_seconds=0.,interrupted_calls=0,
                               interrupted_seconds=0.,source_traversals_started=0,cache_hits=0))
        mode = 'completed' if complete else 'interrupted'
        row[mode+'_calls'] += 1
        row[mode+'_seconds'] += seconds
        row['source_traversals_started'] += traversals
        row['cache_hits'] += hits

    def publish():
        dst = Path(out)/'actual_material_search_call_times.json'
        try:
            dst.parent.mkdir(exist_ok=True,parents=True)
            tmp=dst.with_suffix('.tmp')
            tmp.write_text(json.dumps(dict(calls=dict(calls),clock='perf_counter',
                scope='Value/gradient cache hits, physical source traversals and material tangent calls are timed separately. Loaded-control reads include the shell read. Independent readback wall time remains in the original per-node records.'),indent=2)+'\n')
            tmp.replace(dst)
        except OSError as exc:
            if not failures:
                failures.append(str(exc))
                print('TIMING_RECORD_UNAVAILABLE',str(exc),flush=True)

    value, tangent, read, advance = ShellRule.__call__,ShoulderMomentTangent.tangent,LoadedControl.read,ChronologicalSearch.advance
    def timed_value(rule,x):
        rule_names[id(rule.stream)] = rule.name
        visits, hits = rule.traversals, rule.hits
        start=perf_counter()
        ok=False
        try:
            result=value(rule,x)
            ok=True
            return result
        finally:
            dvisit,dhit=rule.traversals-visits,rule.hits-hits
            tally('material_gradient' if dvisit else 'cached_material',rule.name,perf_counter()-start,ok,dhit,dvisit)

    def timed_tangent(stream,x,W):
        name=rule_names.get(id(stream))
        if name is None:
            rule=stream.stream.rule
            name='g%dt%d'%(rule['order'],rule['nt'])
        start=perf_counter()
        ok=False
        try:
            result=tangent(stream,x,W)
            ok=True
            return result
        finally:
            tally('material_tangent',name,perf_counter()-start,ok)

    def timed_read(control,rule,x,d):
        with scope(active[0],float(control.theta)):
            start=perf_counter()
            ok=False
            try:
                result=read(control,rule,x,d)
                ok=True
                return result
            finally:
                tally('loaded_read_including_material',rule.name,perf_counter()-start,ok)

    def timed_advance(search,control,predictor,fine,previous,native,theta_deg,index,*args,**kwargs):
        with scope(index,float(control.theta)):
            try:
                return advance(search,control,predictor,fine,previous,native,theta_deg,index,*args,**kwargs)
            finally:
                publish()

    stack.callback(publish)
    stack.callback(save_material_refreshes, out)
    stack.enter_context(patch.object(ShellRule,'__call__',timed_value))
    stack.enter_context(patch.object(ShoulderMomentTangent,'tangent',timed_tangent))
    stack.enter_context(patch.object(LoadedControl,'read',timed_read))
    stack.enter_context(patch.object(ChronologicalSearch,'advance',timed_advance))
