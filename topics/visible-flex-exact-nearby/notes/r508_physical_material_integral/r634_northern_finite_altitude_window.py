"""True northern rim height window against a rotating disk through z=1.834.

Read the same physical files as r634_physical_outer_skirts.py. The variable
h is the axial height of the retained circle at z=1.834, less the true rim
height at angle zero, divided by the true turning radius.
"""
from pathlib import Path
import json
import sys
import numpy as np
from r634_physical_outer_skirts import (
    Ball, load_data, rotation, project, dot3, cross3, low, high,
)


def outer_window(n, row):
    left, right, w, u, q, p, coordinates, jac = row
    frame_center, errors, end_frame, end_error = rotation([q/jac, -p/jac, u/jac], n)
    frame_error = .00001626 + 2e-7
    v0 = [Ball(v, frame_error) for v in [0., 1., 0.]]
    vl = [Ball(v, end_error + frame_error) for v in end_frame[:, 1]]
    axis = [v * Ball(2/np.sqrt(3), 2e-13) for v in cross3(v0, vl)]
    frame = [[Ball(frame_center[:, i,j], errors + frame_error) for j in range(3)]
             for i in range(3)]
    position = project(frame, [val + Ball(0., .00004430) for val in coordinates])
    outward = [-frame[i][2] for i in range(3)]
    m = -dot3(outward, axis)
    assert np.min(low(m)) > .16
    height = dot3(axis, position)
    k = (height - height.at(0))/w
    yh = [(position[i] - height*axis[i])/w for i in range(3)]
    nh = [outward[i] + m*axis[i] for i in range(3)]
    nhnorm = (1 - m*m).sqrt()
    support = dot3(nh, yh)
    bupper = np.sqrt(np.maximum(high(dot3(yh,yh)), 0.)) + 2e-12
    assert np.max(bupper) < 1.20

    # Actual physical angle in the same balanced cells, with no inverse-trig
    # rounding. This is the exact auxiliary planar rotation in physical theta.
    zero = 0*jac
    planar, planar_err, _, _ = rotation([zero, zero, jac.recip()], n)
    co = Ball(planar[:,0,0], planar_err)
    si = Ball(planar[:,1,0], planar_err)
    er0 = cross3(v0, axis)
    er = [co*er0[i] + si*v0[i] for i in range(3)]
    radius = Ball.endpoints(1.0782-1e-12, 1.07914+1e-12)
    gap = [yh[i]-radius*er[i] for i in range(3)]
    dq = dot3(gap,gap)
    distance_hi = np.sqrt(np.maximum(high(dq), 0.)) + 2e-12
    distance_lo = np.maximum(0., np.sqrt(np.maximum(low(dq), 0.))-2e-12)

    # Forward true planes against all donor points: the endpoint is the
    # lowest axial position, and w_m is the largest horizontal radius.
    support_hi = high(k + (Ball(1.07914, 1e-12)*nhnorm-support)/m)
    # Conversely the root is below the maximum plane if h>max k, and its
    # projection lies inside that equatorial disk by the Fourier certificate.
    # On the outgoing portion use u_o>=-.01980 and axial rise<=.00324 w_t.
    reverse_hi = (low(k) + .99980*(1.0782-bupper)/.01980 - .00324 - 2e-10)
    llo, lhi = .24513-1e-12, .24554+1e-12
    inside = llo**2-distance_hi**2-2e-12
    chord_inner = np.maximum(np.sqrt(np.maximum(inside, 0.))-2e-12, 0.)
    chord_outer = np.sqrt(np.maximum(lhi**2-distance_lo**2+2e-12, 0.))+2e-12

    # Necessary forward test from the outer circle at maximum circumference,
    # whose height is at most .00324 w_t above the retained edge.
    support_necessary = low(k + (Ball(1.0782,1e-12)*nhnorm-support)/m) - .00324
    bounds = {
        'sufficientLower': max(np.max(support_hi), np.max(high(k)),
                               np.max(high(k)-chord_inner)+2e-12),
        'sufficientUpper': min(np.min(reverse_hi), np.min(low(k)+chord_inner)-2e-12),
        'necessaryLower': max(np.max(support_necessary),
                              np.max(low(k)-chord_outer)-2e-12),
        'necessaryUpper': np.min(high(k)+chord_outer)+2e-12,
        'worstSameAngleHorizontalUpper': np.max(distance_hi),
        'worstSameAngleHorizontalLower': np.max(distance_lo),
        'allHorizontalFitLowerL': bool(np.all(inside>0.)),
        'sufficientTruePlaneOnly': np.max(support_hi),
        'necessaryTruePlaneOnly': np.max(support_necessary),
        'sufficientChordUpperOnly': np.min(low(k)+chord_inner)-2e-12,
        'necessaryChordUpperOnly': np.min(high(k)+chord_outer)+2e-12,
    }
    bounds['limitingTruePlaneCell'] = int(np.argmax(support_hi))
    bounds['limitingChordCell'] = int(np.argmin(low(k)+chord_inner))
    bounds['turnWLower'] = float(np.min(low(w)))
    bounds['turnWUpper'] = float(np.max(high(w)))
    print('north finite altitude', left, right, json.dumps(bounds, sort_keys=True), flush=True)
    return bounds


if __name__ == '__main__':
    n = 16384
    rows = [r for r in load_data(Path(sys.argv[1]), Path(sys.argv[2]), n) if r[0]>5.4]
    rows.sort(key=lambda r:r[0])
    assert rows and rows[0][0] <= 6.23092033107525 and rows[-1][1] >= 6.23092033108071
    assert all(a[1]>=b[0] for a,b in zip(rows,rows[1:]))
    data = [outer_window(n, r) for r in rows]
    print('north window all sufficient',
          max(x['sufficientLower'] for x in data), min(x['sufficientUpper'] for x in data),
          all(x['allHorizontalFitLowerL'] for x in data), flush=True)
    # The true root is in one of the time cells. Necessary intervals
    # for different possible time cells are combined by their hull.
    print('north window necessary hull',
          min(x['necessaryLower'] for x in data), max(x['necessaryUpper'] for x in data),
          flush=True)