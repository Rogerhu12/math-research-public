"""Represent explicitly selected existing metric-name mappings as ordered columns.

The v3 deterministic column chooser operates on complete ordered row values.
The corresponding v4 reader independently checks the exact full-report inverse.
"""
import argparse
from pathlib import Path

import encode_recursive_result_tables as columns
import restore_guide_rows as rows
import restore_keyed_measurement_tables as reader


def encode_table(original):
    if not isinstance(original, rows.ObjectPairs) or len(original) < 3:
        raise ValueError("expected a keyed table with at least three original rows")
    keys = [k for k, _ in original]
    values = [v for _, v in original]
    if not all(isinstance(v, rows.ObjectPairs) for v in values):
        raise ValueError("all original measurement rows must be records")
    packed = columns.describe(values)
    stream = iter(rows.tokens(packed))
    data = rows.parse_value(next(stream), stream)
    if next(stream, None) is not None:
        raise ValueError("invalid column representation")
    result = rows.ObjectPairs([(b'"schema"', reader.SCHEMA),
                               (b'"row_keys"', keys), (b'"data"', data)])
    if columns.js_length(rows.serialize(result)) >= columns.js_length(rows.serialize(original)):
        raise ValueError("the proposed member is not smaller")
    return result


def encode(data, table_paths):
    result = reader.transform_exact(data, table_paths, encode_table)
    if reader.restore(result, table_paths) != data:
        raise ValueError("complete report did not restore exactly")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--table", action="append", required=True)
    args = parser.parse_args()
    args.destination.write_bytes(encode(args.original.read_bytes(), args.table))


if __name__ == "__main__":
    main()
