"""Render an ended administrative delivery from its unchanged companion provenance."""
import base64
import argparse
import hashlib
import json
from pathlib import Path
import sys

from restore_guide_rows import ObjectPairs, parse_value, serialize, tokens


def tree(data):
    stream = iter(tokens(data))
    result = parse_value(next(stream), stream)
    if next(stream, None) is not None:
        raise ValueError("unexpected trailing token")
    return result


def at(node, pointer):
    for part in pointer.removeprefix("/").split("/"):
        key = part.replace("~1", "/").replace("~0", "~")
        if isinstance(node, ObjectPairs):
            matches = [value for name, value in node if json.loads(name) == key]
            if len(matches) != 1:
                raise ValueError("missing or ambiguous source key")
            node = matches[0]
        else:
            node = node[int(key)]
    return node


def original_inline_companion(raw, name, expected):
    """Restore the three in-document file identity columns before the original hash guard."""
    if name != 'legacy-generated-adapters-retention-65-complete-provenance.json' or expected != '074322ed90c772b762539d15330051ec66bf4f7466a62759757864fb8c4cc40c':
        return raw
    parsed = json.loads(raw)
    tag = parsed.get('inline_historical_identity_table')
    if tag is None:
        return raw
    if tag != {'schema': 'offline-historical-identity-columns-v1', 'path': 'computations/' + name}:
        raise ValueError('Unknown inline administrative companion')
    def binary(s):
        b = base64.b64decode(s, validate=True)
        if base64.b64encode(b).decode('ascii') != s:
            raise ValueError('Noncanonical identity bytes')
        return b
    def uints(s):
        v, factor, rows = 0, 1, []
        for c in binary(s):
            v += (c & 127) * factor
            if v >= 2**53:
                raise ValueError('Identity integer too large')
            if c < 128:
                if factor > 1 and not c:
                    raise ValueError('Noncanonical identity integer')
                rows.append(v)
                v, factor = 0, 1
            else:
                factor *= 128
        if factor != 1:
            raise ValueError('Truncated identity integer')
        return rows
    compact = lambda v: json.dumps(v, ensure_ascii=True, separators=(',', ':')).encode('ascii')
    suffix = b',"inline_historical_identity_table":' + compact(tag) + b'}\n'
    if not raw.endswith(suffix):
        raise ValueError('Missing complete identity annotation')
    data = raw[:-len(suffix)] + b'}\n'
    labels = ['path','bytes','sha256','git_blob_sha','restore_commit']
    for key in ('retained_parameter_resource_and_conclusion_records','sources','canonical_files_kept'):
        table = parsed[key]
        keys, cols = table['inline_identity_columns']
        if keys != labels or [x[0] for x in cols] != ['p','v','h','h','d']:
            raise ValueError('Wrong retained identity fields')
        _, perm, prefixes, ends = cols[0]
        order, lens, sizes = uints(perm), uints(prefixes), uints(cols[1][1])
        if sorted(order) != list(range(len(order))) or len(lens) != len(order) or len(ends) != len(order) or len(sizes) != len(order):
            raise ValueError('Invalid retained path list')
        last, paths = '', [None] * len(order)
        for i,n,tail in zip(order,lens,ends):
            if n > len(last):
                raise ValueError('Invalid retained path prefix')
            last = last[:n] + tail
            paths[i] = last
        hs, gs = binary(cols[2][2]), binary(cols[3][2])
        d, ix = cols[4][1], uints(cols[4][2])
        if (cols[2][1],cols[3][1],len(hs),len(gs),len(ix)) != (32,20,32*len(order),20*len(order),len(order)):
            raise ValueError('Incomplete retained identity list')
        rows = [dict(zip(labels,(p,sizes[i],hs[32*i:32*i+32].hex(),gs[20*i:20*i+20].hex(),d[ix[i]]))) for i,p in enumerate(paths)]
        old = compact(table)
        if data.count(old) != 1:
            raise ValueError('Ambiguous retired table')
        data = data.replace(old, compact(rows), 1)
    if len(data) != 85846 or hashlib.sha256(data).hexdigest() != expected or hashlib.sha1(b'blob 85846\0' + data).hexdigest() != '04b0bf6d9ba8f05892e437a3cc3e494a7e4f4605':
        raise ValueError('Full current-predecessor identity changed')
    return data


def restore(represented):
    original = represented.read_bytes()
    item = json.loads(original)
    binding = item["$retired_delivery_source"]
    note = binding["old_sha256"]
    # Each marker is inserted once in the published administrative document.
    for src in binding["sources"]:
        name = src["file"]
        if Path(name).name != name:
            raise ValueError("companion must sit in the same directory")
        raw = (represented.parent / name).read_bytes()
        raw = original_inline_companion(raw, name, src["sha256"])
        if hashlib.sha256(raw).hexdigest() != src["sha256"]:
            raise ValueError("companion bytes differ")
        source = tree(raw)
        for key, ptr in src["members"].items():
            marker = json.dumps({"original_companion_member": key}, separators=(",", ":")).encode()
            if original.count(marker) != 1:
                raise ValueError("marker absent or ambiguous")
            original = original.replace(marker, serialize(at(source, ptr)))
    # Published original and represented delivery are complete compact UTF-8 JSON.
    last = b',"$retired_delivery_source":'
    if original.count(last) != 1:
        raise ValueError("administrative binding absent")
    original = original.split(last)[0] + b"}\n"
    if hashlib.sha256(original).hexdigest() != note:
        raise ValueError("restored original bytes differ")
    return original


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("represented", type=Path)
    sys.stdout.buffer.write(restore(parser.parse_args().represented))
