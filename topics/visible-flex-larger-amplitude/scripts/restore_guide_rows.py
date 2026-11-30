"""Restore the complete original bytes of an exact-json-row-columns-v1 guide report.

Usage: python restore_guide_rows.py COLUMNAR.json ORIGINAL_SHA256 > restored.json
The expected digest is the one from the original scientific run's index.
No scientific values are converted to Python integers or floating-point numbers.
"""
import argparse
import hashlib
from pathlib import Path
import re
import sys


TOKEN = re.compile(
    rb'"(?:\\(?:["\\/bfnrt]|u[0-9a-fA-F]{4})|[^"\\\x00-\x1f])*"'
    rb'|-?(?:0|[1-9]\d*)(?:\.\d+)?(?:[eE][+-]?\d+)?'
    rb'|true|false|null|[\[\]{},:]|[ \t\r\n]+'
)


class ObjectPairs(list):
    """Ordered object members, retaining each original quoted key token."""


def tokens(data):
    offset = 0
    while offset < len(data):
        match = TOKEN.match(data, offset)
        if match is None:
            raise ValueError(f"unrecognized JSON token at byte {offset}")
        offset = match.end()
        item = match.group()
        if item[:1] not in (b" ", b"\t", b"\r", b"\n"):
            yield item


def parse_value(first, items):
    if first == b"{":
        obj = ObjectPairs()
        key = next(items)
        if key == b"}":
            return obj
        while True:
            if not key.startswith(b'"') or next(items) != b":":
                raise ValueError("expected an object key and colon")
            obj.append((key, parse_value(next(items), items)))
            separator = next(items)
            if separator == b"}":
                return obj
            if separator != b",":
                raise ValueError("invalid object separator")
            key = next(items)
    if first == b"[":
        result = []
        item = next(items)
        if item == b"]":
            return result
        while True:
            result.append(parse_value(item, items))
            separator = next(items)
            if separator == b"]":
                return result
            if separator != b",":
                raise ValueError("invalid array separator")
            item = next(items)
    if first in (b"}", b"]", b",", b":"):
        raise ValueError("expected a scalar")
    return first


def serialize(node):
    if isinstance(node, ObjectPairs):
        return b"{" + b",".join(key + b":" + serialize(v) for key, v in node) + b"}"
    if isinstance(node, list):
        return b"[" + b",".join(serialize(v) for v in node) + b"]"
    return node


def index(token):
    if not isinstance(token, bytes) or re.fullmatch(rb"0|[1-9]\d*", token) is None:
        raise ValueError("expected an unsigned format index")
    return int(token)


def expand_column(column, count):
    if isinstance(column, ObjectPairs):
        descriptor = dict(column)
        if set(descriptor) == {b'"constant"'}:
            result = [descriptor[b'"constant"']] * count
        elif set(descriptor) == {b'"distinct_values"', b'"value_indexes"'}:
            values = descriptor[b'"distinct_values"']
            result = [values[index(v)] for v in descriptor[b'"value_indexes"']]
        else:
            raise ValueError("unknown column descriptor")
    elif isinstance(column, list):
        result = column
    else:
        raise ValueError("expected a data column")
    if len(result) != count or any(not isinstance(v, bytes) for v in result):
        raise ValueError("wrong column length or scientific token type")
    return result


def expand_layout(layout, columns, row):
    if isinstance(layout, ObjectPairs):
        return ObjectPairs((key, expand_layout(child, columns, row)) for key, child in layout)
    if isinstance(layout, list):
        return [expand_layout(child, columns, row) for child in layout]
    return columns[index(layout)][row]


def restore(data):
    items = iter(tokens(data))
    root = parse_value(next(items), items)
    if next(items, None) is not None or not isinstance(root, ObjectPairs):
        raise ValueError("expected one complete JSON report object")
    positions = [i for i, (key, _) in enumerate(root) if key == b'"rows"']
    if len(positions) != 1:
        raise ValueError("expected exactly one rows member")
    pos = positions[0]
    record = dict(root[pos][1])
    if record[b'"schema"'] != b'"exact-json-row-columns-v1"':
        raise ValueError("unexpected rows schema")
    count = index(record[b'"row_count"'])
    columns = [expand_column(column, count) for column in record[b'"columns"']]
    layout = record[b'"row_layout"']
    root[pos] = (b'"rows"', [expand_layout(layout, columns, i) for i in range(count)])
    return serialize(root) + b"\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("original_sha256")
    args = parser.parse_args()
    original = restore(args.source.read_bytes())
    actual = hashlib.sha256(original).hexdigest()
    if actual != args.original_sha256.lower():
        raise SystemExit(f"original digest mismatch, calculated {actual}")
    sys.stdout.buffer.write(original)


if __name__ == "__main__":
    main()
