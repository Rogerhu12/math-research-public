"""Propagate the proven whole-shell geometric margins to the seventh actual R937 shape.

Radial spline rows are nonnegative and have sum at most one; the Fourier ellipse for each
frequency is estimated by its exact 2x2 Euclidean operator norm. The polar-clock value
may be any number in [0,1]. No sampling of an azimuth or an intermediate phase occurs.
"""
import argparse
import hashlib
import io
import json
import zipfile
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path

import numpy as np

BRANCH = 'original_six_accepts_with_free_global_arclength'
SIX = '2e5b0b8ff7011d2588955a897c6767a7e070f0afcf0cdc20ddc75fdc52fc06fd'
SEVEN = '18cff53b10b50c41ce2829b90f0069c8f4c2133b8411b617f7b723bae4bcbb64'
SCALE = 1 << 128


def sqrt_bounds(x):
    if x < 0:
        raise ArithmeticError('negative squared length')
    k = isqrt((x.numerator * SCALE**2) // x.denominator)
    return Q(k, SCALE), Q(k + int(k*k*x.denominator != x.numerator*SCALE**2), SCALE)


def vec(v):
    return tuple(Q.from_float(float(z)) for z in v)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def fourier_upper(rows, modes):
    d = {i: vec(z) for i, z in zip(modes, rows, strict=True)}
    result = sqrt_bounds(dot(d[0], d[0]))[1]
    for k in range(1, max(modes) + 1):
        a, b = d[k], d[-k]
        aa, bb, ab = dot(a, a), dot(b, b), dot(a, b)
        disc = sqrt_bounds((aa-bb)**2 + 4*ab**2)[1]
        result += sqrt_bounds((aa+bb+disc)/2)[1]
    return result


def checked(path, digest):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError('different public checkpoint')
    return zipfile.ZipFile(io.BytesIO(data))


def member(f, suffix):
    names = [n for n in f.namelist() if n == suffix or n.endswith('/'+suffix)]
    depth = min(n.count('/') for n in names)
    name, = [n for n in names if n.count('/') == depth]
    return f.read(name)


def clock(nodes, poly, knots):
    # Choose one shared binary value/slope per knot. The terminal data are the
    # exact polynomial limit from the last cell. Positivity proves the canonical
    # primitive is a C² strictly increasing diffeomorphism after normalization.
    x = vec(nodes)
    if len(x)<2 or poly.shape != (4,len(x)-1) or any(b<=a for a,b in zip(x,x[1:])):
        raise ValueError('malformed original clock')
    c = [vec(row) for row in poly]
    y = list(c[3]); slopes = list(c[2]); h = x[-1]-x[-2]
    y.append(((c[0][-1]*h + c[1][-1])*h + c[2][-1])*h + c[3][-1])
    slopes.append((3*c[0][-1]*h + 2*c[1][-1])*h + c[2][-1])
    lower = None
    for j,(a,b) in enumerate(zip(x,x[1:])):
        h = b-a
        q = min(y[j], y[j]+h*slopes[j]/3, y[j+1]-h*slopes[j+1]/3, y[j+1])
        lower = q if lower is None else min(lower,q)
    ks = vec(knots)
    if lower<=0 or ks[:4]!=(Q(0),)*4 or ks[-4:]!=(Q(1),)*4 or any(b<=a for a,b in zip(ks[3:-4],ks[4:-3])):
        raise ArithmeticError('invalid positive clamped cubic basis')
    return len(ks)-10,lower


def read_seven(f):
    raw = member(f,'summary.json')
    if hashlib.sha256(raw).hexdigest()!='ddac580716319b61c345571a98b58cded9efe70985e31e086e4de02d343320e9':
        raise ValueError('changed accepted physical state')
    st=json.loads(raw)
    branch=st['stages'][BRANCH]
    if (not st['complete'] or st['error'] or not branch['passes_against_original_six_accepts'] or
            [s['chosen'] for s in branch['steps'] if s['chosen'] is not None]!=[[5,.03125]]):
        raise ValueError('missing public seventh spatial increment')
    saved = member(f,BRANCH+'/final-swept-physical.npz')
    with np.load(io.BytesIO(saved),allow_pickle=False) as a:
        q=a['q']; modes=list(map(int,a['angular_modes'])); k=a['radial_knots']
    if modes!=list(range(-max(modes),max(modes)+1)) or not np.isfinite(q).all():
        raise ValueError('different actual angular basis')
    parts=[];start=0;matched=[]
    with np.load(io.BytesIO(member(f,'physical-clocks.npz')),allow_pickle=False) as z:
        for j in (3,1,2):
            ks=z['knots_'+str(j)]; matched.append(ks)
            n,lower=clock(z['nodes_'+str(j)],z['positive_speed_poly_'+str(j)],ks)
            part=q[start:start+n*len(modes)].reshape(n,len(modes),3)
            upper=max(fourier_upper(row,modes) for row in part)
            parts.append(dict(clock=j,radial_controls=n,minimum_positive_speed=str(lower),
                              uniform_displacement_upper=str(upper)))
            start+=n*len(modes)
    if q.shape!=(start,3) or not np.array_equal(k,np.concatenate(matched)):
        raise ValueError('incompatible controls and registered clocks')
    return sum(Q(p['uniform_displacement_upper']) for p in parts),parts,hashlib.sha256(saved).hexdigest()


def transfer(s,delta):
    if not (s['canonical'] and s['full_mixed_both_signs_both_orders_all_times'] and
            s['original_move_gate'] and s['grip_diameter_gate'] and s['accepted_updates']==6):
        raise ValueError('missing genuine six-step margins')
    D=Q(s['whole_motion_diameter_upper'])+2*delta
    r=3*D/100
    sep=sqrt_bounds(Q(s['mixed_squared_distance_lower']))[0]-delta
    # Source witness and the entire gripper are exactly fixed. Only the opposite
    # moving surface incurs the C0 error. Close same-sign graph and static wings
    # use the original R937 uniform Hessian 8.6 at this updated required radius.
    held=Q(s['held_lower'])-delta
    return dict(whole_motion_diameter_upper=str(D),required_radius_upper=str(r),
                whole_core_to_static_distance_lower=str(sep),held_displacement_lower=str(held),
                original_held_point_ratio_lower=str(held/D),
                mixed_separation_slack=str(sep-2*r),all_time_both_orders_both_signs_mixed=
                bool(sep>2*r and Q(86,10)*r<1 and 2*r<Q(9,10)),
                held_excess=str(held-3*D/10),held_macro=held>3*D/10,
                grip_diameter_gate=Q(61,100)>D/5,whole_metric_verified=False,
                moving_to_moving_rolling_verified=False)


def main():
    p=argparse.ArgumentParser()
    for k in ('six_certificate','seven_shape','out'):p.add_argument(k,type=Path)
    a=p.parse_args()
    with checked(a.six_certificate,SIX) as f:
        s=json.loads(member(f,'summary.json'))
    with checked(a.seven_shape,SEVEN) as f:
        delta,parts,digest=read_seven(f)
    out=transfer(s,delta)
    out.update(source_accepted_steps=7,source_q_npz_sha256=digest,six_certificate_sha256=SIX,
               seventh_uniform_displacement_upper=str(delta),positive_clocks=parts)
    a.out.mkdir(parents=True,exist_ok=True)
    table=json.dumps(out,separators=(',',':'))
    (a.out/'summary.json').write_text(table+'\n')
    print(table)


if __name__=='__main__':main()
