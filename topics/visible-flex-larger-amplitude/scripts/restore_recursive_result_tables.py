"""Restore explicitly named, recursively columnar scientific result arrays.

python restore_recursive_result_tables.py REPRESENTATION.json ORIGINAL_SHA256
Optional repeated --table pointers restrict decoding to an exact approved set.
Original object key spellings, member order and scalar tokens are retained.
The adjacent restore_guide_rows.py provides the original ordered lexical parser.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import restore_guide_rows as rows


SCHEMA = b'"recursive-row-columns-v3"'
LIMIT = 100000


def fields(value):
    if not isinstance(value, rows.ObjectPairs):
        raise ValueError("expected a descriptor object")
    result = dict(value)
    if len(result) != len(value):
        raise ValueError("duplicate format metadata")
    return result


def size(value):
    number = rows.index(value)
    if number > LIMIT:
        raise ValueError("declared column exceeds the size of eligible reports")
    return number


def array(value, what):
    if type(value) is not list:
        raise ValueError(f"expected an array of {what}")
    return value


def expand(column, count):
    if type(column) is list:
        if len(column) != count:
            raise ValueError("literal data column length mismatch")
        return column
    descriptor = fields(column)
    keys = set(descriptor)
    if keys == {b'"one"'}:
        return [descriptor[b'"one"']] * count
    if keys == {b'"values"', b'"indexes"'}:
        values = array(descriptor[b'"values"'], "distinct original values")
        indices = array(descriptor[b'"indexes"'], "original value indices")
        if len(indices) != count:
            raise ValueError("distinct-value column length mismatch")
        places = [size(value) for value in indices]
        if any(place >= len(values) for place in places):
            raise ValueError("distinct-value index outside the column")
        return [values[place] for place in places]
    if keys == {b'"object"'}:
        layout = descriptor[b'"object"']
        if not isinstance(layout, rows.ObjectPairs):
            raise ValueError("expected the original ordered object keys")
        values = [(key, expand(child, count)) for key, child in layout]
        return [rows.ObjectPairs((key, col[i]) for key, col in values)
                for i in range(count)]
    if keys == {b'"array"'}:
        values = [expand(child, count) for child in array(descriptor[b'"array"'], "positions")]
        return [[col[i] for col in values] for i in range(count)]
    if keys == {b'"lengths"', b'"items"'}:
        lengths = [size(value) for value in array(descriptor[b'"lengths"'], "lengths")]
        if len(lengths) != count or sum(lengths) > LIMIT:
            raise ValueError("invalid variable-array dimensions")
        items = expand(descriptor[b'"items"'], sum(lengths))
        result = []
        first = 0
        for length in lengths:
            result.append(items[first:first + length])
            first += length
        return result
    if keys == {b'"groups"'}:
        missing = object()
        result = [missing] * count
        for entry in array(descriptor[b'"groups"'], "row groups"):
            group = fields(entry)
            if set(group) != {b'"at"', b'"data"'}:
                raise ValueError("invalid row group metadata")
            places = [size(value) for value in array(group[b'"at"'], "row positions")]
            values = expand(group[b'"data"'], len(places))
            for place, value in zip(places, values):
                if place >= count or result[place] is not missing:
                    raise ValueError("invalid or duplicated original row position")
                result[place] = value
        if any(value is missing for value in result):
            raise ValueError("missing original rows")
        return result
    raise ValueError("unknown recursive column descriptor")


def pointer_member(key):
    return json.loads(key).replace("~", "~0").replace("/", "~1")


def restore(data, table_paths=None):
    stream = iter(rows.tokens(data))
    root = rows.parse_value(next(stream), stream)
    if next(stream, None) is not None or not isinstance(root, rows.ObjectPairs):
        raise ValueError("expected one complete original root object")
    expected = None if table_paths is None else set(table_paths)
    seen = set()

    def visit(node, path):
        if isinstance(node, rows.ObjectPairs):
            if any(key == b'"schema"' and value == SCHEMA for key, value in node):
                description = fields(node)
                if set(description) != {b'"schema"', b'"count"', b'"data"'}:
                    raise ValueError("unexpected named-table fields")
                if path in seen or (expected is not None and path not in expected):
                    raise ValueError(f"undeclared or ambiguous named table {path}")
                seen.add(path)
                return expand(description[b'"data"'], size(description[b'"count"']))
            return rows.ObjectPairs((key, visit(value, path + "/" + pointer_member(key)))
                                    for key, value in node)
        if type(node) is list:
            return [visit(value, path + "/" + str(i)) for i, value in enumerate(node)]
        return node

    original = rows.serialize(visit(root, "")) + b"\n"
    if not seen or (expected is not None and expected != seen):
        raise ValueError("not all declared scientific tables were present")
    if not len(original) < LIMIT:
        raise ValueError("source outside the eligible original byte range")
    return original


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("original_sha256")
    parser.add_argument("--table", action="append", help="exact JSON Pointer of an encoded table")
    args = parser.parse_args()
    restored = restore(args.source.read_bytes(), args.table)
    digest = hashlib.sha256(restored).hexdigest()
    if digest != args.original_sha256.lower():
        raise SystemExit(f"original digest mismatch, calculated {digest}")
    sys.stdout.buffer.write(restored)


if __name__ == "__main__":
    main()
