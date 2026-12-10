"""Continue a signed H040 field with checked 64-angle natural shoulder geometry."""
import argparse
from contextlib import ExitStack, contextmanager
import importlib
import inspect
import os
from pathlib import Path
import sys
import traceback
from types import SimpleNamespace
from unittest.mock import patch

import contact_H040_soft_free270_continue_with_original_Fourier_tables_for_each_shoulder_grid_4f20805d as legacy

HERE = Path(__file__).resolve()
BASE = legacy.BASE
SCHEMA = 'q151-H040-fine-gram-verified-64-angle-geometry-v1'
LEGACY = ['scripts/contact_H040_soft_free270_continue_with_original_Fourier_tables_for_each_shoulder_grid_4f20805d.py',
          'a03e7a6d4187240e6907b119fb121617230d56e1feac706a53cf1b05ac3c8b23']
BATCH = ['scripts/verify_live_64_angle_shoulder_batches_with_original_chart_guards_4f20805d.py',
         '3cb759251e49d37379ae3ba3a594eba91da4331c935a529ed162950d33a2e93c']
FORCE_READER = ["scripts/read_H040_soft_free270_saved_projected_force_blocks_and_recent_TOTAL_secants_4f20805d.py","c0d17e5675bdeb21335906b238b5ff8f8c64e17098560ad222eb3be08300fc72"]
spline = legacy.previous
quality = legacy.quality


def __getattr__(name):
    return getattr(legacy, name)


def self_ref():
    return [HERE.relative_to(BASE).as_posix(),legacy.digest(HERE)]


def expected_origin(ref):
    q = legacy.signed(ref)
    legacy.check(q['schema'] == SCHEMA and q['entry'] == self_ref() and
                 q['spline_worker'] == legacy.PREVIOUS == spline.self_ref() and
                 q['previous_execution_worker'] == LEGACY == legacy.self_ref() and
                 q['geometry_guard'] == BATCH and legacy.digest(BASE/BATCH[0]) == BATCH[1] and
                 q['fallback_tables'] == legacy.TABLES and
                 Path(legacy.angles.__file__).resolve() == (BASE/legacy.TABLES[0]).resolve() and
                 legacy.digest(Path(legacy.angles.__file__)) == legacy.TABLES[1] and
                 q['preserved_pressure_inputs'] == spline.PRESSURE,
                 'Different registered natural geometry or retained H040 inputs')
    old = spline.expected_origin(q['spline_request'])
    return dict(old,entry=self_ref(),request=ref,spline_worker=legacy.PREVIOUS,
                spline_request=q['spline_request'],geometry_guard=BATCH,
                prior_producers=[*old['prior_producers'],LEGACY,self_ref()])


def source_implementation(entry):
    return sys.modules[__name__] if entry == self_ref() else legacy.source_implementation(entry)


def verified_source_request(receipt, previous_ref=None):
    if receipt['fine_gram_producer']['entry'] != self_ref():
        return legacy.verified_source_request(receipt,previous_ref)
    fn = quality.in_scope(spline.delegate.verified_source_request,self_ref=self_ref,
                          expected_origin=expected_origin,source_implementation=source_implementation)
    return fn(receipt,previous_ref)


def constructor(core, previous_ref):
    def received(receipt):
        return verified_source_request(receipt,previous_ref)
    return quality.in_scope(quality.transport.continuation_constructor(core),verified_source_request=received)


def memory_headroom():
    """Bound the extra angle-table allocation using the available runner and cgroup limits."""
    available = []
    try:
        for line in Path('/proc/meminfo').read_text().splitlines():
            if line.startswith('MemAvailable:'):
                available.append(1024*int(line.split()[1]))
    except (OSError, ValueError, IndexError):
        pass
    for limit, used in [('/sys/fs/cgroup/memory.max','/sys/fs/cgroup/memory.current'),
                        ('/sys/fs/cgroup/memory/memory.limit_in_bytes','/sys/fs/cgroup/memory/memory.usage_in_bytes')]:
        try:
            available.append(max(0,int(Path(limit).read_text())-int(Path(used).read_text())))
        except (OSError,ValueError):
            pass
    return min(available) if available else None


def snapshot(state):
    report = state['report']
    checks = report.get('checks',[])
    bad = [v for v in checks if v.get('equal') is not True]
    return dict(guard=BATCH,active=report.get('active') is True,
                mode=state['mode'],reason=report.get('reason'),headroom_before_bytes=state['headroom'],
                guard_calls=len(checks),bitwise_equal_calls=len(checks)-len(bad),
                first_difference=bad[0] if bad else None,
                original_calls=report.get('original_calls',0),fast_calls=report.get('fast_calls',0),
                table_counts=dict(report.get('tables',{})))


@contextmanager
def cache_with_observed_coefficients(coefficients,timer,original_context,observe):
    """Install the batch scope after the real representative has been attached."""
    legacy.check([Path(coefficients.__file__).resolve().relative_to(BASE).as_posix(),
                  legacy.digest(Path(coefficients.__file__))] == spline.CACHE,
                 'Different spline cache implementation')
    old = inspect.getsource(original_context)
    before = "                with patch.object(geometry, 'rep', coefficients):\n                    return measured(x)"
    after = "                with patch.object(geometry, 'rep', coefficients), batch_scope(instance, observation):\n                    return measured(x)"
    legacy.check(old.count(before)==1 and after not in old,'Different original spline traversal')
    changed = old.replace(before,after)
    legacy.check(changed.replace(after,before)==old,'Nonlocal scalar traversal edit')
    active = {}

    @contextmanager
    def batch_scope(stream, observation):
        observe()
        state = dict(mode='original',headroom=memory_headroom(),report=dict(active=False))
        active[observation] = state
        try:
            with ExitStack() as stack:
                try:
                    if state['headroom'] is None or state['headroom'] < 512*2**20:
                        raise ValueError('Insufficient measured headroom for the angle tables')
                    # The comparison module sets four defaults on import. Preserve the
                    # delegate's environment across both imports and entry-time checks.
                    with patch.dict(os.environ,{}):
                        engine = importlib.import_module(Path(BATCH[0]).stem)
                        legacy.check(Path(engine.__file__).resolve()==(BASE/BATCH[0]).resolve() and
                                     legacy.digest(Path(engine.__file__))==BATCH[1],
                                     'Different verified geometry implementation')
                        state['report'] = stack.enter_context(engine.verified_geometry(stream))
                except (ImportError, AttributeError, OSError, TypeError, KeyError, ValueError) as exc:
                    state['report'] = dict(active=False,reason=str(exc)[:240])
                if state['report'].get('active') is True:
                    state['mode']='verified_64_angle'
                else:
                    geom=getattr(getattr(getattr(stream,'old',None),'_geom',None),'source',None)
                    try:
                        tables,method=legacy.angles.scoped_shoulder(geom)
                    except (AttributeError, OSError, TypeError, KeyError, ValueError):
                        pass
                    else:
                        stack.callback(tables.clear)
                        stack.enter_context(patch.object(geom,'_shoulder',method))
                        state['mode']='original_four_tables'
                # An active geometry mismatch or material error escapes unchanged.
                yield
        finally:
            active.pop(observation,None)

    env=dict(original_context.__wrapped__.__globals__,batch_scope=batch_scope)
    exec(compile(changed,str(Path(coefficients.__file__).resolve())+'::inside_spline_scope','exec'),env)
    old_save=timer.Timing.save
    def save(observation,name,data):
        state=active.get(observation)
        if state is not None:
            data=dict(data,verified_shoulder_batch=snapshot(state))
        return old_save(observation,name,data)
    with patch.object(timer.Timing,'save',save), env[original_context.__name__](timer):
        yield


def run(args):
    done=False
    registered=None
    def observe():
        nonlocal registered,done
        if done:
            return
        try:
            if registered is None:
                ref=[args.plan.resolve().relative_to(BASE).as_posix(),args.plan_sha256]
                inner=legacy.signed(expected_origin(ref)['inner_request'])
                receipt_ref=inner['continued_receipt']
                restore_ref=inner['continued_restore']
                actual=legacy.signed(receipt_ref)
                restore=legacy.signed(restore_ref)
                legacy.check(actual['archive']==restore['archive']==inner['continued_archive'],
                             'Different physical source for the force readout')
                x,d=actual['current_point']
                marker=args.out/'fields'/(x+'_'+d)/'g5t4096'/'reference_arrays'/'projected_total.npz'
                registered=(marker,actual,restore,receipt_ref,restore_ref)
            marker,actual,restore,receipt_ref,restore_ref=registered
            if not marker.is_file():
                return
            done=True
            path=BASE/FORCE_READER[0]
            legacy.check(legacy.digest(path)==FORCE_READER[1],'Different force table reader')
            reader=importlib.import_module(path.stem)
            legacy.check(Path(reader.__file__).resolve()==path.resolve(),'Different loaded force table reader')
            reader.summarize(args.out,actual,restore,receipt_ref,restore_ref)
        except Exception as exc:
            done=True
            print('Optional saved H040 force table: '+type(exc).__name__+': '+str(exc)[:300],flush=True)

    def context(coefficients,timer,original):
        return cache_with_observed_coefficients(coefficients,timer,original,observe)
    # The predecessor installs the original 07d coefficient and scalar contexts.
    delegate=quality.in_scope(legacy.run,expected_origin=expected_origin,constructor=constructor,
                              angles=SimpleNamespace(cache_with_observed_coefficients=context))
    try:
        return delegate(args)
    finally:
        observe()


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    a=cli.parse_args()
    try:
        run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        quality.transport.save(a.out/'fine_gram_material_search_stop.json',
              dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:],
                   outer_entry=self_ref()[0],outer_entry_sha256=self_ref()[1]))
        raise
