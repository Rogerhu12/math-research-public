#!/usr/bin/env python3
"""Check one complete small linear problem against the frozen shooting helper.

This deliberately constructed linear problem is not a native tail or accepted
field. Both original correction and full-M tangent protocols use the same
complete matrix. Numerical fixture/output arrays stay in the given scratch
directory; the receipt contains only hashes, dimensions and scalar findings.
"""
import os
for _key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_key] = '1'

import argparse
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sparse_shooting_linear_typed_coo as typed


def ref(path):
    path = Path(path).resolve()
    return dict(path=str(path), sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def assembled_prefix(source, payload, *, provenance=None):
    if source.count("mode=x['mode']\n") != 1:
        raise ValueError('The original complete-assembly boundary changed')
    source = source.split("mode=x['mode']\n", 1)[0]
    namespace = dict(__name__='_complete_matrix_comparison',
                     _storage_provenance=provenance)
    previous = sys.stdin
    try:
        sys.stdin = io.StringIO(json.dumps(payload))
        exec(compile(source, '<literal-complete-assembly>', 'exec'), namespace)
    finally:
        sys.stdin = previous
    return namespace


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--outdir', type=Path, required=True)
    args = parser.parse_args()
    out = args.outdir.resolve()
    repository = HERE.parents[4]
    if out == repository or repository in out.parents:
        raise ValueError('Constructed comparison arrays must remain outside Git')
    out.mkdir(parents=True, exist_ok=False)
    started = time.monotonic()
    M, L = 4, 7
    K = 2*M
    Js = [[[float(i == j)+(((stage+3)*(i+1)+5*(j+2)) % 17-8)/1024
            for j in range(K)] for i in range(K)] for stage in range(L)]
    # Exercise the original eliminate_zeros() path without dropping any slot
    # from the complete COO insertion inventory.
    Js[2][1][6] = 0.0
    Js[5][7][2] = -0.0
    payload = dict(M=M, depth=L, Js=Js, scales=[2.0**(-j) for j in range(L+1)],
        deepGraph=[-(j+1)/8 for j in range(M)], mode='correction',
        residuals=[[(3*stage-2*j+1)/4096 for j in range(K)] for stage in range(L)],
        deepEnd=[(j-2)/8192 for j in range(M)],
        targetDelta=[(j+1)/2048 for j in range(M)])
    source, provenance = typed.source_contract()
    old = assembled_prefix(typed.ORIGINAL.read_text(), payload)
    new = assembled_prefix(source, payload, provenance=provenance)
    a, b = old['A'], new['A']
    equal = {name:getattr(a, name).dtype == getattr(b, name).dtype
        and getattr(a, name).shape == getattr(b, name).shape
        and getattr(a, name).tobytes() == getattr(b, name).tobytes()
        for name in ('data', 'indices', 'indptr')}
    if a.shape != b.shape or not all(equal.values()):
        raise ArithmeticError('The full original CSC matrix differs')
    release = dict(JSON_Js_present_in_original='Js' in old['x'],
        JSON_Js_absent_after_typed_copy='Js' not in new['x'],
        old_COO_lists_remain=all(name in old for name in ('row', 'col', 'data')),
        typed_COO_inputs_absent_after_CSC=all(name not in new for name in ('row', 'col', 'data')))
    if not all(release.values()):
        raise ArithmeticError('The actual last-use reference release differs')
    matrix = dict(shape=list(a.shape), nnz=int(a.nnz), complete_COO_slots=L*(K*K+K)+3*M,
        bitwise_equal_arrays=equal, index_dtype=b.indices.dtype.name,
        storage_reference_release=release)
    del old, new, a, b
    checks = []
    for mode in ('correction', 'tangent'):
        payload['mode'] = mode
        wire = (json.dumps(payload, separators=(',', ':'))+'\n').encode()
        input_path = out/(mode+'-input.json')
        input_path.write_bytes(wire)
        outputs = []
        for label, entry in (('original', typed.ORIGINAL), ('typed', Path(typed.__file__))):
            command = [sys.executable, str(entry)]
            child = subprocess.run(command, input=wire, stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE)
            stdout = out/(mode+'-'+label+'-stdout.json')
            stderr = out/(mode+'-'+label+'-stderr.txt')
            stdout.write_bytes(child.stdout); stderr.write_bytes(child.stderr)
            if child.returncode != 0:
                raise RuntimeError('Actual small complete helper returned '+str(child.returncode))
            outputs.append(dict(source=ref(entry), command=command,
                returncode=child.returncode, stdout=ref(stdout), stderr=ref(stderr),
                result=json.loads(child.stdout)))
        original, actual = (row['result'] for row in outputs)
        storage = actual.pop('linear_storage')
        if storage['schema'] != typed.SCHEMA or storage['source'] != ref(typed.__file__):
            raise ValueError('The actual independent helper identity is missing')
        first = {k:v for k,v in original.items() if k != 'seconds'}
        second = {k:v for k,v in actual.items() if k != 'seconds'}
        same = json.dumps(first,sort_keys=True,separators=(',',':')) == json.dumps(second,sort_keys=True,separators=(',',':'))
        if not same or not actual['normwise_backward_error'] < 1e-11:
            raise ArithmeticError('The complete original output or backward-error gate differs')
        checks.append(dict(mode=mode, input=ref(input_path),
            executions=[{k:v for k,v in row.items() if k != 'result'} for row in outputs],
            all_original_result_fields_except_wall_seconds_identical=True,
            dimension=actual['dimension'], rhs_columns=actual['rhs_columns'],
            normwise_backward_error=actual['normwise_backward_error'],
            componentwise_backward_error=actual['componentwise_backward_error'],
            residual_linf=actual['residual_linf'], storage=storage))
    result = dict(status='one_complete_small_shooting_matrix_and_both_original_protocols_checked',
        source=ref(__file__), helper=typed.description(), M=M, stages=L,
        complete_matrix=matrix, protocol_checks=checks,
        deliberately_constructed_small_linear_problem=True,
        real_native_field_used=False, native_or_model_or_BVP_or_audit_executed=False,
        production_full_J_or_DN_accepted=False,
        no_new_production_numerical_gate=True, seconds=time.monotonic()-started)
    path = out/'summary.json'
    path.write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps(dict(status=result['status'], report=ref(path),
        dimension=(L+1)*K, complete_COO_slots=L*(K*K+K)+3*M,
        both_protocols_identical=True, seconds=result['seconds'])), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
