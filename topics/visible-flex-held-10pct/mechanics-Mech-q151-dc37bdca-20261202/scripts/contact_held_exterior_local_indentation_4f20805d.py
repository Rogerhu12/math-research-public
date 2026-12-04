"""Read local chord sags and annular quadratic depths on an actual held shell exterior."""
import numpy as np


def _angle_difference(value, origin):
    return (value - origin + np.pi) % (2 * np.pi) - np.pi


def _diagonal_skin(shell, x, sigma, angle):
    from contact_waist_4f20805d import skin
    from q151_ritz import L

    sigma, angle = np.asarray(sigma), np.asarray(angle)
    if np.any(abs(sigma) > L):
        raise ValueError('Some local samples leave the shoulder chart')
    natural = np.empty((len(sigma), 3))
    current = np.empty_like(natural)
    for side in (1, -1):
        rows = np.flatnonzero(np.where(sigma < 0, -1, 1) == side)
        for first in range(0, len(rows), 8):
            idx = rows[first:first + 8]
            field = shell.sample('shoulder', abs(sigma[idx]), angle[idx] % (2 * np.pi), side)
            diag = np.arange(len(idx))
            natural[idx] = skin(field.grid.y0, -side, shell.h)[0][diag, diag]
            current[idx] = skin(field.jets(x), -side, shell.h)[0][diag, diag]
    return natural, current


def _read_pad(shell, x, finger, active, centers, radius, rotation):
    from contact_waist_4f20805d import skin
    from q151_ritz import L

    if not active:
        return {'available': False, 'reason': 'No positive-area node has positive penetration'}
    if any(row[0] != 'shoulder' for row in active):
        return {'available': False, 'reason': 'This pad also contacts the cap chart'}
    coordinates = np.asarray([row[1:] for row in active], float)
    peak = finger['peak_material']
    if peak['chart'] != 'shoulder':
        return {'available': False, 'reason': 'The recorded pressure peak lies outside the shoulder chart'}
    side, q0, u0 = int(peak['side']), float(peak['q']), float(peak['u'])
    sigma0 = side * q0
    center_field = shell.sample('shoulder', [q0], [u0], side)
    ref = center_field.grid.y0
    cur = center_field.jets(x)
    rpos, rn, _, _ = skin(ref, -side, shell.h)
    xpos, xn, _, _ = skin(cur, -side, shell.h)
    rpos, xpos = rpos[0, 0], xpos[0, 0]
    rn, xn = -side * rn[0, 0], -side * xn[0, 0]
    tangent = np.array([side * ref[1, 0, 0], ref[2, 0, 0]])
    metric = tangent @ tangent.T
    root = np.linalg.cholesky(metric)
    dz = np.column_stack((coordinates[:, 0] - sigma0, _angle_difference(coordinates[:, 1], u0)))
    R = float(np.max(np.linalg.norm(dz @ root, axis=1)))
    if R <= 0:
        return {'available': False, 'reason': 'Contact sampling gives no positive in-plane extent'}
    overlap = coordinates[:, 2]
    center_error = np.linalg.norm(xpos - np.asarray(finger['current_skin_body_mm']))
    peak_gap_error = abs(float(overlap.max()) - finger['peak_overlap_mm'])
    if center_error > 1.e-6 or peak_gap_error > 1.e-8:
        raise ValueError('The local sample and the production pressure-peak record disagree')
    geom = {'available': True, 'pressure_peak': peak, 'peak_penalty_overlap_mm': float(overlap.max()),
            'contact_area_mm2': finger['active_area_mm2'], 'positive_weight_active_samples': len(active),
            'max_active_distance_in_reference_tangent_mm': R, 'reference_metric': metric.tolist(),
            'independent_center_skin_difference_mm': float(center_error), 'measurements': {}}
    scales = (1.25, 1.50, 1.75, 2.00)
    alpha = 2 * np.pi * np.arange(64) / 64
    unit = np.column_stack((np.cos(alpha), np.sin(alpha)))
    displacement = (np.asarray(scales)[:, None, None] * R * unit[None]).reshape(-1, 2)
    dqdu = np.linalg.solve(root.T, displacement.T).T
    sigmas = sigma0 + dqdu[:, 0]
    if np.any(abs(sigmas) > L) or np.any(abs(dqdu[:, 1]) >= np.pi):
        geom.update(available=False, reason='The proposed ring leaves the local shoulder parameterization')
        return geom
    r, z = _diagonal_skin(shell, x, sigmas, u0 + dqdu[:, 1])
    rheight = ((r - rpos) @ rn).reshape(4, 64)
    zheight = ((z - xpos) @ xn).reshape(4, 64)
    lab = z @ rotation.T
    gaps = np.linalg.norm(lab[:, None] - centers[None], axis=2) - radius
    gaps = gaps.reshape(4, 64, 2)
    for count in (32, 64):
        take = np.arange(0, 64, 64 // count)
        chords, fits = [], []
        for j in (0, 2):
            dims = {}
            for axis, offset in [('meridional', 0), ('orthogonal', count // 4)]:
                p, m = take[offset], take[offset + count // 2]
                h0 = float((rheight[j, p] + rheight[j, m]) / 2)
                h1 = float((zheight[j, p] + zheight[j, m]) / 2)
                dims[axis] = {'natural_sag_mm': h0, 'current_sag_mm': h1, 'increase_mm': h1 - h0,
                              'two_endpoints_clear_of_both_fingers': bool(np.all(gaps[j, [p, m]] > 0))}
            chords.append({'radius_mm': scales[j] * R, 'axis_sags': dims})
            points = np.vstack([scales[l] * unit[take] for l in (j, j+1)])
            a, b = points.T
            design = np.column_stack((np.ones_like(a), a, b, a*a, a*b, b*b))
            heights = np.column_stack((rheight[j:j+2, take].ravel(), zheight[j:j+2, take].ravel()))
            coeff, _, rank, _ = np.linalg.lstsq(design, heights, rcond=None)
            gmin = np.min(gaps[j:j+2, take], axis=(0, 1))
            fits.append({'radii_mm': [scales[j] * R, scales[j+1] * R], 'fit_rank': int(rank),
                         'minimum_clearance_to_each_finger_mm': gmin.tolist(),
                         'all_sampled_ring_points_clear_of_both_fingers': bool(np.all(gmin > 0)),
                         'natural_intercept_mm': float(coeff[0, 0]), 'current_intercept_mm': float(coeff[0, 1]),
                         'increase_mm': float(coeff[0, 1] - coeff[0, 0])})
        geom['measurements'][str(count)] = {'two_orthogonal_chord_sags': chords, 'annular_quadratic_fits': fits}
    return geom


def read_indentation(contact, x, theta, travel, penalty, stats):
    from contact_F15_30deg_fine_4f20805d import raw
    from contact_loaded_tangent_4f20805d import visit
    from contact_waist_4f20805d import rotate_z, SIGNS

    active = [[], []]
    def collect(band, r, u, factor, take, finger, p, q, n, jac, off, s, dist, overlap, kw, axis, close):
        for i in np.flatnonzero((overlap > 0) & (kw > 0)):
            row, col = r[take[i]], u[take[i]]
            chart = 'shoulder' if band.dq[row] < 0 else 'cap'
            active[finger].append((chart, band.side[row] * band.q[row], band.u[col], overlap[i]))
    _, examined = visit(contact, x, theta, travel, penalty, 0., collect)
    centers = contact.rest_centers.copy()
    centers[:, 1] += SIGNS * travel
    rotation = rotate_z(np.eye(3), theta).T
    pads = [_read_pad(contact.shell, x, f, pts, centers, contact.radius, rotation)
            for f, pts in zip(stats['fingers'], active)]
    return {'schema': 'q151-held-exterior-local-chord-and-annulus-v1', 'x_sha256': raw(x),
            'finger_travel_sha256': raw(travel), 'finger_travel_mm': travel.tolist(),
            'theta_rad': float(theta), 'sphere_centers_world_mm': centers.tolist(),
            'field': 'exterior at half thickness, evaluated at the same material coordinates in both configurations',
            'definition': 'Positive sag means the contact center is recessed relative to the opposite vertices on a specified circle. Heights use the local outward normal in each configuration. The tangent plane and material ring labels are fixed by the natural midsurface at the measured pressure peak. The radius scale is the farthest positive-weight active node in that reference tangent metric.',
            'quadratic_depth': 'Intercept of a quadratic fitted to two rings relative to the actual center on its own normal. Two ring pairs show the dependence on radius. Sampled clearances are measured against both current spheres.',
            'active_search': examined, 'fingers': pads, 'new_equilibria': 0}
