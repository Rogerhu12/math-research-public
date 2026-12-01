#!/usr/bin/env python3
"""Recover the resolved q151 phase-torque spectrum from the published 0.1-degree CSV.
Run in the engineering directory with: python scripts/check_phase_spectrum.py
No numerical packages or original geometry arrays are required.
"""
import argparse
import csv
import hashlib
import json
import math
import os
from pathlib import Path
import tempfile


ROOT = Path(__file__).resolve().parents[1]
FINE = ROOT / 'results' / 'runs' / '46709564962' / 'phase-fine'
CSV_NAME = 'phase_q151_n512_g4.csv'
EXPECTED_SHA256 = 'bc98b1a588a998f18849288eb805edc723bf4865e59b60c564ee5f4f4daa7bd9'


def read_torque(curve, manifest):
    raw = curve.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    meta = json.loads(manifest.read_text(encoding='utf-8'))
    if (str(meta['run_id']) != '46709564962' or digest != EXPECTED_SHA256
            or digest != meta['hashes'][CSV_NAME]):
        raise ValueError('Input does not match the archived phase-fine receipt')
    reader = csv.DictReader(raw.decode('utf-8').splitlines())
    points = [(float(r['alpha_deg']), float(r['dU_dalpha_Nm'])) for r in reader]
    if len(points) != 3601 or any(abs(a-i/10) > 1e-10 for i,(a,_) in enumerate(points)):
        raise ValueError('The expected 0, 0.1, ..., 360-degree grid is missing')
    if abs(points[0][1]-points[-1][1]) > 1e-12:
        raise ValueError('The published torque does not close periodically')
    return points[:-1], digest, meta


def spectrum(points, max_mode):
    n = len(points)
    angles = [math.radians(a) for a,_ in points]
    torque = [v for _,v in points]
    coefficients = []
    # Sign convention: torque = c_0 + sum_m [c_m cos(m alpha) + s_m sin(m alpha)].
    # The archived curve is evaluated from 512 source DFT slots, whose frequencies
    # have absolute value at most 256, including the real Nyquist contribution.
    for mode in range(max_mode+1):
        factor = (1 if mode == 0 else 2)/n
        cosine = factor*math.fsum(y*math.cos(mode*a) for a,y in zip(angles,torque))
        sine = factor*math.fsum(y*math.sin(mode*a) for a,y in zip(angles,torque))
        coefficients.append((mode,cosine,sine))
    return angles, torque, coefficients


def audit(points, digest, archive):
    highest = 256
    angles, torque, coefficients = spectrum(points, highest)
    leading = coefficients[2][2]
    tail = [(m,m*abs(s)/2) for m,_,s in coefficients if m > 2 and m%2 == 0]
    L = leading-math.fsum(cost for _,cost in tail)
    L34 = leading-math.fsum(cost for m,cost in tail if m <= 34)
    odd_noise = math.fsum(math.hypot(c,s) for m,c,s in coefficients if m%2)
    cos_noise = math.fsum(abs(c) for m,c,_ in coefficients if m%2 == 0)
    projected = [(m,s) for m,_,s in coefficients if m >= 2 and m%2 == 0]
    max_error = 0.0
    max_error_projected = 0.0
    for a,y in zip(angles,torque):
        recovered = math.fsum(c*math.cos(m*a)+s*math.sin(m*a) for m,c,s in coefficients)
        sym = math.fsum(s*math.sin(m*a) for m,s in projected)
        max_error = max(max_error,abs(recovered-y))
        max_error_projected = max(max_error_projected,abs(sym-y))
    if not (.102480 < L < .102482 and .167090 < leading < .167094
            and odd_noise+cos_noise < 1e-12 and max_error < 1e-12):
        raise ValueError('Unexpected reconstructed torque spectrum')
    return {
        'schema': 'q151-resolved-phase-torque-audit-v1',
        'input': {'source_run_id': str(archive['run_id']), 'source_commit': archive['source_sha'],
                  'source_job': archive['job'], 'file': CSV_NAME, 'sha256': digest,
                  'column': 'dU_dalpha_Nm', 'units': 'N m per radian of phase (generalized torque in N m)'},
        'grid': {'source_angle_count': 512, 'native_span_gauss_order': 4,
                 'csv_rows': len(points)+1, 'distinct_phases': len(points),
                 'step_deg': 0.1, 'omitted_duplicate_deg': 360, 'max_abs_mode': highest},
        'method': 'Direct trigonometric DFT of published external torque, including mode 256. '
                  'Project onto even angular modes, sine component only, using the half-turn '
                  'period and reflection symmetry of the ideal reference-A prescribed path.',
        'sin2_coefficient_Nm': leading,
        'lower_coefficient_Nm': L,
        'lower_coefficient_through_m34_Nm': L34,
        'm36_to_256_weighted_penalty_Nm': math.fsum(cost for m,cost in tail if m>34),
        'odd_modes_amplitude_sum_Nm': odd_noise,
        'even_modes_cosine_amplitude_sum_including_dc_Nm': cos_noise,
        'discarded_components_uniform_upper_estimate_Nm': odd_noise+cos_noise,
        'max_abs_full_DFT_vs_csv_at_3600_points_Nm': max_error,
        'max_abs_projected_vs_csv_at_3600_points_Nm': max_error_projected,
        'domain': '0 < alpha < pi/2 in radians. Half-turn/quarter-interval extension by symmetry.',
        'inequality': 'For the symmetry-projected resolved trigonometric polynomial, '
                      'tau(alpha) >= L sin(2 alpha), where '
                      'L = s_2 - sum_even_m>=4 (m/2)|s_m|. '
                      'Uses |sin(kx)| <= k sin(x) for k integer, 0 <= x <= pi.',
        'scope': 'Numerical certificate for this symmetry-projected, resolved Fourier polynomial. '
                 'Ordinary double arithmetic, without interval rounding or a bound on unrepresented '
                 'continuum harmonics. Only applies to the uniform prescribed reference-A path.',
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--curve', type=Path, default=FINE/CSV_NAME)
    p.add_argument('--manifest', type=Path, default=FINE/'run.json')
    p.add_argument('--output', type=Path, default=ROOT/'results'/'phase_spectrum_audit.json')
    args = p.parse_args()
    result = audit(*read_torque(args.curve,args.manifest))
    data = json.dumps(result, indent=2, allow_nan=False)+'\n'
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=args.output.parent, delete=False) as f:
        tmp = Path(f.name)
    try:
        tmp.write_text(data, encoding='utf-8')
        os.chmod(tmp,0o644)
        tmp.replace(args.output)
    finally:
        tmp.unlink(missing_ok=True)
    print(data,end='')


if __name__ == '__main__':
    main()
