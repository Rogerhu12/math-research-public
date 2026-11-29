#!/usr/bin/env python3
"""Complete the original mode lift using two truly joined complete inlets.

The only numerical calls reused are the two full original inlet projections
and their complete parameter Jacobians. Their literal physical core and flow
are reconstructed, the original exact-lift wrapper runs, and every original
raw node, parameter transfer, physical PPoly and finite six-jet gate remains.
"""
import argparse
import hashlib
import inspect
import json
import linecache
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import complete_lift_initial_cache as cache

PREVIOUS_SHA = '3c9a2bce48c7375fa569174b2345ad2f1c200c5cb25e3292b33fc06cc33c25a3'


def main():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--old-initial-record', type=Path)
    parser.add_argument('--old-initial-terminal', type=Path)
    parser.add_argument('--new-initial-record', type=Path)
    parser.add_argument('--new-initial-terminal', type=Path)
    options, arguments = parser.parse_known_args()
    previous_path = HERE/'lift_converged_metric_seed_bounded_integrals.py'
    previous = cache.module('_held10_complete_lift_from_two_joined_inlets',
                            previous_path, PREVIOUS_SHA)
    if '--help' in arguments or '-h' in arguments:
        print(__doc__)
        print('Required: --old-initial-record/terminal and --new-initial-record/terminal FILE')
        sys.argv = [str(previous_path), *arguments]
        return previous.main()
    if any(getattr(options, key) is None for key in
           ('old_initial_record', 'old_initial_terminal', 'new_initial_record', 'new_initial_terminal')):
        raise ValueError('Both actual full initial records and joined owner terminals are required')

    def option(flag):
        if arguments.count(flag) != 1:
            raise ValueError('Require exactly one original option '+flag)
        return arguments[arguments.index(flag)+1]

    context, source, bindings = cache.source_context(option('--source-run'), option('--port'),
        int(option('--modes')), int(option('--angular')), option('--execution-command'))
    old = cache.read_joined_cache(options.old_initial_record, options.old_initial_terminal,
                                 context, 'old')
    new = cache.read_joined_cache(options.new_initial_record, options.new_initial_terminal,
                                 context, 'new')
    caches = {context['old_modes']: old, context['new_modes']: new}
    out = Path(option('--outdir')).resolve()
    receipt = out.with_name(out.name+'-staged-initials-execution.json')
    if out.exists() or receipt.exists():
        raise FileExistsError('The complete staged lift must use a new output and receipt')
    record = dict(kind='actual_original_mode_lift_from_separately_joined_complete_inlets',
        status='starting_original_lift_from_complete_literal_inlets',
        command=list(sys.argv), context=context,
        old_complete_inlet=old['actual_joined_stage'],
        new_complete_inlet=new['actual_joined_stage'],
        source_hashes={**bindings, str(Path(__file__).resolve()): cache.sha(__file__),
            str(Path(cache.__file__).resolve()): cache.sha(cache.__file__),
            str(previous_path): cache.sha(previous_path)},
        original_full_core_and_flow_constructors_retained=True,
        original_outer_exact_lift_initial_wrapper_retained=True,
        original_all_nodes_parameters_PPoly_mean_and_finite_six_jet_gate_retained=True,
        all_cached_initial_parameter_columns_and_real_unlifted_diagnostics_restored=True,
        source_accepted=False, output_accepted=False, new_BVP_or_Jacobian=False,
        actual_initial_cache_installations=0)
    cache.save(receipt, record)

    def install(Flow, Base, phase, restorers):
        original = cache.install_literal_initials(Base, context, caches, phase, restorers)
        record['actual_initial_cache_installations'] += 1
        record['actual_original_unlifted_initial'] = original
        cache.save(receipt, record)

    before = inspect.getsource(previous.main)
    anchor = '                    Flow,Base=original_build(*args,**kwargs)\n'
    replacement = anchor+'                    _held10_install_complete_literal_inlets(Flow,Base,phase,restorers)\n'
    if before.count(anchor) != 1:
        raise ValueError('The original complete-lift unlifted installation boundary changed')
    after = before.replace(anchor, replacement, 1)
    if after.replace(replacement, anchor, 1) != before:
        raise ValueError('An undeclared original full-lift source change occurred')
    record.update(original_main_sha256=hashlib.sha256(before.encode()).hexdigest(),
        executed_main_sha256=hashlib.sha256(after.encode()).hexdigest(),
        reversing_single_declared_inlet_installation_recovers_original_main=True)
    previous._held10_install_complete_literal_inlets = install
    filename = str(Path(__file__).resolve())+'::original_complete_lift_with_literal_initials'
    linecache.cache[filename] = (len(after), None, after.splitlines(keepends=True), filename)
    original_main = previous.main
    exec(compile(after, filename, 'exec'), previous.__dict__)
    sys.argv = [str(previous_path), *arguments]
    try:
        result = previous.main()
        if record['actual_initial_cache_installations'] != 1:
            raise ValueError('Exactly one actual original Base installation is required')
        transfer = out/'transfer.json'
        value = json.loads(transfer.read_text())
        if (value.get('status') != 'nodal_initial_guess_ready'
                or value.get('meridian_two_jets_checked') is not True
                or value.get('accepted_bvp') is not False
                or value.get('source_run_sha256') != context['source_run_sha256']):
            raise ValueError('The full original finite reference lift did not actually return')
        record.update(status='original_complete_unaccepted_mode_lift_returned',
            actual_transfer=dict(path=str(transfer), sha256=cache.sha(transfer)))
        return result
    except BaseException as error:
        record.update(status='original_complete_staged_lift_interrupted_or_failed',
                      actual_exception=type(error).__name__+': '+str(error))
        raise
    finally:
        previous.main = original_main
        cache.save(receipt, record)
        print(json.dumps(dict(status=record['status'], receipt=str(receipt),
            sha256=cache.sha(receipt)), allow_nan=False), flush=True)


if __name__ == '__main__':
    main()
