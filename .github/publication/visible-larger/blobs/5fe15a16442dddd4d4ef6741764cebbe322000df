#!/usr/bin/env python3
"""Reproduce one ended actual91 derived key report from its complete fixed Git original.
Byte decoding, original JSON field copying and lexical formatting only.
No scientific source is imported or executed; no matrix, norm, ratio or IEEE calculation.
All output goes only to the explicit --output path chosen by the caller.
"""
from pathlib import Path
import argparse
import gzip
import hashlib
import json
import subprocess
import sys

TOPIC = "topics/visible-flex-larger-amplitude/"
ORIGINAL_COMMIT = "87c7fa745c6572a81ddcc61468006ba0b76bc061"
LITERAL_NAME = "2026-11-15-actual91-complete-literal-readout.json.gz"
LITERAL_GIT = "2014bdb6841bbdfdd91eab9e00dd8ce10cc532aa"
LITERAL_BYTES = 793461
LITERAL_SHA = "e1ea3fec9f820c9b9f51d33ac351e81b8fec77f3c1ded042c0f90637f26ce580"
WRITER_GIT = "43b21fa911109a1e9aadc27eb486095619dcbb14"
OLD_GIT = "9c8e67b3a1cda143b1eedf688a91a93c401cf72c"
OLD_BYTES = 145903
OLD_SHA = "9b044e41fa002ae8d6d2e1802bdd8d175ed6cd4aeed4c49c06bd6c28643003c4"
CURRENT_GIT = "c8485ee2c227a4c992064e861f5d5d538556cffe"
CURRENT_BYTES = 110158

def sha(data):
    return hashlib.sha256(data).hexdigest()

def oid(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def git(*args):
    return subprocess.check_output(["git", "-C", str(cli.repo), *args])

def same(condition, explanation):
    if not condition:
        raise ValueError(explanation)

def lexical_json(data):
    result = bytearray()
    quoted = False
    escaped = False
    for b in data:
        if quoted:
            result.append(b)
            if escaped:
                escaped = False
            elif b == 92:
                escaped = True
            elif b == 34:
                quoted = False
        elif b == 34:
            result.append(b)
            quoted = True
        elif b not in (32, 9, 13, 10):
            result.append(b)
    same(not quoted and not escaped, "Unclosed JSON string")
    return bytes(result) + b"\n"

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--repo", type=Path, required=True)
parser.add_argument("--output", type=Path, required=True)
parser.add_argument("--original-format", action="store_true")
cli = parser.parse_args()
same(not cli.output.exists(), "Use a fresh explicit scratch output path")
same(git("rev-parse", ORIGINAL_COMMIT + ":" + TOPIC + "notes/" + LITERAL_NAME).decode().strip() == LITERAL_GIT,
     "Independent complete historical input path differs")
same(int(git("cat-file", "-s", LITERAL_GIT)) == LITERAL_BYTES, "Input metadata size differs")
raw = git("cat-file", "blob", LITERAL_GIT)
same(len(raw) == LITERAL_BYTES and sha(raw) == LITERAL_SHA and oid(raw) == LITERAL_GIT,
     "Independent complete original gzip differs")
lraw = gzip.decompress(raw)
literal = json.loads(lraw)
result = literal["complete_original_result"]
rows = literal["all_four_complete_224_column_reports"]
norm = result["dimensionless_native_norm_word_diagnostics"]
lp = Path(LITERAL_NAME)
def identity(path):
    same(path.name == LITERAL_NAME, "Only the complete original literal is an input")
    return {"file": LITERAL_NAME, "bytes": len(raw), "sha256": sha(raw)}

# The following selection is copied literally from WRITER_GIT's final compact-report block.
compact={'schema':'actual91-four-row-literal-key-results-v1','actual_run':literal['actual_run'],'reported_completion':{k:result[k] for k in ['completed','elapsed_seconds','maximum_RSS_kib','complete_original_row_count','complete_incoming_contribution_count','complete_outgoing_contribution_count','complete_original_four_node_coordinate_count','new_RHS_calls','new_J_calls','new_ODE_steps','new_QR_calls','new_solve_calls','new_trial_calls','errors']},'original_tolerance':result['original_tolerance'],'native_norm_words':norm,'rows':[],'source_scope_limits':result['source_scope_limits'],'complete_literal':identity(lp),'complete_literal_decoded_bytes':len(lraw),'complete_literal_decoded_sha256':sha(lraw)}
for r in rows:
 j=r['largest_absolute_incoming_contribution']['column'];compact['rows'].append({k:r[k] for k in ['original_global_equation_row','original_stage','original_row','component','mode','propagation_orientation','original_sigma','original_eight_row_values','groups','incoming_total_over_sigma','outgoing_negative_identity_contribution','complete_state_formation_sum_over_sigma','largest_absolute_incoming_contribution','actual_output_and_target']}|{'dominant_input_column_complete_original_record':r['all_224_incoming_contributions'][j]})
# The original writer used exactly this Python JSON layout, including its final LF.
original = (json.dumps(compact,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode()
same(len(original) == OLD_BYTES and sha(original) == OLD_SHA and oid(original) == OLD_GIT,
     "Complete original 145903-byte output differs")
current = lexical_json(original)
same(len(current) == CURRENT_BYTES and oid(current) == CURRENT_GIT,
     "Complete later token-preserving 110158-byte output differs")
output = original if cli.original_format else current
cli.output.parent.mkdir(parents=True, exist_ok=True)
with cli.output.open("xb") as stream:
    stream.write(output)
print(json.dumps({"output": str(cli.output), "bytes": len(output),
                  "sha256": sha(output), "git_blob_sha": oid(output),
                  "original_whole_sha256": sha(original),
                  "input_whole_sha256": sha(raw),
                  "scientific_execution": False,
                  "all_source_and_parameter_files_unchanged": True},
                 ensure_ascii=False, separators=(",",":")))
