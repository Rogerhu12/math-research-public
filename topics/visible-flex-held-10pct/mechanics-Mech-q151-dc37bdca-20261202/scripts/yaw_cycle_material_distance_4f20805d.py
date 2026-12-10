"""Compare the zero-energy motion to F(-theta) on the natural material equator.
Default: small JSON with three quadratures. --cycle: uncompressed 16 x 145 CSV to stdout.
"""
import argparse
import csv
import json
import sys
from cmath import exp
from hashlib import sha256
from math import pi, cos, sin, fsum, sqrt
from pathlib import Path

root = Path(__file__).resolve().parents[1] / 'results'


def read(path, key):
    data = (root / path).read_bytes()
    if sha256(data).hexdigest() != key:
        raise ValueError(path)
    return data


doc = json.loads(read('runs/48591541087/extension-1-H150-short-axis-tangency-check-the-natural-support-against-material-jets/'
                      'output/actual_H150_zero_yaw_waist_support.json',
                      'bf6d2f2ade95ecf196d5b566c667beafaab2e61a1a885d2f34038d32b69273f1'))
waist = read('H150_yaw_only_two_tangencies_4f20805d.csv',
             '641e5e5a176cb87203a8dbed29992050a57d20f30efece9181b93a8cdcb58c71')
modes = list(zip(doc['n'],doc['c'],strict=True))
if not (doc['ready'] and sum(abs(c)*(j*j-1) for j,c in modes)<1):
    raise ValueError('Material angle map needs a positive derivative')
length = 150 / doc['height']


def position(u):
    lo,hi = 0., 2*pi
    for _ in range(56):
        phi = (hi+lo)/2
        material = phi + fsum((1-j*j)*c*sin(j*phi)/j for j,c in modes)
        if material < u:
            lo = phi
        else:
            hi = phi
    phi = (hi+lo)/2
    h = 1 + fsum(c*cos(j*phi) for j,c in modes)
    dh = -fsum(j*c*sin(j*phi) for j,c in modes)
    return length*exp(1j*phi)*complex(h,dh)


angles = list(range(0,91,5))


def measure(n):
    if n % 72:
        raise ValueError('use integer shifts')
    x = [position(2*pi*i/n) for i in range(n)]
    c = 2*fsum((v*exp(-2j*pi*i/n)).real*cos(4*pi*i/n) for i,v in enumerate(x))/n
    # Remove center and upper yaw. X is then stationary, F(-theta) has argument u+theta.
    def distance(theta):
        r = exp(-1j*pi*theta/180)
        shift = theta*n//360
        return sqrt(fsum(abs(v-r*x[(i+shift)%n])**2 for i,v in enumerate(x))/n)
    return c, [distance(theta) for theta in angles]


def summarize():
    levels = [144,288,576]
    C,D = zip(*(measure(n) for n in levels))
    if any(v[0] != 0 or min(v[1:])<=0 for v in D):
        raise ValueError('unexpected zero rotation or period')
    errors = [max(abs(x-y)/y*100 for x,y in zip(a[1:],b[1:])) for a,b in zip(D,D[1:])]
    # Project the displacement to e_r(u), then retain just the radial second harmonic.
    bounds = [[sqrt(2)*abs(c*sin(pi*a/180)) for a in angles] for c in C]
    ratios = [x/y for dist,limit in zip(D,bounds) for x,y in zip(dist[1:],limit[1:])]
    if min(ratios)<1:
        raise ValueError('RMS below radial projection')
    print(json.dumps(dict(radial_bound_mm_finest=bounds[-1], rms_over_bound_range=[min(ratios),max(ratios)],
                          theta_deg=angles, equator_points=levels, natural_radial_second_harmonic_mm=C,
                          registered_equator_rms_mm=D, max_adjacent_pct_excluding_zero=errors),
                     allow_nan=False,separators=(',',':')))


def history():
    c,d = measure(576)
    pose = {(float(x['h_mm']),float(x['theta_deg'])):x for x in csv.DictReader(waist.decode().splitlines())}
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow(('h_mm','gap','lower_pole','step','leg','theta_deg','tx_mm','ty_mm','material_alpha_deg',
                  'equator_C_mm','C_over_C0','equator_rms_vs_F_minus_theta_mm','normal_plus_N','normal_minus_N',
                  'torque_upper_Nm','torque_lower_Nm','Um_J','Ub_J','contact_J','springs_J','total_J',
                  'max_membrane_abs','max_outer_abs','max_inner_abs'))
    for gap in ('fixed','compliant'):
        for lower in ('free_yaw','synchronous'):
            for h in (.2,.4,.6,.8):
                for k in range(145):
                    theta = 5*min(k,144-k)
                    a = theta%180
                    folded = min(a,180-a)
                    p = pose[h,folded]
                    dx,dy = float(p['tx_mm']),float(p['ty_mm'])
                    if a>90:
                        dy = -dy
                    out.writerow([h,gap,lower,k,'outgoing' if k<=72 else 'return',theta,dx or 0,dy or 0,
                                  0,round(c,9),1,round(d[folded//5],9)]+[0]*12)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cycle',action='store_true',help='one continuous zero-pressure branch, 5 degree steps')
    history() if parser.parse_args().cycle else summarize()
