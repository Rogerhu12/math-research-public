"""Evaluate the frozen native finite Fourier / RK4 maps in extended precision."""
import argparse
import gzip
import json
from pathlib import Path

import numpy as np


def evaluate(data, point, scalar, root_tolerance):
    cosine = np.array(data['cs'], dtype=scalar)
    sine = np.array(data['sn'], dtype=scalar)
    modes = 2 * np.arange(1, sine.shape[1] + 1, dtype=scalar)
    count, M = sine.shape
    sq2, sq12 = map(scalar, (data['sq2'], data['sq12']))
    mu = scalar(point['mu'])
    eye = np.eye(M + 1, dtype=scalar)
    root_stats = []
    # Keep the literal binary64 inputs of the original evaluated geometry.
    def field(y, geometry):
        r, w, w2, E, dr = (scalar(geometry[k]) for k in ('r', 'w', 'w2', 'E', 'drdx'))
        Q, pi = y[:M], y[M:]
        p = -modes * r**3 * Q / (sq2 * w)
        P = sine @ p
        Pt = cosine[:, 1:] @ (modes * p)
        target = np.r_[scalar(0), (sq12 * mu / (sq2 * r**4 * w2)) * pi]
        L = target.copy()
        def root_eval(L):
            Lv = cosine @ L
            K = Lv - Pt
            T = 2 * K + K*K + E * P*P
            u = w2 * T
            D, S, A = 1-u, 1-w2*P*P, 1+Lv+w2*Pt
            if min(D.min(), S.min(), A.min()) <= .01:
                raise ArithmeticError('positive-root domain exceeded')
            sd = np.sqrt(D)
            fc = u*(2+sd)/(2*sd*(1+sd)**2)
            gc = w2*(P*P + S*T/(1+sd))/(S*sd)
            quad = .5*(K*K+E*P*P) + K*Pt + T*fc + (1+K)*Pt*gc
            F = (L + (cosine.T @ quad) / count) - target
            scale = max(scalar(1e-300), np.abs(quad).max(), np.abs(target).max())
            return np.abs(F).max(), scale, F, Lv, K, u, S, sd, A
        for it in range(30):
            err, scale, F, Lv, K, u, S, sd, A = root_eval(L)
            if err <= root_tolerance * scale:
                break
            am = Lv + w2*Pt
            bm = am + (1+am)*np.expm1(-scalar(1.5)*np.log1p(-u))
            B = eye + (cosine.T @ (cosine*bm[:, None])) / count
            # The correction is refined against a residual in scalar precision.
            step = np.linalg.solve(B.astype(float), F.astype(float)).astype(scalar)
            for j in range(20):
                trial = L - step * scalar(2)**(-j)
                try:
                    new_error = root_eval(trial)[0]
                except ArithmeticError:
                    continue
                if new_error < err or new_error <= root_tolerance*scale:
                    L = trial
                    break
            else:
                raise ArithmeticError('angular root stalled')
        else:
            raise ArithmeticError('angular root iteration limit')
        root_stats.append((float(err/scale), it, float(A.min())))
        linear_flux = -modes * L[1:] + (modes*modes-1)*p
        U = sine @ linear_flux
        nonlinear = (sine.T @ (U * ((K+u/(1+sd)+w2*P*P*sd)/(S*sd)))) / count
        sigma = dr/r
        pref = sq2 * r**3 * dr * w2 / (sq12*mu)
        return np.r_[sigma*((modes*modes-4)*Q+sq2*w*L[1:]/r**3),
                     4*sigma*pi+pref*modes*(linear_flux+nonlinear)]
    y = np.array(point['source'], dtype=scalar)
    grid = point['grid']
    for k, (left, mid, right) in enumerate(point['fields']):
        h = scalar(grid[k+1] - grid[k])
        a=field(y, left)
        b=field(y+h*a/2, mid)
        c=field(y+h*b/2, mid)
        d=field(y+h*c, right)
        y += h*(a+2*b+2*c+d)/6
    y[M:] /= scalar(point['portRatio'])
    res = y - np.array(point['target'], dtype=scalar)
    scale = scalar(point['scale'])
    normalized = res/scale
    native = np.array(point['native_residue'], dtype=scalar)/scale
    return dict(stage=point['n'], signed_pi60=float(normalized[61]),
                native_pi60=float(native[61]), delta_from_native=float(np.max(np.abs(normalized-native))),
                norm=float(np.abs(normalized).max()), angular_max_relative=max(v[0] for v in root_stats),
                minA=min(v[2] for v in root_stats), root_iterations=max(v[1] for v in root_stats),
                field=[float(v) for v in normalized])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('capsule', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    data = json.load(gzip.open(args.capsule))
    assert np.finfo(np.longdouble).nmant >= 63
    result = dict(mantissa_bits=int(np.finfo(np.longdouble).nmant+1), runs={})
    for label, scalar, tolerance in [('binary64', np.float64, 8e-14),
                                    ('extended_native_stop', np.longdouble, 8e-14),
                                    ('extended_tight', np.longdouble, 3e-18)]:
        result['runs'][label] = []
        for p in data['points']:
            record=evaluate(data,p,scalar,scalar(tolerance))
            result['runs'][label].append(record)
            print(label, {k:v for k,v in record.items() if k!='field'},flush=True)
        args.output.write_text(json.dumps(result, indent=1)+'\n')


if __name__ == '__main__':
    main()
