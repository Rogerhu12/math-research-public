#!/usr/bin/env python3
"""Run one complete original inlet in its own process for a full mode lift.

All source, physical-port, full raw and exact-lift setup gates precede the
unchanged original initial call. The new-mode producer obtains the old scales
from the original constructor, releases that object, and constructs the new
mode separately. It does not perform a lift or claim any BVP acceptance.
"""
import argparse
import datetime
import hashlib
import inspect
import json
import linecache
import os
from pathlib import Path
import resource
import sys
import time

for _key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_key] = '1'

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import complete_lift_initial_cache as cache


def main():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--stage', choices=('old', 'new'))
    parser.add_argument('--execution-command', type=Path)
    options, arguments = parser.parse_known_args()
    original_path = cache.SCRIPTS/'resume_m3/prepare_lifted_mode_restart.py'
    original = cache.module('_staged_initial_original_lift_setup', original_path,
                            cache.ORIGINAL_LIFT_SHA)
    if '--help' in arguments or '-h' in arguments:
        print(__doc__)
        print('Required additional options: --stage old|new --execution-command FILE')
        sys.argv = [str(original_path), *arguments]
        return original.main()
    if options.stage is None or options.execution_command is None:
        raise ValueError('The explicit inlet stage and complete execution binding are required')

    def option(flag):
        if arguments.count(flag) != 1:
            raise ValueError('Require exactly one original option '+flag)
        return arguments[arguments.index(flag)+1]

    if '--raw' in arguments or '--tail-config' in arguments:
        raise ValueError('Use only the recorded full raw and actual explicit enlarged port')
    source, port, out = (Path(option(flag)).resolve() for flag in
                         ('--source-run', '--port', '--outdir'))
    repo = cache.SCRIPTS.parents[2]
    if out == repo or repo in out.parents:
        raise ValueError('Complete numerical inlet packages belong only in scratch')
    modes, angular = int(option('--modes')), int(option('--angular'))
    context, source_record, bindings = cache.source_context(source, port, modes,
        angular, options.execution_command)
    adapter_path = cache.SCRIPTS/'resume_20261128/analytic/material_core_integral_row_batches.py'
    dead_path = cache.SCRIPTS/'resume_20261128/analytic/material_support_dead_array_release.py'
    trim_path = HERE/'complete_factor_mmap.py'
    adapter = cache.module('_staged_initial_complete_integrals', adapter_path,
                           cache.CORE_ADAPTER_SHA)
    dead = cache.module('_staged_initial_dead_arrays', dead_path, cache.DEAD_ARRAY_SHA)
    trim = cache.module('_staged_initial_unused_allocator', trim_path, cache.TRIM_SHA)
    sources = dict(bindings)
    sources.update({str(path.resolve()): cache.sha(path) for path in
        (Path(__file__), Path(cache.__file__), original_path, adapter_path, dead_path, trim_path)})
    receipt = out.with_name(out.name+'-stage-execution.json')
    journal = out.with_name(out.name+'-stage-phases.jsonl')
    if out.exists() or receipt.exists() or journal.exists():
        raise FileExistsError('Each complete inlet stage requires new output and records')
    started = time.monotonic()
    record = dict(kind='separate_original_complete_initial_execution', stage=options.stage,
        status='starting_original_complete_initial_stage', command=list(sys.argv),
        started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        actual_execution_command=dict(path=str(options.execution_command.resolve()),
                                      sha256=cache.sha(options.execution_command)),
        context=context, source_hashes=sources, source_accepted=False,
        output_accepted=False, new_BVP_or_Jacobian=False,
        original_full_reference_six_jet_check_not_yet_run=True)

    def phase(name, **fields):
        row = dict(event=name, utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                   seconds=time.monotonic()-started, memory=trim.memory(), **fields)
        with journal.open('a') as stream:
            stream.write(json.dumps(row, allow_nan=False)+'\n')
            stream.flush()
        record['last_observed_phase'] = row
        cache.save(receipt, record)

    cache.save(receipt, record)
    restorers = []
    original_load = original.module

    def load(name, path):
        value = original_load(name, path)
        if name == 'resize_core':
            actual = sys.modules[value.MaterialFlattenedSupportCore.__module__]
            integral_install, restore = adapter.install(actual, position_rows=64, weighted_rows=64)
            restorers.append(restore)
            dead_install, restore = dead.install(actual)
            restorers.append(restore)
            record['actual_integral_installation'] = integral_install
            record['actual_dead_array_installation'] = dead_install
            phase('actual_integral_and_dead_array_adapters_installed')
        return value
    original.module = load

    def produce(a, rec, Base, cfg, physical_port, q, warp, old_m, new_m, raw):
        original_initial, factory, original_initial_record = cache.original_unlifted_initial(Base)
        phase('original_old_scale_constructor_enter', modes=old_m,
              actual_target_port_sha256=context['enlarged_target_port_sha256'])
        old = Base(cfg, physical_port, q, old_m, int(rec['angular']), False, warp)
        phase('original_old_scale_constructor_return', modes=old.M)
        with np.load(raw, allow_pickle=False) as r:
            x, y0, p0 = r['x'].copy(), r['y'].copy(), r['p'].copy()
            if (y0.shape != (old.n, len(x)) or p0.shape != (old_m,)
                    or not np.array_equal(r['pscale'], old.pscale)):
                raise ValueError('Raw dimensions or old physical parameter scales differ')
        if options.stage == 'old':
            obj, p = old, p0
            phase('original_complete_Lift_initial_enter', modes=obj.M,
                  original_projection_angular=max(2048, 128*obj.M))
        else:
            old_scales = old.pscale.copy()
            del old
            phase('old_scale_only_object_released_before_new_constructor',
                  release=trim.collect_and_trim(), old_initial_was_called=False)
            nt = a.angular or max(int(rec['angular']), 32*new_m)
            phase('original_new_constructor_enter', modes=new_m, angular=nt)
            obj = Base(cfg, physical_port, q, new_m, nt, False, warp)
            phase('original_new_constructor_return', modes=obj.M)
            p = np.zeros(new_m)
            p[0] = p0[0]
            p[1:old_m] = p0[1:]*old_scales/obj.pscale[:old_m-1]
            phase('original_complete_Lift_initial_enter', modes=obj.M,
                  original_projection_angular=max(2048, 128*obj.M),
                  original_physical_parameter_transfer_order_retained=True)
        result = cache.write_complete_initial(obj, p, context, options.stage,
            a.outdir, sources, original_initial_record)
        phase('original_complete_Lift_initial_returned_and_saved', modes=obj.M,
            complete_record=str((a.outdir/'complete-initial.json').resolve()),
            complete_record_sha256=cache.sha(a.outdir/'complete-initial.json'),
            complete_initial_sha256=result['complete_initial']['sha256'],
            initial_shape=result['complete_initial']['arrays']['initial']['shape'],
            initial_jac_shape=result['complete_initial']['arrays']['initial_jac']['shape'])
        record['status'] = 'original_complete_initial_stage_returned'
        record['complete_initial_record'] = dict(path=str((a.outdir/'complete-initial.json').resolve()),
            sha256=cache.sha(a.outdir/'complete-initial.json'))
        return result

    before = inspect.getsource(original.main)
    anchor = '    old=Base(cfg,port,q,old_m,int(rec["angular"]),False,warp)\n'
    if before.count(anchor) != 1:
        raise ValueError('The original full lift setup boundary changed')
    prefix, omitted = before.split(anchor, 1)
    suffix = ('    return _produce_complete_original_initial(a,rec,Base,cfg,port,q,warp,'
              'old_m,new_m,raw)\n')
    executed = prefix+suffix
    record['original_setup_prefix_sha256'] = hashlib.sha256(prefix.encode()).hexdigest()
    record['original_main_sha256'] = hashlib.sha256(before.encode()).hexdigest()
    record['executed_stage_main_sha256'] = hashlib.sha256(executed.encode()).hexdigest()
    record['unchanged_original_setup_prefix_preserved'] = before.startswith(prefix)
    record['original_lift_suffix_not_executed'] = True
    original._produce_complete_original_initial = produce
    filename = str(Path(__file__).resolve())+'::original_setup_then_complete_initial_stage'
    linecache.cache[filename] = (len(executed), None, executed.splitlines(keepends=True), filename)
    exec(compile(executed, filename, 'exec'), original.__dict__)
    sys.argv = [str(original_path), *arguments]
    try:
        original.main()
        if record['status'] != 'original_complete_initial_stage_returned':
            raise ValueError('The original complete initial did not actually return')
    except BaseException as error:
        record.update(status='complete_initial_stage_interrupted_or_failed',
                      actual_exception=type(error).__name__+': '+str(error))
        raise
    finally:
        original.module = original_load
        for restore in reversed(restorers):
            restore()
        record.update(seconds=time.monotonic()-started,
            finished_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
            maximum_process_RSS_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        cache.save(receipt, record)
        print(json.dumps(dict(status=record['status'], receipt=str(receipt),
            sha256=cache.sha(receipt), maximum_process_RSS_KiB=record['maximum_process_RSS_KiB']),
            allow_nan=False), flush=True)


if __name__ == '__main__':
    main()
