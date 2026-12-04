"""Extend an accepted local Ritz frame while retaining its shell and compact columns exactly."""
import numpy as np
from scipy.linalg import qr


def extend_local_frame(old_local, old_coupling, larger_local, larger_coupling, native_report):
    """Use an orthogonal complement of the embedded old local chart inside the full chart.

    The coupled allowed-coordinate chart represents physical coefficients by
    [[W0, -W0 @ coupling], [0, local]]. Its first old_count compact functions
    are supplied in their original physical order by the caller.
    """
    n_old = old_local.shape[0]
    n_new = larger_local.shape[0]
    if (old_local.shape != (n_old, n_old) or larger_local.shape != (n_new, n_new)
            or larger_coupling.shape != (old_coupling.shape[0], n_new)
            or old_coupling.shape[1] != n_old or n_new <= n_old):
        raise ValueError('The parent and enriched chart shapes are incompatible')
    physical_old = np.zeros((n_new, n_old))
    physical_old[:n_old] = old_local
    inside = np.linalg.solve(larger_local, physical_old)
    q, r, piv = qr(inside, mode='full', pivoting=True)
    diag = abs(np.diag(r[:n_old]))
    if not np.isfinite(diag).all() or diag.min() <= np.finfo(float).eps * n_new * diag.max():
        raise ValueError('The enlarged normalized local chart does not retain all parent columns')
    appended = q[:, n_old:]
    local = np.column_stack((physical_old, larger_local @ appended))
    coupling = np.column_stack((old_coupling, larger_coupling @ appended))
    if not np.array_equal(local[:, :n_old], physical_old) or not np.array_equal(coupling[:, :n_old], old_coupling):
        raise ValueError('The parent physical columns changed')
    rec = dict(old_local_count=n_old, enlarged_local_count=n_new, appended_count=n_new-n_old,
               embedded_parent_local_bytes_equal=True, embedded_parent_coupling_bytes_equal=True,
               parent_inside_full_chart_relative=float(np.linalg.norm(larger_local @ inside - physical_old) /
                                                       np.linalg.norm(physical_old)),
               transformed_old_local_against_new_max_abs=float(np.max(abs(inside.T @ appended))),
               new_coordinate_orthogonality_max_abs=float(np.max(abs(appended.T @ appended-np.eye(n_new-n_old)))),
               parent_old_block_change_in_full_chart_inf=float(np.max(abs(larger_coupling @ inside-old_coupling))),
               full_chart_native_metric_resolved=bool(native_report['joint_native_metric_resolved']),
               metric_scope=native_report['reference'])
    if max(rec['parent_inside_full_chart_relative'], rec['transformed_old_local_against_new_max_abs'],
           rec['new_coordinate_orthogonality_max_abs']) > 1.e-7:
        raise ValueError('The parent representation or its coordinate complement is numerically unresolved')
    return local, coupling, rec

def add_half_radius_patches(parent):
    """Keep the two archived patches, their material centers, and the original order."""
    if parent.size != 36 or len(parent.patches) != 2:
        raise ValueError('Expected one six-function Cartesian patch on each finger')
    smaller = []
    for p in parent.patches:
        entry = p.copy()
        for key in ('radius_mm', 'radius_to_equivalent_active_disk', 'sigma_bound'):
            entry[key] = 0.5 * p[key]
        smaller.append(entry)
    result = type(parent)(parent.patches + smaller)
    if result.size != 72 or result.patches[:2] != parent.patches:
        raise ValueError('The first 36 physical compact fields must remain unchanged')
    error = []
    for p in parent.patches:
        sigma = p['sigma0'] + p['sigma_bound'] * np.asarray([-1.2, -.61, -.19, 0., .24, .73, 1.1])
        angular_radius = p['radius_mm'] / np.sqrt(p['g_u_u'])
        angle = p['u0'] + angular_radius * np.asarray([0., .3, -.2, 0., .35, -.12, .1])
        for side in (-1, 1):
            select = (sigma * side >= 0)
            if not np.any(select):
                continue
            q, u = abs(sigma[select]), angle[select]
            before = parent.cartesian_columns('shoulder', q, u, side)
            after = result.cartesian_columns('shoulder', q, u, side)[..., :36]
            error.append(float(np.max(abs(before-after))))
    if not error or max(error) != 0:
        raise ValueError('The original raw six jets changed on the nested map')
    return result, {'parent_column_count': 36, 'enlarged_column_count': 72,
                    'max_old_column_six_jet_difference_sampled': max(error),
                    'parent_radii_mm': [p['radius_mm'] for p in parent.patches],
                    'added_radii_mm': [p['radius_mm'] for p in smaller]}
