"""Render an ended administrative delivery from its unchanged companion provenance."""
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
