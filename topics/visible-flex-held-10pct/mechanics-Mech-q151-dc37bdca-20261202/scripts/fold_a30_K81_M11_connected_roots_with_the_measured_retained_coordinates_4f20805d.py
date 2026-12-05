"""Continue the 30-degree fixed-thickness pair in the coordinates saved by its work measurement."""
from pathlib import Path
import hashlib
import json
import subprocess
from unittest.mock import patch

import numpy as np

import fold_a30_K81_M11_connected_pair_from_actual_added_work_4f20805d as original

own, radial, branch, require = original.own, original.radial, original.branch, original.require


def document(base, spec):
    path = base / spec['path']
    if path.is_file():
        data = path.read_bytes()
    else:
        data = subprocess.check_output(['git', '-C', str(base), 'show', spec['ref'] + ':./' + spec['path']])
    require(len(data) == spec['bytes'] and hashlib.sha256(data).hexdigest() == spec['sha256'],
            'Changed source document: ' + spec['path'])
    return json.loads(data)


def recover_retained(a, report, old, new, kept, added):
    model, _, axes, lift, rebuilt, _, _ = old
    high, _, _, new_lift, full, _, _ = new
    source = report['source']
    require(len(kept) == 4656 and len(added) == 972 and full.shape == (5628,5620) and
            np.array_equal(np.sort(np.concatenate((kept,added))), np.arange(5628)) and
            radial.digest(kept) == source['retained_indices_sha256'] and
            radial.digest(full) == source['fixed_basis_sha256'] and radial.digest(new_lift) == source['lift_sha256'],
            'Different signed M11 physical coordinates')
    require(not np.any(full[added,:4648]), 'Measured M9 directions have components outside their embedding')
    retained = np.ascontiguousarray(full[kept,:4648])
    digest = radial.digest(retained)
    current_digest = radial.digest(rebuilt)
    for tag in ('G3','G5'):
        for role in ('well','saddle'):
            require(report['measurements'][tag][role]['source']['D'] == digest,
                    'Retained coordinate block differs from its actual endpoint work')
    require(radial.digest(model._reference) == source['natural_reference']['old_sha256'] and
            radial.digest(high._reference) == source['natural_reference']['new_sha256'] and
            np.all(np.isfinite(retained)) and np.all(np.isfinite(lift)),
            'Different natural metric or nonfinite allowed coordinates')
    # native_border already compares the retained natural matrix to the complete old matrix.
    rows = np.vstack((model.gauge,axes))
    target = np.vstack((np.zeros((6,2)),np.eye(2)))
    scale = np.linalg.norm(rows,axis=1)
    require(rows.shape == (8,4656) and np.all(scale > 0), 'Invalid original control rows')
    rank = int(np.linalg.matrix_rank(rows / scale[:,None]))
    residual = float(np.max(abs(rows @ retained)))
    lift_residual = float(np.max(abs(rows @ lift - target)))
    audit = dict(K=81, angle_deg=30, reference_h_mm=.05, material_h_mm=.00365,
                 measured_M11_D=radial.digest(full), measured_M11_L=radial.digest(new_lift),
                 recomputed_M9_D=current_digest, measured_M9_D=digest, retained_M9_shape=list(retained.shape),
                 recomputed_M9_lift=radial.digest(lift), recomputed_M9_lift_used_for_original_row_witness=True,
                 natural_M11=source['natural_reference']['new_sha256'], natural_M9=source['natural_reference']['old_sha256'],
                 current_full_whitening_inf=float(a.reference_whitening_error), rank=rank,
                 current_retained_row_max=residual, current_lift_constraint_max=lift_residual,
                 extra_rows_exact_zero=True, retained_natural_matrix_exact=True)
    radial.save(a.out/'actual_retained_M9_coordinates_in_the_M11_frame.json',audit)
    require(rank == 8 and residual < 1.e-8 and lift_residual < 1.e-8 and
            a.reference_whitening_error < 1.e-5, 'Measured coordinates fail the current physical constraints')
    return (*old[:4], retained, *old[5:])


def run(a,p,tmp):
    prior = own.original.checked(a,p['original_registration'])
    for key, value in prior.items():
        if key == 'operators':
            require(all(p['operators'].get(n) == v for n,v in value.items()),'Changed previous operators')
        else:
            require(p.get(key) == value, 'Changed previous physics registration: ' + key)
    docs = {key:document(a.base,spec) for key,spec in p['stopped_source'].items()}
    require(docs['failure'] == dict(status='failed',exception='ValueError',reason='Lost original allowed coordinates')
            and docs['identity']['request_sha256'] == p['original_registration'][1],
            'Different previous stop or numerical request')
    receipt = own.original.checked(a,p['added_work'])
    report = document(a.base,receipt['inputs']['sources']['report'])
    require(report['source']['natural_reference']['old_sha256'] == docs['material']['reference_sha256'] and
            docs['material']['natural_h_mm'] == .05 and report['source']['old_fixed_rank'] == 4648 and
            report['source']['new_fixed_rank'] == 5620, 'Different registered physical space')
    prior_test = '    require(len(add)==972 and np.array_equal(new[4][keep,:4648],old[4])'
    frames = own.adapter.translated(own.frames,[(prior_test,
        '    old = stored_retained(a, old, new, keep, add)\n' + prior_test)],
        stored_retained=lambda args,old,new,keep,add: recover_retained(args,report,old,new,keep,add))
    with patch.object(own,'frames',frames):
        return branch.bound(original.run,__file__=__file__)(a,p,tmp)


if __name__ == '__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
