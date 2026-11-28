#!/usr/bin/env python3
"""Check native write-capacity integers and exact original-source I/O adapters.

These are formal byte-length cases and source identities. No native input is
generated, no numerical stage is executed, and no accepted field is supplied.
"""
import hashlib
import itertools
import json
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import native_request_write_budget as budget
import parallel_native_write_budget as parallel


def main():
    began = time.monotonic()
    source = Path(parallel.KERNEL).read_text()
    if ('char error[4096]' not in source or
            'size_t n=std::min(cap-1,std::strlen(e.what()))' not in source):
        raise ValueError('The actual original bounded failure-message source changed')
    description = parallel.description()
    if not (description['source_contract']['reverse_declared_changes_reproduce_original_main']
            and description['original_split_wire_function_identical']
            and description['original_output_records_function_identical']):
        raise ValueError('An original wire/math body changed')
    cases, combinations, strict_success = [], 0, 0
    for M, S, declared_workers, jac in itertools.product((1, 2, 16, 24, 64),
                                                       range(1, 10), range(1, 5), (False, True)):
        # Lengths only: one-point, one-step stage shapes are not serialized
        # into a native or scientific input, nor passed to any acceptance gate.
        common = 140+8*(20+4096*(2*M+1))
        stage_bytes = 8+8*(2*M+2+(M+12))+36
        input_bytes = common+S*stage_bytes
        cap = budget.binary_capacity(input_bytes, common, M, S, declared_workers, jac)
        W = min(declared_workers, S)
        R = 8+8*(2*M+2)*(1+int(jac)*2*M)+8*8
        counts = [len(range(child, S, W)) for child in range(W)]
        child_inputs = sum(common+counts[j]*stage_bytes for j in range(W))
        if child_inputs != cap['all_child_input_bytes']:
            raise ArithmeticError('The enumerated full original child input lengths differ')
        success_outputs = sum(88+n*R for n in counts)
        success_total = input_bytes+child_inputs+(88+S*R)+success_outputs
        if success_total != cap['total_successful_binary_bytes_before_original_shard_cleanup']:
            raise ArithmeticError('The complete original successful file inventory differs')
        strict_success += 1
        choices = [[None, *range(n)] for n in counts]
        for failures in itertools.product(*choices):
            for message_bytes in (0, 1, 4095):
                failed_records = 12+message_bytes
                child_outputs = sum(88+(n*R if fail is None else fail*R+failed_records)
                                    for n,fail in zip(counts,failures))
                global_failures = [fail*W+child for child,fail in enumerate(failures) if fail is not None]
                first = min(global_failures) if global_failures else None
                parent_output = 88+(S*R if first is None else first*R+failed_records)
                exact_total = input_bytes+child_inputs+child_outputs+parent_output
                if exact_total > cap['total_binary_upper_bytes_before_original_shard_cleanup']:
                    raise ArithmeticError('A possible original ordered failure exceeds the full request capacity')
                combinations += 1
        cases.append(dict(I=input_bytes, C=common, M=M, S=S, workers=declared_workers,
                          withJac=jac, python=cap))
    javascript = """
import {binaryCapacity} from __HELPER__;
let text='';for await(const b of process.stdin)text+=b;
const rows=JSON.parse(text);
process.stdout.write(JSON.stringify(rows.map(x=>binaryCapacity(x.I,x.C,x.M,x.S,x.workers,x.withJac))));
""".replace('__HELPER__', json.dumps((HERE/'native_request_write_budget.mjs').as_uri()))
    child = subprocess.run(['node', '--input-type=module', '-e', javascript],
        input=json.dumps(cases).encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
    node = json.loads(child.stdout)
    if len(node) != len(cases):
        raise ArithmeticError('The real Node capacity inventory differs')
    mapping = {
        'successful_binary_bytes_before_original_cleanup':
            'total_successful_binary_bytes_before_original_shard_cleanup',
        'all_binary_upper_before_original_cleanup':
            'total_binary_upper_bytes_before_original_shard_cleanup',
    }
    for actual,case in zip(node,cases):
        if actual['workers'] != case['python']['workers']:
            raise ArithmeticError('The actual Node worker/min-stage count differs')
        for left,right in mapping.items():
            if int(actual[left]) != case['python'][right]:
                raise ArithmeticError('The Python/Node exact-byte contracts disagree')
    invalid = [(0, 1, False), (65, 1, False), (1, 0, False), (True, 1, False), (1, 1, 1)]
    refused = 0
    for args in invalid:
        try:
            budget.output_capacity(*args)
        except ValueError:
            refused += 1
        else:
            raise ArithmeticError('An invalid original ABI length case was admitted')
    result = dict(status='formal_native_write_lengths_and_original_IO_source_identity_checked',
        byte_length_cases=len(cases), exact_success_inventory_checks=strict_success,
        original_ordered_failure_combinations_checked=combinations,
        bounded_message_byte_lengths=[0, 1, 4095], invalid_ABI_cases_rejected=refused,
        actual_Node_integer_comparison_returncode=child.returncode,
        actual_Node_integer_cases=len(node), native_process_executed=False,
        scientific_input_generated=False, mathematical_field_or_DN_acceptance=False,
        original_parallel_source_contract=description,
        sources={str(p.resolve()):hashlib.sha256(p.read_bytes()).hexdigest() for p in
                 (Path(__file__), Path(budget.__file__), Path(parallel.__file__),
                  HERE/'native_request_write_budget.mjs')},
        seconds=time.monotonic()-began)
    print(json.dumps(result, indent=2, allow_nan=False), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
