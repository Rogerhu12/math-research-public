#!/usr/bin/env python3
"""Exact contour/convolution tails for one actual complete material core.

The unchanged r=4 true curvature is bounded in physical material arclength.
The basis curvature Fourier integral is first changed to the normal angle,
where kappa0*du=dphi exactly. A rationally enclosed contour shift gives an
exponential coefficient majorant. The original degree-nine window is then
convolved with every basis-curvature frequency, including both infinite tails.
No curve/core sampling, Jacobian, BVP, native solve, input change, position
certificate or computational-psi Gram certificate occurs.
"""
import os
for _variable in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_variable] = '1'

import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from math import comb, factorial
from pathlib import Path
import resource
import sys
import time


HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
REPO = SCRIPTS.parents[2]
READER = HERE/'returned_core_finite_fourier_tail.py'
READER_SHA = '50bc22df04b166a85173d6dd3a02eeff10c856fa4031f0f0e0fc16a826338109'
BOUND = HERE/'true_material_core_finite_fourier_tail.py'
BOUND_SHA = 'cfcff38a76df3bd6dc01c3ed0d2c39d195a06cfc7f608c647d3937644619ac2d'
PI_LOWER = Q(333, 106)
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


def upward(value, bits=BITS):
    value = Q(value)
    if value < 0:
        raise ValueError('Positive majorants only')
    numerator = value.numerator*(1 << bits)
    return Q((numerator+value.denominator-1)//value.denominator, 1 << bits)


def sinh_upper(x):
    """Positive Taylor sum and a rigorously decreasing-ratio remainder."""
    x = Q(x)
    if x < 0:
        raise ValueError('Nonnegative sinh argument required')
    count = max(32, (x.numerator+x.denominator-1)//x.denominator+8)
    term, total = x, x
    for j in range(1, count+1):
        term *= x*x/Q((2*j)*(2*j+1))
        total += term
    first_omitted = term*x*x/Q((2*count+2)*(2*count+3))
    ratio = x*x/Q((2*count+4)*(2*count+5))
    if not 0 <= ratio < 1:
        raise ValueError('The declared positive-series tail does not contract')
    return upward(total+first_omitted/(1-ratio), bits=160), count


def exp_negative_upper(x):
    """Reciprocal of a positive partial exp series; no floating exp."""
    x = Q(x)
    if x <= 0:
        raise ValueError('A strictly positive strip exponent is required')
    term, total = Q(1), Q(1)
    for j in range(1, 49):
        term *= x/j
        total += term
    return upward(1/total)


def contour_candidates(coefficients):
    weights = [(9*(j+1)**2-1)*abs(a) for j, a in enumerate(coefficients)]
    candidates = []
    for numerator in (1, 2, 3, 4, 6, 8, 12, 16, 24, 32):
        eta = Q(numerator, 256)
        displacement = Q(0)
        maximum_terms = 0
        for j, weight in enumerate(weights, 1):
            enclosed, terms = sinh_upper(3*j*eta)
            displacement += weight*enclosed/(3*j)
            maximum_terms = max(maximum_terms, terms)
        delta = eta-displacement
        candidates.append(dict(eta_exact=str(eta), delta_lower_exact=str(delta),
            positive=delta > 0, sinh_largest_last_series_index=maximum_terms))
    positive = [row for row in candidates if row['positive']]
    if not positive:
        raise ValueError('This explicit finite strip grid did not produce a positive lower bound')
    best = max(positive, key=lambda row: Q(row['delta_lower_exact']))
    q3 = exp_negative_upper(3*Q(best['delta_lower_exact']))
    if not 0 < q3 < 1:
        raise ValueError('The exact positive-frequency geometric majorant does not contract')
    return candidates, best, q3


def geometric_moment(q, after, order):
    """Sum_{j>after} (3j)^order q^j, enclosed upward, order 0..2."""
    first = after+1
    reciprocal = 1/(1-q)
    if order == 0:
        bracket = reciprocal
    elif order == 1:
        bracket = first*reciprocal+q*reciprocal**2
    elif order == 2:
        bracket = first*first*reciprocal+2*first*q*reciprocal**2+q*(1+q)*reciprocal**3
    else:
        raise ValueError('Only value, first and second material derivatives are included')
    return upward(3**order*q**first*bracket)


class WindowMajorant:
    """Original complete r=4 window, indexed by physical frequencies 3*j."""
    def __init__(self, S, width, through):
        self.r = 4
        self.through = through
        self.mean = upward(3*(2*S+width)/(2*PI_LOWER))
        normalizer = 9*comb(8, 4)
        # U=1-W has twelve complete transition endpoints on [0,2*pi].
        self.jump_sums = {j:Q(12*normalizer*comb(4, j-5)*factorial(j-1))/width**j
                          for j in range(5, 10)}
        self.decay = {j+1:value/(2*PI_LOWER*3**(j+1))
                      for j,value in self.jump_sums.items()}
        self.coefficients = [self.mean]
        for n in range(1, through+1):
            by_jumps = sum((value/Q(n**power) for power,value in self.decay.items()), Q(0))
            by_variation = 1/(PI_LOWER*n)
            self.coefficients.append(upward(min(self.mean, by_variation, by_jumps)))
        self.tails = []
        for order in range(3):
            tail = [Q(0)]*(through+1)
            tail[-1] = self.power_tail(through, order)
            for n in range(through, 0, -1):
                tail[n-1] = upward(tail[n]+(3*n)**order*self.coefficients[n])
            self.tails.append(tail)
        self.norms = [upward(2*self.tails[s][0]+(self.mean if s == 0 else 0))
                      for s in range(3)]

    def power_tail(self, after, order):
        first = after+1
        total = Q(0)
        for power, value in self.decay.items():
            exponent = power-order
            if exponent <= 1:
                raise ValueError('The complete polynomial window tail must be summable')
            total += value*3**order*(Q(1,first**exponent)
                                     +Q(1,(exponent-1)*first**(exponent-1)))
        return upward(total)

    def positive_tail(self, after, order):
        if after < 0:
            raise ValueError('The supplied lower positive-mode index is invalid')
        return self.tails[order][after] if after <= self.through else self.power_tail(after, order)


def convolution_tail(window, q, cutoff, order):
    """Every positive/negative basis mode; no unreported finite truncation.

    The basis correction mu=kappa0-1 has zero mean and |mu_(3j)|<=q^|j|.
    For 1<=j<=k, use both shifted positive window tails. For all j>k,
    the complete weighted window norm and exact geometric moments suffice.
    """
    k = cutoff//3
    finite = Q(0)
    qpower = Q(1)
    for j in range(1, k+1):
        qpower = upward(qpower*q)
        shifted = Q(0)
        for t in range(order+1):
            shifted += comb(order,t)*(3*j)**(order-t)*(
                window.positive_tail(k-j,t)+window.positive_tail(k+j,t))
        finite = upward(finite+2*qpower*shifted)
    infinite = Q(0)
    for t in range(order+1):
        infinite += 2*comb(order,t)*window.norms[t]*geometric_moment(q,k,order-t)
    return upward(finite+infinite), upward(finite), upward(infinite)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--returned-run',type=Path,required=True)
    parser.add_argument('--prior-tail-report',type=Path,required=True)
    parser.add_argument('--prior-report-sha256',required=True)
    parser.add_argument('--outdir',type=Path,required=True)
    parser.add_argument('--cutoffs',nargs='+',type=int,default=[97,145,193,289,577])
    args = parser.parse_args()
    out = args.outdir.resolve()
    if out == REPO or REPO in out.parents or out.exists():
        raise ValueError('Use a fresh scratch output outside the repository')
    if (not args.cutoffs or any(c < 3 or c > 3000 for c in args.cutoffs)
            or sha(READER) != READER_SHA or sha(BOUND) != BOUND_SHA
            or sha(args.prior_tail_report) != args.prior_report_sha256):
        raise ValueError('The explicit complete prior input or finite cutoff contract differs')
    started = time.monotonic()
    reader = module('_held10_contour_returned_reader',READER)
    source = args.returned_run.resolve()
    actual = reader.returned_core_source(source)
    prior = json.loads(args.prior_tail_report.read_text())
    coefficients = [Q.from_float(float(x)) for x in actual['raw_return']['core_summary']['physical_parameters']]
    settings = actual['core_settings']
    lam,S,width,k = (Q.from_float(float(settings[key])) for key in
                   ('homotopy','halfwidth','transition','target_curvature'))
    if (prior['source_role'] != 'original_complete_BVP_RMS_BC_return_with_failed_metric_gate'
            or Path(prior['source_run']).resolve() != source
            or prior['source_run_sha256'] != sha(source)
            or prior['raw_sha256'] != actual['raw_return']['sha256']
            or prior['physical_sha256'] != actual['physical_sha256']
            or prior['source_settings'] != settings
            or prior['complete_support_coefficients_exact'] != list(map(str,coefficients))
            or prior['source_lambda_exact'] != str(lam)
            or (S,width,k) != (Q.from_float(.675),Q.from_float(.3),Q(1,2))
            or settings['curvature_blend'] != 1 or not 0 < lam <= 1):
        raise ValueError('The complete actual original r4 material-core identity differs')
    A = sum(((9*j*j-1)*abs(a) for j,a in enumerate(coefficients,1)),Q(0))
    if not 0 <= A <= Q(8,9):
        raise ValueError('This explicit true-core calculation retains the proved support box')
    old = next(row for row in prior['window_cases'] if row['r'] == 4 and row['source_window_unchanged'])
    J,TL = 2*S+width,2*PI_LOWER/3
    beta = min((TL-k*J)/(TL-J),(1/(1-A)-k)*J/(TL-J))
    if str(beta) != old['true_beta_upper_exact'] or str(A) != old['A_exact']:
        raise ValueError('The true normalization upper bound differs from the bound actual input')
    candidates,best,q3 = contour_candidates(coefficients)
    head = max(512,2*(max(args.cutoffs)//3))
    window = WindowMajorant(S,width,head)
    old_tails = {row['absolute_material_u_frequency_cutoff']:row for row in old['finite_material_frequency_tails']}
    result = []
    for cutoff in args.cutoffs:
        if cutoff not in old_tails:
            raise ValueError('Compare only a cutoff actually paid in the bound prior report')
        derivatives = []
        for order in range(3):
            base = upward(2*geometric_moment(q3,cutoff//3,order))
            win = upward(2*window.positive_tail(cutoff//3,order))
            conv,finite,infinite = convolution_tail(window,q3,cutoff,order)
            total = upward(base+lam*((1-k+beta)*win+conv))
            old_bound = Q(old_tails[cutoff]['derivatives'][order]['kappa_uniform_absolute_tail_upper_exact'])
            derivatives.append(dict(material_derivative=order,
                base_curvature_tail_upper_exact=str(base),window_tail_upper_exact=str(win),
                convolution_tail_upper_exact=str(conv),convolution_finite_shifted_part_exact=str(finite),
                convolution_infinite_basis_part_exact=str(infinite),
                actual_r4_true_curvature_tail_upper_exact=str(total),
                actual_r4_true_curvature_tail_upper_display=float(total),
                prior_R102_tail_upper_display=float(old_bound),
                new_bound_strictly_smaller=total<old_bound,
                upper_bound_ratio_display=float(total/old_bound)))
        result.append(dict(absolute_material_u_frequency_cutoff=cutoff,derivatives=derivatives))
    report=dict(schema='actual_r4_true_material_curvature_contour_convolution_tail_v1',
        source_role=prior['source_role'],source_run=str(source),source_run_sha256=sha(source),
        raw_sha256=actual['raw_return']['sha256'],physical_sha256=actual['physical_sha256'],
        actual_source_metric=actual['prefix_audit']['metric_l1'],source_declared_accepted=False,
        prior_tail_report=str(args.prior_tail_report.resolve()),prior_tail_report_sha256=sha(args.prior_tail_report),
        source_hashes={str(p.resolve()):sha(p) for p in (Path(__file__),READER,BOUND)},
        source_modes=actual['modes'],source_settings=settings,A_exact=str(A),
        complete_support_coefficients_exact=list(map(str,coefficients)),
        original_window_r=4,current_window_or_coefficients_changed=False,
        arithmetic='exact Fraction; each optional 128-bit dyadic rounding is upward; displays are not endpoints',
        strip_candidates=candidates,selected_contour=best,
        basis_frequency_3_geometric_ratio_upper_exact=str(q3),
        original_window_complete_jump_sums_exact={str(j):str(v) for j,v in window.jump_sums.items()},
        window_finite_positive_frequency_majorant_head=head,
        window_weighted_Wiener_norms_upper_exact=list(map(str,window.norms)),
        complete_tail_bounds=result,
        base_curvature_coefficient_identity='kappa0_hat_n=(2*pi)^(-1)*integral exp(-i*n*u(phi)) dphi',
        full_true_position_or_tangent_exponential_reconstruction_paid=False,
        finite_GL_error_paid=False,computational_psi_or_Gram_error_paid=False,
        actual_curve_sampled=False,Jacobian_BVP_or_native_called=False,
        seconds=time.monotonic()-started,maximum_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    out.mkdir(parents=True,exist_ok=False)
    destination=out/'report.json'
    destination.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print(json.dumps(dict(report=str(destination),report_sha256=sha(destination),source_sha256=sha(__file__),
        selected_eta=best['eta_exact'],selected_delta_lower_display=float(Q(best['delta_lower_exact'])),
        scalar_summary=[dict(cutoff=row['absolute_material_u_frequency_cutoff'],
            value_tail_upper=row['derivatives'][0]['actual_r4_true_curvature_tail_upper_display'],
            value_bound_ratio_to_R102=row['derivatives'][0]['upper_bound_ratio_display'],
            second_tail_upper=row['derivatives'][2]['actual_r4_true_curvature_tail_upper_display'],
            second_bound_ratio_to_R102=row['derivatives'][2]['upper_bound_ratio_display'])
            for row in result],seconds=report['seconds'],maximum_rss_KiB=report['maximum_rss_KiB'],
        Jacobian_BVP_or_native_called=False)))


if __name__ == '__main__':
    main()
