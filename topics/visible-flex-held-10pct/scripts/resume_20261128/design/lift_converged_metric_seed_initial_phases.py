#!/usr/bin/env python3
"""Observe existing complete inlet operations without another field evaluation.

The delegated lift uses the checked independent integral-row adapter. This
entry adds scalar begin/return/exception observations to operations already
called during Base.initial. Outside that call the original functions execute
without a phase record. No numerical expression, array, cache or gate changes.
"""
import hashlib
import importlib.util
import inspect
import json
import linecache
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
PREVIOUS_SHA = '3c9a2bce48c7375fa569174b2345ad2f1c200c5cb25e3292b33fc06cc33c25a3'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def install_phase_observations(module):
    active = []
    installed = set()

    def dimensions(value):
        shape = getattr(value, 'shape', None)
        if shape is not None:
            return dict(shape=list(shape), dtype=str(value.dtype))
        if isinstance(value, (int, float, str, bool)) or value is None:
            return value
        return dict(type=type(value).__module__+'.'+type(value).__qualname__)

    def wrap(owner, name, label, phase, restorers):
        key = (id(owner), name)
        if key in installed:
            return
        installed.add(key)
        descriptor = inspect.getattr_static(owner, name)
        if isinstance(descriptor, classmethod):
            raise ValueError('Unexpected classmethod in the original inlet path')
        static = isinstance(descriptor, staticmethod)
        original = descriptor.__func__ if static else getattr(owner, name)
        owned = name in owner.__dict__

        def observed(*args, **kwargs):
            if not active:
                return original(*args, **kwargs)
            details = dict(initial_modes=active[-1], operation=label,
                arguments=[dimensions(value) for value in (args if static else args[1:])],
                keyword_arguments={key: dimensions(value) for key, value in kwargs.items()})
            phase('original_initial_operation_enter', **details)
            try:
                result = original(*args, **kwargs)
            except BaseException as error:
                phase('original_initial_operation_exception', **details,
                    original_exception=type(error).__name__+': '+str(error))
                raise
            phase('original_initial_operation_return', **details)
            return result

        setattr(owner, name, staticmethod(observed) if static else observed)

        def restore():
            if getattr(owner, name) is not observed:
                raise RuntimeError('An owned inlet phase hook changed')
            if owned:
                setattr(owner, name, descriptor)
            else:
                delattr(owner, name)
        restorers.append(restore)

    def flow_scope(Flow, Base, phase, restorers):
        for name in ('angular', 'basis', 'project', 'values'):
            wrap(Flow, name, 'Flow.'+name, phase, restorers)
        original = Base.initial

        def initial(self, *args, **kwargs):
            active.append(int(self.M))
            try:
                return original(self, *args, **kwargs)
            finally:
                active.pop()
        Base.initial = initial
        restorers.append(lambda: setattr(Base, 'initial', original))

    def material_scope(actual, phase, restorers):
        cls = actual.MaterialFlattenedSupportCore
        for name in ('__init__', 'evaluate', 'parameter_derivatives',
                     'jet_parameter_derivatives'):
            wrap(cls, name, 'MaterialCore.'+name, phase, restorers)

    module._held10_initial_flow_phases = flow_scope
    module._held10_initial_material_phases = material_scope


def main():
    path = HERE/'lift_converged_metric_seed_bounded_integrals.py'
    if sha(path) != PREVIOUS_SHA:
        raise ValueError('The checked complete integral-row lift changed')
    name = '_held10_complete_lift_with_original_initial_phases'
    spec = importlib.util.spec_from_file_location(name, path)
    previous = importlib.util.module_from_spec(spec)
    sys.modules[name] = previous
    spec.loader.exec_module(previous)
    if '--help' in sys.argv or '-h' in sys.argv:
        return previous.main()
    if sys.argv.count('--outdir') != 1:
        raise ValueError('One new complete-lift output is required')
    out = Path(sys.argv[sys.argv.index('--outdir')+1]).resolve()
    receipt = out.with_name(out.name+'-initial-phase-adapter.json')
    if out.exists() or receipt.exists():
        raise FileExistsError('The complete lift and observation receipt must be new')
    before = inspect.getsource(previous.main)
    edits = (
        ('                actual=sys.modules[loaded.MaterialFlattenedSupportCore.__module__]\n',
         '                actual=sys.modules[loaded.MaterialFlattenedSupportCore.__module__]\n'
         '                _held10_initial_material_phases(actual,phase,restorers)\n'),
        ('                    Flow,Base=original_build(*args,**kwargs)\n',
         '                    Flow,Base=original_build(*args,**kwargs)\n'
         '                    _held10_initial_flow_phases(Flow,Base,phase,restorers)\n'))
    after = before
    for old, new in edits:
        if after.count(old) != 1:
            raise ValueError('An exact initial observation installation anchor changed')
        after = after.replace(old, new)
    restored = after
    for old, new in reversed(edits):
        if restored.count(new) != 1:
            raise ValueError('An inserted initial observation anchor is ambiguous')
        restored = restored.replace(new, old)
    if restored != before:
        raise ValueError('An undeclared complete-lift source change occurred')
    record = dict(kind='scalar_observations_of_existing_complete_initial_operations',
        actual_command=list(sys.argv), source=str(Path(__file__).resolve()),
        source_sha256=sha(__file__), delegated_source=str(path),
        delegated_source_sha256=PREVIOUS_SHA,
        original_main_sha256=hashlib.sha256(before.encode()).hexdigest(),
        executed_main_sha256=hashlib.sha256(after.encode()).hexdigest(),
        exact_insertions=[dict(before=old, after=new) for old, new in edits],
        reversing_declared_installations_restores_original_source=True,
        added_field_or_Jacobian_evaluations=0,
        original_arithmetic_array_cache_quadrature_and_acceptance_changed=False)
    with receipt.open('x') as stream:
        json.dump(record, stream, indent=2, allow_nan=False)
        stream.write('\n')
    install_phase_observations(previous)
    filename = str(Path(__file__).resolve())+'::original_lift_with_initial_call_observations'
    linecache.cache[filename] = (len(after), None, after.splitlines(keepends=True), filename)
    original_main = previous.main
    exec(compile(after, filename, 'exec'), previous.__dict__)
    try:
        return previous.main()
    finally:
        previous.main = original_main


if __name__ == '__main__':
    main()
