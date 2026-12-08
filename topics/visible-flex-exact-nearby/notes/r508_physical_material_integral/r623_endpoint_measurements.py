"""Certify signed R623 measurements on the physical endpoint of a frozen wave trial."""
import argparse
import hashlib
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

import numpy as np


Q = 1 << 128
ROWS = np.arange(347, 364)
DATA = {
    'north': ('7efb24ad2c478dd5340c64128bd85887c976e1ea1c2a80ba03a82d60576e50dd',
              '.728760', [
        ('-.003838','.003573'),('-.004331','.003063'),('-.003853','.003525'),
        ('-.003022','.004342'),('.003011','.010364'),('-.004235','.003109'),
        ('.014009','.021344'),('-4.190741','-4.183412'),('58.296054','58.300128'),
        ('-4.197371','-4.190050'),('.013905','.021225'),('-.004291','.003028'),
        ('.003100','.010420'),('-.002984','.004338'),('-.003828','.003497'),
        ('-.004313','.003016'),('-.003804','.003531')]),
    'south': ('b847d1696daa128e5336f78f0c9d083d629773d1baee61d9bf9445db5be040b7',
              '6.481633', [
        ('-.49201','.58405'),('-.36747','.48707'),('-.26497','.41523'),
        ('-.18704','.35607'),('-.15560','.27952'),('-.32412','.02611'),
        ('-.28583','-.00229'),('-33.10928','-32.87801'),('218.64255','218.73809'),
        ('-33.12655','-32.96800'),('-.20190','-.06801'),('-.19904','-.08398'),
        ('.01822','.11909'),('.04425','.13461'),('.03692','.11963'),
        ('.02278','.10001'),('.00967','.08305')])
}


def file_sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def weight(m):
    target = (1 + 9*m*m)*Q**3
    lower, upper = 0, 1 << ((target.bit_length()+2)//3)
    while upper-lower > 1:
        mid = (upper+lower)//2
        if mid**3 >= target:
            upper = mid
        else:
            lower = mid
    return F(upper, Q)


def sqrt_up(x):
    a, b = x.numerator*Q**2, x.denominator
    n = isqrt(a//b)
    return F(n + int(n*n*b < a), Q)


def decimal(x, direction):
    scale = 10**24
    n = direction * (-(int(-direction*x.numerator*scale)//x.denominator))
    sign = '-' if n < 0 else ''
    quotient, rem = divmod(abs(n), scale)
    return f'{sign}{quotient}.{rem:024d}'


def dyad(x):
    return F.from_float(float(x))


def support(g, weights, tail2, box, radius):
    # A multiplier of either sign is admissible; optimization only proposes dyadics.
    w = np.array(list(map(float, weights)))
    h = np.array(list(map(float, g)))
    lo, hi = np.array([[float(l), float(u)] for l,u in box]).T
    var = float(tail2)
    lim = float(radius)**2

    def norm2(step):
        d = np.clip(step*w*h, lo, hi)
        return float(np.sum(d*d/w)) + step**2*var

    lower, upper = 0., 1.
    while upper < 2.**120 and norm2(upper) < lim:
        upper *= 2
    for _ in range(96):
        mid = (lower+upper)/2
        if norm2(mid) >= lim:
            upper = mid
        else:
            lower = mid
    s = max(upper, 2.**-96)
    proposed = h - np.clip(s*w*h, lo, hi)/(s*w)
    candidates = [[F(0)]*len(g), g, list(map(dyad, proposed))]
    fees = []
    for z in candidates:
        box_fee = sum(v*(b if v >= 0 else a) for v,(a,b) in zip(z,box))
        remainder = tail2 + sum(wi*(x-v)**2 for wi,x,v in zip(weights,g,z))
        fees.append(box_fee + radius*sqrt_up(remainder))
    best = min(range(len(fees)),key=fees.__getitem__)
    return fees[best], {
        'candidate':best, 'weightHex':[float(f).hex() for f in candidates[best]],
        'fullBall':decimal(fees[0],1), 'allTargetRows':decimal(fees[1],1)}


def run(endpoint, summary_path, pressure, end):
    summary = json.loads(summary_path.read_text())
    endpoint_sha = file_sha(endpoint)
    cap_sha, radius, intervals = DATA[end]
    assert endpoint_sha == summary['endpointSHA256'] and file_sha(pressure) == cap_sha
    assert summary['direction'] == {'north':'south-to-north','south':'north-to-south'}[end]
    assert summary['launch'] == 355
    with np.load(endpoint,allow_pickle=False) as z:
        field = z['terminal']
    with np.load(pressure,allow_pickle=False) as z:
        assert z['pressure'].shape == (1100,17)
        pe = list(map(dyad,z['pressure'][:,8]))
    assert field.shape == (summary['modes'],summary['columns'],2)
    assert field.shape[0] >= 1100 and np.all(np.isfinite(field))
    w = [weight(i) for i in range(len(field))]
    inside = set(map(int, ROWS))
    box = [(F(a)-pe[i],F(b)-pe[i]) for i,(a,b) in zip(ROWS,intervals)]
    p_sign = 1 if end == 'north' else -1
    rows = []
    for col in range(field.shape[1]):
        h = list(map(dyad, field[:,col,0]))
        signed_p = p_sign*dyad(field[355,col,1])
        center = signed_p + sum(f*x for f,x in zip(pe,h))
        low = [h[i] for i in ROWS]
        partial = [w[i] for i in ROWS]
        tail2 = sum(wi*x*x for i,(wi,x) in enumerate(zip(w,h)) if i not in inside)
        plus, zp = support(low,partial,tail2,box,F(radius))
        minus, zm = support([-x for x in low],partial,tail2,box,F(radius))
        rows.append(dict(column=col,portLower=decimal(center-minus,-1),
                         portUpper=decimal(center+plus,1),
                         centralLower=decimal(center,-1),centralUpper=decimal(center,1),
                         endpointConormal=decimal(signed_p,1),
                         heightHOneThird=decimal(sqrt_up(sum(x*y*y for x,y in zip(w,h))),1),
                         outsideTargetHOneThird=decimal(sqrt_up(tail2),1),
                         upperSupport=zp,lowerSupport=zm))
    return dict(scope='R623 exact cap on frozen physical wave-trial endpoints',
                endpointSHA256=endpoint_sha,pressureSHA256=cap_sha,
                terminal=end,radius=radius,rows=rows)


if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('endpoint','summary','pressure','output'):
        p.add_argument(key,type=Path)
    p.add_argument('--terminal',required=True,choices=tuple(DATA))
    args=p.parse_args()
    result=run(args.endpoint,args.summary,args.pressure,args.terminal)
    args.output.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print('R623_LITERAL_ENDPOINT_PORTS',json.dumps(result,sort_keys=True))
