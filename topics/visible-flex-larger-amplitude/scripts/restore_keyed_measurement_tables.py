"""Restore a completed keyed measurement table to its exact original JSON bytes.

Only the declared JSON Pointers are transformed. Scientific property names
are held as original quoted tokens in original order. Numeric tokens are
expanded by the standalone v3 reader with no floating-point conversion.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import restore_guide_rows as rows
import restore_recursive_result_tables as columns


SCHEMA = b'"keyed-measurement-columns-v4"'


def strict_document(data):
    if len(data) >= columns.LIMIT:
        raise ValueError("the full document must be under the format size limit")
    stream = iter(rows.tokens(data))
    root = rows.parse_value(next(stream), stream)
    if next(stream, None) is not None or not isinstance(root, rows.ObjectPairs):
        raise ValueError("expected one complete JSON object")
    if rows.serialize(root) + b"\n" != data:
        raise ValueError("expected compact literal JSON followed by LF")
    return root


def visit_named(node, path, requested, seen, transform):
    if path in requested:
        if path in seen:
            raise ValueError("ambiguous named measurement member")
        seen.add(path)
        return transform(node)
    if isinstance(node, rows.ObjectPairs):
        return rows.ObjectPairs((k, visit_named(v, path + "/" + columns.pointer_member(k),
                                                requested, seen, transform))
                                for k, v in node)
    if type(node) is list:
        return [visit_named(v, path + "/" + str(i), requested, seen, transform)
                for i, v in enumerate(node)]
    return node


def restore_table(value):
    fields = columns.fields(value)
    if list(fields) != [b'"schema"', b'"row_keys"', b'"data"'] or fields[b'"schema"'] != SCHEMA:
        raise ValueError("unexpected keyed measurement descriptor")
    names = columns.array(fields[b'"row_keys"'], "original quoted measurement property names")
    if not 2 < len(names) < columns.LIMIT:
        raise ValueError("keyed measurement count out of bounds")
    if any(not isinstance(k, bytes) or not k.startswith(b'"') or
           not isinstance(json.loads(k), str) for k in names):
        raise ValueError("invalid measurement property")
    if len(set(json.loads(k) for k in names)) != len(names):
        raise ValueError("ambiguous measurement property")
    values = columns.expand(fields[b'"data"'], len(names))
    if any(not isinstance(v, rows.ObjectPairs) for v in values):
        raise ValueError("expected original keyed measurement records")
    return rows.ObjectPairs(zip(names, values))


def transform_exact(data, table_paths, transform):
    requested = set(table_paths)
    if not requested or len(requested) != len(table_paths) or "" in requested:
        raise ValueError("expected unique nonroot measurement pointers")
    seen = set()
    original = strict_document(data)
    output = rows.serialize(visit_named(original, "", requested, seen, transform)) + b"\n"
    if requested != seen or len(output) >= columns.LIMIT:
        raise ValueError("missing measurement member or result outside the format limit")
    return output


def restore(data, table_paths):
    return transform_exact(data, table_paths, restore_table)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("original_sha256")
    parser.add_argument("--table", action="append", required=True)
    args = parser.parse_args()
    restored = restore(args.source.read_bytes(), args.table)
    if hashlib.sha256(restored).hexdigest() != args.original_sha256.lower():
        raise SystemExit("complete restored original SHA256 mismatch")
    sys.stdout.buffer.write(restored)


if __name__ == "__main__":
    main()
