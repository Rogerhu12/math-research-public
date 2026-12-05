"""Record actual shell value/gradient and tangent calls without requesting extra source work."""
from collections import defaultdict
from contextlib import contextmanager
import json
from pathlib import Path
from time import perf_counter
from unittest.mock import patch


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
    stack.enter_context(patch.object(ShellRule,'__call__',timed_value))
    stack.enter_context(patch.object(ShoulderMomentTangent,'tangent',timed_tangent))
    stack.enter_context(patch.object(LoadedControl,'read',timed_read))
    stack.enter_context(patch.object(ChronologicalSearch,'advance',timed_advance))
