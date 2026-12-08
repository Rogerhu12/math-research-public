"""R1402. Independent original waist controls, exact Fourier product and curvature.

Run python whole_d2_waist_curvature.py without any input files.
An optional authentic R1312 collar.json compares every reconstructed coefficient.
The three original SHA256 identities and the extraction rules are given below.
"""
import argparse
import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path

IDENTITY = '10f7c47a9aa767fee2e32ff3d6d15bbb9ca6daa513f2af03a38dff38cdfc136f'


# step3.json SHA256 2286d5e9dfd3081c49b362f468b9321b6dede173c3cad763441ed7627ec2fc9d,
# from run 47206025779, artifact 15776480436. For axes y,z these are the
# original first clamped meridional control of each odd angular row k=1,3,...,25.
NATIVE = (
    (
        '-21776432066515/35184372088832',
        '-1214676225693/35184372088832',
        '-121974879121/8796093022208',
        '-70398416159/8796093022208',
        '-241832916709/35184372088832',
        '-89668700449/17592186044416',
        '-30639724839/8796093022208',
        '-43357524189/17592186044416',
        '-63531756187/35184372088832',
        '-7573652145/17592186044416',
        '26181652481/35184372088832',
        '11418430751/35184372088832',
        '-417949275/2199023255552',
    ),
    (
        '17645095989365/17592186044416',
        '135206711453/2199023255552',
        '1025339542537/35184372088832',
        '139268268041/17592186044416',
        '40065181469/8796093022208',
        '34271319395/17592186044416',
        '53239905577/35184372088832',
        '20148235077/35184372088832',
        '30065122945/35184372088832',
        '36393364501/17592186044416',
        '16170570479/35184372088832',
        '-49653126147/35184372088832',
        '17517259123/35184372088832',
    ),
)
# shape4.json SHA256 2228f6f49b0cd472b9d6dd6f30416b88d619de726d5a3694a0df3b78708da11b,
# from run 47233290736, artifact 15788110867. These are the ten original
# independent waist coefficients after the internal meridional controls.
RADIAL = (
    '6434430488144917/2305843009213693952',
    '-2853461379591669/1152921504606846976',
    '-446428656268375/576460752303423488',
    '5515662517572959/9223372036854775808',
    '6012618822089915/9223372036854775808',
    '-3062632973370561/18446744073709551616',
    '6604216400233453/73786976294838206464',
    '-3495159007306075/18446744073709551616',
    '3855527182184985/36893488147419103232',
    '-3772412722555057/36893488147419103232',
)


def waist():
    # Native basis degree 26. Radial multiplier degree 11 in 2u.
    e = [F(1)] + [F(0)]*11
    for j, a in enumerate(map(F, RADIAL)):
        e[j] += a
        e[j+2] -= a
    result = [[F(0)]*49 for _ in range(3)]
    for axis, row in enumerate(NATIVE, start=1):
        for k, a in zip(range(1, 26, 2), map(F, row)):
            for j, b in enumerate(e):
                v = a*b/2
                result[axis][k+2*j] += v
                d = k-2*j
                result[axis][abs(d)] += v if axis == 2 or d > 0 else -v
    return result


def multiply(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    c[i+j] += x*y/2
                    c[abs(i-j)] += x*y/2
    return c


def difference(a, scale, b):
    return [(a[i] if i < len(a) else 0) - scale*(b[i] if i < len(b) else 0)
            for i in range(max(len(a), len(b)))]


def integer_bernstein(c):
    # T_j(2u-1) power coefficients on [0,1].
    while c and c[-1] == 0:
        c.pop()
    n = len(c) - 1
    cs = [F(0)] * (n+1)
    prev, cur = [], [1]
    for x in c:
        for i, a in enumerate(cur):
            cs[i] += x*a
        nxt = [0] * (len(cur)+1)
        for i, a in enumerate(cur):
            nxt[i] -= 2*a
            nxt[i+1] += 4*a
        if not prev:
            nxt = [-1, 2]
        else:
            for i, a in enumerate(prev):
                nxt[i] -= a
        prev, cur = cur, nxt
    d = [c/math.comb(n, i) for i, c in enumerate(cs)]
    d = [sum(d[i]*math.comb(j,i) for i in range(j+1)) for j in range(n+1)]
    scale = math.lcm(*(z.denominator for z in d))
    return [int(z*scale) for z in d]


def prove_positive(c):
    work = [(integer_bernstein(c), 0)]
    boxes = depth = 0
    while work:
        row, level = work.pop()
        boxes += 1
        depth = max(depth, level)
        if min(row) > 0:
            continue
        if max(row) <= 0 or level >= 30:
            raise ArithmeticError('positivity failed')
        n = len(row)-1
        left, right = [row[0] << n], [row[-1] << n]
        for power in range(n-1, -1, -1):
            row = [a+b for a,b in zip(row, row[1:])]
            left.append(row[0] << power)
            right.append(row[-1] << power)
        work.extend([(left, level+1), (right[::-1], level+1)])
    return boxes, depth


def value(a, x):
    prev, cur = 1, x
    result = a[0]
    for z in a[1:]:
        result += z*cur
        prev, cur = cur, 2*x*cur-prev
    return result


def main(path):
    X, Y, Z = waist()
    if path is not None:
        data = Path(path).read_bytes()
        if hashlib.sha256(data).hexdigest() != IDENTITY:
            raise ValueError('wrong archived collar')
        rows = [list(map(F, c)) for c in json.loads(data)['pieces'][0]['coefficients'][0]]
        if rows != [X, Y, Z]:
            raise ArithmeticError('archived Fourier spectrum differs')
        print('archived 3 by 49 native coefficients exactly reproduced')
    if any(X) or any(Y[::2]) or any(Z[::2]) or len(Y) != len(Z):
        raise ValueError('wrong Fourier parity')
    kmax = len(Y)-1
    S, P = [F(0)]*(2*kmax+1), [F(0)]*(2*kmax+1)
    for i in range(1, kmax+1, 2):
        for j in range(1, kmax+1, 2):
            T, U = i*j*Y[i]*Y[j]/2, i*j*Z[i]*Z[j]/2
            V, W = -i*j*j*Y[i]*Z[j]/2, -i*j*j*Z[i]*Y[j]/2
            S[abs(i-j)] += T+U
            S[i+j] += T-U
            P[abs(i-j)] += V+W
            P[i+j] += V-W
    S, P = S[::2], P[::2]     # x=cos(2u)
    T, W = multiply(P, P), multiply(multiply(S, S), S)
    lo, hi = F(9644,1000000), F(388730,100000)
    print('positivity S, P, P²-lo²S³, hi²S³-P²',
          prove_positive(S[:]), prove_positive(P[:]),
          prove_positive(difference(T, lo*lo, W)),
          prove_positive(difference([hi*hi*x for x in W], 1, T)))
    x = F(75735,100000)
    squared = value(P,x)**2/value(S,x)**3
    if not squared < F(96443,10000000)**2:
        raise ArithmeticError('flat point not certified')
    peak_x = F(97,100)
    if value(P,peak_x)**2 <= F(38872,10000)**2 * value(S,peak_x)**3:
        raise ArithmeticError('high-curvature point not certified')
    print('at cos(2u)=.97, |n|>3.8872; 10/|n|<',float(10/F(38872,10000)))
    c = F(3892155,1000000)
    print('full signed outward n between -3.88730 and -.009644;',
          'at cos(2u)=.75735 |n|<.0096443; C=3.892155 k0 upper',float(c*F(96443,10000000)))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('collar', nargs='?')
    main(parser.parse_args().collar)

