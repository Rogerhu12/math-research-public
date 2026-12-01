"""Both frequency signs in the reflected T_w I tail, on the actual normalized lift."""
import argparse
import gzip
import hashlib
import json
import subprocess
from fractions import Fraction
from pathlib import Path

from flint import arb, ctx


def A(x):
    q = Fraction(x)
    return arb(q.numerator) / q.denominator


def digest(data):
    return hashlib.sha256(data).hexdigest()


def require(test, label):
    if not test:
        raise ValueError(label)


def complete_tail(m, cut, peak, expected, weights):
    # h=k-j, other multiplier harmonic t=k+j. Each k>cut, 1<=j<=m once.
    limit = 4096 + 2*m
    p = [1] * (limit + 2*m + 1)
    p[peak] = 8
    rows = [arb(0) for _ in range(limit + 1)]
    summable = arb(0)
    for j in range(1, m + 1):
        w = A(Fraction(1, 16*j*j))
        summable += w
        for h in range(cut + 1 - j, limit + 1):
            t = h + 2*j
            a, b = weights[h], weights[t]
            pair = w*(a*p[h] + b*p[t])
            rows[h] += a*pair/p[h]
            if t <= limit:
                rows[t] += b*pair/p[t]
    finite = max(rows, key=lambda x: float(x.mid()))
    bound = A(expected)
    # Assert every row strictly. No reliance on above floating diagnostic ordering.
    require(all(v < bound**2 for v in rows), 'finite two-sign row comparison')
    # h>limit has only neighbors >=4097, hence p=1 throughout that row.
    require(4*summable*weights[4097]**2 < bound**2, 'infinite two-sign row comparison')
    return {'upper':expected, 'finite_max_sqrt':str(finite.sqrt()),
            'infinite_upper':str((4*summable*weights[4097]**2).sqrt())}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', type=Path, required=True)
    parser.add_argument('--work', type=Path, required=True)
    args = parser.parse_args()
    ctx.prec = 256
    topic = args.repo/'topics/visible-flex-exact-nearby'
    source = (args.work/'normalized-lift.json').read_bytes()
    require(digest(source) == 'b63c7dbb532267125cc323ced428ca8edb24e2e4a87bb3f3e638b664f466ab46',
            'original complete signed finite solve and geometry receipt')
    rho = (arb(5831714953207175)+arb(5).sqrt())/21212218271020390
    W = arb(12044)/arb(2).sqrt()
    weights = [arb(0)]
    for h in range(1, 4096 + 4*96 + 1):
        sin_inverse = 1/abs((arb.pi()*h*rho).sin()) if h <= 4096 else 136*h
        weights.append(W*sin_inverse/(4*h)**3)
    result = {f'{m}/{cut}':complete_tail(m,cut,peak,upper,weights)
              for m,cut,peak,upper in ((96,106,40,'.003647'),(64,90,40,'.003497'),
                                        (96,104,11,'.006014'))}
    manifest = (topic/'notes/2026-11-26-reflected-waist-rows-inputs.json').read_bytes()
    require(digest(manifest) == 'be8da3e31973d9c3725a4dcb4834287a1add06121e3853ea4308b08b656fac05',
            'complete original angle receipt manifest')
    native = next(r for r in json.loads(manifest)['historical_inputs'] if r['role']=='H_native')
    plain = subprocess.check_output(['git','-C',str(args.repo),'show',native['commit']+':'+native['path']])
    require(len(plain) == native['bytes'] and digest(plain) == native['sha256'], 'original chart')
    hs = [A(abs(Fraction(x))) for x in json.loads(gzip.decompress(plain))['exact_H_sine_coefficients'][:4]]

    def far(m, n, tau):
        tau = A(tau)
        mass = [v*(4*j*tau).exp() for j,v in enumerate(hs,1)]
        deriv = sum(4*j*v for j,v in enumerate(mass,1))
        shift = (A('.0000111')+A('1.017')*A('.000000246')*4*m)/A('.983').sqrt()
        return shift+(1+deriv)*(4*m*sum(mass)-4*(n+1-m)*tau).exp()

    for n,m,t1,t2,upper in ((112,104,'.39','.29','.0111'),(120,106,'.42','.36','.00386')):
        raw = far(96,n,t1)+A('1.335')*far(m,n,t2)/4+A('1.017').sqrt()*A(result[f'96/{m}']['upper'])
        require(raw < A(upper), 'full raw transported difference')
    require((A('.003497')**2+(A('1.335')/260)**2).sqrt() < A('.006214'), 'full 96-input split')
    output = {'source':digest(Path(__file__).read_bytes()), 'original_finite_solve':digest(source),
              'both_signs':result,'w_96_to_above90':'.006214','unscaled_chart_B_above112':'.0111',
              'unscaled_chart_B_above120':'.00386'}
    blob = (json.dumps(output,sort_keys=True,separators=(',',':'))+'\n').encode()
    (args.work/'reflected-multiplier.json').write_bytes(blob)
    print(len(blob),digest(blob),flush=True)


if __name__ == '__main__':
    main()
