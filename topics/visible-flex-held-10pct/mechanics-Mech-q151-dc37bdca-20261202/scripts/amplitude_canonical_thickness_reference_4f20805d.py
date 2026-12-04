"""Reweight an accepted full natural Koiter space for a different wall thickness.

No physical source integral is repeated. The old complete whitening map is only
a full-rank coordinate frame. The target thickness has its own actual natural
matrix, its own Cholesky factor, and the existing physical whitening/gauge gates.
"""
import json
from pathlib import Path
from types import MethodType

import numpy as np
from scipy.linalg import cholesky, eigvalsh, solve_triangular

import amplitude_actual_canonical_F5_first_point_4f20805d as first

radial, nested, sweeps = first.radial, first.nested, first.sweeps
require = first.require


def reference(a, shell, membrane, bending, base_W, base_receipt, label, contract):
    require(shell.h > 0 and membrane.shape == bending.shape == (shell.size, shell.size),
            'Different target natural components')
    base = base_receipt['assessment']
    require(base['identified'] and base['all_natural_eigenvalues_positive'] and
            not base['eigenvalues_clipped'] and base_W.shape == (shell.size, shell.size-6) and
            radial.digest(base_W) == base['actual_whitening_sha256'] and
            base['maximum_entry_whitening_error'] < base['whitening_error_gate'] == 1.e-5 and
            base['whitened_rigid_gauge_inf'] < base['rigid_gauge_gate'] == 1.e-8,
            'The source reference does not span the accepted six-gauge quotient')
    H = shell.h * membrane + shell.h**3 * bending
    identity = dict(task=contract, label=label, h_mm=shell.h, dimension=shell.size,
        operator_sha256=radial.sha(Path(__file__)), H_sha256=radial.digest(H),
        gauge_sha256=radial.digest(shell.gauge),
        source_reference_contract=base_receipt['contract'],
        source_reference_identity=base_receipt['identity'],
        source_whitening_sha256=radial.digest(base_W))
    signature = nested.signature(identity)
    folder = a.out / 'thickness_reference_cache' / label
    folder.mkdir(parents=True, exist_ok=True)
    document, numeric = folder / 'reference.json', folder / 'whitening.npz'
    if document.exists():
        receipt = json.loads(document.read_bytes())
        require(receipt['contract'] == signature and receipt['identity'] == identity,
                'A resumed target reference has different physical components')
        record = receipt['assessment']
        if not record['identified']:
            return None, receipt
        require(radial.sha(numeric) == receipt['npz_sha256'], 'Changed target whitening archive')
        with np.load(numeric, allow_pickle=False) as data:
            require(data.files == ['W'], 'Unexpected target whitening archive')
            W = data['W'].copy()
        require(np.isfinite(W).all() and W.shape == base_W.shape and
                radial.digest(W) == record['actual_whitening_sha256'] and
                record['complete_natural_reference_sha256'] == identity['H_sha256'] and
                record['all_natural_eigenvalues_positive'] and not record['eigenvalues_clipped'] and
                record['maximum_entry_whitening_error'] < record['whitening_error_gate'] == 1.e-5 and
                record['whitened_rigid_gauge_inf'] < record['rigid_gauge_gate'] == 1.e-8 and
                record['actual_whitened_natural_eigenvalue_range'][0] > 0,
                'The saved target whitening did not pass the existing gates')
    else:
        reduced = base_W.T @ H @ base_W
        reduced = (reduced + reduced.T) * .5
        values = eigvalsh(reduced, check_finite=True)
        record = dict(h_mm=shell.h, identified=False, rigid_gauge_rank=6,
            allowed_dimension=shell.size-6, complete_natural_reference_sha256=radial.digest(H),
            natural_eigenvalue_range_in_source_coordinates=[float(values[0]), float(values[-1])],
            eigenvalues_sha256=radial.digest(values),
            all_natural_eigenvalues_positive=bool(values[0] > 0), eigenvalues_clipped=False,
            source_coordinates_cover_complete_allowed_space=True,
            new_physical_source_integrals=0, deformed_stability_assessed=False)
        W = None
        if values[0] > 0:
            L = cholesky(reduced, lower=True, check_finite=True)
            W = solve_triangular(L, base_W.T, lower=True, check_finite=True).T
            gram = W.T @ H @ W
            error = float(np.max(abs(gram - np.eye(shell.size-6))))
            gauge_error = float(np.max(abs(shell.gauge @ W)))
            checked = eigvalsh((gram + gram.T) * .5, check_finite=True)
            record.update(maximum_entry_whitening_error=error, whitening_error_gate=1.e-5,
                whitened_rigid_gauge_inf=gauge_error, rigid_gauge_gate=1.e-8,
                actual_whitened_natural_eigenvalue_range=[float(checked[0]), float(checked[-1])],
                actual_whitening_sha256=radial.digest(W),
                identified=bool(np.isfinite(error) and error < 1.e-5 and
                                gauge_error < 1.e-8 and checked[0] > 0))
        receipt = dict(contract=signature, identity=identity, assessment=record,
                       accepted_reference_factorizations_repeated=False)
        if W is not None and record['identified']:
            sweeps.write_npz(numeric, W=W)
            receipt['npz_sha256'] = radial.sha(numeric)
        radial.save(document, receipt)
        if not record['identified']:
            return None, receipt
    shell._reference, shell.whitening = H, W
    shell.whitening_min = shell.last_whitened_min = record['actual_whitened_natural_eigenvalue_range'][0]
    # material() copies object attributes, including methods bound to the old
    # object. Bind this method to the target object after installing its matrix.
    shell.whitener = MethodType(first.full.FixedMaterialPhaseGrid.whitener, shell)
    return W, receipt
