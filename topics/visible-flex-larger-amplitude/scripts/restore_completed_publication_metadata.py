"""Restore completed publication metadata using the unchanged original production inputs.

The old SHA-256 verifies the complete restored document, including its final LF.
Use --repo-root for the checked-out repository containing the pinned inputs.
"""
import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys

from restore_guide_rows import ObjectPairs, parse_value, serialize, tokens


LAYOUT = "$complete_original_delivery_layout"
SCHEMA = "fixed-source-members-of-completed-delivery-v1"
ROOT = "topics/visible-flex-larger-amplitude/computations/"
SOURCES = {
    "/scientific_inputs", "/actual_frozen_inputs",
    "/complete_public_source_bindings/declared_sources",
    "/complete_public_source_bindings/matching_frozen_roles_by_worktree_root",
}
PULLS = "/readme_pulls_this_publication"
DELIVERY = set("""
entire_budget scientific_budget original_budget complete_retained_scientific_inputs
complete_new_or_shared_delivery_files immutable_controls scientific_path_arguments
original_arguments output_publication_contract scientific_environment actual_numerical_environment
exact_common_controls exact_executable_scientific_closure complete_retained_scientific_parent_sources
complete_scientific_registry complete_current_accurate_input_source_records runtime_sources
source_provenance release_payload files source_set
""".split())


def compact(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf8")


def tree(data):
    stream = iter(tokens(data))
    node = parse_value(next(stream), stream)
    if next(stream, None) is not None:
        raise ValueError("trailing JSON tokens")
    return node


def quote_pointer(name):
    return str(name).replace("~", "~0").replace("/", "~1")


def steps(node):
    if isinstance(node, ObjectPairs):
        for key, child in node:
            yield json.loads(key), key, child
    elif isinstance(node, list):
        for i, child in enumerate(node):
            yield str(i), None, child


def map_children(node, fn):
    if isinstance(node, ObjectPairs):
        return ObjectPairs((key, fn(child, name)) for name, key, child in steps(node))
    if isinstance(node, list):
        return [fn(child, name) for name, unused, child in steps(node)]
    return node


def at(root, pointer):
    if not pointer:
        return root
    if not pointer.startswith("/") or re.search(r"~(?![01])", pointer):
        raise ValueError("invalid JSON pointer")
    result = root
    for item in pointer[1:].split("/"):
        name = item.replace("~1", "/").replace("~0", "~")
        if isinstance(result, ObjectPairs):
            matches = [v for key, v in result if json.loads(key) == name]
            if len(matches) != 1:
                raise ValueError("source object member missing or ambiguous")
            result = matches[0]
        elif isinstance(result, list) and re.fullmatch(r"0|[1-9]\d*", name):
            result = result[int(name)]
        else:
            raise ValueError("source pointer outside container")
    return result


def check_dependencies(identities, inputs):
    if set(inputs) != set(identities) or set(inputs) - {"request", "parameters"}:
        raise ValueError("source closure differs")
    parsed = {}
    for label, desc in identities.items():
        path = desc["path"]
        parts = PurePosixPath(path)
        data = inputs[label]
        if (not path.startswith(ROOT) or not path.endswith(".json") or
                ".." in parts.parts or str(parts) != path or
                not 0 < len(data) == desc["bytes"] < 100000 or
                hashlib.sha256(data).hexdigest() != desc["sha256"] or
                hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest() != desc["git_blob_sha"]):
            raise ValueError("original input path or whole-file identity differs")
        parsed[label] = tree(data)
    return parsed


def utf16_length(data):
    return len(data.decode("utf8").encode("utf-16-le")) // 2


def encode_delivery(original, identities, inputs):
    sources = check_dependencies(identities, inputs)
    root = tree(original)
    if (not isinstance(root, ObjectPairs) or serialize(root) + b"\n" != original or
            LAYOUT in json.loads(original) or b'"original_member_from":' in original):
        raise ValueError("original lexical layout or reserved key collision")
    dictionary = {}
    used = set()
    def index(node, label, pointer):
        if not isinstance(node, list) or not node:
            return
        raw = serialize(node)
        if utf16_length(raw) >= 128:
            marker = compact({"original_member_from": label, "pointer": pointer})
            previous = dictionary.get(raw)
            if previous is None or utf16_length(marker) < utf16_length(previous[1]):
                dictionary[raw] = (label, marker)
        for name, key, child in steps(node):
            index(child, label, pointer + "/" + quote_pointer(name))
    for label in ("request", "parameters"):
        if label in sources:
            index(sources[label], label, "")
    def pack(node):
        raw = serialize(node)
        if not isinstance(node, list) or not node or utf16_length(raw) < 128:
            return node
        hit = dictionary.get(raw)
        if hit and utf16_length(raw) - utf16_length(hit[1]) >= 90:
            used.add(hit[0])
            return tree(hit[1])
        return map_children(node, lambda value, name: pack(value))
    out = ObjectPairs((key, pack(value) if name in DELIVERY else value)
                      for name, key, value in steps(root))
    if not used:
        raise ValueError("no exactly repeated eligible members")
    selected = {k: identities[k] for k in ("request","parameters") if k in used}
    out.append((compact(LAYOUT), tree(compact({"schema": SCHEMA, "dependencies": selected}))))
    return serialize(out) + b"\n"


# The original public request already contains these complete protocol declarations.
# Resolve this outer representation before applying the prior delivery layout.
SHARED_DECLARATIONS = "$original_request_summary_fields"
SHARED_NAMES = {"scientific_budget_source", "scientific_protocol", "direct_input_lineage",
                "compact_readout", "budget", "family_execution", "fixed_analytic_target", "mathematics"}


def restore_request_summary(root, sources):
    declaration = json.loads(serialize(root[-1][1]))
    if declaration["schema"] != "closed-original-request-summary-v1":
        raise ValueError("unknown original request-summary layout")
    fields = set(declaration["fields"])
    if not fields or not fields <= SHARED_NAMES or "request" not in sources:
        raise ValueError("unexpected original request-summary fields")
    restored = ObjectPairs()
    recovered = set()
    for name, key, value in steps(ObjectPairs(root[:-1])):
        if name in fields:
            marker = json.loads(serialize(value))
            if not isinstance(marker, dict) or list(marker) != ["complete_original_request_field"]:
                raise ValueError("invalid complete request field")
            value = at(sources["request"], marker["complete_original_request_field"])
            recovered.add(name)
        restored.append((key, value))
    previous = serialize(restored) + b"\n"
    oid = hashlib.sha1(b"blob " + str(len(previous)).encode() + b"\0" + previous).hexdigest()
    identity = [len(previous), hashlib.sha256(previous).hexdigest(), oid]
    if recovered != fields or identity != declaration["previous"]:
        raise ValueError("the previous complete delivery differs")
    return restored


def expand_source_member_runs(node):
    """Expand an ordered list of neighboring documentary pointers into the prior layout."""
    if isinstance(node, ObjectPairs):
        return map_children(node, lambda child, name: expand_source_member_runs(child))
    if not isinstance(node, list):
        return node
    expanded = []
    for entry in node:
        if not isinstance(entry, ObjectPairs) or [key for key, _ in entry] != [b'"original_member_run"']:
            expanded.append(expand_source_member_runs(entry))
            continue
        label, prefix, names = json.loads(serialize(entry[0][1]))
        if not isinstance(label, str) or not isinstance(prefix, str) or not isinstance(names, list):
            raise ValueError("invalid original documentary pointer run")
        for name in names:
            if not isinstance(name, str):
                raise ValueError("invalid original member name")
            expanded.append(tree(compact({"original_member_from": label, "pointer": prefix + name})))
    return expanded


def restore_delivery(data, identities, inputs, table_paths):
    root = expand_source_member_runs(tree(data))
    sources = None
    if isinstance(root, ObjectPairs) and root and root[-1][0] == compact(SHARED_DECLARATIONS):
        sources = check_dependencies(identities, inputs)
        root = restore_request_summary(root, sources)
    if not isinstance(root,ObjectPairs) or not root or root[-1][0] != compact(LAYOUT):
        raise ValueError("final layout declaration absent")
    meta = json.loads(serialize(root[-1][1]))
    if meta != {"schema":SCHEMA,"dependencies":identities}:
        raise ValueError("external source identities differ from document")
    if sources is None:
        sources = check_dependencies(identities, inputs)
    used = set()
    touched = set()
    count = 0
    def unpack(node, top):
        nonlocal count
        if isinstance(node,ObjectPairs) and [x[0] for x in node] == [b'"original_member_from"',b'"pointer"']:
            if top not in DELIVERY:
                raise ValueError("source pointer outside declared delivery sections")
            descriptor = json.loads(serialize(node))
            label = descriptor["original_member_from"]
            value = at(sources[label], descriptor["pointer"])
            if not isinstance(value,list) or not value:
                raise ValueError("empty or scalar input cannot replace a member array/object")
            used.add(label); touched.add("/" + quote_pointer(top)); count += 1
            return value
        return map_children(node, lambda child, name: unpack(child,top))
    out = ObjectPairs((key, unpack(v,name)) for name,key,v in steps(ObjectPairs(root[:-1])))
    if not count or used != set(identities) or (table_paths is not None and touched != set(table_paths)):
        raise ValueError("actual source subtrees or their scope differ")
    return serialize(out) + b"\n", count


def ordered_pulls(d):
    if d["schema"] != "exact-ordered-rules-pulls-v1":
        raise ValueError("unknown ordered README declaration")
    heads = d["heads"]; indexes = d["head_order"]; intervals = d["signed_seconds"]
    if (len(indexes) != 1+len(intervals) or not indexes or len(set(heads)) != len(heads) or
            any(not re.fullmatch(r"[0-9a-f]{40}",h) for h in heads) or
            any(type(n) is not int or n<0 or n>=len(heads) for n in indexes) or
            list(dict.fromkeys(indexes)) != list(range(len(heads))) or any(type(x) is not int for x in intervals)):
        raise ValueError("invalid ordered pull list or complete heads")
    time = datetime.strptime(d["first_utc"],"%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    rows = []
    for i,num in enumerate(indexes):
        if i:
            time += timedelta(seconds=intervals[i-1])
        rows.append([time.strftime("%Y-%m-%dT%H:%M:%SZ"),heads[num]])
    return rows


def source_records(descriptor, source_node, request_git):
    if descriptor.get("schema") != "raw-original-request-source-v1" or descriptor.get("request_git") != request_git:
        raise ValueError("original source declaration or Git identity differs")
    mode = descriptor["mode"]
    pairs = list(steps(source_node))
    if not isinstance(source_node, ObjectPairs) or not pairs:
        raise ValueError("complete scientific role registry absent")
    if mode == "declared":
        return source_node,len(pairs)
    if mode == "all-declared-roles-in-original-worktree":
        return tree(compact({descriptor["worktree_prefix"]:[name for name,_,_ in pairs]})),len(pairs)
    result = ObjectPairs()
    for name, role_key, entry in pairs:
        record = {json.loads(k):v for k,v in entry}
        if mode == "declared-identities":
            fields = [(compact(k),record[k]) for k in ("path","bytes","sha256","git_blob_sha") if k in record]
        elif mode == "observed-all-identity-matches":
            fields=[]
            for k in descriptor["observed_columns"]:
                if k == "path":
                    val = compact(descriptor["worktree_prefix"] + "/" + json.loads(record["path"]))
                elif k == "original_path":
                    val = record["path"]
                else:
                    val = record[k]
                fields.append((compact(k),val))
        else:
            raise ValueError("unknown original request observation model")
        result.append((role_key,ObjectPairs(fields)))
    return result,len(pairs)


def restore_report(data, identities, inputs, table_paths):
    parsed = check_dependencies(identities,inputs)
    wanted = set(table_paths)
    if not wanted or wanted - (SOURCES|{PULLS}):
        raise ValueError("unknown historical primary member")
    root=tree(data)
    if wanted & SOURCES:
        if set(parsed)!={"request"}:
            raise ValueError("original request is required for the source records")
        source=at(parsed["request"],"/scientific_inputs")
    seen=set(); count=0
    def visit(node,ptr):
        nonlocal count
        if ptr in wanted:
            descriptor=json.loads(serialize(node))
            if ptr==PULLS:
                rows=ordered_pulls(descriptor);value=tree(compact(rows));n=len(rows)
            else:
                value,n=source_records(descriptor,source,identities["request"]["git_blob_sha"])
            count+=n;seen.add(ptr)
            return value
        return map_children(node, lambda child,name: visit(child,ptr+"/"+quote_pointer(name)))
    result=visit(root,"")
    if seen!=wanted:
        raise ValueError("one or more requested original fields are absent")
    return serialize(result)+b"\n",count


def restore(data, identities, inputs, table_paths):
    if LAYOUT in json.loads(data):
        return restore_delivery(data,identities,inputs,table_paths)
    return restore_report(data,identities,inputs,table_paths)


def main():
    command=argparse.ArgumentParser(description=__doc__)
    command.add_argument("represented",type=Path)
    command.add_argument("expected_original_sha256")
    command.add_argument("--repo-root",type=Path,default=Path("."))
    command.add_argument("--registry",type=Path,help="Optional complete external dependency-identity object")
    command.add_argument("--member",action="append",help="Original JSON pointer; repeat for reported members")
    command.add_argument("--prior-source-member-layout", action="store_true", help="Print the complete preceding archival publication layout")
    args=command.parse_args()
    data=args.represented.read_bytes();obj=json.loads(data)
    if args.prior_source_member_layout:
        previous = serialize(expand_source_member_runs(tree(data))) + b"\n"
        if hashlib.sha256(previous).hexdigest() != args.expected_original_sha256:
            raise ValueError("preceding archival layout differs")
        sys.stdout.buffer.write(previous)
        return
    identities=(json.loads(args.registry.read_bytes()) if args.registry else obj[LAYOUT]["dependencies"])
    inputs={label:(args.repo_root / identity["path"]).read_bytes() for label,identity in identities.items()}
    result,count=restore(data,identities,inputs,args.member)
    if hashlib.sha256(result).hexdigest()!=args.expected_original_sha256:
        raise ValueError("decoded complete original SHA-256 differs")
    sys.stdout.buffer.write(result)


if __name__ == "__main__":
    main()
