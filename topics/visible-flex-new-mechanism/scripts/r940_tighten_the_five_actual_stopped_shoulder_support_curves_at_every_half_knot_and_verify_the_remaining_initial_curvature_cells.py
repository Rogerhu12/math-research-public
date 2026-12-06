"""Bound the stopped support at the true native station and fixed normal before propagating the signed angular forcing."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys
import time

import numpy as np
from flint import arb

import r940_close_the_remaining_mixed_resolution_initial_spindle_focal_rectangles_using_the_true_cartesian_spline_bearing_at_every_physical_point as parent

probe, point, p, I, one = parent.probe, parent.point, parent.p, parent.I, parent.one
rec, joint = point.rec, point.joint
original_angles = probe.angular
original_signed = probe.TwoEndedSigned
stations = []
station_data = {}
station_stats = []
angle_cache = {}


class NativeStations(rec.Direct):
    # The original one-sided enclosure is sufficient for the moving query.
    # Rec.DIRECT is invoked explicitly on fixed stations during construction.
    def direction(self, z, x, y, ids=None):
        return rec.old_direction.direction(self, z, x, y, ids)


def half_value(controls):
    row = list(controls)
    while len(row) > 1:
        row = [(a + b) / 2 for a, b in zip(row, row[1:])]
    return row[0]


def interleave_original_and_half(table):
    pos, val, slope = [], [], []
    period = table.knots[-1]
    for a, b, controls in zip(table.knots, table.knots[1:], table.polys):
        derivative = p.coeff.cert.derivative(controls, b - a)
        pos.extend((a / period, (a + b) / (2 * period)))
        val.extend((p.bound(controls[0]), p.bound(half_value(controls))))
        slope.extend((p.bound(derivative[0]), p.bound(half_value(derivative))))
    theta = [2 * arb.pi() * p.aq(x) for x in pos]
    factor = p.arf(p.aq(period) / (2 * arb.pi()))
    return (p.join([p.arf(x.cos()) for x in theta]),
            p.join([p.arf(x.sin()) for x in theta]),
            np.array([float(x) for x in pos]), p.join(val), factor * p.join(slope))


def doubled(row):
    return I(np.repeat(row.l, 2), np.repeat(row.h, 2))


class FixedStationDiscrepancy(original_signed):
    def __init__(self, raw, i, frozen, source):
        super().__init__(raw, i, frozen, source)
        start = time.perf_counter()
        table = rec.old_direction.last
        z = p.bound(stations[i])
        co, si, order, fh, fd = interleave_original_and_half(p.Table.hermite(source))
        if len(order) != 2 * self.size:
            raise ArithmeticError("The discrepancy and frozen support have different knot counts")
        joint.intersection(self.cos, co[::2])
        joint.intersection(self.sin, si[::2])
        actual = [[], []]
        for l in range(0, len(order), 128):
            s = slice(l, min(l + 128, len(order)))
            jet = rec.Direct.direction(table, z, co[s], si[s])
            actual[0].append(jet[0] - fh[s])
            actual[1].append(jet[3] - fd[s])
        join = lambda rows: I(np.concatenate([a.l for a in rows]), np.concatenate([a.h for a in rows]))
        h, d = [join(rows) for rows in actual]
        for old, v in zip(self.anchor, (h,d)):
            v.l[::2] = np.maximum(v.l[::2], old.l)
            v.h[::2] = np.minimum(v.h[::2], old.h)
            if np.any(v.l > v.h):
                raise ArithmeticError("The two independent enclosures of a true station disagree")
        axes = rec.Direct.direction(table, z, I(np.array([1.,0.])), I(np.array([0.,1.])))[0]
        for k in range(2):
            table.signed[i]['axes'][k] = joint.intersection(table.signed[i]['axes'][k], axes[k]-frozen.axes[k])
        self.values = [doubled(row) for row in self.values]
        self.cos, self.sin, self.approx, self.size = co, si, order, len(order)
        self.anchor = [h,d]
        j = np.roll(np.arange(self.size), -1)
        cc, ss = co * co[j] + si * si[j], co * si[j] - si * co[j]
        if np.any(cc.l <= 0) or np.any(ss.l <= 0):
            raise ArithmeticError("A new forcing arc lost its positive acute orientation")
        cc = I(cc.l, np.ones(self.size))
        ss = I(np.zeros(self.size), ss.h)
        dc = ss.sq() / (one + cc)
        cc = joint.intersection(cc, one-dc)
        rho = self.values[2]
        self.values[0] = joint.intersection(self.values[0], joint.intersection(h*cc+d*ss+rho*dc, h[j]*cc-d[j]*ss+rho*dc))
        self.values[1] = joint.intersection(self.values[1], joint.intersection(-h*ss+d*cc+rho*ss, h[j]*ss+d[j]*cc-rho*ss))
        table.signed[i]['vn'] = I(min(float(table.signed[i]['vn'].h), float(h.absup().max())))
        table.signed[i]['pn'] = I(min(float(table.signed[i]['pn'].h), float(d.absup().max())))
        for name, v in zip(('node_h','node_phi','arc_h','arc_phi','arc_forcing'), [h,d,*self.values]):
            station_data[f'station_{i}_{name}_lower'] = v.l
            station_data[f'station_{i}_{name}_upper'] = v.h
        axes = table.signed[i]['axes']
        station_data[f'station_{i}_axes'] = np.array([[float(a.l),float(a.h)] for a in axes])
        station_stats.append(dict(station=i, half_knots=self.size, node_h_width=float(np.max(h.h-h.l)),
                                  node_slope_width=float(np.max(d.h-d.l)), seconds=time.perf_counter()-start))
        print('REGISTERED_ACTUAL_STATION_HALF_KNOTS',json.dumps(station_stats[-1]),flush=True)


def cached_angles(ids, n, point_query):
    # All interval entries originate in the original 120-bit trigonometric enclosure.
    key = (n, bool(point_query))
    if key not in angle_cache:
        angle_cache[key] = [np.zeros(n, bool), {}, None]
    seen, boxes, half = angle_cache[key]
    fresh = np.unique(ids[~seen[ids]])
    if len(fresh):
        grid, midpoint, half = original_angles(fresh, n, point_query)
        for k, group in enumerate((grid, midpoint)):
            for m, pair in group.items():
                for nxy, a in enumerate(pair):
                    store_key = (k,m,nxy)
                    if store_key not in boxes:
                        boxes[store_key] = [np.empty(n),np.empty(n)]
                    boxes[store_key][0][fresh] = a.l
                    boxes[store_key][1][fresh] = a.h
        seen[fresh] = True
        angle_cache[key][2] = half
    def extract(k):
        return {m:tuple(I(boxes[k,m,i][0][ids],boxes[k,m,i][1][ids]) for i in (0,1)) for m in (0,1,2,4,6,8,10,12)}
    return extract(0), extract(1), angle_cache[key][2]


def continue_cover(cfg, src, out, test, n, unused):
    rows = json.loads((src / 'remaining-mixed-resolution-initial-focal-cells-after-physical-Cartesian-bearing.json').read_text())
    measure = lambda v: sum(((Q(r['z'][1])-Q(r['z'][0]))*len(r['failed'])/r['sectors'] for r in v),Q(0))
    total_area = measure(rows)
    if total_area != Q(3059458096862935143639827152982817913,8166776806102523123120990578362437074944) or sum(len(v['failed']) for v in rows)!=541568:
        raise ArithmeticError("The incoming mixed-resolution remainder changed")
    np.savez_compressed(out/'five-stopped-physical-support-intervals-at-every-true-twice-refined-station-knot.npz',**station_data)
    reports=[]; evidence=[]; total=0; tic=time.perf_counter()
    for layer in range(3):
        if layer:
            if 4*sum(len(v['failed']) for v in rows)>cfg['focal_region_budget']-total:break
            children=[]
            for v in rows:
                a,b=map(Q,v['z']);m=(a+b)/2
                subs=(2*np.array(v['failed'])[:,None]+np.arange(2)).ravel().tolist()
                for l,r in ((a,m),(m,b)):
                    children.append(dict(z=[str(l),str(r)],sectors=2*v['sectors'],failed=subs))
            rows=children
        before_area=measure(rows);passed=examined=goal_negative=0;lower=np.inf;rest=[]
        for k,v in enumerate(rows):
            l,r=map(Q,v['z']);ids=np.asarray(v['failed'],int);remaining=[]
            if len(np.unique(ids))!=len(ids) or np.min(ids)<0 or np.max(ids)>=v['sectors']:raise ArithmeticError("Malformed sector list")
            for j in range(0,len(ids),512):
                sample=ids[j:j+512]
                result=test(l,r,sample,v['sectors'],False)
                lo,hi=result['low'],result['high']
                if not np.isfinite(lo).all() or not np.isfinite(hi).all() or np.any(lo>hi):raise ArithmeticError("Invalid focal interval")
                excluded=sample[result['excluded_at_required']]
                if len(excluded):evidence.append(dict(z=v['z'],sectors=v['sectors'],ids=excluded.tolist()))
                passed+=int(np.sum(lo>0));examined+=len(sample);goal_negative+=int(np.sum(hi<0))
                remaining.extend(sample[lo<=0].tolist());lower=min(lower,float(lo.min()))
            if remaining:rest.append(dict(z=v['z'],sectors=v['sectors'],failed=remaining))
            if k%120==0:print('REGISTERED_STATION_CELL_PROGRESS',layer,k,examined,passed,flush=True)
        rows=rest;left=measure(rows);total+=examined
        if passed+sum(len(v['failed']) for v in rows)!=examined or not Q(0)<=left<=before_area:raise ArithmeticError("A rectangle is unaccounted for")
        reports.append(dict(layer=layer,examined=examined,passed=passed,unresolved=examined-passed,
                            lowest=lower,negative_goal=goal_negative,negative_necessary=sum(len(v['ids']) for v in evidence),
                            remaining_area=str(left),fraction_incoming_closed=float(1-left/total_area)))
        (out/'unresolved-initial-spindle-rectangles-after-paired-half-knot-contraction.json').write_text(json.dumps(rows))
        (out/'summary.json').write_text(json.dumps(dict(stations=station_stats,rounds=reports,excluded=evidence,
                                    elapsed_after_setup=time.perf_counter()-tic,
                                    distinct_certified_sector_enclosures=int(sum(np.count_nonzero(v[0]) for v in angle_cache.values())))))
        print('REGISTERED_HALF_KNOT_REGION_ROUND',json.dumps(reports[-1]),flush=True)
        if evidence or not rows:break


if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3])
    meta=json.loads((src/cfg['support_belt']['metadata']).read_text())
    widths=[p.q(meta['normalized_d']),*[p.q(v[0]) for v in meta['released_options']['clocks']]]
    stations.extend(p.q(meta['domain_lo'])+Q(3,2)*d for d in widths)
    probe.Tensor=parent.PhysicalTensor
    probe.LiveNative=NativeStations
    probe.TwoEndedSigned=FixedStationDiscrepancy
    probe.angular=cached_angles
    probe.main(cfg,src,out,continue_cover)
