"""Read the four original H060 primary replay checks before independent material integration."""
import argparse
from hashlib import sha256
import importlib
import inspect
import math
import os
from pathlib import Path
import platform
import sys
from types import FunctionType

HERE = Path(__file__).resolve()
ORIGINAL = 'contact_H060_fixed_free80_finish_the_independent_rules_on_the_committed_8192_field_4f20805d'
ORIGINAL_SHA = 'b1cdb0aa6f95121a0f68495584ec9bb3c408b9a92555bb7f7e0135850113e8e1'
PLAN_SHA = 'f294eda648416d0a7646fcbab439ec4146d15844d64d13b1e209f6131b67ed56'
OUT = 'H060_primary_8192_signed_replay_comparison.json'
ERROR = 'Different signed primary force, energy or stationarity'
CHECK = """            check(high.traversals==0 and raw(state[1])==m['projected']==q['projected_total'] and
                  abs(state[0]/1000-m['field']['total_potential_J'])<1e-12 and ctrl.allowed(state[2]),
                  'Different signed primary force, energy or stationarity')
"""


class ObservedPass(BaseException):
    pass


def sha(path):
    return sha256(path.read_bytes()).hexdigest()


def number(value):
    value = float(value)
    return value if math.isfinite(value) else str(value)


def main(a):
    filename = HERE.with_name(ORIGINAL + '.py')
    if sha(filename) != ORIGINAL_SHA or sha(a.plan) != a.plan_sha256 or a.plan_sha256 != PLAN_SHA:
        raise ValueError('Different frozen H060 source or plan')
    native = importlib.import_module(ORIGINAL)
    if Path(native.__file__).resolve() != filename:
        raise ValueError('Different H060 module path')
    # The original profile re-execs its HERE path. Keep this diagnostic as the program on re-exec.
    FunctionType(native.profile.__code__, dict(native.profile.__globals__, HERE=HERE))()
    import numpy as np

    record = {}
    def observe(high, ctrl, state, m, q, identity, current, x, d, g, raw):
        actual, expected = state[2], m['field']
        ph, mh, qh = raw(state[1]), m['projected'], q['projected_total']
        actual_J = float(state[0]) / 1000
        expected_J = expected['total_potential_J']
        allowed = bool(ctrl.allowed(actual))
        checks = dict(zero_traversals=high.traversals == 0, projected_hash=(ph == mh == qh),
                      energy_within_original_tolerance=abs(actual_J-expected_J) < 1e-12, allowed=allowed)
        checks = {k:bool(v) for k,v in checks.items()}
        scalars = ('projected_inf','projected_l2','constraint_residual','contact_J','shell_J',
                   'total_potential_J','drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm',
                   'upper_pose_min_correlation','lower_yaw_correlation')
        fingers = ('finger_N','finger_travel_mm','finger_area_mm2')
        owner = ('source_rule','x_sha256','d_sha256','operator_identity')
        fields = lambda obs: dict({k:obs[k] for k in owner}, proper_pose=bool(obs['proper_pose']),
                                  **{k:number(obs[k]) for k in scalars},
                                  **{k:[number(v) for v in obs[k]] for k in fingers})
        layout = lambda arr: dict(shape=list(arr.shape),dtype=arr.dtype.str,strides=list(arr.strides),
                                  address_mod64=int(arr.ctypes.data % 64))
        envkeys = ('OPENBLAS_CORETYPE','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS',
                   'BLIS_NUM_THREADS','NPY_DISABLE_CPU_FEATURES')
        member = a.out / 'H060_first_replayed_8192_projected_total.npz'
        tmp = member.with_suffix('.writing')
        with tmp.open('wb') as stream:
            np.savez_compressed(stream, projected_total=state[1])
        tmp.replace(member)
        record.update(original_entry=[filename.name, ORIGINAL_SHA], original_plan=[a.plan.name, PLAN_SHA],
                      source_434_members=q['source_434_members'], accepted_member=current['member'],
                      primary_source_identity=identity, actual_observation=fields(actual),
                      accepted_observation=fields(expected), checks=checks,
                      traversals=dict(actual=int(high.traversals),required=0,signed_cache_hits=int(high.hits)),
                      projected_sha256=dict(actual=ph,accepted_member=mh,registered_plan=qh),
                      projected_member=dict(file=member.name,bytes=member.stat().st_size,sha256=sha(member),
                                            array='projected_total',raw_sha256=ph),
                      potential_J=dict(actual=number(actual_J),accepted=number(expected_J),
                                       signed_difference=number(actual_J-expected_J),strict_tolerance=1e-12),
                      allowable=dict(actual=allowed,proper_pose=bool(actual['proper_pose']),
                                     r_inf=number(actual['projected_inf']),r_inf_limit=float(ctrl.p.gtol),
                                     constraint_residual=number(actual['constraint_residual']),constraint_strict_limit=1e-7),
                      signed_inputs=dict(x=raw(x),d=raw(d),shell_gradient=raw(g),projected=mh,
                                         shell_Nmm=number(m['shell_Nmm'])),
                      layout=dict(W=layout(ctrl.W),shell_gradient=layout(g),projected=layout(state[1])),
                      runtime=dict(python=platform.python_version(),numpy=np.__version__,machine=platform.machine(),
                                   env={key:os.environ.get(key) for key in envkeys}),
                      new_equilibria=0,independent_material_or_face_reads=0)
        native.put(a.out / OUT, record)

    source = inspect.getsource(native.run)
    if source.count(CHECK) != 1:
        raise ValueError('Different original projected-gradient check')
    prefix = '            observe(high,ctrl,state,m,q,identity,current,x,d,g,raw)\n'
    observed = source.replace(CHECK, prefix + CHECK + '            raise ObservedPass()\n')
    scope = dict(native.run.__globals__, observe=observe, ObservedPass=ObservedPass)
    exec(compile(observed, str(filename) + '::primary_replay_checks', 'exec'), scope)
    try:
        scope['run'](a)
    except ObservedPass:
        if not record or not all(record['checks'].values()):
            raise ValueError('Original check and observed terms disagree')
        record['original_check'] = 'passed'
    except ValueError as exc:
        if str(exc) != ERROR or not record or all(record['checks'].values()):
            raise
        record['original_check'] = 'failed'
    else:
        raise ValueError('Original primary check was not reached')
    native.put(a.out / OUT, record)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'cache', 'grid-dir', 'out'):
        parser.add_argument('--' + key, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    parser.add_argument('--minutes', type=float, default=270.)
    main(parser.parse_args())
