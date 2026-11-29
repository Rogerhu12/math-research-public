"""Publish the actual R846 full angular sectors, both cap poses and the complete physical sphere."""
import argparse
from functools import lru_cache
import math
import os
import re
from pathlib import Path

import observe_r815_double_shoulder_conclusions as parent
import finite_conclusion_tables as summaries


def checked_source_rules(*args,**kwargs):
    checked = parent.checked_pull(*args,**kwargs)
    os.environ["R846_RULES_COMMIT"] = checked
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


def choose(result, key, value, address, minimum=False):
    if not isinstance(value,(int,float)) or not math.isfinite(value):
        return
    known = result.get(key)
    if known is None or (value<known["value"] if minimum else value>known["value"]):
        result[key] = {"value":value, **address}


@lru_cache(maxsize=96)
def cap_and_marked_ends(pathname, sha, kind):
    grids = {}
    for row in parent.phase_rows(Path(pathname)):
        for grid in ("native","doubled"):
            block = row.get(grid) or {}
            data = grids.setdefault(grid, {})
            if kind=="stress":
                for station, cap in enumerate(block.get("cap_cauchy", [])):
                    where = {"phase":row.get("phase"), "station_index":station//2,
                             "material_s":cap.get("material_s"), "sign":cap.get("sign")}
                    data["total_collar_replays"] = data.get("total_collar_replays",0)+1
                    if cap.get("failure"):
                        data["failed_collar_replays"] = data.get("failed_collar_replays",0)+1
                        if "first_failure" not in data:
                            data["first_failure"] = {**where,"failure":str(cap["failure"]).splitlines()[0][:240],
                                "requested_nodes":cap.get("requested_nodes"), "completed_nodes":cap.get("completed_nodes"),
                                "requested_depth":cap.get("requested_depth"), "completed_depth":cap.get("completed_depth")}
                    else:
                        data.setdefault("failed_collar_replays",0)
                    for key in ("raw_form_gap","sewn_physical_form_gap"):
                        choose(data,key,cap.get(key),where)
                    requested = cap.get("requested_depth")
                    completed = cap.get("completed_depth")
                    if isinstance(requested,(int,float)) and requested>0 and isinstance(completed,(int,float)):
                        detail = {**where,"requested_depth":requested,"completed_depth":completed,
                                  "requested_nodes":cap.get("requested_nodes"),"completed_nodes":cap.get("completed_nodes")}
                        choose(data,"minimum_depth_fraction",completed/requested,detail,True)
            else:
                for key in ("marked_12x2_end_positions","marked_12x2_end_frames","marked_12x2_end_second"):
                    for station, pair in enumerate(block.get(key,[])):
                        for side, val in enumerate(pair):
                            choose(data, key, val, {"phase":row.get("phase"),"station_index":station,
                                                  "side_index":side})
    return grids


def documents(value, note):
    records, docs = parent.documents(value, note)
    root = Path(value["command"][-1])
    for mode, branch in records.get("original_processes", {}).items():
        exc = branch.get("returned_exception_type")
        if isinstance(exc,str) and branch.get("returncode") not in (None,0):
            branch.update(original_failure(str(root/mode/"original-stdout-stderr.log"),exc))
    registered = {}
    by_kind = {"stress":{},"transfer":{}}
    for name, whole in records.get("original_report_whole_identities", {}).items():
        path = root/name
        kind = path.name.split("-",1)[0]
        try:
            if kind=="stage":
                value_by_label = worst_registered_pair(str(path),whole[1])
                if value_by_label:
                    registered[name] = value_by_label
            elif kind in by_kind:
                by_kind[kind][name] = cap_and_marked_ends(str(path),whole[1],kind)
        except (KeyError,ValueError,OSError):
            continue
    if registered:
        records["registered_reach_worst_cases"] = summaries.table(registered)
    for kind, original in by_kind.items():
        if original:
            records["original_"+kind+"_labelled_worst_cases"] = summaries.table(original)
    summaries.compact_branch_extrema(records)
    return records, docs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",type=Path,required=True)
    parser.add_argument("--setup-conclusion",required=True)
    args = parser.parse_args()
    os.environ["R846_SOURCE_COMMIT"] = os.environ["GITHUB_SHA"]
    runner = parent.runner
    runner.checked_pull = checked_source_rules
    runner.scientific_documents = documents
    runner.publish = parent.identities.publish
    raise SystemExit(runner.supervise(args.request,args.setup_conclusion))
