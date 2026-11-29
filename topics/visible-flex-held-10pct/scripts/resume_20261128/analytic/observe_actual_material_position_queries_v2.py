#!/usr/bin/env python3
"""Optional zero-extra-evaluation observation of actual finite positions.

Wrap only the already loaded original MaterialFlattenedSupportCore.evaluate.
After a real successful return, capture a few actually queried arguments,
the returned F, and every supplied physical POSITION column already in its
cache. No Ft/Ftt claim or derivative-of-a-floating-function claim is made.
Ordinary metadata failures never reject the original solve; original numeric
exceptions propagate. A later posterior reader must use fixed literal u and
the true period, not silently reuse the original binary sector number.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import functools
import hashlib
import importlib.util
import inspect
import json
import marshal
import os
from pathlib import Path
import sys
import tempfile


HERE=Path(__file__).resolve().parent
HELPER=HERE/'actual_binary_gauss12_rule.py'
HELPER_SHA='db07ca7878830cf2259dbf2859a3ea47b6808210f3dc4140f0b231d0f3df8287'
SCHEMA='optional_actual_original_material_finite_position_return_observer_v2'
CAPTURE_SCHEMA='actual_original_material_evaluate_positions_and_complete_supplied_columns_v2'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def ref(path):
    path=Path(path).resolve(strict=True)
    return dict(path=str(path),sha256=sha(path))


def failure(error):
    return type(error).__module__+'.'+type(error).__qualname__+': '+str(error)


def utc():
    return datetime.now(timezone.utc).isoformat()


def helper():
    if sha(HELPER)!=HELPER_SHA:
        raise ValueError('The frozen complete literal core-rule reader changed')
    spec=importlib.util.spec_from_file_location('_finite_position_actual_binary_reader',HELPER)
    obj=importlib.util.module_from_spec(spec)
    sys.modules[spec.name]=obj
    try:
        spec.loader.exec_module(obj)
    except BaseException:
        if sys.modules.get(spec.name) is obj:
            sys.modules.pop(spec.name)
        raise
    return obj


def original_contract(cls,method,H):
    if (not inspect.isclass(cls) or cls.__name__!='MaterialFlattenedSupportCore'
            or not inspect.isfunction(method)
            or list(inspect.signature(method).parameters)!=['self','theta']):
        raise ValueError('Use the actual original material class and evaluate signature')
    path=Path(inspect.getfile(cls)).resolve()
    function_path=Path(inspect.getsourcefile(method)).resolve()
    if path!=function_path or sha(path)!=H.MATERIAL_SHA256:
        raise ValueError('The observed method must be the original finite material evaluate')
    return dict(material_source=ref(path),function_qualname=method.__qualname__,
        function_source_sha256=hashlib.sha256(inspect.getsource(method).encode()).hexdigest(),
        actual_code_sha256=hashlib.sha256(marshal.dumps(method.__code__)).hexdigest(),
        actual_module=cls.__module__,actual_class=cls.__qualname__)


def array_identity(value):
    """Hash every C-order value with a bounded read-only buffer, no full copy."""
    import numpy as np
    if (not isinstance(value,np.ndarray) or value.dtype.kind!='f'
            or value.dtype.itemsize!=8 or value.dtype.hasobject):
        raise TypeError('An already returned actual float64 array is required')
    digest=hashlib.sha256()
    with np.nditer(value,flags=['external_loop','buffered','zerosize_ok'],
                   op_flags=['readonly'],order='C',buffersize=65536) as iterator:
        for block in iterator:
            if not np.isfinite(block).all():
                raise ValueError('The actual complete observed array must be finite')
            digest.update(block.tobytes(order='C'))
    return dict(dtype=value.dtype.str,shape=list(value.shape),original_strides=list(value.strides),
        bytes=int(value.nbytes),literal_C_bytes_sha256=digest.hexdigest(),
        complete_array_read_without_full_copy=True)


def select_actual_indices(theta,period,maximum=11):
    """Select already returned rows only; no new angular point is queried.

    Include the ends/middle and actual samples bracketing the four binary
    multiples 0,T_hat,2*T_hat,3*T_hat. These multiples choose rows only and
    are not claimed to be actual observed floor/division intermediate values.
    """
    import numpy as np
    if type(maximum) is not int or not 3<=maximum<=32:
        raise ValueError('Use a bounded number of complete observed point rows')
    n=len(theta)
    if n==0:
        raise ValueError('There is no successfully evaluated angular point')
    mandatory={0,n//2,n-1}
    selected=set(mandatory)
    order=np.argsort(theta,kind='stable')
    sorted_theta=theta[order]
    for multiplier in range(4):
        target=float(multiplier)*float(period)
        i=int(np.searchsorted(sorted_theta,target,side='left'))
        for j in (i-1,i):
            if 0<=j<n:
                selected.add(int(order[j]))
    # Truncation is only this explicit optional observation selector. The
    # original numerical call and every one of its returned rows are unchanged.
    boundary_only=sorted(selected-mandatory)
    slots=maximum-len(mandatory)
    return sorted(mandatory|set(boundary_only[:slots]))


def capture_successful_return(core,result,output,*,context_refs,original_evaluate,
                              maximum_points=11):
    """Read one actual successful return and its matching existing cache.

    The caller must have just called original_evaluate successfully and must
    pass its exact returned dict. This helper performs no numerical core call.
    All ordinary errors are for the optional wrapper to record, not propagate
    into the solver. It never deletes an already written genuine capture.
    """
    import numpy as np
    H=helper()
    output=H.scratch_output(output)
    data_path=H.scratch_output(output.with_suffix('.npz'))
    rule_path=H.scratch_output(output.with_name(output.stem+'-core-rule.json'))
    contract=original_contract(type(core),original_evaluate,H)
    if not isinstance(context_refs,dict) or not context_refs:
        raise ValueError('Bind the immutable actual execution/state sources')
    context={str(k):H.ref(H.checked_ref(v)) for k,v in context_refs.items()}
    if (not isinstance(result,dict) or 'F' not in result
            or type(core.original).__name__!='PlanarSupportCore'
            or sha(inspect.getfile(type(core.original)))!=H.SUPPORT_SHA256):
        raise ValueError('The actual original material/support return is required')
    theta=core._cache_theta
    cache=core._cache_jets
    if not isinstance(cache,tuple) or len(cache)!=3:
        raise ValueError('The original complete matching three-jet cache is absent')
    F,physical=result['F'],cache[0]
    p=int(core._p)
    if (not isinstance(theta,np.ndarray) or theta.ndim!=1 or p<1
            or not isinstance(F,np.ndarray) or F.shape!=(len(theta),3)
            or not isinstance(physical,np.ndarray) or physical.shape!=(p,len(theta),3)
            or core.coefficients.shape!=(p,)):
        raise ValueError('The actual full angular/geometric/physical position shape differs')
    before=dict(theta=array_identity(theta),returned_F=array_identity(F),
                cached_complete_supplied_position_columns=array_identity(physical))
    indices=select_actual_indices(theta,core.period,maximum_points)
    coefficients_before=core.coefficients.tobytes(order='C')
    arrays=dict(complete_evaluated_material_arguments=np.array(theta,order='C',copy=True),
        selected_indices=np.asarray(indices,dtype=np.int64),
        selected_material_arguments=np.array(theta[indices],order='C',copy=True),
        actual_returned_positions=np.array(F[indices],order='C',copy=True),
        actual_supplied_physical_position_columns=np.array(np.moveaxis(physical[:,indices,:],0,1),order='C',copy=True))
    if (arrays['actual_supplied_physical_position_columns'].shape!=(len(indices),p,3)
            or arrays['actual_returned_positions'].shape!=(len(indices),3)
            or arrays['complete_evaluated_material_arguments'].tobytes(order='C')!=theta.tobytes(order='C')
            or arrays['selected_material_arguments'].tobytes(order='C')!=theta[indices].tobytes(order='C')
            or arrays['actual_returned_positions'].tobytes(order='C')!=F[indices].tobytes(order='C')
            or arrays['actual_supplied_physical_position_columns'].tobytes(order='C')
                !=np.moveaxis(physical[:,indices,:],0,1).tobytes(order='C')):
        raise ValueError('An observed original value changed during the complete literal copy')
    if (core._cache_theta is not theta or core._cache_jets is not cache
            or core.coefficients.tobytes(order='C')!=coefficients_before):
        raise ValueError('The actual core/cache changed before its observation completed')
    rule=H.capture_actual_core_rule(core,rule_path,context_refs=context)
    fd,tmp=tempfile.mkstemp(prefix=data_path.name+'.pending-',dir=data_path.parent)
    temporary=Path(tmp)
    try:
        with os.fdopen(fd,'wb') as stream:
            np.savez(stream,**arrays)
            stream.flush();os.fsync(stream.fileno())
        os.link(temporary,data_path)
    finally:
        temporary.unlink(missing_ok=True)
    directory=os.open(data_path.parent,os.O_RDONLY|os.O_DIRECTORY)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)
    metadata={name:array_identity(value) for name,value in arrays.items() if name!='selected_indices'}
    metadata['selected_indices']=dict(dtype=arrays['selected_indices'].dtype.str,
        shape=list(arrays['selected_indices'].shape),
        literal_C_bytes_sha256=hashlib.sha256(arrays['selected_indices'].tobytes(order='C')).hexdigest())
    record=dict(schema=CAPTURE_SCHEMA,captured_utc=utc(),source=H.ref(__file__),
        binary_capture_helper=H.ref(HELPER),original_evaluate=contract,
        original_support_source=H.ref(inspect.getfile(type(core.original))),
        immutable_execution_inputs=context,actual_core_rule=rule,
        complete_arrays=H.ref(data_path),complete_array_metadata=metadata,
        complete_actual_call_array_identities=before,
        actual_instance_id=id(core),actual_original_instance_id=id(core.original),
        physical_parameter_count=p,complete_physical_coefficient_C_bytes_sha256=hashlib.sha256(coefficients_before).hexdigest(),
        actual_evaluated_argument_count=len(theta),selected_actual_indices=indices,
        selected_actual_point_count=len(indices),maximum_observed_points=maximum_points,
        all_physical_position_columns_and_three_cartesian_components_retained=True,
        literal_period_binary64=H._binary64_scalar(core.period),
        literal_halfperiod_binary64=H._binary64_scalar(core.halfperiod),
        observed_arguments_are_actual_flattened_cache_theta=True,
        literal_period_rule='original sector=floor(theta/period); local=theta-sector*period; rotation=exp(1j*sector*period)',
        original_sector_or_local_intermediates_observed=False,
        original_sector_or_local_or_rotation_recomputed=False,
        boundary_multiples_used_only_to_select_already_returned_rows=True,
        posterior_target_required='same fixed literal material u, reduced against TRUE 2*pi/3 with every possible true boundary branch; never substitute binary-period fraction or assume equal sector',
        supplied_Ft_or_Ftt_captured=False,
        finite_position_derivative_consistency_claimed=False,
        supplied_physical_position_columns_claimed_derivatives_of_float_function=False,
        actual_output_or_cache_mutated=False,additional_numeric_core_inverse_phase_integral_field_or_J_calls=0,
        continuous_or_true_position_error_paid=False,surrounding_BVP_acceptance_inferred=False)
    return H.write_atomic(output,record)


def install(module,output,*,context_refs,expected_modes=None,minimum_query_points=3,maximum_points=11):
    """Return observation metadata and an idempotent, ownership-aware restore.

    Install on the actual loaded material module before its first wanted
    evaluate. Ordinary setup/capture/storage failures are nonblocking. Only
    the first successful eligible call is observed; no delayed retry creates
    extra calls or unbounded I/O. Keep returned metadata in the owner's final
    sidecar even if optional observation-file writes fail.
    """
    output=Path(output).resolve()
    observation=output.with_name(output.stem+'-observation.json')
    record=dict(schema=SCHEMA,source=ref(__file__),prepared_utc=utc(),output=str(output),
        observation_file=str(observation),installed=False,restored=False,
        expected_modes=expected_modes,minimum_query_points=minimum_query_points,
        maximum_points=maximum_points,original_calls=0,successful_original_returns=0,
        eligible_successful_returns=0,capture_attempted=False,capture=None,
        active_original_calls=0,metadata_error=None,observation_write_error=None,
        additional_numeric_core_inverse_phase_integral_field_or_J_calls=0,
        additional_solver_or_acceptance_gate=False)
    H=cls=original=wrapper=None
    created=False

    def save():
        nonlocal created
        if H is None:
            return
        try:
            if not created:
                H.write_atomic(observation,record);created=True
                return
            data=(json.dumps(record,indent=2,allow_nan=False)+'\n').encode()
            fd,tmp=tempfile.mkstemp(prefix=observation.name+'.pending-',dir=observation.parent)
            try:
                with os.fdopen(fd,'wb') as stream:
                    stream.write(data);stream.flush();os.fsync(stream.fileno())
                os.replace(tmp,observation)
            finally:
                Path(tmp).unlink(missing_ok=True)
        except Exception as error:
            record['observation_write_error']=failure(error)

    def restore():
        if record['restored']:
            return record
        if record['active_original_calls']:
            record['restoration_error']='Original evaluate still active; method not changed'
            save();return record
        if record['installed']:
            if cls.__dict__.get('evaluate') is not wrapper:
                record['restoration_error']='A different later method hook is present; not overwritten'
                save();return record
            cls.evaluate=original
        record['restored']=True
        record['restored_utc']=utc();save()
        return record

    try:
        H=helper()
        if (expected_modes is not None and (type(expected_modes) is not int or expected_modes<1)
                or type(minimum_query_points) is not int or minimum_query_points<1
                or type(maximum_points) is not int or not 3<=maximum_points<=32):
            raise ValueError('Use explicit bounded optional observation dimensions')
        cls=module.MaterialFlattenedSupportCore
        original=inspect.getattr_static(cls,'evaluate')
        record['original_evaluate']=original_contract(cls,original,H)
        context={str(k):H.ref(H.checked_ref(v)) for k,v in context_refs.items()}
        if not context:
            raise ValueError('The actual immutable execution context is required')
        H.scratch_output(output)
        H.scratch_output(output.with_suffix('.npz'))
        H.scratch_output(output.with_name(output.stem+'-core-rule.json'))
        H.scratch_output(observation)

        @functools.wraps(original)
        def wrapped(core,theta):
            record['original_calls']+=1
            record['active_original_calls']+=1
            try:
                # No original exception is caught or converted into metadata.
                result=original(core,theta)
            finally:
                record['active_original_calls']-=1
            record['successful_original_returns']+=1
            if not record['capture_attempted']:
                try:
                    n=len(core._cache_theta)
                    if (expected_modes is None or int(core._p)==expected_modes) and n>=minimum_query_points:
                        record['eligible_successful_returns']+=1
                        record['capture_attempted']=True
                        record['capture']=capture_successful_return(core,result,output,
                            context_refs=context,original_evaluate=original,maximum_points=maximum_points)
                        record['status']='actual_original_finite_positions_captured'
                        save()
                except Exception as error:
                    record['metadata_error']=failure(error)
                    record['status']='optional_position_capture_failed_original_return_preserved'
                    # The first eligible attempt is one-shot, even if writing
                    # metadata fails. No original numerical method is retried.
                    record['capture_attempted']=True
                    save()
            return result

        wrapper=wrapped
        cls.evaluate=wrapper
        record['installed']=True
        record['status']='optional_actual_evaluate_observer_installed'
        record['immutable_execution_inputs']=context
        save()
    except Exception as error:
        record['metadata_error']=failure(error)
        record['status']='optional_position_observer_setup_failed'
        save()
    return record,restore


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--describe',action='store_true',required=True)
    parser.parse_args()
    H=helper()
    print(json.dumps(dict(schema=SCHEMA,source=ref(__file__),binary_helper=ref(HELPER),
        original_material_source_sha256=H.MATERIAL_SHA256,original_support_source_sha256=H.SUPPORT_SHA256,
        API='install(actual_material_module,new_output,context_refs=immutable_refs,expected_modes=target_M)',
        direct_API='capture_successful_return(core,result,new_output,context_refs=refs,original_evaluate=actual_original)',
        original_numeric_methods_or_instances_called=0,actual_capture_executed=False,
        original_floating_F_and_complete_cached_position_columns_only=True,
        true_period_rollover_and_fixed_material_argument_comparison_required=True,
        ordinary_optional_error_does_not_reject_original_solve=True),indent=2))


if __name__=='__main__':
    main()
