#!/usr/bin/env python3
"""Original complete staged lift with strict actual-producer provenance.

The frozen v1 consumer and its complete original lift are delegated unchanged;
only its cache reader is replaced by the explicit v2 source and stage validator.
"""
import hashlib
import importlib.util
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
PREVIOUS_SHA = '7bc5a2db2119f8254aaefa3428e37c025bb778d6833f5fa1231826467463de22'


def main():
    path = HERE/'lift_converged_metric_seed_staged_initials.py'
    if hashlib.sha256(path.read_bytes()).hexdigest() != PREVIOUS_SHA:
        raise ValueError('The complete original staged lift changed')
    sys.path.insert(0, str(HERE))
    import complete_lift_initial_cache_v2 as cache
    spec = importlib.util.spec_from_file_location('_original_complete_staged_lift_v1', path)
    previous = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = previous
    spec.loader.exec_module(previous)
    previous.cache = cache
    return previous.main()


if __name__ == '__main__':
    main()
