"""Install the certified wider finite material jet on the actual shoulder cut.

The saved chart is C2 on its full original domain.  Its portion to the right of
the cut is auxiliary: the eventual analytic cone uses the separately bounded
completion of the saved left jet.  No metric estimate is transferred here.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
from arc_port_jet import sha


def slots(odd, even, wide_odd, wide_even):
    n = len(wide_odd)
    return np.r_[np.searchsorted(wide_odd, odd),
                 n + np.searchsorted(wide_odd, odd),
                 2*n, 2*n+1+np.searchsorted(wide_even, even)]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('shoulder', 'port', 'certificate', 'out'):
        p.add_argument('--'+name, type=Path, required=True)
    p.add_argument('--widths', default='.08,.008,.001')
    a = p.parse_args()
    rec = json.loads(a.shoulder.with_suffix('.json').read_bytes())
    cert = json.loads(a.certificate.read_bytes())
    assert rec['arrays'] == sha(a.shoulder) and cert['arrays'] == sha(a.port)
    assert rec['fixed_target'] == cert['fixed'] and rec['changed_raw'] == cert['raw']
    with np.load(a.shoulder) as z:
        data = {k: z[k] for k in z.files}
    with np.load(a.port) as z:
        odd, even, target = z['odd'], z['even'], z['jets'].copy()
        end = float(z['inner_end'])
    assert end == cert['material_end'] == rec['inner_end']
    k = data['knots']
    where = np.flatnonzero(k == end)
    assert len(where) == 1
    j = int(where[0])
    assert np.isin(data['odd'], odd).all() and np.isin(data['even'], even).all()
    old = data['jets']
    expanded = np.zeros((3, 2*len(odd)+1+len(even), len(k)))
    index = slots(data['odd'], data['even'], odd, even)
    expanded[:, index] = old
    center = expanded[:, :, 0].copy()
    terminal = expanded[:, :, -1].copy()
    height = float(rec.get('common_height_shift', 0.0))
    target[0, 2*len(odd)] += height
    difference = target - expanded[:, :, j]
    widths = [float(v) for v in a.widths.split(',')]
    assert len(widths) == 3 and min(widths) > 0
    actual = []
    zero = np.zeros_like(target)
    for b, width in enumerate(widths):
        li = int(np.argmin(abs(k[:j]-(end-width))))
        ri = j+1+int(np.argmin(abs(k[j+1:]-(end+width))))
        assert data['lift_width'].item() < k[li] < end < k[ri] < k[-1]
        jet = zero.copy()
        jet[b] = difference[b]
        lift = BPoly.from_derivatives([k[li], end, k[ri]], [zero, jet, zero])
        active = np.arange(li+1, ri)
        for d in range(3):
            expanded[d, :, active] += lift(k[active], d)
        actual.append([float(k[li]), float(k[ri])])
    expanded[:, :, j] = target
    assert np.array_equal(expanded[:, :, 0], center)
    assert np.array_equal(expanded[:, :, -1], terminal)
    data.update(jets=expanded, odd=odd, even=even)
    out = a.out.with_suffix('.npz')
    with out.with_suffix('.partial').open('wb') as f:
        np.savez_compressed(f, **data)
    out.with_suffix('.partial').replace(out)
    rec.update(source=sha(Path(__file__)), arrays=sha(out), prior=sha(a.shoulder),
               finite_inner_port=sha(a.port), finite_inner_port_certificate=sha(a.certificate),
               angular_orders=[int(odd[-1]), int(even[-1])],
               finite_inner_lift_supports=actual,
               finite_inner_jet_change=np.max(abs(difference), axis=1).tolist(),
               analytic_outer_cut=end, common_height_shift=height,
               scope='Actual wider finite inner shoulder on the original fixed metric. '
                     'The saved C2 right-hand continuation is auxiliary; the true outer cone '
                     'and its exact completion must use the certified cut and recorded height.')
    a.out.write_text(json.dumps(rec, indent=2)+'\n')
    print(rec['arrays'], rec['finite_inner_jet_change'], actual, flush=True)


if __name__ == '__main__':
    main()
