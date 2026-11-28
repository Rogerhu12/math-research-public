#!/usr/bin/env python3
"""Complete true-position tails from the actual unchanged r4 curvature.

This consumes a hash-bound actual contour/convolution curvature report. A
real mean-one curvature range bounds its variance and the Wiener norm of the
zero-mean phase primitive. Every Taylor term of kappa*exp(i*P) retains its
complete convolution tail; the infinite Taylor remainder is enclosed. Thus
Gamma''=i*exp(i*(u+constant))*kappa*exp(i*P) is bounded without pretending that
the piecewise-smooth flattened position is analytic. No curve samples or
solver/Jacobian/native calls occur, and all original physical inputs remain.
"""
import os
for _variable in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_variable] = '1'

import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from math import factorial, isqrt
from pathlib import Path
import resource
import sys
import time


HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
REPO = SCRIPTS.parents[2]
CURVATURE_SOURCE = HERE/'true_material_core_contour_convolution_tail.py'
CURVATURE_SOURCE_SHA = '48c99bc5b64d7c5689baf51b299914242bbdc2c5eb06ad83403c7b16b737fd6c'
BITS = 128


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    sys.modules[name] = result
    spec.loader.exec_module(result)
    return result


def upward(value):
    value = Q(value)
    if value < 0:
        raise ValueError('Only positive upper bounds are rounded')
    numerator = value.numerator*(1 << BITS)
    return Q((numerator+value.denominator-1)//value.denominator,1 << BITS)


def sqrt_upper(value):
    value = Q(value)
    if value < 0:
        raise ValueError('A squared norm must be nonnegative')
    scaled = value.numerator*(1 << (2*BITS))
    integer = isqrt(scaled//value.denominator)
    if integer*integer*value.denominator < scaled:
        integer += 1
    result = Q(integer,1 << BITS)
    if result*result < value:
        raise AssertionError('The exact square-root upper endpoint does not enclose')
    return result


def inverse_square_tails(through):
    """Sum_{j>h} j^-2 bounded by a complete finite head and integral tail."""
    tails = [Q(0)]*(through+1)
    tails[-1] = Q(1,through)
    for j in range(through,0,-1):
        tails[j-1] = tails[j]+Q(1,j*j)
    return tails


def build_norms_and_tails(core, coefficients, settings, old, contour, max_cutoff):
    A = sum(((9*j*j-1)*abs(a) for j,a in enumerate(coefficients,1)),Q(0))
    lam,S,width,k = (Q.from_float(float(settings[key])) for key in
                   ('homotopy','halfwidth','transition','target_curvature'))
    beta = Q(old['true_beta_upper_exact'])
    lower = (1-lam)/(1+A)+lam*k
    upper = 1/(1-A)+lam*beta
    if not 0 < lower <= 1 <= upper:
        raise ValueError('The real curvature range must contain its exact mean one')
    variance = (upper-1)*(1-lower)
    last = (max_cutoff-1)//3
    zeta_head = max(512,2*last)
    zeta_tails = inverse_square_tails(zeta_head)
    phase_norm = sqrt_upper(Q(2,9)*variance*zeta_tails[0])
    q = Q(contour['basis_frequency_3_geometric_ratio_upper_exact'])
    window = core.WindowMajorant(S,width,max(512,2*last))
    curvature_tails = []
    for h in range(last+1):
        base = 2*core.geometric_moment(q,h,0)
        win = 2*window.positive_tail(h,0)
        convolution,_,_ = core.convolution_tail(window,q,3*h,0)
        curvature_tails.append(upward(base+lam*((1-k+beta)*win+convolution)))
    candidates = [sqrt_upper(2*h*variance)+curvature_tails[h]
                  for h in range(last+1)]
    best = min(range(last+1),key=lambda h:candidates[h])
    curvature_nonzero_norm = upward(candidates[best])
    curvature_norm = 1+curvature_nonzero_norm
    # Each prefix minimum is valid because the actual Fourier tail decreases.
    running = curvature_nonzero_norm
    for h in range(last+1):
        running = min(running,curvature_tails[h])
        curvature_tails[h] = running
    phase_tails = [min(phase_norm,
        upward(curvature_tails[h]/(3*(h+1))),
        sqrt_upper(Q(2,9)*variance*zeta_tails[h])) for h in range(last+1)]
    return dict(A=A,lower=lower,upper=upper,variance=variance,
        phase_norm=phase_norm,curvature_norm=curvature_norm,
        curvature_nonzero_norm=curvature_nonzero_norm,
        curvature_norm_head=best,curvature_tails=curvature_tails,
        phase_tails=phase_tails,inverse_square_sum_head=zeta_head)


def position_tail(norms, cutoff, degree):
    # Gamma'' = i exp(i(u+constant)) * kappa * exp(iP).
    # |n|>K implies |n-1|>K-1; the latter frequencies are multiples of three.
    L = (cutoff-1)//3
    phase = norms['phase_norm']
    curvature = norms['curvature_norm']
    if phase >= degree+2:
        raise ValueError('The declared infinite exponential remainder does not contract')
    rows = [dict(power=0,curvature_split_index=L,
                 term_tail_upper_exact=str(norms['curvature_tails'][L]))]
    total = norms['curvature_tails'][L]
    phase_powers = [Q(1)]
    for j in range(1,degree+2):
        phase_powers.append(upward(phase_powers[-1]*phase))
    for m in range(1,degree+1):
        best = curvature*phase_powers[m]
        best_index = None
        for a in range(L+1):
            phase_index = (L-a)//m
            value = (norms['curvature_tails'][a]*phase_powers[m]
                +m*curvature*phase_powers[m-1]*norms['phase_tails'][phase_index])
            if value < best:
                best,best_index = value,a
        term = upward(best/factorial(m))
        total = upward(total+term)
        rows.append(dict(power=m,curvature_split_index=best_index,
                         all_Wiener_norm_bound_used=(best_index is None),
                         term_tail_upper_exact=str(term)))
    remainder = upward(curvature*phase_powers[degree+1]/factorial(degree+1)
                        /(1-phase/Q(degree+2)))
    second = upward(total+remainder)
    return dict(absolute_material_u_frequency_cutoff=cutoff,
        exponential_finite_degree=degree,complete_Taylor_terms=rows,
        infinite_Taylor_remainder_upper_exact=str(remainder),
        Gamma_second_derivative_tail_upper_exact=str(second),
        Gamma_first_derivative_tail_upper_exact=str(upward(second/(cutoff+1))),
        Gamma_position_tail_upper_exact=str(upward(second/(cutoff+1)**2)),
        Gamma_second_derivative_tail_upper_display=float(second))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--curvature-report',type=Path,required=True)
    parser.add_argument('--curvature-report-sha256',required=True)
    parser.add_argument('--outdir',type=Path,required=True)
    parser.add_argument('--cutoffs',nargs='+',type=int,default=[97,145,193,289,577])
    parser.add_argument('--exponential-degree',type=int,default=16)
    args = parser.parse_args()
    out=args.outdir.resolve()
    if (out==REPO or REPO in out.parents or out.exists()
            or not args.cutoffs or any(k<3 or k>3000 for k in args.cutoffs)
            or not 8<=args.exponential_degree<=32
            or sha(CURVATURE_SOURCE)!=CURVATURE_SOURCE_SHA
            or sha(args.curvature_report)!=args.curvature_report_sha256):
        raise ValueError('The explicitly bound true-curvature input or fresh scratch contract differs')
    started=time.monotonic()
    core=module('_held10_wiener_actual_curvature_bound',CURVATURE_SOURCE)
    if sha(core.READER)!=core.READER_SHA or sha(core.BOUND)!=core.BOUND_SHA:
        raise ValueError('The original complete metric-failing source contract changed')
    contour=json.loads(args.curvature_report.read_text())
    for path,expected in contour['source_hashes'].items():
        if sha(path)!=expected:
            raise ValueError('A bound actual curvature calculation source changed')
    prior_path=Path(contour['prior_tail_report'])
    if sha(prior_path)!=contour['prior_tail_report_sha256']:
        raise ValueError('The full R102 report identity changed')
    prior=json.loads(prior_path.read_text())
    reader=module('_held10_wiener_actual_returned_reader',core.READER)
    source=Path(contour['source_run']).resolve()
    actual=reader.returned_core_source(source)
    coefficients=[Q.from_float(float(x)) for x in actual['raw_return']['core_summary']['physical_parameters']]
    if (contour['schema']!='actual_r4_true_material_curvature_contour_convolution_tail_v1'
            or contour['source_run_sha256']!=sha(source)
            or contour['source_settings']!=actual['core_settings']
            or contour['raw_sha256']!=actual['raw_return']['sha256']
            or contour['physical_sha256']!=actual['physical_sha256']
            or contour['original_window_r']!=4 or contour['current_window_or_coefficients_changed']
            or contour['complete_support_coefficients_exact']!=list(map(str,coefficients))
            or prior['source_run_sha256']!=sha(source)
            or prior['complete_support_coefficients_exact']!=list(map(str,coefficients))):
        raise ValueError('The actual complete unchanged r4 source identity differs')
    old=next(row for row in prior['window_cases'] if row['r']==4 and row['source_window_unchanged'])
    old_tails={row['absolute_material_u_frequency_cutoff']:row for row in old['finite_material_frequency_tails']}
    norms=build_norms_and_tails(core,coefficients,actual['core_settings'],old,contour,max(args.cutoffs))
    results=[]
    for cutoff in args.cutoffs:
        if cutoff not in old_tails:
            raise ValueError('Compare only a previously paid R102 cutoff')
        row=position_tail(norms,cutoff,args.exponential_degree)
        old_bound=Q(old_tails[cutoff]['derivatives'][2]['Gamma_uniform_Euclidean_tail_upper_exact'])
        current=Q(row['Gamma_second_derivative_tail_upper_exact'])
        row.update(prior_R102_second_derivative_tail_upper_display=float(old_bound),
            new_bound_strictly_smaller=current<old_bound,
            upper_bound_ratio_display=float(current/old_bound))
        results.append(row)
    report=dict(schema='actual_r4_true_position_complete_Wiener_exponential_tail_v1',
        source_role=contour['source_role'],source_run=str(source),source_run_sha256=sha(source),
        raw_sha256=actual['raw_return']['sha256'],physical_sha256=actual['physical_sha256'],
        actual_source_metric=actual['prefix_audit']['metric_l1'],source_declared_accepted=False,
        curvature_report=str(args.curvature_report.resolve()),curvature_report_sha256=sha(args.curvature_report),
        prior_tail_report=str(prior_path),prior_tail_report_sha256=sha(prior_path),
        source_hashes={str(p.resolve()):sha(p) for p in (Path(__file__),CURVATURE_SOURCE,core.READER,core.BOUND)},
        source_modes=actual['modes'],source_settings=actual['core_settings'],original_window_r=4,
        exact_curvature_mean=1,curvature_range_lower_exact=str(norms['lower']),
        curvature_range_upper_exact=str(norms['upper']),variance_upper_exact=str(norms['variance']),
        phase_Wiener_norm_upper_exact=str(norms['phase_norm']),
        curvature_Wiener_norm_upper_exact=str(norms['curvature_norm']),
        curvature_Wiener_L2_head_modes=norms['curvature_norm_head'],
        inverse_square_series_complete_head=norms['inverse_square_sum_head'],
        original_core_and_window_or_coefficients_changed=False,
        complete_true_position_exponential_reconstruction_included=True,
        arithmetic='exact Fraction; optional dyadic rounding and square roots are outward upper endpoints',
        curvature_value_tail_majorants_exact=list(map(str,norms['curvature_tails'])),
        phase_primitive_tail_majorants_exact=list(map(str,norms['phase_tails'])),
        complete_position_tail_bounds=results,
        finite_GL_or_independent_supplied_jets_error_paid=False,
        computational_psi_composition_or_Gram_error_paid=False,
        actual_curve_sampled=False,Jacobian_BVP_or_native_called=False,
        seconds=time.monotonic()-started,maximum_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    out.mkdir(parents=True,exist_ok=False)
    destination=out/'report.json';destination.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print(json.dumps(dict(report=str(destination),report_sha256=sha(destination),source_sha256=sha(__file__),
        phase_Wiener_norm_upper_display=float(norms['phase_norm']),
        curvature_Wiener_norm_upper_display=float(norms['curvature_norm']),
        scalar_summary=[dict(cutoff=row['absolute_material_u_frequency_cutoff'],
            Gamma_second_tail_upper=row['Gamma_second_derivative_tail_upper_display'],
            ratio_to_R102=row['upper_bound_ratio_display'],strictly_smaller=row['new_bound_strictly_smaller'])
            for row in results],seconds=report['seconds'],maximum_rss_KiB=report['maximum_rss_KiB'],
        Jacobian_BVP_or_native_called=False)))


if __name__=='__main__':
    main()
