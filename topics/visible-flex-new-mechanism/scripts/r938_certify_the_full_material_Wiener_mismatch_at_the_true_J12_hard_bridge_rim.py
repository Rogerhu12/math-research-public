"""Enclose the true original-angle Fourier mismatch to the bridge's finite inlet."""
import argparse
import json
import math
import time
import traceback
from fractions import Fraction
from pathlib import Path

import numpy as np
from flint import acb, arb, ctx
from r938_fit_the_full_J12_quartic_bridge_and_gnomonic_positive_disk import Inlet
from r938_restore_the_returned_J12_cap_and_impose_every_hard_physical_rim_trace import coeff
import r938_read_the_true_original_material_derivative_of_the_certified_J12_quartic_exit as deriv

rim = deriv.rim
ZERO = arb(0)
ONE = arb(1)


def finite_upper(x):
    if not x.is_finite():
        raise ArithmeticError('Nonfinite Wiener bound')
    return x.upper()


def dft(values, sign):
    """Unnormalized radix-two transform with independently enclosed twiddles."""
    n = len(values)
    if n < 2 or n & (n - 1) or sign not in (-1, 1):
        raise ValueError('Expected a radix-two transform')
    data = list(map(acb, values))
    reverse = 0
    for j in range(1, n):
        bit = n // 2
        while reverse & bit:
            reverse ^= bit
            bit //= 2
        reverse ^= bit
        if j < reverse:
            data[j], data[reverse] = data[reverse], data[j]
    length = 2
    while length <= n:
        twiddle = []
        for j in range(length // 2):
            theta = sign * 2 * arb.pi() * j / length
            twiddle.append(acb(theta.cos(), theta.sin()))
        for i in range(0, n, length):
            for j, root in enumerate(twiddle):
                lo = i + j
                hi = lo + length // 2
                left, right = data[lo], data[hi] * root
                data[lo], data[hi] = left + right, left - right
        length *= 2
    return data


def contour_table(lat, n, shifts):
    """Vertical displacement of U on the contour from its real cosine polynomial."""
    c, y = lat.hat
    degree = len(c) - 1
    if 2 * degree >= n:
        raise ValueError('Contour grid cannot represent the displacement polynomial')
    admissible = []
    report = []
    for text in shifts:
        s = rim.ap(Fraction(text))
        if not s > 0:
            raise ValueError('A positive contour shift is required')
        series = [acb(0) for _ in range(n)]
        series[0] = acb(s)
        second = ZERO
        cm = abs(c[0])
        ym = abs(y[0])
        for j in range(1, degree + 1):
            angle = 2 * j * s
            term = c[j].real * angle.sinh() / (j * lat.J)
            series[j] = series[-j] = acb(term / 2)
            second += (2*j)**2 * abs(term)
            cm += 2 * abs(c[j]) * angle.cosh()
            ym += 2 * abs(y[j]) * angle.cosh()
        nodes = dft(series, 1)
        if not all(z.is_finite() for z in nodes):
            raise ArithmeticError('Nonfinite shifted primitive')
        lower = (min(z.real.lower() for z in nodes) - second * arb.pi()**2 / (8*n*n)).lower()
        report.append(dict(shift=text, positive=bool(lower > 0), lower_display=rim.low(lower)))
        if lower > 0:
            zm = ym / (lat.p**2 * lat.q)
            numer = [1/lat.p, lat.q*zm, lat.pp*(zm**2+cm**2)]
            admissible.append((lower, [finite_upper(v / lat.J) for v in numer]))
    if not admissible:
        raise ArithmeticError('No positive imaginary height of the material primitive')
    return admissible, report


def alias_remainder(contours, cutoff, field):
    # The symmetric interpolation convention can count every true coefficient
    # at |k| >= cutoff once on the outside and at most once again as an alias.
    return min(finite_upper(4*m[field]*(-2*cutoff*b).exp()/(1-(-2*b).exp()))
               for b, m in contours)


def nominal_nodes(lat, floor, nodes):
    """Enclose the nominal traces at uniform physical arclength labels."""
    half = nodes // 2
    guess = lat.proposal(np.arange(half+1, dtype=float) * np.pi / nodes)
    derivatives = [sum(2*(2*j)*abs(z) for j,z in enumerate(series)) for series in lat.hat]
    values = [[], [], []]
    largest_inverse = ZERO
    for i, proposal in enumerate(guess):
        x = ZERO if i == 0 else arb.pi()/2 if i == half else arb(float(proposal))
        c, y, label = lat.point(x, ONE, 0)
        dx = finite_upper(lat.J * abs(label - arb.pi()*i/nodes) / floor)
        largest_inverse = largest_inverse.max(dx)
        C = c[0] + rim.sym(dx * derivatives[0])
        Y = y[0] + rim.sym(dx * derivatives[1])
        if not C > 0:
            raise ArithmeticError('Inverse material label lost positive density')
        Z = Y/(lat.p**2 * lat.q)
        triple = [1/(lat.p*C), lat.q*Z/C, lat.pp*(Z**2/C-C)]
        for k, val in enumerate(triple):
            if not val.is_finite():
                raise ArithmeticError('Nonfinite nominal terminal shape')
            values[k].append(val)
    # l,n are even, m odd about u=0 and u=pi/2. Row half is u=pi/2.
    for row, parity in zip(values, (1,-1,1), strict=True):
        row.extend([parity*v for v in row[-2:0:-1]])
    return values, largest_inverse


def parseval(e0, e1, lo=0, hi=None):
    # Each candidate controls the same full-band norm, so selecting by
    # outward intervals and intersecting is legitimate.
    candidates = [finite_upper(arb(2*a+1).sqrt()*e0 + e1/arb(2*a).sqrt())
                  for a in (1 << j for j in range(46))]
    if hi is not None:
        count = 2*(hi-lo+1) - int(lo == 0)
        candidates.append(finite_upper(arb(count).sqrt()*e0))
    if lo >= 1:
        if hi is not None:
            weight = sum((ONE/(2*j*j) for j in range(lo,hi+1)),ZERO)
        elif lo > 1:
            weight = ONE/(2*(lo-1))
        else:
            weight = arb.pi()**2/12
        candidates.append(finite_upper(weight.sqrt()*e1))
    return min(candidates)


def original_inlet(path, expected):
    # Use the active Inlet and coefficient convention of the actual hard seam.
    # Its Nyquist cosine has weight one in the single-sided list, hence half
    # in each signed complex coefficient below. All dyadics are saved.
    inlet = Inlet(path, expected)
    a = np.stack([coeff(v[:256],129) for v in (inlet.l,inlet.m,inlet.n)])
    if a.shape != (3,129) or not np.all(np.isfinite(a)) or np.any(a[:,[0,-1]].imag):
        raise ValueError('Different physical inlet spectrum')
    return a


def field_result(f, nodes, P, e0, e1, contour, cutoffs):
    n = len(nodes)
    high = n//2
    alias = alias_remainder(contour, high, f)
    samples = dft(nodes,-1)
    mismatch = []
    for j in range(high+1):
        # Compare bilateral coefficient masses: at an interior +/-j the
        # pair has twice the complex difference; at fine Nyquist it occurs
        # once in the real interpolant. P uses Re(a_j exp(2iju)).
        actual = acb(float(P[j].real),float(P[j].imag)) if j<len(P) else acb(0)
        mass = samples[j] * ((1 if j in (0,high) else 2)*ONE/n)
        mismatch.append(finite_upper(abs(mass-actual)))
    entire = finite_upper(sum(mismatch,ZERO)+alias+parseval(e0,e1))
    bands = []
    for lo,hi in zip(cutoffs[:-1],cutoffs[1:],strict=True):
        first = lo + int(lo != -1)
        first = max(0,first)
        nom = sum(mismatch[first:hi+1],ZERO)
        band = finite_upper(nom+alias+parseval(e0,e1,first,hi))
        bands.append(dict(absolute_index=[first,hi],finite_nominal_minus_bridge=rim.enc(nom),
                          true_minus_bridge=rim.enc(band)))
    tail = []
    for j in cutoffs[1:]:
        # Beyond any j >= 128 the hard bridge polynomial is zero. For a
        # smaller cutoff the finite difference still includes its real P.
        nominal = finite_upper(sum(mismatch[j+1:],ZERO)+alias)
        if j>=len(P)-1:
            nominal = min(nominal, finite_upper(alias_remainder(contour,j+1,f)/2))
        tail.append(dict(above_absolute_index=j,true_minus_bridge=rim.enc(
            finite_upper(nominal+parseval(e0,e1,j+1)))))
    return dict(whole=rim.enc(entire),real_comparison_part=rim.enc(parseval(e0,e1)),
                zero_order_input=rim.enc(e0),first_derivative_input=rim.enc(e1),
                finite_nominal_minus_bridge=rim.enc(sum(mismatch,ZERO)),alias=rim.enc(alias),
                bands=bands,tails=tail), np.array([rim.up(v) for v in mismatch])


def main():
    parser=argparse.ArgumentParser()
    for k in ('config','parents','out'):
        parser.add_argument('--'+k,required=True,type=Path)
    args=parser.parse_args()
    cfg=json.loads(args.config.read_bytes())
    out=args.out;out.mkdir(parents=True,exist_ok=True)
    ctx.prec=cfg['bits']
    started=time.perf_counter_ns()
    doc=dict(status='entered',PDE_steps=0,old_space_time_FFT=0,old_frame_steps=0,
             closed_cap_certificate=False,fields={})
    def save():
        doc['science_ns']=time.perf_counter_ns()-started
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(doc,allow_nan=False)+'\n')
        tmp.replace(out/'summary.json')
    save()
    try:
        parents=cfg['parents']
        fields,path,src=deriv.read(args.parents/'0',parents[0])
        cert,rows,raw=deriv.read(args.parents/'1',parents[1])
        deriv_doc=json.loads((args.parents/'2'/'summary.json').read_bytes())
        if deriv.meta(args.parents/'2'/'summary.json') != dict(
            name='summary.json',bytes=parents[2]['summary_bytes'],sha256=parents[2]['summary_sha256']):
            raise ValueError('Changed derivative receipt')
        peer,physical,member=deriv.read(args.parents/'3',parents[3])
        if (not cert['complete_marked_rim'] or not cert['all_time_Cauchy_comparison']
            or raw != cert['directed_residual_file'] or src!=fields['readings'][1]['mass_definition']
            or deriv_doc['material_derivative_cells']!=cert['certified_cells']
            or deriv_doc['actual_through']!=cert['certified_through']):
            raise ValueError('Different time chain for the three terminal receipts')
        last=None
        with rows.open() as fin:
            for line in fin:
                last=json.loads(line)
        if last is None:
            raise ValueError('Empty directed time table')
        if last['right']!=cert['certified_through']:
            raise ValueError('Wrong terminal physical comparison row')
        with np.load(path,allow_pickle=False) as fin:
            data={key:fin[key].copy() for key in fin.files}
        rim.inlet(data,fields['readings'][1])
        T=rim.R(data['t'][-1])
        if T!=Fraction(last['right']):
            raise ValueError('Wrong mass endpoint')
        lat=rim.Latitude(data['field_time_jet'][-1,0],T,1)
        n=int(cfg['material_nodes'])
        if n < 2048 or n & (n-1):
            raise ValueError('Expected a fine radix-two material grid')
        P=original_inlet(physical,member['sha256'])
        curve, record=contour_table(lat,n,cfg['contour_shifts'])
        doc.update(source_terminal_time=str(T),material_nodes=n,contours=record,
                   covered_period='pi in true original arclength u; antipodal repetition',
                   original_bridge_mass_convention='Re(a_j exp(2iju)), j=0,...,128')
        save()
        samples,dx=nominal_nodes(lat,arb(last['density_lower']),n)
        doc['max_nominal_inverse_uncertainty']=rim.enc(dx)
        e0=[deriv.upper(last['physical_upper'][k]) for k in ('shape_l','shape_m','shape_n')]
        e1=[deriv.upper(v) for v in deriv_doc['terminal_true_to_nominal_shape_u'][:3]]
        spectra=[]
        for i,name in enumerate(('l','m','n')):
            doc['fields'][name],bound=field_result(i,samples[i],P[i],e0[i],e1[i],curve,
                                                   [-1,0,4,16,32,64,128,256,512,n//2])
            spectra.append(bound)
            print('TRUE_J12_RIM_WIENER',name,doc['fields'][name]['whole'],
                  doc['fields'][name]['alias'],flush=True)
            save()
        ofile=out/'J12-hard-rim-finite-Fourier-comparison.npz'
        np.savez_compressed(ofile,hard_inshape=P,
                finite_nominal_paired_mismatch_upper=np.stack(spectra),
                mode_pair_indices=np.arange(n//2+1),terminal_time=str(T),
                physical_input_sha256=member['sha256'],mass_input_sha256=src['sha256'])
        doc.update(status='completed full true material Wiener comparison',spectrum=deriv.meta(ofile))
        save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
