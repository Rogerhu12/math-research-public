#!/usr/bin/env python3
"""Original ext4 recovery with one exact same-instance initial RHS reuse.

The original domain call is retained and its full returned F is captured. Only
the first complete solver RHS can consume it, under all exact byte, provider
and instance checks. All later calls and all original scientific gates remain.
"""
import hashlib
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import prefix_retained_csr_ext4_core_rule_driver as previous
import prefix_retained_csr_ext4_driver as ordinary
import initial_domain_rhs_one_shot_memo as memo

EXPECTED_PREVIOUS = '17135375cdf8c60b20294d6ae5eae99a2e6b98628d4c00f74ccba180564d3255'
EXPECTED_ORDINARY = '05c58488e60f193d859f7e5fc1abf941abf9e24aecb2ee025d56385724e090f7'


def main():
    for module, expected in ((previous, EXPECTED_PREVIOUS), (ordinary, EXPECTED_ORDINARY)):
        if hashlib.sha256(Path(module.__file__).read_bytes()).hexdigest() != expected:
            raise ValueError('The frozen complete ordinary-disk entry changed')
    if '--help' in sys.argv or '-h' in sys.argv or '--prepare-only' in sys.argv:
        return previous.main()
    command = list(sys.argv)
    if command.count('--core-rule-command-record') != 1 or command.count('--outdir') != 1:
        raise ValueError('The exact complete command record and original outdir are required')
    record_path = Path(command[command.index('--core-rule-command-record') + 1])
    out = Path(command[command.index('--outdir') + 1])
    loader_owner = ordinary.integral.previous.previous.original.storage_driver.previous
    _, restore = memo.install(loader_owner, out, record_path)
    try:
        return previous.main()
    finally:
        restore()


if __name__ == '__main__':
    sys.exit(main())
