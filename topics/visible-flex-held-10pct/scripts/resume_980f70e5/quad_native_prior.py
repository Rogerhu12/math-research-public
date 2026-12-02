"""Authenticate a published binary128 native center as a Newton predictor for a new field."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from native_grassmann import original_system


def sha(path):
    with path.open('rb') as fp:
        return hashlib.file_digest(fp, 'sha256').hexdigest()


def load(path):
    return json.loads(path.read_bytes())


def verify_quad_prior(view, expected_sha):
    summary = view / 'result.json'
    assert sha(summary) == expected_sha, 'The prior view must match its archived result SHA256'
    status = load(summary)
    artifacts = {'root/verified-state.npz':'root', 'root/node-tangents.npz':'tangents', 'root/return.json':'quad_return',
                 'final-wire/004.input':'input', 'final-wire/004.output':'output', 'final-wire/004.output.parallel.json':'FJ_receipt',
                 'native/binding.json':'binding', 'native/native/native-manifest.json':'source_native', 'native/batch':'binary',
                 'independent-cut/boundary.npz':'cut', 'jets/boundary.npz':'cut', 'outer/outer-dn.npz':'outer',
                 'outer/outer-dn.json':'outer_report'}
    files = {name:sha(view / name) for name in artifacts}
    assert all(files[name] == status[key] for name, key in artifacts.items())
    quad = load(view / 'root/return.json')
    assert quad['verified'] and quad['mantissa_precision_bits'] == 113 and quad['original_root_unchanged_nodal_states']
    assert (quad['stages'], quad['modes']) == (1152, 32)
    pairs = {'native_binding':'binding', 'final_original_input':'input', 'final_original_output':'output', 'field':'field',
             'metric':'metric', 'root':'root', 'all_node_tangents':'tangents', 'source_root':'original_state_bundle',
             'source':'quad_source', 'original_blocks':'original_blocks'}
    assert all(quad[key] == status[parent] for key, parent in pairs.items())
    assert float(quad['linear_backward_error']) < 1e-11 and float(quad['rounded_linear_backward_error']) < 1e-11
    coarse = (view / 'native').resolve().parent / 'root/verified-state.npz'
    assert sha(coarse) == status['original_state_bundle']
    with np.load(coarse) as original, np.load(view / 'root/verified-state.npz') as corrected:
        assert np.array_equal(original['states'], corrected['states'])
    files['original_state_bundle'] = status['original_state_bundle']
    assert quad['graph_decimal'] == sha(view / 'root/graph-decimal.txt')
    assert quad['native_graph'] == sha(view / 'native/graph.json')
    meta = view / 'native/native-fields/static-metadata.json.gz'
    assert quad['reference_stage_metadata'] == sha(meta)
    native = load(view / 'native/binding.json')
    assert native['annulus_sha256'] == status['field'] and native['annulus_geometry'] == status['metric']
    assert native['accepted_geometry'] == status['geometry']
    history = load(view / 'root/history.json')[-1]
    blocks = status['original_blocks']
    assert history['fresh_jacobian'] and history['blocks'] == blocks and max(blocks.values()) == history['norm'] < 1e-9
    assert min(history['A'], history['D']) > 0 and history['output_sha256'] == status['output']
    assert history['input_fingerprint'] == quad['original_fingerprint']
    full = load(view / 'final-wire/004.output.parallel.json')
    assert full['success'] and full['with_jacobian'] and full['all_original_stage_payloads_verified']
    assert (full['stages'], full['modes']) == (1152, 32) and full['native_cli']['sha256'] == status['binary']
    assert full['original_input']['sha256'] == status['input'] and full['complete_output']['sha256'] == status['output']
    jets, cut = [load(view / name / 'return.json') for name in ('jets', 'independent-cut')]
    for part in (jets, cut):
        assert part['verified'] and part['J_shape'] == [98, 32] and part['root_blocks'] == blocks
        assert (part['saved_root'], part['field'], part['metric'], part['boundary_sha256']) == (status['root'], status['field'], status['metric'], status['cut'])
        assert (part['min_A'], part['min_D']) == (history['A'], history['D'])
    assert cut['verified_nonlinear_deep'] and cut['bound_native_J'] == sha(view / 'jets/jets.json')
    assert cut['source_input'] == sha(view / 'jets/state.json') and cut['verified_source'] == sha(view / 'native/native/scripts/q151-verified-cut.mjs')
    gate = status['reentry']
    assert gate['accepted'] and gate['min_domain'] > 0
    assert max(gate['residual'], gate['physical_inner_slope'], gate['physical_inner_second']) < 3e-9
    assert (gate['field'], gate['geometry'], gate['cut'], gate['binding']) == (status['field'], status['metric'], status['cut'], status['binding'])
    outer = load(view / 'outer/outer-dn.json')
    assert outer['verified_nonlinear_deep'] and outer['J_shape'] == [98, 32] and outer['packet'] == status['outer']
    assert (outer['source_field'], outer['metric'], outer['endpoint_source']) == (status['field'], status['metric'], status['cut'])
    assert outer['root_original_determinant_max'] == status['original_outer_rows'] < 3e-9 and outer['relative_backward_error'] == status['exterior_backward'] < 1e-11
    # Authenticate the full archived input independently of its self-description. Stage records
    # cover states 1..1152; the root's independently bound cut heights constrain node 0.
    init = load(view / 'native/initial-export.json')
    assert init['binding'] == status['binding'] and (init['field'], init['metric']) == (status['field'], status['metric'])
    assert init['authenticated_original_first_input'] == sha(view / 'native/native-fields/0001-jac-input.bin')
    tpl = view / 'native/native-fields/static-template.bin'
    assert sha(tpl) == init['original_static']['native-fields/static-template.bin'] and sha(meta) == init['original_static']['native-fields/static-metadata.json.gz']
    with (
        np.load(view / 'root/verified-state.npz') as root,
        np.load(view / 'root/node-tangents.npz') as tangents,
        np.load(view / 'independent-cut/boundary.npz') as boundary,
    ):
        Y = root['states']
        G = root['graph']
        T = tangents['state_tangent']
        r = float(tangents['computational_radius'])
        assert Y.shape == (1153, 64) and G.shape == (32, 32) and T.shape == (1153, 64, 32) and np.isfinite(Y).all() and np.isfinite(T).all()
        assert np.max(np.abs(T[0, :32]-np.eye(32))) < 1e-11 and np.array_equal(T[0, 32:], G)
        assert float(root['linear_backward_error']) < 1e-11 and tangents['input_fingerprint'].item() == history['input_fingerprint']
        assert tangents['columns'].item() == 'cut_height_divided_by_working_radius_fourth_power' and r > 0
        height = np.asarray(native['computational_H'])
        normalized = height / r**4
        assert np.array_equal(root['physical_computational_H'], normalized*r**4)
        assert np.array_equal(Y[0, :32], normalized) and np.array_equal(boundary['U'], native['normalized_U'])
        assert boundary['geometry'].item() == status['metric'] and boundary['source_field'].item() == status['field']
    # The original reader decodes every signed stage in the output, matches its initial
    # state to the input wire, and recomputes the shooting, cut and far residuals.
    decoded = original_system(view / 'native', view / 'root', view / 'final-wire/004.output', view / 'native')[-1]
    assert decoded['original_blocks'] == blocks and decoded['original_fingerprint'] == quad['original_fingerprint']
    assert decoded['source_root'] == status['root'] and decoded['final_original_output'] == status['output']
    for name in ('root/history.json', 'native/ready.json', 'native/runtime.json', 'native/initial-export.json', 'jets/return.json', 'independent-cut/return.json'):
        files[name]=sha(view / name)
    files['result.json']=expected_sha
    return status, files


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--view', type=Path, required=True)
    p.add_argument('--sha256', required=True)
    a = p.parse_args()
    status, files = verify_quad_prior(a.view, a.sha256)
    print('Authenticated binary128 prior', status['field'], status['root'], status['cut'], len(files))
