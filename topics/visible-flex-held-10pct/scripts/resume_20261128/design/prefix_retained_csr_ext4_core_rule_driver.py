#!/usr/bin/env python3
"""Keep the checked metadata-only core observer around the ordinary-disk entry.

The observer body is the frozen 13c source, with only the delegated entry,
its actual numerical-root argument, and its corresponding loader path changed.
Every original initial call and metadata-error/restore boundary is retained.
"""
import hashlib
import inspect
from pathlib import Path
import sys
import textwrap

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import prefix_retained_csr_core_rule_driver as original

EXPECTED_ORIGINAL = '13c0bc0d37e6a9f1f41ebd429557af0ce02d343bef745b96111423bcbf772ab8'
EXPECTED_EXT4 = '05c58488e60f193d859f7e5fc1abf941abf9e24aecb2ee025d56385724e090f7'
if hashlib.sha256(Path(original.__file__).read_bytes()).hexdigest() != EXPECTED_ORIGINAL:
    raise RuntimeError('The previously checked optional metadata observer changed')
if hashlib.sha256((HERE / 'prefix_retained_csr_ext4_driver.py').read_bytes()).hexdigest() != EXPECTED_EXT4:
    raise RuntimeError('The actual ordinary-disk entry changed')

_SOURCE = textwrap.dedent(inspect.getsource(original.main))
_CHANGES = [
    ("previous_path = HERE/'prefix_retained_csr_tmpfs_driver.py'",
     "previous_path = HERE/'prefix_retained_csr_ext4_driver.py'"),
    ("previous = importlib.import_module('prefix_retained_csr_tmpfs_driver')",
     "previous = importlib.import_module('prefix_retained_csr_ext4_driver')"),
    ("root = Path(option(forwarded, '--tmpfs-root')).resolve()",
     "root = Path(option(forwarded, '--numerical-root')).resolve()"),
    ("            phase = importlib.import_module('prefix_tmpfs_post_qr_phase_driver')\n"
     "            loader_owner = phase.original.original.previous.previous.original.storage_driver.previous\n",
     "            loader_owner = previous.integral.previous.previous.original.storage_driver.previous\n"),
]
_DERIVED = _SOURCE
for before, after in _CHANGES:
    if _DERIVED.count(before) != 1:
        raise RuntimeError('The precise optional observer location anchor changed')
    _DERIVED = _DERIVED.replace(before, after)
_INVERSE = _DERIVED
for before, after in reversed(_CHANGES):
    _INVERSE = _INVERSE.replace(after, before)
if _INVERSE != _SOURCE:
    raise RuntimeError('The complete optional observer body was not preserved')
_NAMESPACE = dict(original.main.__globals__)
_NAMESPACE.update(__file__=__file__, __doc__=__doc__, EXPECTED_PREVIOUS=EXPECTED_EXT4)
exec(compile(_DERIVED, '<ordinary-ext4-original-optional-core-observer>', 'exec'), _NAMESPACE)
main = _NAMESPACE['main']


if __name__ == '__main__':
    sys.exit(main())
