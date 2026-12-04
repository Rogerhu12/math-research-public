"""Serialize a run receipt with one line per output file and all payload hashes."""

import json


def format_run_receipt(receipt):
    sections = []
    for key in sorted(receipt):
        value = receipt[key]
        if key == "outputs" and value:
            members = [
                "    " + json.dumps(name) + ": " + json.dumps(value[name], sort_keys=True)
                for name in sorted(value)
            ]
            serialized = "{\n" + ",\n".join(members) + "\n  }"
        else:
            serialized = json.dumps(value, indent=2, sort_keys=True).replace("\n", "\n  ")
        sections.append("  " + json.dumps(key) + ": " + serialized)
    return "{\n" + ",\n".join(sections) + "\n}\n"
