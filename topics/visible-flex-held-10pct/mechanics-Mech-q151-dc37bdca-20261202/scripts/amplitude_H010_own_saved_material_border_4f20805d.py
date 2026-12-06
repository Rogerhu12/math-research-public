"""Reuse the measured H.1 native natural border without new source integrals."""
from io import BytesIO
import hashlib
import json
from zipfile import ZipFile

import numpy as np

import amplitude_H010_five_half_fields_shared_material_midpoints_4f20805d as owner
import amplitude_H020_fixed30_preserved_curve_fields_4f20805d as inputs

shared, require = owner.shared, owner.require


def original_border(a, p, tmp, rules, chart):
    spec = p['own_completed_natural_border']
    manifest = inputs.document(a, spec['manifest'])
    identity = inputs.document(a, spec['identity'])
    require(p['h_mm'] == identity['h_mm'] == .1 and
            manifest['run_id'] == str(spec['archive']['run_id']) and
            manifest['source_sha'] == spec['archive']['source_commit'] and
            manifest['script_sha256'] == p['operators']['scripts/amplitude_H010_five_half_fields_shared_material_midpoints_4f20805d.py'] and
            manifest['solver_step'] == 'success' and manifest['source_recovery'] == 'success' and
            identity['single_natural_reference']['old_matrix_sha256'] == p['accepted_joint_matrix_sha256'] and
            identity['degrees'] == p['degrees'] == [0,30,45,60,90] and
            all(identity['field_and_midpoint_chart'][k] == chart[k] for k in
                ('original_coordinate_indices','joint_rows_sha256','raw_extra_rows_sha256',
                 'canonical_centers_sha256','transformation_sha256','angular_values_deg')) and
            identity['source_rules'] == [r.meta for r in rules],
            'Different original H010 natural matrix, physical chart or source rules')
    for name, member in spec['members'].items():
        actual = manifest['outputs'][name]
        require(actual['sha256'] == member['sha256'] and actual['bytes'] == member['bytes'],
                'Changed original natural member '+name)
    archive = tmp/'original_H010_natural_border.zip'
    shared.received.source.archive_download(spec['archive'], archive)
    loaded = {}
    try:
        with ZipFile(archive) as z:
            require(len(z.namelist()) == len(set(z.namelist())), 'Duplicate H010 archive member')
            for name, member in spec['members'].items():
                raw = z.read(name)
                require(len(raw) == member['bytes'] and hashlib.sha256(raw).hexdigest() == member['sha256'],
                        'Changed exact H010 natural arrays '+name)
                with np.load(BytesIO(raw), allow_pickle=False) as saved:
                    loaded[name] = {k:saved[k].copy() for k in saved.files}
    finally:
        archive.unlink(missing_ok=True)
    border = loaded['measured_natural_border.npz']
    original = loaded['shared_sources/G3.npz']
    contract = identity['contract']
    require(str(border['contract']) == contract and
            str(border['original_square_sha256']) == p['accepted_joint_matrix_sha256'] and
            str(original['contract']) == shared.half.screen.signature([contract,rules[0].meta,True]) and
            int(original['done']) == 328,
            'Different completed H010 physical natural border')
    cross, block = border['cross'], border['self_block']
    source_block = original['self_block']
    require(cross.shape == (3009,36) and block.shape == (36,36) and
            original['cross'].shape == cross.shape and source_block.shape == block.shape and
            original['action'].shape == (3045,) and
            all(np.isfinite(x).all() for x in (cross,block,source_block,original['action'])) and
            np.array_equal(cross, original['cross']) and
            np.array_equal(block, .5*(source_block+source_block.T)),
            'Different original H010 cross or symmetrized self matrix')
    require(np.max(abs(source_block-source_block.T)) <= 1.e-8*max(1.,np.max(abs(source_block))),
            'Changed original natural bilinear form')
    test = np.sin(.39*np.arange(1,37))
    test /= np.linalg.norm(test)
    error = float(np.linalg.norm(np.r_[cross@test,block@test]-original['action'])/
                  max(1.,np.linalg.norm(original['action'])))
    require(error <= 2.e-8, 'The saved natural action does not match its own original blocks')
    receipt = dict(original_contract=contract, source=spec, old_matrix_sha256=p['accepted_joint_matrix_sha256'],
                   action_replay_relative=error, original_cross_sha256=shared.radial.digest(cross),
                   original_self_sha256=shared.radial.digest(block), new_material_integrals=0)
    shared.radial.save(a.out/'reused_H010_natural_border.json',receipt)
    return dict(cross=cross,self_block=block,provenance=receipt)
