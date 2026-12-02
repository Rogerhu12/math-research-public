"""Verify a fresh original radial return and compare its actual physical matrix to the previous accepted level."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from native_graph_physical import analytic, blocks

FIELD = 'f51939c9c9f83bab8a58f7c5a8d73b9f006daf5ffb86827d19f1b0105cb42975'
METRIC = '7dbece97bee21ef7c3c7ea5c340752e391896712bd0edc115d6dd1c910ca077c'


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def payload(values):
    # Linux x86 extended precision uses ten value bytes plus six ABI padding bytes.
    assert sys.byteorder == 'little' and np.finfo(np.longdouble).nmant == 63
    array = np.ascontiguousarray(values, dtype=np.longdouble)
    assert array.dtype.itemsize == 16
    return array.view(np.uint8).reshape(-1, 16)[:, :10].copy().tobytes()


def verify(directory, full):
    complete = read(directory / 'complete.json')
    chart = read(directory / 'chart/return.json')
    assert complete['field'] == chart['field'] == FIELD
    assert complete['metric'] == chart['metric'] == METRIC
    assert (chart['modes'], chart['stages'], chart['mantissa_precision_bits']) == (32, 1152, 113)
    assert chart['verified'] and chart['original_root_unchanged_nodal_states']
    files = {'physical': 'physical.npz', 'chart_receipt': 'chart/return.json',
             'graph': 'chart/graph-decimal.txt', 'material': 'original-material.json'}
    if full:
        files.update(chart='chart/verified-state.npz', tangents='chart/node-tangents.npz',
                     original_jets='jets/jets.json', complete_trajectory_audit='jets/audit.json',
                     independent_cut='independent-cut/boundary.npz')
        original = complete['actual_original']
        assert original['verified'] and original['nonlinear_steps'] == complete['steps']
        assert original['field'] == FIELD and original['metric'] == METRIC
        assert chart['source_root'] == original['root']
        assert chart['original_blocks'] == original['fine_original_blocks']
        assert max(chart['original_blocks'].values()) < 1e-9
        assert chart['final_original_input'] == original['final_input']
        assert chart['final_original_output'] == original['final_output']
    for key, name in files.items():
        assert sha(directory / name) == complete[key], (key, name)
    with np.load(directory / 'physical.npz') as stored:
        matrix = stored['assembled'].copy()
    assert matrix.shape == (98, 32) and np.isfinite(matrix).all()
    assert np.array_equal(matrix[-32:], np.eye(32))
    material = read(directory / 'original-material.json')
    graph = [np.longdouble(word) for word in (directory / 'chart/graph-decimal.txt').read_text().splitlines()]
    rebuilt, checks = analytic({**material, 'graph': graph}, np.longdouble)
    assert np.array_equal(rebuilt, matrix) and payload(rebuilt) == payload(matrix)
    assert checks == complete['analytic_checks']
    return complete, matrix, dict(complete=sha(directory / 'complete.json'),
        physical=complete['physical'], numerical_payload=hashlib.sha256(payload(matrix)).hexdigest(),
        steps=complete['steps'], checked_files=files, original_blocks=chart['original_blocks'],
        high_precision_scaled_row_residual=chart['scaled_all_row_residual'],
        analytic_reconstruction_identical=True, analytic_checks=checks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('old', 'new', 'out'):
        parser.add_argument('--' + name, type=Path, required=True)
    args = parser.parse_args()
    old, before, a = verify(args.old, False)
    new, after, b = verify(args.new, True)
    assert old['steps'] * 2 == new['steps']
    difference = blocks(before - after)
    assert difference['identity_rows']['maximum'] == 0
    result = dict(source=sha(Path(__file__)), field=FIELD, metric=METRIC,
                  old=a, new=b, actual_old_minus_new=difference,
                  scope='Two genuine original grids on one fixed input. The previous accepted matrix is reused; both physical matrices are independently rebuilt from their original material and decimal graph. Native solves and an infinite-grid conclusion are not replaced by this comparison.')
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2, allow_nan=False) + '\n')
    print(json.dumps(difference), flush=True)


if __name__ == '__main__':
    main()
