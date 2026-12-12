"""Resolve every fixed mark window, then continue the actual seven-time circle."""
from pathlib import Path
import json
import sys

import numpy as np

import r940_construct_an_arclength_registered_material_circle_through_all_actual_marks_of_the_certified_two_step_sphere as old


def quadrature(breaks, subdivisions, order):
    """Mapped Gauss nodes with separate endpoints for every material subarc."""
    nodes, weights = np.polynomial.legendre.leggauss(order)
    xs, ws = [], []
    for a, b, n in zip(breaks[:-1], breaks[1:], subdivisions):
        a = np.asarray(a)[:, None]
        width = (np.asarray(b)[:, None] - a) / n
        assert np.all(width > 0)
        unit = (np.arange(n)[:, None] + (nodes + 1) / 2).ravel()
        xs.append(a + width * unit)
        ws.append(width * np.tile(weights / 2, n))
    return np.concatenate(xs, axis=1), np.concatenate(ws, axis=1)


class Rule:
    def __init__(self, geo, waves, pieces, order):
        n = len(geo.gaps)
        zero, one = np.zeros(n), np.ones(n)
        left = geo.width / geo.gaps
        right = np.roll(geo.width, -1) / geo.gaps
        assert max(left.max(), right.max()) < .16
        breaks = [zero, left, .16 * one]
        left_rule = quadrature(breaks, [pieces * 2, pieces], order)
        right_rule = quadrature([.84 * one, one - right, one], [pieces, pieces * 2], order)
        self.end = tuple(np.concatenate([a, b], axis=1) for a, b in zip(left_rule, right_rule))
        self.mid = quadrature([.16 * one, .84 * one], [pieces * waves * 2], order)
        self.geo = geo
        self.end_chart = geo.coordinate(self.end[0], waves)
        self.mid_chart = geo.coordinate(self.mid[0], waves)

    def integrals(self, model, amp, chunk, part, area_ref=None):
        chart = self.end_chart if part == 'end' else self.mid_chart
        weights = self.end[1] if part == 'end' else self.mid[1]
        p, v, beta = self.geo.locations(chart, amp)
        if area_ref is None:
            values = model.speed(self.geo.t, p.reshape(-1, 3), v.reshape(-1, 3), chunk).reshape(beta.shape)
        else:
            values = area_ref.sp.ev(chart[0].ravel(), beta.ravel()).reshape(beta.shape) * self.geo.gaps[:, None]
        return np.sum(values * weights, axis=1)


def main():
    cfg = json.loads(Path(sys.argv[1]).read_text())
    root, out = Path(sys.argv[2]), Path(sys.argv[3])
    out.mkdir(exist_ok=True, parents=True)
    model = old.Actual(root, cfg)
    previous = np.load(next(root.rglob('actual-marked-material-circle-and-its-equal-arclength-amplitude-controls.npz')))
    # The antipodal axes can have identical minimum clearance. Continue the saved frame.
    axis,frame = previous['axis'],previous['frame']
    angles,gaps,heights = previous['angles'],previous['gaps'],previous['latitude']
    address = {int(a): i for i,a in enumerate(model.mark_ids)}
    idx = np.array([address[int(a)] for a in previous['indices']])
    assert np.array_equal(np.sort(idx), np.arange(len(model.mark_ids)))
    reconstructed = ((np.cos(angles)*np.cos(heights))[:,None]*frame[:,0]
        + (np.sin(angles)*np.cos(heights))[:,None]*frame[:,1]
        + np.sin(heights)[:,None]*axis)
    assert np.max(np.abs(reconstructed-model.marks[idx])) < 3e-12
    assert np.max(np.abs(gaps-np.diff(np.r_[angles,angles[0]+2*np.pi]))) < 1e-12
    base = (min(gaps.min(),(.5*np.pi-abs(heights)).min()),axis,frame,idx,angles,gaps,heights)
    ts = previous['times']
    def chart(t, fine=False):
        key = 'audit_' if fine else ''
        return old.AreaChart(model, base, t, cfg[key + 'latitude_nodes'], cfg[key + 'azimuth_nodes'], cfg['chunk'])
    shapes = [chart(t) for t in ts]
    check = [chart(t, True) for t in ts]
    upper = np.full(len(idx), .19 * min(z.minimum_column for z in shapes))
    lower = .08 * upper
    chunk = cfg['chunk']
    history = []
    for waves in cfg['waves']:
        work = [Rule(g, waves, cfg['pieces'], cfg['order_spatial']) for g in shapes]
        audit = [Rule(g, waves, cfg['audit_pieces'], cfg['audit_order_spatial']) for g in shapes]
        end = np.array([q.integrals(model, lower, chunk, 'end') for q in work])
        independent_end = np.array([q.integrals(model, lower, chunk, 'end') for q in audit])
        def totals(rules, fixed, amps):
            return fixed + np.array([q.integrals(model, a, chunk, 'mid') for q, a in zip(rules, amps)])
        if waves == previous['waves']:
            old_err = totals(audit, independent_end, previous['amplitudes']) - previous['target']
            print('OLD CONTROLS ON TRUE END WINDOWS', abs(old_err).max(), 'END TWO RULES', abs(independent_end-end).max(), flush=True)
        lo = totals(work, end, [lower]*len(ts)).max(axis=0)
        hi = totals(work, end, [upper]*len(ts)).min(axis=0)
        margin = float((hi-lo).min())
        history.append((int(waves), margin))
        print('RESOLVED WHOLE ARC INTERSECTION',waves,margin,flush=True)
        if margin < cfg['minimum_aperture']:
            continue
        target = lo + .15 * (hi - lo)
        amp = []
        for state, (q, fixed) in enumerate(zip(work, end)):
            a, b = lower.copy(), upper.copy()
            for j in range(cfg['bisect']):
                mid = (a+b)/2
                below = fixed + q.integrals(model, mid, chunk, 'mid') < target
                a, b = np.where(below, mid, a), np.where(below, b, mid)
            amp.append((a+b)/2)
            print('RESOLVED AMPLITUDE',state,flush=True)
        amp = np.asarray(amp)
        working = totals(work, end, amp)
        dense = totals(audit, independent_end, amp)
        area = np.array([sum(q.integrals(model, a, chunk, 'end', ref) + q.integrals(model, a, chunk, 'mid', ref)) - ref.total/2 for q,a,ref in zip(audit,amp,check)])
        residual = np.abs(dense-target)
        worst = np.unravel_index(np.argmax(residual),residual.shape)
        print('TRUE RESOLVED MARK WINDOWS',len(idx),waves,target.sum(),abs(working-target).max(),
              residual.max(),(residual/target).max(),abs(area).max(),worst,flush=True)
        np.savez_compressed(out/'actual-end-window-resolved-material-arc-controls.npz',indices=model.mark_ids[idx],axis=axis,
            frame=frame,angles=angles,latitude=heights,gaps=gaps,times=ts,amp=amp,target=target,history=history,
            independent_lengths=dense,working_lengths=working,independent_half_area=area,
            end_length=end,independent_end_length=independent_end)
        return
    raise RuntimeError(('no aperture on the actual resolved curves',history))


if __name__ == '__main__':
    main()
