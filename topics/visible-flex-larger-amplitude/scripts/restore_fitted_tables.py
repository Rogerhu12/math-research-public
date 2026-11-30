"""Recover the exact original fitted and intermediate phase tables.

Run python restore_fitted_tables.py CURRENT_JSON ORIGINAL_SHA256 > original.json.
The adjacent restore_guide_rows.py supplies the ordered lexical JSON reader.
In each data column a single-element array refers to one exact scalar token in
fitted.shared_scalar_tokens. Plain scalar tokens remain literal. Scientific
arrays and original quoted keys are reconstructed from each table's row_layout.
"""
import argparse
import hashlib
from pathlib import Path
import sys

import restore_guide_rows as rows


SCHEMA = b'"exact-json-named-columns-v2"'
TABLES = (b'"fitted"', b'"intermediate"')


def fields(node):
    if not isinstance(node, rows.ObjectPairs):
        raise ValueError("expected a JSON object")
    result = dict(node)
    if len(result) != len(node):
        raise ValueError("duplicate format field")
    return result


def scalar(node, pool):
    if isinstance(node, bytes):
        return node
    if type(node) is list and len(node) == 1:
        index = rows.index(node[0])
        if index < len(pool):
            return pool[index]
    raise ValueError("invalid shared scalar reference")


def column(node, count, pool):
    if type(node) is list:
        expanded = [scalar(value, pool) for value in node]
    else:
        spec = fields(node)
        if set(spec) == {b'"constant"'}:
            expanded = [scalar(spec[b'"constant"'], pool)] * count
        elif set(spec) == {b'"distinct_values"', b'"value_indexes"'}:
            values = [scalar(value, pool) for value in spec[b'"distinct_values"']]
            expanded = [values[rows.index(i)] for i in spec[b'"value_indexes"']]
        else:
            raise ValueError("invalid scalar column descriptor")
    if len(expanded) != count:
        raise ValueError("column length differs from declared row count")
    return expanded


def restore(data):
    stream = iter(rows.tokens(data))
    root = rows.parse_value(next(stream), stream)
    if not isinstance(root, rows.ObjectPairs) or next(stream, None) is not None:
        raise ValueError("expected one complete JSON object")
    entries = {key: [] for key in TABLES}
    for pos, (key, value) in enumerate(root):
        if key in entries:
            entries[key].append((pos, fields(value)))
    if any(len(items) != 1 for items in entries.values()):
        raise ValueError("expected one fitted and one intermediate table")
    pool = entries[TABLES[0]][0][1][b'"shared_scalar_tokens"']
    if type(pool) is not list or any(not isinstance(token, bytes) for token in pool):
        raise ValueError("shared scalar pool contains a nonscalar")
    for key, items in entries.items():
        pos, spec = items[0]
        if spec[b'"schema"'] != SCHEMA:
            raise ValueError("unexpected table schema")
        expected = {b'"schema"', b'"row_count"', b'"row_layout"', b'"columns"'}
        if key == TABLES[0]:
            expected.add(b'"shared_scalar_tokens"')
        if set(spec) != expected:
            raise ValueError("unexpected table fields")
        count = rows.index(spec[b'"row_count"'])
        data_columns = [column(item, count, pool) for item in spec[b'"columns"']]
        layout = spec[b'"row_layout"']
        root[pos] = (key, [rows.expand_layout(layout, data_columns, i) for i in range(count)])
    return rows.serialize(root) + b"\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("original_sha256")
    args = parser.parse_args()
    restored = restore(args.source.read_bytes())
    digest = hashlib.sha256(restored).hexdigest()
    if digest != args.original_sha256.lower():
        raise SystemExit(f"original digest mismatch, calculated {digest}")
    sys.stdout.buffer.write(restored)


if __name__ == "__main__":
    main()
