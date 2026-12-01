"""Directed all-label gap of the R271-sheared WCS ordinary model."""
from fractions import Fraction as F
from hashlib import sha256
from math import inf, nextafter
from pathlib import Path
from flint import arb, ctx
import json
import sys

here = Path(__file__).resolve()
receipt = Path(sys.argv[1]).read_bytes()
assert sha256(receipt).hexdigest() == '6e9fb6ddad23c4f8bb86bacdad8fa15269dd4ce3b40cf3fc541886a2c6fea45a'
paid = json.loads(receipt)
assert paid['bands'] == 2449 and paid['signed_keys'][-1] == 'tB_over_tA'
ctx.prec = 192

def exact(x):
    x = F(x)
    return arb(x.numerator) / x.denominator

def interval(a,b):
    return exact(a).union(exact(b))

def upper(x):
    return nextafter(float(arb(x).upper()),inf)

def lower(x):
    return nextafter(float(arb(x).lower()),-inf)

def extent(x):
    return [lower(x),upper(x)]

# Use the rigorously real constants from R265/R271. The displayed rational
# hulls contain the real parts of the 256-bit admitted original enclosures.
c = interval('4.554436153','4.554436167')
m = interval('-243.614888','-243.614872')
u = interval('29.0545874','29.0545886')
z = interval('-40153.31','-40152.69')
V = interval('243.614854','243.614946')
Vp = interval('21786.392','21786.408')
L = exact('0.0005')
Ai, Aip = arb(0).airy_ai(),arb(0).airy_ai(derivative=1)
Bi, Bip = arb(0).airy_bi(),arb(0).airy_bi(derivative=1)
pi = arb.pi()

def signed_shear(j):
    if str(j) in paid['signed']:
        return interval(*paid['signed'][str(j)][-1][0])
    n = arb(4*j)
    k = n**exact(F(-2,3))
    h = L/k
    B, Bp = h.airy_ai(),h.airy_ai(derivative=1)
    E = Bp**2 - h*B**2
    i0 = Aip**2-E
    i1 = (B*Bp-h*E-Ai*Aip)/3
    i2 = min((h*i1).upper(),(Ai**2/(4*(-Aip/Ai)**3)).upper())
    remainder = arb(0,(3830956*k*k*i2/2).upper())
    J = V*i0 + k*Vp*i1 + remainder
    loss = min((276*L*L/2).upper(),(4*276*L*k).upper())
    beta4 = pi*J*(1-arb(0).union(loss))/(1-arb(0).union((4*276*L*k).upper()))
    a, x = k*k, 1/n
    beta = a*beta4
    Y, Yp = Ai+beta*Bi, Aip+beta*Bip
    den = c + x*x*(z-m*u)
    assert den > 4
    e = (-c*k*V*(m+V)*Y+c*Vp*Yp/3)/den
    a_corr = pi*(Bip*V*Yp-e*(Bip*m*x*x+Bi*k))
    b_corr = beta4+pi*(-Aip*V*Yp+e*(Aip*m*x*x+Ai*k))
    assert 1+a*a_corr > 0
    return a*b_corr/(1+a*a_corr)

rho = (arb(5831714953207175)+arb(5).sqrt())/21212218271020390
nu = 2*interval('18.478324305027005','18.478338742519616')
cuts = [97,101,191,401,693,1024,2241,8192,16384,65537,2**20+1,2**34]
score = {j:[[0,0],[0,0],[0,0],[0,0]] for j in cuts}
cheap_gate = exact(F(1,32))
special = {97,98,99,100,190,401,692,886,1024,1314}
signed, dangerous, bands = {}, [], {}
for row in (97,99,190,1024,16384,1048576):
    bands[row] = [exact(paid['bounds'][str(row)][idx]) for idx in (1,3,4)]

def add(start,witness,g):
    n = arb(4*start)
    vals = [g,g/n,g**3/n,g/(n**exact(F(1,3)))]
    for threshold,result in score.items():
        if start >= threshold:
            for row,val in zip(result,vals):
                if val.upper() > row[0]:
                    row[:] = [val.upper(),witness]

def cheap_shear(n,j):
    b0,b4,b6 = bands[max(b for b in bands if b<=j)]
    return min(b0.upper(),(b4*n**exact(F(-4,3))).upper(),(b6/n**2).upper())

for j in range(97,65537):
    n = arb(4*j)
    t = nu/n
    x = pi*j*rho+t.atan()-pi/4
    s,cx = x.sin_cos()
    factor = (1+t*t).sqrt()
    bound = cheap_shear(n,j)
    lo = abs(s).lower()-bound*abs(cx).upper()
    if j in special or lo<=0 or (n*factor*lo).lower() < 1/cheap_gate:
        gamma = signed_shear(j)
        qabs = factor*abs(s+gamma*cx)
        assert qabs>0, j
        g = 1/(n*qabs)
        if j in special:
            signed[j] = dict(shear=extent(gamma),primitive=extent(g),divisor=extent(qabs))
        if j<=2240 and g.upper()>cheap_gate:
            dangerous.append(j)
    else:
        g = 1/(n*factor*lo)
    add(j,j,g)

def tail(start,old,b6):
    n = arb(4*start)
    denom = 1/old-(1+(nu/n)**2).sqrt()*b6/n
    assert denom>0
    g = 1/denom
    add(start,-start,g)
    return upper(g)

tails = {65537:tail(65537,exact('.573'),bands[16384][2]),
         2**20+1:tail(2**20+1,exact(F(157286400,123298349)),bands[2**20][2]),
         2**34:tail(2**34,exact(F(3,5)),bands[2**20][2])}
# Each tail range preceding the next threshold has decreasing common bound.
print(json.dumps(dict(keys=['g','g/n','g^3/n','g/n^(1/3)'],finite_cut=65536,
                       maxima={k:[[upper(a),j] for a,j in v] for k,v in score.items()},
                       special=signed,tails=tails,above_1_over_32_to_2240=dangerous),
                 sort_keys=True,separators=(',',':'),allow_nan=False))
