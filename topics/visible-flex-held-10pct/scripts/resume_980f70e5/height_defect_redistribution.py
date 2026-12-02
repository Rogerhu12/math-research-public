"""Exact comparisons for the outermost 144-circle height reconstruction of R179."""
import argparse
import hashlib
import json
import math
import sys
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

TAIL = Path(__file__).resolve().parents[1] / "resume_a1252693/tail"
sys.path.insert(0, str(TAIL))
from q151_core_hull import diff, fup, height_controls, span_bounds

CIRCLES = [
    "58168658437b3d7d884bffea074299afe56e4c2c059d79cc03b31c8a67c5c57e",
    "de296856c819b5def15ccb77333f38155fee622a5854fa829cf6caf553f37b8f",
]
ROOTS = [
    "e7efa2e6d4582509bfc4100f86134fee2df3aca34b89f627da9c5cbe22e40040",
    "912786257bd6ef3227aff021a0355b5baaede80f220dffde3207d20454ced1ee",
]
N, M, BLOCK = 1152, 32, 144


def read(folder, expected_circle, expected_root):
    def metadata(name):
        return json.loads((folder / name).read_text())

    report = metadata("continuous.json")
    circles = folder / "circles/computational-circles.npz"
    with circles.open("rb") as stream:
        assert hashlib.file_digest(stream, "sha256").hexdigest() == expected_circle
    assert report["scientific_inputs"]["circles"] == expected_circle
    assert report["source_state"] == expected_root
    with np.load(circles) as payload:
        assert payload["source_state"].item() == expected_root
        assert payload["field"].item() == report["field"]
        assert payload["metric"].item() == report["metric"]
        raw = payload["nodes"]
    assert raw.shape == (N+1, 3*M+4) and np.array_equal(raw[:, 0], np.arange(N+1))
    binding = metadata("portable-native/binding.json")
    assert binding["annulus_sha256"] == report["field"] and binding["annulus_geometry"] == report["metric"]
    h = Q(binding["h"])
    cuff = Q(metadata("canonical/terminal/circles.json")["next_radius"])
    scales = tuple(map(Q, report["registration_L_bounds"]))
    assert list(map(Q, report["rotational_through_bounds"])) == [h*cuff*x for x in scales]
    return raw, (report["field"], report["metric"], h, cuff, scales)


def distribute(radii, original, first):
    """Preserve slopes/accelerations throughout and both heights of the chosen outer block."""
    rows = [row[:] for row in original]
    widths = [b-a for a, b in zip(radii[first:-1], radii[first+1:], strict=True)]
    denominator = sum(d*d for d in widths)
    for k in range(M):
        increments = []
        for offset, d in enumerate(widths):
            i = first+offset
            left, right = original[i], original[i+1]
            increments.append(d*(left[M+k]+right[M+k])/2 +
                              d*d*(left[2*M+k]-right[2*M+k])/12)
        discrepancy = original[-1][k] - original[first][k] - sum(increments)
        for offset, (d, integral) in enumerate(zip(widths, increments, strict=True)):
            i = first+offset
            rows[i+1][k] = rows[i][k]+integral+discrepancy*d*d/denominator
        assert rows[-1][k] == original[-1][k]
    assert original[first] == rows[first] and original[-1] == rows[-1]
    assert all(a[M:] == b[M:] for a, b in zip(original, rows, strict=True))
    return rows


def physical_row(row, h):
    return ([h*x for x in row[:M]], row[M:2*M], [x/h for x in row[2*M:3*M]], row[-2], row[-1]/h)


def bezier(controls, t):
    while len(controls)>1:
        controls = [(1-t)*x+t*y for x, y in zip(controls[:-1], controls[1:], strict=True)]
    return controls[0]


def radial_value(lo, hi, yl, yr, t):
    """Signed radial Hessian at material angle zero, including the mean and every cosine."""
    d = hi-lo
    al, ar = yl[-2], yr[-2]
    mean = [al, al+d*yl[-1]/3, ar-d*yr[-1]/3, ar]
    result = bezier(diff(mean,d),t)
    for k in range(M):
        base = height_controls(lo,hi,yl[k],yr[k],yl[M+k],yr[M+k],yl[2*M+k],yr[2*M+k])
        result += bezier(diff(diff(base,d),d),t)
    return result


def correction_bounds(radii, original, modified, h, scale_lower):
    """Full physical polar gradient/Hessian of the change at one level, in the plane frame."""
    shifts = [[b-a for a,b in zip(old[:M],new[:M],strict=True)]
              for old,new in zip(original,modified,strict=True)]
    maxima = [Q(0)]*3
    for i,(lo,hi) in enumerate(zip(radii[:-1],radii[1:],strict=True)):
        d = hi-lo
        hess_rr = hess_rt = hess_tt = grad_r = grad_t = height = Q(0)
        for k,(a,b) in enumerate(zip(shifts[i],shifts[i+1],strict=True),1):
            m = 2*k
            amplitude = max(abs(a),abs(b))
            slope = Q(15,8)*abs(b-a)/d
            height += amplitude
            grad_r += slope
            grad_t += m*amplitude/lo
            hess_rr += 6*abs(b-a)/d**2
            hess_rt += m*(slope/lo+amplitude/lo**2)
            hess_tt += slope/lo+m*m*amplitude/lo**2
        bounds = (height/lo**2,(grad_r+grad_t)/lo,max(hess_rr,hess_tt)+hess_rt)
        maxima = [max(x,y/(h*scale_lower)) for x,y in zip(maxima,bounds,strict=True)]
    return dict(zip(("height_over_r2","gradient_over_r","hessian"),map(fup,maxima),strict=True))


def audit(lower, upper):
    (x, spec), (y, spec2) = [read(d,c,r) for d,c,r in zip((lower,upper),CIRCLES,ROOTS,strict=True)]
    assert spec == spec2 and x[:,:2].tobytes() == y[:,:2].tobytes()
    field, metric, h, cuff, (lmin,lmax) = spec
    radii = [cuff]+[Q(float(r)) for r in x[::-1,1]]
    assert all(a<b for a,b in zip(radii[:-1],radii[1:],strict=True))
    zeros = [Q(0)]*(3*M+2)
    pair = [zeros]+[[Q(float(b))-Q(float(a)) for a,b in zip(ax,by,strict=True)]
                    for ax,by in zip(x[::-1,2:],y[::-1,2:],strict=True)]
    start = len(radii)-1-BLOCK
    smooth = distribute(radii,pair,start)
    # Check the linear difference against reconstruction of both original circles independently.
    base_rows = [[Q(float(value)) for value in row] for row in x[:BLOCK+1,2:][::-1]]
    top_rows = [[Q(float(value)) for value in row] for row in y[:BLOCK+1,2:][::-1]]
    left = distribute(radii[start:],base_rows,0)
    right = distribute(radii[start:],top_rows,0)
    assert all(rb-lb == v for l,r,s in zip(left,right,smooth[start:],strict=True)
               for lb,rb,v in zip(l,r,s,strict=True))

    max_old = (Q(0), None)
    max_new = (Q(0), None)
    for j, (lo,hi) in enumerate(zip(radii[:-1],radii[1:],strict=True)):
        def bound(rows):
            return tuple(span_bounds(h*lo,h*hi,physical_row(rows[j],h),physical_row(rows[j+1],h)))[-1]/lmin
        old = bound(pair)
        new = old if j<start else bound(smooth)
        index = N+1-j                   # inner node label, except the synthetic terminal label N+1
        if old>max_old[0]:
            max_old = (old,index)
        if new>max_new[0]:
            max_new = (new,index)
    assert max_old[1] == 2 and max_new[1] == 197
    assert max_old[0] < Q("2.47130e-12") and max_new[0] < Q("2.431e-15")
    j = N+1-max_old[1]
    witness = abs(radial_value(radii[j],radii[j+1],pair[j],pair[j+1],Q(1,5)))/(h*lmax)
    assert witness > Q("7.11e-13") and witness>290*max_new[0]
    word = float(x[2,2])
    node_steps = pair[j][0]/Q(math.ulp(word))
    assert abs(node_steps)==1 and pair[j+1][0]==0
    individual = [correction_bounds(radii[start:],a,b,h,lmin)
                  for a,b in ((base_rows,left),(top_rows,right))]
    for a,b in ((base_rows,left),(top_rows,right)):
        assert a[0] == b[0] and a[-1] == b[-1]
    return {
        "roots": ROOTS, "circles": CIRCLES, "field": field, "metric":metric,
        "original_global_bound_outward":fup(max_old[0]),
        "new_global_bound_outward":fup(max_new[0]),
        "original_witness_lower_exact":str(witness),
        "original_largest_span_inner_node":max_old[1],
        "new_largest_span_inner_node":max_new[1],
        "new_global_bound_exact":str(max_new[0]),
        "individual_height_field_change_bounds_rk64_then_rk128":individual,
        "old_height_change_in_ulps_at_node_2":str(node_steps),
        "true_old_norm_over_true_new_norm_strictly_greater_than":290,
        "unchanged_block_end_jets_each_level_and_all_node_slopes_accelerations":True,
    }


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rk64",type=Path)
    parser.add_argument("rk128",type=Path)
    args=parser.parse_args()
    print(json.dumps(audit(args.rk64,args.rk128),indent=2))
