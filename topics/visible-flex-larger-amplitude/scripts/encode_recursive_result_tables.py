"""Encode only explicitly named scientific tables in an original compact JSON report.

The adjacent restore_guide_rows and restore_recursive_result_tables modules parse
original scalar bytes and independently verify the complete exact inverse.
Scores count UTF-16 code units, matching the original JavaScript encoder even
for unescaped non-ASCII text. Equal scores keep the first representation.
"""
import argparse
from pathlib import Path

import restore_guide_rows as rows
import restore_recursive_result_tables as reader


def js_length(data):
    if data.isascii():
        return len(data)
    return len(data.decode("utf-8").encode("utf-16-le")) // 2


def integers(values):
    return b"[" + b",".join(str(i).encode("ascii") for i in values) + b"]"


def signature(item):
    if isinstance(item, rows.ObjectPairs):
        return ("object", tuple(key for key, _ in item))
    return ("array",) if type(item) is list else ("scalar",)


def describe(items, depth=0):
    literals = [rows.serialize(item) for item in items]
    ordinary = b"[" + b",".join(literals) + b"]"
    if len(items) < 2 or js_length(ordinary) < 14 or depth > 18:
        return ordinary
    best = ordinary
    best_size = js_length(best)

    def offer(candidate):
        nonlocal best, best_size
        size = js_length(candidate)
        if size < best_size:
            best, best_size = candidate, size

    distinct = list(dict.fromkeys(literals))
    if len(distinct) == 1:
        offer(b'{"one":' + distinct[0] + b"}")
        return best
    if len(distinct) < len(literals):
        indices = {value: i for i, value in enumerate(distinct)}
        order = integers(indices[value] for value in literals)
        offer(b'{"values":[' + b",".join(distinct) + b'],"indexes":' + order + b"}")

    groups = {}
    for i, item in enumerate(items):
        groups.setdefault(signature(item), []).append(i)
    if len(groups) == 1:
        first = items[0]
        if isinstance(first, rows.ObjectPairs):
            columns = [key + b":" + describe([r[i][1] for r in items], depth + 1)
                       for i, (key, _) in enumerate(first)]
            offer(b'{"object":{' + b",".join(columns) + b"}}")
        elif type(first) is list:
            lengths = [len(v) for v in items]
            if all(n == lengths[0] for n in lengths):
                columns = [describe([v[i] for v in items], depth + 1)
                           for i in range(lengths[0])]
                offer(b'{"array":[' + b",".join(columns) + b"]}")
            flattened = [member for value in items for member in value]
            if 0 < len(flattened) < 100000:
                offer(b'{"lengths":' + integers(lengths) + b',"items":'
                      + describe(flattened, depth + 1) + b"}")
    elif 2 * len(groups) < len(items) and len(groups) <= 50:
        parts = [b'{"at":' + integers(indices) + b',"data":'
                 + describe([items[i] for i in indices], depth + 1) + b"}"
                 for indices in groups.values()]
        offer(b'{"groups":[' + b",".join(parts) + b"]}")
    return best


def encode(data, table_paths):
    if not len(data) < reader.LIMIT:
        raise ValueError("original must be under the declared byte limit")
    paths = set(table_paths)
    if not paths or len(paths) != len(table_paths):
        raise ValueError("at least one unique original table pointer is required")
    stream = iter(rows.tokens(data))
    root = rows.parse_value(next(stream), stream)
    if next(stream, None) is not None or not isinstance(root, rows.ObjectPairs):
        raise ValueError("expected one complete original report object")
    if rows.serialize(root) + b"\n" != data:
        raise ValueError("expected original compact literal JSON followed by LF")
    seen = set()

    def visit(node, path):
        if path in paths:
            if path in seen or type(node) is not list or len(node) < 2:
                raise ValueError("missing, repeated, or undersized scientific array")
            if all(isinstance(x, bytes) for x in node):
                raise ValueError("original format requires at least one structured row")
            packed = (b'{"schema":' + reader.SCHEMA + b',"count":'
                      + str(len(node)).encode("ascii") + b',"data":' + describe(node) + b"}")
            if js_length(packed) >= js_length(rows.serialize(node)):
                raise ValueError("declared representation provides no saving")
            seen.add(path)
            return packed
        if isinstance(node, rows.ObjectPairs):
            return b"{" + b",".join(key + b":" + visit(v, path + "/" + reader.pointer_member(key))
                                    for key, v in node) + b"}"
        if type(node) is list:
            return b"[" + b",".join(visit(v, path + "/" + str(i))
                                    for i, v in enumerate(node)) + b"]"
        return node

    result = visit(root, "") + b"\n"
    if seen != paths or reader.restore(result, paths) != data:
        raise ValueError("declared scientific arrays did not restore the exact original bytes")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--table", action="append", required=True, help="exact JSON Pointer")
    args = parser.parse_args()
    args.destination.write_bytes(encode(args.original.read_bytes(), args.table))


if __name__ == "__main__":
    main()
