"""Wrap an unchanged signed history plan in explicit array-transport metadata.

This writes a plan only. It neither launches a new history nor chooses a resume
producer. A scheduled continuation must separately name an actual old artifact.
"""
import argparse
from copy import deepcopy
import hashlib
import json
import math
from pathlib import Path

from amplitude_cached_canonical_history_resume_4f20805d import SUPPORTED, source_blocks_ast


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--original-plan', required=True)
    parser.add_argument('--original-entry', required=True, choices=sorted(SUPPORTED))
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--max-cache-GiB', type=float, default=12.)
    parser.add_argument('--reserve-free-GiB', type=float, default=1.)
    a = parser.parse_args()
    original = a.base / a.original_plan
    p = json.loads(original.read_bytes())
    if p['operators'].get(a.original_entry) != sha(a.base / 'scripts' / a.original_entry):
        raise ValueError('The original plan does not identify this unmodified history entry')
    if not (math.isfinite(a.max_cache_GiB) and a.max_cache_GiB > 0 and
            math.isfinite(a.reserve_free_GiB) and a.reserve_free_GiB >= 0):
        raise ValueError('Invalid runtime-only cache budget')
    out = deepcopy(p)
    additions = ['amplitude_fixed_sample_disk_cache_4f20805d.py',
                 'amplitude_cached_canonical_history_resume_4f20805d.py',
                 'amplitude_exact_native_runtime_4f20805d.py',
                 'amplitude_source_section_4f20805d.py']
    helper_dir = Path(__file__).resolve().parent
    for name in additions:
        path = helper_dir / name
        if not path.is_file():
            path = a.base / 'scripts' / name
        out['operators'][name] = sha(path)
    out['underlying_history'] = dict(entry=a.original_entry,
        entry_sha256=p['operators'][a.original_entry], plan=a.original_plan, plan_sha256=sha(original))
    out['fixed_sample_transport'] = dict(
        cache_operator_sha256=out['operators']['amplitude_fixed_sample_disk_cache_4f20805d.py'],
        original_source_blocks_ast_sha256=source_blocks_ast(a.base / 'scripts' / 'amplitude_source_section_4f20805d.py'),
        additional_operators=additions, max_cache_GiB=a.max_cache_GiB,
        reserve_free_GiB=a.reserve_free_GiB,
        physical_parameters_or_acceptance_thresholds_changed=False,
        original_loading_schedule_preserved=True, source_sampler_owner_never_replaced=True,
        no_new_job_or_producer_selected=True)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(dict(path=str(a.out), bytes=a.out.stat().st_size, sha256=sha(a.out),
                          underlying_parameter_sha256=sha(original))))


if __name__ == '__main__':
    main()
