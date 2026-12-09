"""Signed finite Schur action of the measured R607 direction polynomial.

The first coordinate and final three controls are identity preconditioning
slots. The positive-frequency template retains all of its returning P paths.
The physical remainder and the genuine bordered equations are independent.
"""
import argparse
import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path

import numpy as np

BITS = 200
ONE = 1 << BITS
ALPHA = (-1114 * ONE + 3 * math.isqrt(3 * ONE * ONE)) // 1693
PI = F("3.1415926535897932384626433832795028841971693993751058209749445923078")
SHA_POLY = "8c235a7e80db8fd370c8fab35d61dbf6ae86e408c794ac9cdb4410df8fe76758"
SHA_INDICES = [
    "d01e7dda0a2e7969672087d28b7055a247e983392f261485a1ca846036c9fd81",
    "360cadaf40fd92bb2dd1a62a3a59696271bc71b29d1ccb7253931f5f54cce1ee",
    "2526c66904ba3b6516eced635f0344bca79dd85ca68d142c06e6f82e7d292f16",
]
COUNTS = [91313, 92007, 96855]
CUTS = [75000, 75500, 75000]
BAND = 64
HALO = 12 * BAND
HIGH_TERMS = 10
LOW_TERMS = 112


def bytes_at(path, sha):
    data = Path(path).read_bytes()
    if hashlib.sha256(data).hexdigest() != sha:
        raise ValueError(f"unexpected input digest: {path}")
    return data


def reduced(j):
    turn = (int(j) * ALPHA) % (2 * ONE)
    q = (2 * turn + ONE // 2) // ONE
    return q % 4, 2 * turn - q * ONE


def rational_pair(j):
    q, num = reduced(j)
    t = PI * F(num, 2 * ONE)
    c = sum((-1)**k * t**(2*k) / math.factorial(2*k) for k in range(16))
    s = sum((-1)**k * t**(2*k+1) / math.factorial(2*k+1) for k in range(16))
    return [(c, s), (-s, c), (-c, -s), (s, -c)][q]


def arithmetic(poly, cut):
    c0 = F.from_float(poly["comparisonMean"])
    error = F(1, 10**30)
    low = min(abs(2*j*c - F(2,3)*c0*s) for j in range(1,32)
              for c,s in [rational_pair(j)]) - 70 * error
    chord = min(2*abs(rational_pair(k)[1]) for k in range(1,65)) - 2*error
    oscillation = F(0)
    for c,s in zip(poly["cosine"][1:],poly["sine"][1:]):
        v = F.from_float(c)**2 + F.from_float(s)**2
        oscillation += F(1 + math.isqrt((v.numerator << 320) // v.denominator), 1 << 160)
    assert low > F(".5684") and chord > F(".04337")
    assert oscillation < F(".555510643386")
    diag = F(".5714555") - F(".035771462202") - 2*(c0/3)**3/(3*32**2)
    assert diag > F(".528") and c0/3 < F("2.20")
    e = F(".370341")
    assert F(2,3)*oscillation < e
    c = e / F(".528")
    inv = 1 / (F(".528") - e)
    assert c < F(".702") and inv < F("6.35")
    # Any 10-step path from a high input stays above this floor.
    far = F(".010") * (cut - 12*64) - F("4.40")
    pair = e**2 / (F(".528") * far)
    assert far > 737 and pair < F(".000354")
    omitted_inverse = inv*(c**LOW_TERMS + pair**(HIGH_TERMS//2))
    omitted_schur = e**2*inv*pair**(HIGH_TERMS//2)
    assert omitted_inverse < F("1e-15") and omitted_schur < F("1e-16")
    body = F(".348909128983")
    south = F("15.547262")
    north = F("8.161577")
    single = body + (south + north)/2
    whole = F(2,3)*(oscillation + single)
    resonant = F(2,3)*body + F(".010")*(single + south)/3
    ordinary = F(".010")*cut - F("4.40") - whole
    margin = F(".528") - resonant - whole**2/ordinary
    assert whole < F("8.51") and ordinary > 737 and margin > F(".104")
    return dict(headGapLower=float(low),spacing64Lower=float(chord),
                oscUpper=float(oscillation),modelInverseUpper=float(inv),
                modelReturnTail=float(omitted_schur),modelInverseTail=float(omitted_inverse),
                physicalSameDirectionAccretivityLower=float(margin))


def exact_arc_count(indices, cut):
    x = F(1,200)
    # x + x^3/6 + ... <= asin(x); the omitted positive coefficients are <=1.
    a = sum(F(math.comb(2*k,k), 4**k*(2*k+1))*x**(2*k+1) for k in range(12))
    pi_error = F(1,10**66)
    lower = (2*a/(PI+pi_error))*ONE
    upper = (2*(a+x**25/(1-x*x))/(PI-pi_error))*ONE
    lo = lower.numerator//lower.denominator
    hi = -(-upper.numerator//upper.denominator)
    count = 0
    for m in indices[indices>=cut]:
        j = int(m)
        distance = abs(2*((j*ALPHA)%ONE)-ONE)
        # Floor sqrt and the signed quotient together change alpha by <2 units.
        if distance + 4*j < lo:
            count += 1
        elif distance - 4*j <= hi:
            raise ArithmeticError("arithmetic arc membership unresolved")
    return count


def numeric_pair(start, end):
    n = end - start
    label = np.empty(n, dtype=np.int8)
    reduced_angle = np.empty(n)
    residue = (start * ALPHA) % (2 * ONE)
    for i in range(n):
        part = (2 * residue + ONE // 2) // ONE
        label[i] = part % 4
        reduced_angle[i] = (2*residue-part*ONE)/(2*ONE)
        residue = (residue+ALPHA) % (2*ONE)
    t = float(PI) * reduced_angle
    t2 = -t*t
    c = np.zeros(n)
    s = np.zeros(n)
    for k in reversed(range(13)):
        c = t2*c + 1/math.factorial(2*k)
        s = t2*s + 1/math.factorial(2*k+1)
    s *= t
    ca = np.choose(label, [c, -s, -c, s])
    sa = np.choose(label, [s, c, -s, -c])
    return ca, sa


class Band:
    def __init__(self, start, end, polynomial):
        self.c, self.s = numeric_pair(start, end)
        self.d = 2*np.arange(start,end,dtype=np.float64)*self.c
        self.d -= (2/3)*polynomial["comparisonMean"]*self.s
        if not np.all(np.abs(self.d) > .52799):
            raise ArithmeticError("phase reduction or signed diagonal")
        real = np.asarray(polynomial["cosine"][1:])/2
        imag = -np.asarray(polynomial["sine"][1:])/2
        self.kr = np.r_[real[::-1],0.,real]
        self.ki = np.r_[-imag[::-1],0.,imag]

    def off(self, x, transpose):
        # All constructed intervals have length >=129. Zero extension gives
        # compression of the two Laurent convolutions at the open ends.
        if transpose:
            v = np.convolve(self.c*x,self.ki[::-1],"same")
            v -= np.convolve(self.s*x,self.kr[::-1],"same")
        else:
            v = self.c * np.convolve(x,self.ki,"same")
            v -= self.s * np.convolve(x,self.kr,"same")
        return (2/3)*v

    def solve_series(self, source, terms, transpose, active=None):
        v = source.copy()
        acc = source.copy()
        for _ in range(terms-1):
            v = -self.off(v/self.d, transpose)
            if active is not None:
                v[~active] = 0.
            acc += v
        return acc/self.d


def components(indices):
    split = np.flatnonzero(np.diff(indices)>2*HALO+1)+1
    for piece in np.split(np.arange(len(indices)),split):
        yield piece, max(1,int(indices[piece[0]])-HALO), int(indices[piece[-1]])+HALO+1


def action(indices, poly, cut, values, transpose=False, inverse=False):
    # Four external preconditioning slots are exactly the identity. This
    # leaves the original physical mean and controls in the actual system.
    values = np.asarray(values,dtype=float)
    if values.shape != (len(indices)+3,) or not np.all(np.isfinite(values)):
        raise ValueError("one real finite vector including its three border entries")
    out = values.copy()
    positive = indices[1:]
    src = values[1:-3]
    dest = np.zeros(len(src))
    if inverse:
        last = cut + BAND*LOW_TERMS
        low = Band(1,last,poly)
        input_low = np.zeros(last-1)
        keep = positive<cut
        input_low[positive[keep]-1] = src[keep]
        v = low.solve_series(input_low,LOW_TERMS,transpose)
        read = positive<last
        dest[read] = v[positive[read]-1]
    for pos,lo,hi in components(positive):
        local = positive[pos] - lo
        if inverse:
            selected = positive[pos]>=cut
            if not np.any(selected):
                continue
        b = Band(lo,hi,poly)
        trial = np.zeros(hi-lo)
        if inverse:
            trial[local[selected]] = src[pos[selected]]
            y = b.solve_series(trial,HIGH_TERMS,transpose)
            dest[pos] += y[local]
        else:
            trial[local] = src[pos]
            exterior = np.arange(lo,hi)>=cut
            exterior[local] = False
            off = b.off(trial,transpose)
            rhs = np.where(exterior,off,0.)
            correction = b.solve_series(rhs,HIGH_TERMS,transpose,exterior)
            dest[pos] = (b.d*trial + off - b.off(correction,transpose))[local]
    out[1:-3] = dest
    return out


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("polynomial")
    cli.add_argument("indices")
    cli.add_argument("selection",type=int,choices=range(3))
    cli.add_argument("output")
    cli.add_argument("--vector")
    cli.add_argument("--operation",choices=["apply","transpose","inverse","inverse-transpose"],
                     default="apply")
    opts = cli.parse_args()
    ix = opts.selection
    indices = np.array(bytes_at(opts.indices,SHA_INDICES[ix]).splitlines(), dtype=np.int64)
    assert len(indices)==COUNTS[ix] and indices[0]==0 and np.all(np.diff(indices)>0)
    poly = json.loads(bytes_at(opts.polynomial,SHA_POLY))
    assert len(poly["sine"]) == len(poly["cosine"]) == 65 and poly["degree"] == 64
    cut = CUTS[ix]
    report = arithmetic(poly,cut)
    folder = Path(opts.output)
    folder.mkdir(parents=True,exist_ok=True)
    if opts.vector:
        result = action(indices,poly,cut,np.load(opts.vector,allow_pickle=False),
                        "transpose" in opts.operation,"inverse" in opts.operation)
        np.save(folder/"result.npy",result,allow_pickle=False)
        return
    # Independent deterministic probes in the same Euclidean direction norm.
    rng = np.random.default_rng(609617+ix)
    x,y = rng.normal(size=(2,len(indices)+3))
    x /= np.linalg.norm(x)
    y /= np.linalg.norm(y)
    f = action(indices,poly,cut,x)
    g = action(indices,poly,cut,y,transpose=True)
    back = action(indices,poly,cut,f,inverse=True)
    adj_back = action(indices,poly,cut,g,transpose=True,inverse=True)
    err1 = float(np.linalg.norm(x-back))
    err2 = float(np.linalg.norm(y-adj_back))
    dual = abs(float(np.dot(f,y)-np.dot(x,g)))
    assert err1<1e-8 and err2<1e-8 and dual<1e-7
    cosine = []
    bmax = 0.
    for pos,lo,hi in components(indices[1:]):
        b = Band(lo,hi,poly)
        k = indices[1:][pos]-lo
        cosine.extend((2*np.abs(b.c[k])).tolist())
        bmax = max(bmax,float(np.max(np.abs(b.d[k]))))
    arc = (indices[1:]>=cut) & (np.asarray(cosine)<.010)
    strict_count = exact_arc_count(indices,cut)
    assert strict_count == int(arc.sum())
    report.update(selection=ix,finite=len(indices)+3,positive=len(indices)-1,
                  screenCount=strict_count,maxFiniteDiagonal=bmax,
                  actionNorm=float(np.linalg.norm(f)),reverseActionNorm=float(np.linalg.norm(g)),
                  probeTransposeDefect=dual,probeSolveDefect=err1,probeAdjointSolveDefect=err2,
                  outputConvention="real dephased standard positive halfweights")
    (folder/"receipt.json").write_text(json.dumps(report,indent=2)+"\n")
    np.savez_compressed(folder/"signed-probes.npz",forward=f,transpose=g,
                        recovered=back,recoveredTranspose=adj_back)
    print("R617_FINITE_DIRECTIONAL_PRECONDITIONER",json.dumps(report),flush=True)


if __name__ == "__main__":
    main()
