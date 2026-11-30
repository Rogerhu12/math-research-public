"""Encode a complete original fitted/intermediate report as exact named columns.

python encode_fitted_tables.py ORIGINAL.json ENCODED.json
The adjacent original v1 lexical parser and v2 decoder provide independent
restoration. Column indices are format metadata. Scientific scalars are bytes.
"""
import argparse
from collections import Counter
from pathlib import Path

import restore_fitted_tables as reader
import restore_guide_rows as rows


def pairs(*items):
    return rows.ObjectPairs(items)


def numeric(index):
    return str(index).encode("ascii")


def classify(values):
    distinct = list(dict.fromkeys(values))
    if len(distinct) == 1:
        return "constant", distinct, []
    indices = {value: numeric(i) for i, value in enumerate(distinct)}
    order = [indices[value] for value in values]
    candidate = pairs((b'"distinct_values"', distinct), (b'"value_indexes"', order))
    if len(rows.serialize(candidate)) < len(rows.serialize(values)):
        return "distinct", distinct, order
    return "sequence", values, []


def describe(records, frequencies):
    if type(records) is not list or not records:
        raise ValueError("expected a nonempty phase row array")
    columns = []
    indexes = {}

    def visit(values):
        first = values[0]
        if isinstance(first, rows.ObjectPairs):
            keys = [k for k, _ in first]
            for value in values:
                if not isinstance(value, rows.ObjectPairs) or [k for k, _ in value] != keys:
                    raise ValueError("object key layout differs across phase rows")
            return rows.ObjectPairs((key, visit([item[i][1] for item in values]))
                                    for i, key in enumerate(keys))
        if type(first) is list:
            if any(type(value) is not list or len(value) != len(first) for value in values):
                raise ValueError("array layout differs across phase rows")
            return [visit([item[i] for item in values]) for i in range(len(first))]
        if not all(isinstance(value, bytes) for value in values):
            raise ValueError("a data column mixes structure and scalar")
        key = tuple(values)
        if key not in indexes:
            indexes[key] = len(columns)
            kind, data, order = classify(values)
            columns.append((kind, data, order))
            frequencies.update(data)
        return numeric(indexes[key])

    layout = visit(records)
    return len(records), layout, columns


def encode(data):
    stream = iter(rows.tokens(data))
    root = rows.parse_value(next(stream), stream)
    if next(stream, None) is not None or not isinstance(root, rows.ObjectPairs):
        raise ValueError("expected one original JSON object")
    if rows.serialize(root) + b"\n" != data:
        raise ValueError("original is not literal compact JSON followed by LF")
    frequencies = Counter()
    prepared = []
    for name in reader.TABLES:
        positions = [i for i, (key, _) in enumerate(root) if key == name]
        if len(positions) != 1:
            raise ValueError("each named phase table must occur exactly once")
        pos = positions[0]
        prepared.append((pos, name, describe(root[pos][1], frequencies)))
    pool = sorted((value for value, count in frequencies.items() if count >= 2 and len(value) >= 10),
                  key=lambda value: (-frequencies[value], value))
    shared = {value: [numeric(i)] for i, value in enumerate(pool)}

    def rewrite(column):
        kind, data, order = column
        values = [shared.get(value, value) for value in data]
        if kind == "constant":
            return pairs((b'"constant"', values[0]))
        if kind == "distinct":
            return pairs((b'"distinct_values"', values), (b'"value_indexes"', order))
        return values

    for pos, name, (count, layout, columns) in prepared:
        record = pairs((b'"schema"', reader.SCHEMA), (b'"row_count"', numeric(count)),
                       (b'"row_layout"', layout), (b'"columns"', [rewrite(c) for c in columns]))
        if name == reader.TABLES[0]:
            record.append((b'"shared_scalar_tokens"', pool))
        root[pos] = (name, record)
    encoded = rows.serialize(root) + b"\n"
    if reader.restore(encoded) != data:
        raise ValueError("independent restoration differs from the original bytes")
    return encoded


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    args.destination.write_bytes(encode(args.source.read_bytes()))


if __name__ == "__main__":
    main()
