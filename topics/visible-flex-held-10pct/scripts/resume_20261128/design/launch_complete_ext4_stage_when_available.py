#!/usr/bin/env python3
"""Use the executed ordinary-disk owner loop with explicit new stage identities.

The original resource observations, complete source checks, matched nonce
cancellation and exec of the original owner are unchanged. This source only
supplies new immutable command and control paths to that complete function.
"""
import argparse
import hashlib
import inspect
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import launch_r87_M40_ext4_one_shot_RHS_when_available_20261129 as original

EXPECTED_ORIGINAL = 'e977b84942046edc54929a90158b91252581577161bc9b8e76ac7ff9f4d20ec7'
EXPECTED_OWNER = '865765c7cc19e3ae0e998eda86fe8cf69a96af47f56164948102c37301d86f9f'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('execution-root', 'command-record', 'gate-outdir',
                 'observer-outdir', 'termination-request'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--command-sha256', required=True)
    parser.add_argument('--control-nonce', required=True)
    args = parser.parse_args()
    if hashlib.sha256(Path(original.__file__).read_bytes()).hexdigest() != EXPECTED_ORIGINAL:
        raise ValueError('The actual previously executed complete owner loop changed')
    if hashlib.sha256(original.OWNER.read_bytes()).hexdigest() != EXPECTED_OWNER:
        raise ValueError('The frozen actual process owner changed')
    root = args.execution_root.resolve(strict=True)
    command = args.command_record.resolve(strict=True)
    gate, observer, request = (value.resolve() for value in
        (args.gate_outdir, args.observer_outdir, args.termination_request))
    if (any(path.parent != root for path in (gate, observer, request))
            or len({gate, observer, request}) != 3
            or len(args.command_sha256) != 64
            or any(ch not in '0123456789abcdef' for ch in args.command_sha256)
            or not args.control_nonce):
        raise ValueError('The complete owner requires distinct explicit control paths and nonce')
    source = inspect.getsource(original.main)
    namespace = dict(original.main.__globals__)
    namespace.update(__file__=str(Path(__file__).resolve()), ROOT=root,
        COMMAND=command, COMMAND_SHA=args.command_sha256,
        GATE=gate, OBSERVER=observer, REQUEST=request, NONCE=args.control_nonce)
    exec(compile(source, '<unchanged-ordinary-complete-stage-owner-loop>', 'exec'), namespace)
    # The exact original function body is used, with only explicit immutable
    # launch/control identities provided as its existing global values.
    return namespace['main']()


if __name__ == '__main__':
    sys.exit(main())
