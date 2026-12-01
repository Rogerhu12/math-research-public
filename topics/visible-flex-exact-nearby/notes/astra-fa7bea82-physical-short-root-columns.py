"""Four R258 initial data with the true R271 short-end beta, before propagation."""
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
import gzip
import json
import sys

here = Path(__file__).resolve()
owner = here.with_name('astra-fa7bea82-physical-root-head.py')
raw = owner.read_bytes()
assert sha256(raw).hexdigest() == 'df225857b9faf0d3ec99d8df17e978ec3107f1f0962867979af3fc1c7446e79e'
receipt, dest = map(Path, sys.argv[1:])
short_raw = receipt.read_bytes()
assert sha256(short_raw).hexdigest() == '6e9fb6ddad23c4f8bb86bacdad8fa15269dd4ce3b40cf3fc541886a2c6fea45a'
short = json.loads(short_raw)['signed']
# Original admission, original root jets and signed disk receiver, no R258 case sweep.
exec(compile(raw.split(b'signed_columns={}')[0], str(owner), 'exec'))
columns = {}
for j in (97, 98, 99, 100):
    n = arb(4*j)
    lo, hi = short[str(j)][0][0]
    beta = exact(Fraction(lo)).union(exact(Fraction(hi)))
    Y, Yt = Ai + beta * Bi, Aip + beta * Bip
    aa, he, ni = n**exact(Q(-2,3))*Y, n**-2*Yt, 1/n
    w, J = O.bind_coefficients(w0, j0, j, j, 1)
    b = w.b
    f = b.P(Column(ga.scale(he)))
    residual = b.P(Column(da.scale(aa) + a1.scale(aa*ni)
                    + dg.scale(he) - ga.scale(cc*v0*aa*ni**2)))
    residual = b.add(residual, b.scale(-1,b.T(nb0,Column(Field.scalar(aa)))),
                     b.scale(-1,w.Bop(f)))
    diagonal = cc * Yt + (ra0-ob0)*aa
    residual = b.add(residual,b.scale(-1,w.L(Column(Field.scalar(diagonal*ni/acb(0,w.eta))))))
    column = J._signed_formula(residual)
    gamma = arr['w1b'][0]
    odd, even = {}, {}
    for l in range(-96,97):
        if not l:
            continue
        odd[str(l)] = outer(as_ball(column,j,l)*n**exact(Q(11,6)))
        idx = l-j-gamma.lo
        even[str(l)] = outer(gamma.c[idx]*n**exact(Q(-1,6))*Yt if 0<=idx<len(gamma.c) else 0)
    columns[j] = dict(odd=odd,even=even,independent_even_mean=0)
payload = json.dumps(dict(schema='R271 short terminal beta in four signed R258 initial rows',
                          columns=columns),sort_keys=True,separators=(',',':')).encode()
with dest.open('xb') as f, gzip.GzipFile(filename='',mode='wb',fileobj=f,mtime=0) as z:
    z.write(payload)
assert gzip.decompress(dest.read_bytes()) == payload
print(json.dumps(dict(raw_bytes=len(payload),raw_sha256=sha256(payload).hexdigest(),
                      bytes=dest.stat().st_size,sha256=sha256(dest.read_bytes()).hexdigest()),
                 sort_keys=True,separators=(',',':')))
