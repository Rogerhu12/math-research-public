"""Publish the actual R822 whole-sphere and multi-axis/shoulder conclusions."""
import argparse
from functools import lru_cache
import math
import os
import re
from pathlib import Path

import observe_r815_double_shoulder_conclusions as parent


def checked_source_rules(*args,**kwargs):
    checked = parent.checked_pull(*args,**kwargs)
    os.environ["R822_RULES_COMMIT"] = checked
    return checked


@lru_cache(maxsize=96)
def worst_registered_pair(name,sha):
    result = {}
    for row in parent.phase_rows(Path(name)):
        phase = row.get('phase')
        data = row.get('readme_reach',{})
        for kind in ('outer_to_inner','inner_to_outer','outer_to_surface','inner_to_surface'):
            item = data.get(kind,{})
            value, labels = item.get('max_intrusion'),item.get('worst_labels')
            if not isinstance(value,(int,float)) or not math.isfinite(value):
                continue
            if kind not in result or value>result[kind]['max_intrusion']:
                rec = {'max_intrusion':value,'phase':phase,'radius':data.get('radius'),
                       'point_count_at_this_phase':data.get('point_count'),
                       'strict_overlap_count_at_this_phase':item.get('strict_overlaps_above_1e-11')}
                if isinstance(labels,list) and len(labels)==2 and all(isinstance(x,list) and len(x)==3 for x in labels):
                    rec['two_physical_material_labels'] = labels
                result[kind] = rec
        arc = data.get('intrinsic_chord_arc',{})
        delta = arc.get('max_deficit')
        if isinstance(delta,(int,float)) and math.isfinite(delta):
            known = result.get('intrinsic_chord_arc')
            if known is None or delta>known['max_deficit']:
                record = {'max_deficit':delta,'phase':phase,'radius':data.get('radius'),
                          'point_count_at_this_phase':data.get('point_count'),
                          'ordered_violations_at_this_phase':arc.get('ordered_violations_above_1e-11')}
                labels = arc.get('worst_labels')
                if isinstance(labels,list) and len(labels)==2 and all(isinstance(x,list) and len(x)==3 for x in labels):
                    record['two_physical_material_labels'] = labels
                result['intrinsic_chord_arc'] = record
    return result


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


def documents(value,note):
    records,docs = parent.documents(value,note)
    root = Path(value['command'][-1])
    for mode, branch in records.get('original_processes', {}).items():
        exc = branch.get('returned_exception_type')
        if isinstance(exc, str) and branch.get('returncode') not in (None,0):
            branch.update(original_failure(str(root/mode/'original-stdout-stderr.log'),exc))
    pairs = {}
    for key,whole in records.get('original_report_whole_identities',{}).items():
        path = root/key
        if not path.name.startswith('stage-'):
            continue
        try:
            actual = worst_registered_pair(str(path),whole[1])
        except (ValueError,KeyError,OSError):
            continue
        if actual:
            pairs[key] = actual
    if pairs:
        records['R825_maximum_intrusions_on_actual_oriented_balls'] = pairs
    return records,docs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",type=Path,required=True)
    parser.add_argument("--setup-conclusion",required=True)
    args = parser.parse_args()
    os.environ["R822_SOURCE_COMMIT"] = os.environ["GITHUB_SHA"]
    runner = parent.runner
    runner.checked_pull = checked_source_rules
    runner.scientific_documents = documents
    runner.publish = parent.identities.publish
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
