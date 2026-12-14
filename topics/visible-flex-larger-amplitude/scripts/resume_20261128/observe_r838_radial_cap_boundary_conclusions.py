"""Publish the actual R838 radial-boundary, cap-continuation and whole-sphere conclusions."""
from pathlib import Path as _routine_path_v4
import importlib.util as _routine_loader_v4
_routine_spec_v4 = _routine_loader_v4.spec_from_file_location("_resume_20261128_material_formulas", _routine_path_v4(__file__).with_name("shared_actions_routines.py"))
_routine_formulas_v4 = _routine_loader_v4.module_from_spec(_routine_spec_v4)
_routine_spec_v4.loader.exec_module(_routine_formulas_v4)
import argparse
from functools import lru_cache
import math
import os
import re
from pathlib import Path

import observe_r815_double_shoulder_conclusions as parent


def checked_source_rules(*args,**kwargs):
    checked = parent.checked_pull(*args,**kwargs)
    os.environ["R838_RULES_COMMIT"] = checked
    return checked


@lru_cache(maxsize=96)
def worst_registered_pair(name,sha):
    return _routine_formulas_v4.worst_registered_pair(Path, math, parent, name, sha)


@lru_cache(maxsize=16)
def original_failure(pathname, exception_type):
    path = Path(pathname)
    if not path.is_file():
        return {}
    with path.open('rb') as stream:
        stream.seek(0, os.SEEK_END)
        size = stream.tell()
        stream.seek(max(0, size-32768))
        lines = stream.read().decode('utf-8', errors='replace').splitlines()
    message = None
    location = None
    for line in reversed(lines):
        if message is None and line.startswith(exception_type+':'):
            message = line[:400]
        elif message is not None:
            frame = re.fullmatch(r'\s*File "([^"]+)", line (\d+), in (.+)',line)
            if frame:
                location = {'file':Path(frame[1]).name,'line':int(frame[2]),'function':frame[3][:100]}
                break
    result = {}
    if message:
        result['original_exception_first_line'] = message
    if location:
        result['original_innermost_frame'] = location
    return result


@lru_cache(maxsize=96)
def incomplete_cauchy_collars(pathname, sha):
    cases = {}
    for row in parent.phase_rows(Path(pathname)):
        for grid in ('native','doubled'):
            for index, cap in enumerate(row.get(grid,{}).get('real_cap_Cauchy',[])):
                failure = cap.get('failure')
                if not failure:
                    continue
                key = f'{grid}_cap_{index}'
                if key not in cases:
                    cases[key] = {'first_failed_phase':row.get('phase'),
                                  'original_failure':str(failure).splitlines()[0][:320],
                                  'requested_depth':cap.get('requested_depth'),
                                  'completed_depth_at_first_failure':cap.get('completed_depth'),
                                  'failed_phases':0}
                cases[key]['failed_phases'] += 1
    return cases


def documents(value,note):
    records,docs = parent.documents(value,note)
    root = Path(value['command'][-1])
    for mode, branch in records.get('original_processes', {}).items():
        exc = branch.get('returned_exception_type')
        if isinstance(exc, str) and branch.get('returncode') not in (None,0):
            branch.update(original_failure(str(root/mode/'original-stdout-stderr.log'),exc))
    pairs = {}
    collars = {}
    for key,whole in records.get('original_report_whole_identities',{}).items():
        path = root/key
        if path.name.startswith('stress-'):
            try:
                failed = incomplete_cauchy_collars(str(path),whole[1])
                if failed:
                    collars[key] = failed
            except (ValueError,KeyError,OSError):
                pass
        if not path.name.startswith('stage-'):
            continue
        try:
            actual = worst_registered_pair(str(path),whole[1])
        except (ValueError,KeyError,OSError):
            continue
        if actual:
            pairs[key] = actual
    if collars:
        records['actual_incomplete_cap_Cauchy_continuations'] = collars
    if pairs:
        records['R825_maximum_intrusions_on_actual_oriented_balls'] = pairs
    return records,docs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",type=Path,required=True)
    parser.add_argument("--setup-conclusion",required=True)
    args = parser.parse_args()
    os.environ["R838_SOURCE_COMMIT"] = os.environ["GITHUB_SHA"]
    runner = parent.runner
    runner.checked_pull = checked_source_rules
    runner.scientific_documents = documents
    runner.publish = parent.identities.publish
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
