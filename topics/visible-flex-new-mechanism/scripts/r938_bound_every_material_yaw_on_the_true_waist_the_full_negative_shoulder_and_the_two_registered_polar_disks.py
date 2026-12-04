"""Bound the yaw residual of the actual waist and every material phase near the archived disk."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
from flint import arb, ctx

Q = 2**25
ctx.prec = 112


def lower(x):
    return np.nextafter(x, -np.inf)


def upper(x):
    return np.nextafter(x, np.inf)


def bounds(x):
    return lower(float(x.lower())), upper(float(x.upper()))


def add(x, y):
    return lower(x[0] + y[0]), upper(x[1] + y[1])


def product(x, y):
    vals = np.array([x[i] * y[j] for i in range(2) for j in range(2)])
    return lower(vals.min(axis=0)), upper(vals.max(axis=0))


def trig(t):
    pairs = [(bounds(a.cos()), bounds(a.sin())) for a in t]
    cs, sn = np.moveaxis(np.array(pairs), 0, -1)
    return cs, sn


def neg(x):
    return -x[1], -x[0]


def demodulate(x, y, z, cs, sn):
    a = add(product(cs, x), product(sn, y))
    b = add(product(neg(sn), x), product(cs, y))
    return np.stack((a, b, z), axis=-1)


def box_cloud(cloud):
    lo, hi = cloud
    points = np.rint((lo + hi) * (Q/2)).astype(np.int64)
    if np.max(np.abs(points)) >= 2*Q:
        raise ValueError('Scaled point exceeds the integer dot-product budget')
    error = upper(np.maximum(upper(points/Q - lo), upper(hi - points/Q)))
    err = upper(np.sqrt(upper(upper(error[..., 0]**2) +
                              upper(upper(error[..., 1]**2) + upper(error[..., 2]**2)))))
    return points, upper(err.max())


def diameters(cloud):
    """The three squared integer differences sum exactly in signed int64."""
    pts, err = box_cloud(cloud)
    if pts.ndim == 2:
        pts = pts[None]
    result = []
    for row in pts:
        largest = 0
        for first in range(0, len(row), 128):
            delta = row[first:first+128, None, :] - row[None, :, :]
            largest = max(largest, int(np.max(np.sum(delta*delta, axis=-1))))
        result.append(upper(upper(np.sqrt(upper(float(largest))))/Q + upper(2*err)))
    return np.array(result), err


def cutoff(z):
    one = arb(1)
    if z <= 0:
        return arb(0)
    if z >= 1:
        return one
    if not (z > 0 and z < 1):
        return arb('0.5 +/- 0.5')
    return one / (one + (one/z - one/(one-z)).exp())


def integral_bounds(flo, fhi, wlo, whi):
    # All integrands and lengths are nonnegative. Intervals include zero.
    n = len(flo)
    out = np.zeros((2, n+1))
    low_inc = np.maximum(0, lower(flo*wlo))
    high_inc = upper(fhi*whi)
    for i in range(n):
        out[0, i+1] = max(0., lower(out[0, i] + low_inc[i]))
        out[1, i+1] = upper(out[1, i] + high_inc[i])
    return out


def actual_waist(panels, count):
    pi = arb.pi()
    theta = [pi*i/(2*panels) for i in range(panels+1)]
    cs, sn = trig(theta)
    q = []
    for a in theta:
        d = pi/2-a
        base = 1-cutoff((d-arb(9)/100)/(arb(3)/100))
        cx = d.cos()
        f = arb(12)/100*cx**128 + arb(4)/1000*cx**4
        q.append(bounds(base+(1-base)*f))
    q = np.array(q).T
    wlo, whi = bounds(pi/(2*panels))
    # Q increases from the long-axis pole to the transverse axis.
    iq = integral_bounds(np.maximum(q[0, :-1], 0), q[1, 1:], wlo, whi)
    qmean = [lower(iq[0, -1]/bounds(pi/2)[1]), upper(iq[1, -1]/bounds(pi/2)[0])]
    rmin = lower(bounds(arb(36)/100)[0] +
                 lower(bounds(arb(64)/100)[0]*lower(q[0]/qmean[1])))
    rmax = upper(bounds(arb(36)/100)[1] +
                 upper(bounds(arb(64)/100)[1]*upper(q[1]/qmean[0])))
    rlo, rhi = rmin[:-1], rmax[1:]
    I = integral_bounds(rlo, rhi, wlo, whi)
    X = integral_bounds(np.maximum(lower(rlo*sn[0, :-1]), 0), upper(rhi*sn[1, 1:]), wlo, whi)
    Y = integral_bounds(np.maximum(lower(rlo*cs[0, 1:]), 0), upper(rhi*cs[1, :-1]), wlo, whi)
    labels = [2*pi*j/count for j in range(count)]
    tlo, thi = np.array([bounds(a) for a in labels[:count//4+1]]).T
    lo = np.clip(np.searchsorted(I[1], tlo, side='right') - 1, 0, panels)
    hi = np.clip(np.searchsorted(I[0], thi), 0, panels)
    lo[[0, -1]] = [0, panels]
    hi[[0, -1]] = [0, panels]
    if np.any(lo > hi):
        raise ValueError('Reversed interval for true material label')
    R = bounds(arb(256)/100/pi)
    x = product(R, (lower(X[0, -1]-X[1, hi]), upper(X[1, -1]-X[0, lo])))
    y = product(R, (Y[0, lo], Y[1, hi]))
    n = count//4
    def quadrants(pos, signs):
        result = []
        for k, sign in enumerate(signs):
            ids = np.arange(n) if k%2 == 0 else n-np.arange(n)
            result.append(np.asarray(pos if sign == 1 else neg(pos))[:, ids])
        return np.concatenate(result, axis=1)
    x, y = quadrants(x, [1,-1,-1,1]), quadrants(y, [1,1,-1,-1])
    z = np.zeros_like(x)
    cs, sn = trig(labels)
    d, err = diameters(demodulate(x, y, z, cs, sn))
    # The true waist has |gamma_u|=R and |gamma|<1.114.
    sample_pad = bounds(2*(arb(256)/100/pi + arb(1114)/1000)*pi/count)[1]
    waist = upper(d[0]+sample_pad)
    return dict(panels=panels, material_count=count, mu=qmean, quantized_box_radius=err,
                waist_grid_pair_upper=d[0], all_phase_interpolation=sample_pad, waist_upper=waist)


def true_shoulder(waist):
    qv = [arb(4)/1000, arb(237)/1000, arb(46)/100]
    t = [arb(0), arb(5)/1000, arb(175)/10000, arb(24)/100]
    pmax = arb(823)/1000
    delta_p = sum(pmax*k**2*((t[-1]-l)**2-(t[-1]-r)**2)/2
                  for k,l,r in zip(qv,t[:-1],t[1:]))
    vmax = sum(pmax*k**2*(r-l) for k,l,r in zip(qv,t[:-1],t[1:]))
    c = 1/(1/(arb(994)/100)**2-vmax**2).sqrt()
    pad = 2*c*delta_p
    return dict(max_v=bounds(vmax)[1], bound_radial_principal_over_pdd=bounds(c)[1],
                max_p_minus_waist=bounds(delta_p)[1], two_meridian_pad=bounds(pad)[1],
                exact_shoulder_all_phase_upper=upper(waist+bounds(pad)[1]))


def archived_shape(rho, angles, x):
    cs, sn = trig([arb(float(u)) for u in angles])
    xyz = [(x[..., k], x[..., k]) for k in range(3)]
    values, err = diameters(demodulate(*xyz, cs, sn))
    return values, err


def disk(path):
    with np.load(path, allow_pickle=False) as f:
        rho, u = f['rho'].copy(), f['u'].copy()
        x = f['six_physical_jets'][0].copy()
    v,err = archived_shape(rho, u, x)
    # These are the actual binary material labels. The periodic gap uses true 2pi.
    max_gap = max(upper(np.diff(u)).max(), bounds(2*arb.pi()+arb(float(u[0]))-arb(float(u[-1])))[1])
    k = arb(float(max_gap))/2
    H = max(float(rho[0]), upper(np.diff(rho)).max()/2, float(upper(1.754-rho[-1])))
    # P <= rho from nonnegative K and the regular pole; true length below 1.754.
    if rho[-1] >= 1.754:
        raise ValueError('Check the physical radial length')
    P = arb(1754)/1000
    eps = arb(1)/1000000
    # Outward bound for every stored horizontal norm, independent of argmax rounding.
    radius2 = upper(upper(x[...,0]*x[...,0]) + upper(x[...,1]*x[...,1]))
    max_horizontal = float(upper(np.sqrt(np.max(radius2))))
    pad = 2*(1+eps).sqrt()*(arb(float(H))**2+(P*k)**2).sqrt()+2*k*arb(max_horizontal)
    # Any connector label can be reached from that same material end on the disk.
    # The total collar length from the true .24 hard rim to the cut is < .009.
    collarpad = 2*(1+eps).sqrt()*(arb(9)/1000+P*k)+2*k*arb(max_horizontal)
    d2 = lower(lower(x[...,0]**2)+lower(lower(x[...,1]**2)+lower(x[...,2]**2)))
    diam = lower(2*lower(np.sqrt(np.max(d2))))
    return dict(radial_count=len(rho),angle_count=len(u),angular_half_gap=bounds(k)[1],
                radial_cover=H, certified_chart_P_upper=1.754, horizontal_radius_upper=max_horizontal,
                phase_grid_upper=v.max(), max_grid_at_rho=float(rho[v.argmax()]), quantized_box_radius=err,
                cap_mesh_pad=bounds(pad)[1], disk_conditional_upper=upper(v.max()+bounds(pad)[1]),
                seam_grid_upper=v[-1], collar_mesh_pad=bounds(collarpad)[1],
                connector_conditional_upper=upper(v[-1]+bounds(collarpad)[1]),
                diameter_lower_at_exact_stored_positions=diam,
                witness_indices=list(map(int,np.unravel_index(d2.argmax(),d2.shape))))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes())
    tmp,out=map(Path,sys.argv[2:4])
    before=time.perf_counter_ns()
    record={}
    def saved(key, value):
        record[key]=value
        record['inner_ns']=time.perf_counter_ns()-before
        (out/'summary.json').write_text(json.dumps(record,allow_nan=False)+'\n')
        print('ALL_PHASE_REGISTERED_WORLD',key,json.dumps(value,allow_nan=False),flush=True)
    def source(key):
        item=cfg['input_objects'][key];p=tmp/item['name']
        with p.open('rb') as stream:
            assert p.stat().st_size==item['bytes'] and hashlib.file_digest(stream,'sha256').hexdigest()==item['sha256']
        return p
    saved('true_waist',actual_waist(cfg['panels'],cfg['waist_angles']))
    sh=true_shoulder(record['true_waist']['waist_upper']);saved('true_shoulder',sh)
    with np.load(source('shoulder'),allow_pickle=False) as data:
        vals, err=archived_shape(data['s'],data['material_labels'],data['six_at_labels'][:,0])
        saved('archived_shoulder',dict(radial_count=len(vals),phase_pair_upper=vals.max(),
              waist_grid_upper=vals[0],at_s=float(data['s'][vals.argmax()]),roundoff=err))
    for key in ('disk0','disk1'):
        rec=disk(source(key))
        m=max(rec['disk_conditional_upper'],rec['connector_conditional_upper'],sh['exact_shoulder_all_phase_upper'])
        D=rec['diameter_lower_at_exact_stored_positions']
        gap=arb(3)/10*arb(D)-arb(m)
        # If both original and reflected stored positions move by <= delta,
        # then D_actual>=D-2delta and every registered yaw residual <=m+2delta.
        rec.update(whole_conditional_upper=m,delta_strict_lower=bounds(gap/(arb(26)/10))[0],
                   margin_at_delta_zero=bounds(gap)[0])
        saved(key,rec)
    saved('status','complete')


if __name__=='__main__':
    main()
