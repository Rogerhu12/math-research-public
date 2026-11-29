#!/usr/bin/env python3
"""Optional, nonblocking metadata capture after the real original inlet returns.

install_on_original_base(Base, output, context_refs=...) returns (record,
restore). Install on the actual Base returned by adaptive.build_classes before
install_core_lift wraps it. This observes the original unlifted initial method,
calls that method exactly once, and returns the very same result. The first
successful return supplies an already constructed actual core. No additional
factory, flow, evaluate, summary, integral, quadrature or Jacobian call occurs.

output is a fresh scratch JSON filename in an existing directory. context_refs
must identify immutable actual command/input snapshots as path/SHA pairs. The
adjacent initial-context and observation JSON files belong to the same optional
capture. Ordinary metadata errors disable/record capture without rejecting the
original solve. Its original exceptions and interrupts still propagate. No
capture is an acceptance gate, a finite-core error certificate, or a claim that
the outer exact-lift initial has already returned.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import functools
import hashlib
import importlib.util
import inspect
import json
import os
from pathlib import Path
import tempfile


HERE = Path(__file__).resolve().parent
ORIGINAL_INITIAL_FILE_SHA256 = 'eb70e36397ea47638e042e7f2ef465ccef30cd853342adf049c2e3718261ac70'
CAPTURE_SOURCE_SHA256 = 'db07ca7878830cf2259dbf2859a3ea47b6808210f3dc4140f0b231d0f3df8287'
SCHEMA = 'optional_actual_original_initial_return_binary_rule_observer_v1'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def source_ref(path):
    path = Path(path).resolve()
    return dict(path=str(path), sha256=sha(path))


def utc():
    return datetime.now(timezone.utc).isoformat()


def failure(error):
    return type(error).__module__+'.'+type(error).__qualname__+': '+str(error)


def load_capture():
    path = HERE/'actual_binary_gauss12_rule.py'
    if sha(path) != CAPTURE_SOURCE_SHA256:
        raise ValueError('The separately prepared literal Gauss12 capture changed')
    spec = importlib.util.spec_from_file_location('_actual_rule_optional_capture', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def original_unlifted_owner(Base):
    """Find the real source function and its existing factory; do not call it."""
    for owner in Base.__mro__:
        method = owner.__dict__.get('initial')
        if not inspect.isfunction(method):
            continue
        path = Path(inspect.getsourcefile(method)).resolve()
        if sha(path) != ORIGINAL_INITIAL_FILE_SHA256:
            continue
        if list(inspect.signature(method).parameters) != ['self', 'p']:
            raise ValueError('The original inlet signature differs')
        factory = inspect.getclosurevars(method).nonlocals.get('PlanarSupportCore')
        if not inspect.isfunction(factory):
            raise ValueError('The existing physical material factory closure is required')
        source = dict(file=source_ref(path), owner_module=owner.__module__,
            owner_qualname=owner.__qualname__, function_qualname=method.__qualname__,
            function_source_sha256=hashlib.sha256(inspect.getsource(method).encode()).hexdigest())
        return owner, method, factory, source
    raise ValueError('No actual original unlifted initial is present in this Base MRO')


def array_identity(value):
    import numpy as np
    if not isinstance(value, np.ndarray) or not np.isfinite(value).all():
        raise ValueError('The original returned inlet arrays must be finite actual arrays')
    return dict(shape=list(value.shape), dtype=value.dtype.str,
        original_strides=list(value.strides),
        literal_C_bytes_sha256=hashlib.sha256(value.tobytes(order='C')).hexdigest())


def initial_context(obj, p, result, factory, original, capture, inputs):
    """Read already populated fields only, with no numeric object method calls."""
    import numpy as np
    if (obj.base_mode != 3 or obj.n != 3*obj.M+1 or result is not obj._initial
            or obj._core is None or not isinstance(p, np.ndarray)
            or p.shape != (obj.M,) or obj.pscale.shape != (obj.M-1,)
            or obj._initial.shape != (obj.n,)
            or obj._initial_jac.shape != (obj.n, obj.M)):
        raise ValueError('The complete actual original inlet state was not returned')
    # This is the original method's cache-key comparison, not a claim that the
    # key alone is the complete physical parameterization of the supplied jets.
    expected_key = tuple(np.asarray(p if obj.fixed else p[1:], float))
    if obj._core_key != expected_key:
        raise ValueError('The returned original core key differs from this actual p')
    factory_file = Path(inspect.getsourcefile(factory)).resolve()
    if sha(factory_file) != capture.MATERIAL_SHA256:
        raise ValueError('The actual factory is not the original material factory')
    factory_closure = inspect.getclosurevars(factory).nonlocals
    reference = factory_closure.get('reference')
    if (not inspect.isclass(reference)
            or reference.__name__ != 'PlanarSupportCore'
            or sha(inspect.getfile(reference)) != capture.SUPPORT_SHA256):
        raise ValueError('The existing factory lost its original full support reference')
    settings = getattr(factory, 'flattening_settings', None)
    if not isinstance(settings, dict):
        raise ValueError('The actual material factory settings are unavailable')
    # All JSON text here comes from current source/input fields. Serializing it
    # does not reconstruct beta, a center, a profile value, or a flow.
    cfg_text = json.dumps(obj.cfg, sort_keys=True, separators=(',', ':'), allow_nan=False)
    port_text = json.dumps(obj.port, sort_keys=True, separators=(',', ':'), allow_nan=False)
    settings_text = json.dumps(settings, sort_keys=True, separators=(',', ':'), allow_nan=False)
    scalars = {key: capture._binary64_scalar(getattr(obj, key)) for key in
        ('q', 'seed_support_amplitude', 'support_amplitude', 'warp_q')}
    return dict(schema='actual_original_unlifted_initial_return_context_v1',
        observed_utc=utc(), original_initial=original,
        factory_file=source_ref(factory_file), factory_qualname=factory.__qualname__,
        original_support_file=source_ref(inspect.getfile(reference)),
        actual_class_module=type(obj).__module__, actual_class_qualname=type(obj).__qualname__,
        actual_mode_count=int(obj.M), actual_state_count=int(obj.n),
        actual_angular_count=int(obj.nt), original_inlet_angle_count=max(2048, 128*int(obj.M)),
        fixed_metric=bool(obj.fixed), base_mode=int(obj.base_mode),
        literal_parameters=capture._binary64_array(p),
        literal_parameter_scales=capture._binary64_array(obj.pscale),
        literal_scalar_binary64=scalars,
        literal_core_key_binary64=[capture._binary64_scalar(v) for v in obj._core_key],
        actual_complete_cfg_json=cfg_text,
        actual_complete_cfg_json_sha256=hashlib.sha256(cfg_text.encode()).hexdigest(),
        actual_complete_port_json=port_text,
        actual_complete_port_json_sha256=hashlib.sha256(port_text.encode()).hexdigest(),
        actual_factory_settings_json=settings_text,
        actual_factory_settings_json_sha256=hashlib.sha256(settings_text.encode()).hexdigest(),
        actual_initial_array=array_identity(obj._initial),
        actual_initial_parameter_jacobian_array=array_identity(obj._initial_jac),
        immutable_execution_inputs=inputs,
        original_result_is_actual_initial=True,
        original_cache_key_comparison_passed=True,
        outer_exact_lift_initial_return_observed=False,
        physical_coefficient_reconstruction_performed=False,
        additional_factory_flow_core_integral_or_Jacobian_calls=0,
        surrounding_BVP_acceptance_inferred=False)


def install_on_original_base(Base, output, *, context_refs):
    """Return mutable observation metadata and an idempotent owned restore.

    Setup/capture/storage errors are recorded and never become solver gates.
    A restoration conflict is recorded without overwriting somebody else's
    later hook. The caller must persist this returned record in its own final
    execution sidecar, even if an observation-file write was unavailable.
    """
    output = Path(output).resolve()
    observation = output.with_name(output.stem+'-observation.json')
    context_file = output.with_name(output.stem+'-initial-context.json')
    record = dict(schema=SCHEMA, status='preparing_optional_observer',
        prepared_utc=utc(), source=source_ref(__file__), output=str(output),
        observation_file=str(observation), initial_context_file=str(context_file),
        installed=False, restored=False, capture_attempted=False,
        original_calls=0, successful_original_returns=0,
        original_call_active=False, metadata_error=None, observation_write_error=None,
        additional_factory_flow_core_integral_or_Jacobian_calls=0,
        additional_solver_or_acceptance_gate=False)
    owner = original = wrapper = capture = None
    observation_created = False

    def save_observation():
        nonlocal observation_created
        if capture is None:
            return
        try:
            if not observation_created:
                capture.write_atomic(observation, record)
                observation_created = True
                return
            data = (json.dumps(record, indent=2, allow_nan=False)+'\n').encode()
            fd, temporary = tempfile.mkstemp(prefix=observation.name+'.pending-', dir=observation.parent)
            try:
                with os.fdopen(fd, 'wb') as stream:
                    stream.write(data)
                    stream.flush()
                    os.fsync(stream.fileno())
                os.replace(temporary, observation)
                directory = os.open(observation.parent, os.O_RDONLY | os.O_DIRECTORY)
                try:
                    os.fsync(directory)
                finally:
                    os.close(directory)
            finally:
                Path(temporary).unlink(missing_ok=True)
        except Exception as error:
            record['observation_write_error'] = failure(error)

    def restore():
        if record['restored']:
            return record
        if record['original_call_active']:
            record['restoration_error'] = 'Original inlet call is still active; no method was changed'
            save_observation()
            return record
        if record['installed']:
            if owner.__dict__.get('initial') is not wrapper:
                record['restoration_error'] = 'Owned method was replaced by a different hook; not overwritten'
                save_observation()
                return record
            owner.initial = original
        record['restored'] = True
        record['restored_utc'] = utc()
        save_observation()
        return record

    try:
        capture = load_capture()
        for path in (output, observation, context_file):
            capture.scratch_output(path)
        if not isinstance(context_refs, dict) or not context_refs:
            raise ValueError('Bind actual immutable command/input snapshots')
        inputs = {str(key): capture.ref(capture.checked_ref(value))
                  for key, value in context_refs.items()}
        if 'actual_original_initial_return' in inputs:
            raise ValueError('The actual-return context name is reserved for this observer')
        owner, original, factory, original_record = original_unlifted_owner(Base)
        record.update(capture_source=source_ref(capture.__file__),
                      original_initial=original_record, immutable_execution_inputs=inputs)

        @functools.wraps(original)
        def observe(obj, p):
            record['original_calls'] += 1
            record['original_call_active'] = True
            try:
                value = original(obj, p)
            finally:
                record['original_call_active'] = False
            # The original exception leaves above, unchanged. Only a genuine
            # successful return can start the optional metadata observation.
            record['successful_original_returns'] += 1
            if not record['capture_attempted']:
                record['capture_attempted'] = True
                record['capture_attempted_utc'] = utc()
                try:
                    snapshot = initial_context(obj, p, value, factory,
                                               original_record, capture, inputs)
                    context_ref = capture.write_atomic(context_file, snapshot)
                    record['initial_context'] = context_ref
                    record['actual_rule_capture'] = capture.capture_actual_core_rule(
                        obj._core, output,
                        context_refs={**inputs, 'actual_original_initial_return': context_ref})
                    record['status'] = 'actual_rule_captured_after_original_initial_return'
                except Exception as error:
                    record.update(status='optional_capture_failed_original_solve_continues',
                                  metadata_error=failure(error))
                save_observation()
            return value

        wrapper = observe
        owner.initial = wrapper
        record.update(installed=True, status='waiting_for_actual_original_initial_return',
                      installed_utc=utc())
        save_observation()
    except Exception as error:
        record.update(status='optional_observer_not_installed_original_solve_continues',
                      metadata_error=failure(error))
        save_observation()
    return record, restore


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--show-source-contract', action='store_true',
                        help='print frozen source identities only; do not install or construct anything')
    args = parser.parse_args()
    if not args.show_source_contract:
        parser.print_help()
        return
    print(json.dumps(dict(schema=SCHEMA,
        original_initial_file_sha256=ORIGINAL_INITIAL_FILE_SHA256,
        actual_rule_capture_source_sha256=CAPTURE_SOURCE_SHA256,
        API='install_on_original_base(Base, output, context_refs=immutable_actual_refs)',
        actual_core_or_initial_execution_performed=False), indent=2))


if __name__ == '__main__':
    main()
