"""Unforced spectral exclusions on the original exact 3/13 rectangle, in equator-even height parity."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace
from time import monotonic_ns

import mpmath as mp
import numpy as np
from r935_analytic_first_three_meridian_position_fields_at_the_exact_ground import trial
from r935_dyadic_chebyshev_series_and_regular_polar_division import Space, Series
from r935_graded_polar_fourier_series_for_the_lower_threefold_spatial_fields import Ring
from r935_normalized_ground_defect_and_parameter_derivatives_on_the_octic_rectangle import Data, mids
from r935_verify_the_even_polar_responses_for_a_general_octic_meridian import certify_operator


def inputs(old, cfg):
    pin = cfg['static']
    if (old['identity'] != cfg['original_identity'] or old['exclusive_science_ns'] != pin['fee']
            or sum(v[1] for v in old['costs'].values()) != pin['fee']
            or not old['static_proof']['strict_double_meridian_root'] or not old['static_proof']['positive_ground']
            or len(old['mixed_roots']) != 3):
        raise ValueError('the certified double-meridian archive differs')
    intervals = []
    sigma = Q(old['sigma'])
    for row in old['mixed_roots']:
        lo, hi = map(Q, row['mixed_ratio'])
        sl, su = map(Q, row['q_squared'])
        faces = [tuple(map(Q, r)) for r in row['opposite_resultant_faces']]
        if not (lo <= hi and lo*hi > 0 and 0 < sl <= su < sigma*sigma
                and Q(row['nonzero_B'][1]) < 0 and
                ((faces[0][1] < 0 < faces[1][0]) or (faces[1][1] < 0 < faces[0][0]))):
            raise ValueError('invalid signed mixed root')
        intervals.append((lo, hi, sl, su))
    if any(not (u[1] < v[0] or v[1] < u[0]) or not (u[3] < v[2] or v[3] < u[2])
           for i,u in enumerate(intervals) for v in intervals[:i]):
        raise ValueError('the three ray and metric intervals must be disjoint')
    return intervals


def exact_potential(old, cfg):
    cfg = cfg['inverse']
    g = Space(cfg['radius'], cfg['degree'], cfg['bits'])
    rect = tuple(tuple(map(Q, row)) for row in old['static_proof']['rectangle'])
    a = Q(old['profile_a'])
    def inverse_radius(z):
        def scalar(q):
            return mp.mpf(q.numerator)/q.denominator
        b, d = map(scalar, map(mids, rect))
        x = z*z
        return 1/mp.sqrt(b+(1-b)*x+scalar(a)*x*(1-x)+d*x*(1-x)*(2*x-1))
    raw = trial(g, inverse_radius, 63, 60)
    seed = Series(g,[v if i%2 == 0 else 0 for i,v in enumerate(raw.c)])
    family = SimpleNamespace(range=rect, opts=cfg, a=a, sp=[g], rs=[Ring(g)], recip_sqrt=seed)
    return Data(family,*rect,root_only=True).regular


def product(a,b):
    return {i+j+h for i in a for j in b for h in (-2,0,2)}


def run(cfg, old, out):
    begin = monotonic_ns()
    excluded = 0
    doc = dict(identity=cfg['identity'], task='missing analytic inverses', static=cfg['static'],
               records=[], scientific_cost_includes_only_current_task=True, status='restoring')
    out.mkdir(parents=True,exist_ok=True)
    def save():
        nonlocal excluded
        start = monotonic_ns()
        doc['exclusive_science_ns'] = start-begin-excluded
        p = out/'summary.tmp'
        p.write_text(json.dumps(doc,separators=(',',':'))+'\n')
        p.replace(out/'summary.json')
        excluded += monotonic_ns()-start
    def emit(*v):
        nonlocal excluded
        start = monotonic_ns()
        print(*v,flush=True)
        excluded += monotonic_ns()-start
    try:
        inputs(old,cfg)
        V = exact_potential(old,cfg)
        first = {-13,-3,3,13}
        even = product(first, first)
        third = product(first, even)
        fourth = product(first, third) | product(even, even)
        inherited = {v['record']['harmonic'] for v in old['events']
                     if v['action']=='new mixed second-order operator' and v['record']['proved']
                     and Q(v['record']['radius'])==Q(cfg['inverse']['radius'])}
        if inherited != {abs(k) for k in even if k}:
            raise ValueError('the required twelve original second-order receipts differ')
        cubic = sorted({abs(k) for k in third}-{1,3,13})
        quartic = sorted({abs(k) for k in fourth}-{0}-inherited)
        doc.update(cubic=cubic, quartic=quartic, reused_even=sorted(inherited),
                   height_parity='even radial horizontal scalar; vertical displacement odd',
                   rectangle=old['static_proof']['rectangle'])
        opt = cfg['inverse']
        for k in cubic+quartic:
            for n in opt['sizes']:
                t = monotonic_ns()
                try:
                    row = certify_operator(k,(k*k-1)*V,n,opt['cut'],opt['max_columns'],Q(opt['margin']))[0]
                except (ArithmeticError,ValueError,OverflowError,np.linalg.LinAlgError) as ex:
                    row = dict(harmonic=k,size=n,proved=False,error=repr(ex))
                row['new_ns'] = monotonic_ns()-t
                doc['records'].append(row)
                save()
                emit('DOUBLE_OCTIC_NEW_INVERSE',k,n,row['proved'],row.get('left_defect'),row['new_ns'])
                if row['proved']:
                    break
        solved = {r['harmonic'] for r in doc['records'] if r['proved']}
        doc.update(cubic_remaining=sorted(set(cubic)-solved),quartic_remaining=sorted(set(quartic)-solved),
                   status='all requested new mode tests returned')
    except Exception as ex:
        doc.update(status='interrupted; completed mode tests retained',error=repr(ex))
        raise
    finally:
        save()
        emit('DOUBLE_OCTIC_INVERSE_EXCLUSIVE_NS',doc['exclusive_science_ns'])


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    for k in ('config','static','out'):
        p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args()
    run(json.loads(a.config.read_text()),json.loads(a.static.read_text()),a.out)
