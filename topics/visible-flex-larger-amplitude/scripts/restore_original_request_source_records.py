"""Read or write references to original request identities in completed Run reports.

The three named members hold either original source declarations or the observed
fact that every frozen file matched them in one real worker directory. The
decode direction restores the previous keyed-column representation byte for byte.
Use the existing keyed and recursive decoders for any earlier representations.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import encode_keyed_measurement_tables as keyed_encoder
import restore_guide_rows as lexical
import restore_keyed_measurement_tables as keyed_reader


SCHEMA = "original-request-identity-projection-v1"
MODES = {
    "/scientific_inputs": "declared",
    "/complete_public_source_bindings/declared_sources": "declared-identities",
    "/actual_frozen_inputs": "observed-all-identity-matches",
}
IDENTITIES = ("path", "bytes", "sha256", "git_blob_sha")
FROZEN = {"original_path", "path", "bytes", "sha256", "git_blob_sha"}


def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()


def token_tree(value):
    compact = json.dumps(value, ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode("utf-8")
    stream = iter(lexical.tokens(compact))
    node = lexical.parse_value(next(stream), stream)
    if next(stream, None) is not None:
        raise ValueError("ambiguous source identity JSON")
    return node


def projected_rows(declaration, ref):
    mode = ref["mode"]
    if mode == "declared":
        return declaration
    if mode == "declared-identities":
        return {role: {k: row[k] for k in IDENTITIES if k in row} for role, row in declaration.items()}
    columns = ref["observed_columns"]
    root = ref["worktree_prefix"]
    if not isinstance(root, str) or not root.startswith("/") or root.endswith("/"):
        raise ValueError("invalid actual frozen worker path prefix")
    if not isinstance(columns, list) or len(columns) != len(FROZEN) or set(columns) != FROZEN:
        raise ValueError("incomplete or unexpected original captured file columns")
    result = {}
    for role, row in declaration.items():
        actual = dict(row)
        actual["original_path"] = row["path"]
        actual["path"] = root + "/" + row["path"]
        result[role] = {key: actual[key] for key in columns}
    return result


def apply(data, request_data, table_paths, encode=False):
    header = json.loads(data)
    declared_request = header["request"]
    if (len(request_data) != declared_request["bytes"] or
            hashlib.sha256(request_data).hexdigest() != declared_request["sha256"]):
        raise ValueError("original immutable request length or SHA-256 differs")
    declaration = json.loads(request_data)["scientific_inputs"]
    request_git = git_blob(request_data)
    paths = list(table_paths)
    if not paths or len(set(paths)) != len(paths) or any(path not in MODES for path in paths):
        raise ValueError("only the three explicit completed source identity members may be projected")
    for path in paths:
        mode = MODES[path]

        def convert(node):
            fields = ["schema", "request_git", "mode"]
            if mode == "observed-all-identity-matches":
                fields.extend(["worktree_prefix", "observed_columns"])
            if encode:
                restored = keyed_reader.restore_table(node)
                observed = json.loads(lexical.serialize(restored))
                ref = {"schema": SCHEMA, "request_git": request_git, "mode": mode}
                if mode == "observed-all-identity-matches":
                    first = next(iter(observed.values()))
                    suffix = "/" + first["original_path"]
                    if not first["path"].endswith(suffix):
                        raise ValueError("actual captured file disagrees with its declared path")
                    ref["worktree_prefix"] = first["path"][:-len(suffix)]
                    ref["observed_columns"] = list(first)
                regenerated = keyed_encoder.encode_table(token_tree(projected_rows(declaration, ref)))
                if lexical.serialize(regenerated) != lexical.serialize(node):
                    raise ValueError("request does not reproduce every prior keyed record byte")
                return token_tree(ref)

            ref = json.loads(lexical.serialize(node))
            if (list(ref) != fields or ref["schema"] != SCHEMA or ref["request_git"] != request_git
                    or ref["mode"] != mode):
                raise ValueError("invalid original-request projection")
            return keyed_encoder.encode_table(token_tree(projected_rows(declaration, ref)))

        data = keyed_reader.transform_exact(data, [path], convert)
    return data


def restore(data, request_data, table_paths):
    return apply(data, request_data, table_paths)


def encode(data, request_data, table_paths):
    paths = list(table_paths)
    represented = apply(data, request_data, paths, encode=True)
    if restore(represented, request_data, paths) != data:
        raise ValueError("full original report bytes did not restore")
    return represented


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["encode", "restore"])
    parser.add_argument("report", type=Path)
    parser.add_argument("request", type=Path)
    parser.add_argument("expected_output_sha256")
    parser.add_argument("--table", action="append", required=True)
    args = parser.parse_args()
    fn = encode if args.operation == "encode" else restore
    result = fn(args.report.read_bytes(), args.request.read_bytes(), args.table)
    if hashlib.sha256(result).hexdigest() != args.expected_output_sha256:
        raise SystemExit("complete output SHA-256 mismatch")
    sys.stdout.buffer.write(result)


if __name__ == "__main__":
    main()
