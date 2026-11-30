"""Directed integer enclosure of the full R1228 two-exit convex-core geometry."""
import argparse
import gzip
import hashlib
import json
from math import factorial, isqrt
from pathlib import Path

S = 10**18
N = 512
HALF = N // 2
ITERATIONS = 24

def updiv(a, b):
    return -((-a) // b)

class I:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi):
        self.lo, self.hi = lo, hi
        if lo > hi:
            raise ArithmeticError("empty directed interval")

    def __add__(self, y):
        y = box(y)
        return I(self.lo + y.lo, self.hi + y.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, y):
        return self + (-box(y))

    def __rsub__(self, y):
        return box(y) + (-self)

    def __mul__(self, y):
        y = box(y)
        values = (self.lo*y.lo, self.lo*y.hi, self.hi*y.lo, self.hi*y.hi)
        return I(min(values)//S, updiv(max(values), S))

    __rmul__ = __mul__

    def __truediv__(self, y):
        y = box(y)
        if y.lo <= 0:
            raise ArithmeticError("unproved strictly positive denominator")
        return self * I(S*S//y.hi, updiv(S*S, y.lo))

    def __rtruediv__(self, y):
        return box(y) / self

    def square(self):
        a = max(abs(self.lo), abs(self.hi))
        b = 0 if self.lo <= 0 <= self.hi else min(abs(self.lo), abs(self.hi))
        return I(b*b//S, updiv(a*a, S))

    def sqrt(self):
        if self.lo < 0:
            raise ArithmeticError("unproved nonnegative radicand")
        upper = isqrt(self.hi*S)
        return I(isqrt(self.lo*S), upper + int(upper*upper < self.hi*S))

    def abs_upper(self):
        return max(abs(self.lo), abs(self.hi))

    def intersect(self, y):
        return I(max(self.lo, y.lo), min(self.hi, y.hi))

    def pair(self):
        return [self.lo, self.hi]

def box(n):
    if isinstance(n, I):
        return n
    if not isinstance(n, int):
        raise TypeError("only exact integer or interval inputs")
    return I(n*S, n*S)

def rat(n, d):
    return I(n*S//d, updiv(n*S, d))

def atanh_inverse_tangent(n):
    # atan(1/n) with the alternating tail through degree 33.
    val = box(0)
    for k in range(17):
        val += rat((-1)**k, (2*k+1)*n**(2*k+1))
    return val + I(-updiv(S, 35*n**35), 0)

PI = 16*atanh_inverse_tangent(5) - 4*atanh_inverse_tangent(239)
DX = PI / (2*N)
L = rat(37, 20)
R = rat(81, 200)
C = rat(29, 100)

def sc_point(p):
    # At |p|<=2 the degree 25/24 Taylor remainders are < 2^26/26!, 2^25/25!.
    if p.abs_upper() > 2*S:
        raise ArithmeticError("trigonometric Taylor radius")
    z = -p.square()
    sr = rat(1, factorial(25))
    cr = rat(1, factorial(24))
    for k in range(11, -1, -1):
        sr = rat(1, factorial(2*k+1)) + z*sr
        cr = rat(1, factorial(2*k)) + z*cr
    ds = updiv(S*2**26, factorial(26))
    dc = updiv(S*2**25, factorial(25))
    return p*sr + I(-ds, ds), cr + I(-dc, dc)

def sincos(x):
    m = (x.lo+x.hi)//2
    span = max(m-x.lo, x.hi-m)
    si, co = sc_point(I(m,m))
    err = I(-span,span)
    return (si+err).intersect(I(-S,S)), (co+err).intersect(I(-S,S))

def tan_pos(x):
    si, co = sincos(x)
    return (si/co).intersect(I(0, 10*S))

def exp_point(x):
    # Here 0<=x<=2. Bound the positive remainder by e^2*2^25/25! <8*2^25/25!.
    if x.lo < 0 or x.hi > 2*S:
        raise ArithmeticError("exponential Taylor radius")
    val = rat(1, factorial(24))
    for k in range(23,-1,-1):
        val = rat(1, factorial(k)) + x*val
    return val + I(0, updiv(S*8*2**25, factorial(25)))

def tanh_pos(x):
    def at(p):
        ee = exp_point(I(2*p,2*p))
        return (ee-1)/(ee+1)
    return I(max(0,at(x.lo).lo), min(S,at(x.hi).hi))

def partial(integral, piece):
    # Range of the primitive on a cell, for integrand of either sign.
    return integral + I(min(0,piece.lo), max(0,piece.hi))

def octave_data():
    rows = []
    p0 = box(0)
    tc = tan_pos(C)
    for i in range(HALF):
        angle = I((DX*i).lo, (DX*(i+1)).hi)
        su, cu = sincos(angle)
        s, c = sincos(2*angle)
        s = s.intersect(I(0,S))
        c = c.intersect(I(0,S))
        h = (rat(53,25)+rat(28,25)*c).sqrt()
        hrot = (rat(53,25)-rat(28,25)*c).sqrt()
        rho = rat(81,25)/(h*h.square())
        rhot = rat(81,25)/(hrot*hrot.square())
        dp = ((rhot-rho)/L).intersect(I(0,10*S))
        p = partial(p0, DX*dp)
        p0 += DX*dp
        # W_sum/s >= 1.12/(2*sqrt(2.12)) > .384.
        ku = (rat(28,25)*(1/h+1/hrot)-rat(384,1000))/L
        rhs = 4*C-tc + 4*C.square()*tc*c.square()
        lhs = ku*(1+4*C*tc-(4*C.square()+4*C*tc)*c.square())
        rows.append(dict(su=su,cu=cu,s=s,c=c,h=h,hrot=hrot,rho=rho,rhot=rhot,p=p,
                         obstacle=rhs-lhs, phi=I(0,(C*s).hi)))
    return rows

def enclose_angle(rows):
    for _ in range(ITERATIONS):
        integral = box(0)
        for row in reversed(rows):
            tphi = tan_pos(row["phi"])
            forcing = (row["p"]+tphi)/(1-row["p"]*tphi)
            step = DX*forcing
            row["dphi"] = tanh_pos(partial(integral, step))
            integral += step
        endpoint = tanh_pos(integral)
        integral = box(0)
        for row in rows:
            step = DX*row["dphi"]
            row["phi"] = row["phi"].intersect(partial(integral,step))
            integral += step
    return endpoint

def full_rows():
    octants = octave_data()
    slope = enclose_angle(octants)
    rows = [dict(x) for x in octants]
    for x in reversed(octants):
        rows.append(dict(x,su=x["cu"],cu=x["su"],c=-x["c"],rho=x["rhot"],rhot=x["rho"],
                         dphi=-x["dphi"],h=x["hrot"],hrot=x["h"]))
    for row in rows:
        z = row["dphi"]; p = row["p"]
        sf, cf = sincos(row["phi"])
        sf = sf.intersect(I(0,S))
        ell = (1-z.square()).sqrt()
        den = cf-p*sf
        aa = ell/den
        row.update(ell=ell, af=aa, sig=sf, cof=cf, rz=ell*den, tau=z/ell,
                   tauprime=(p*cf+sf)/(ell*den),
                   ex=row["rho"]*(cf*row["su"]-sf*z*row["cu"]),
                   ey=row["rho"]*(cf*row["cu"]+sf*z*row["su"]),
                   dz=row["rho"]*ell*sf, ak=p*aa)
    return rows, slope

def write_exact_rows(path, iterable):
    hasher = hashlib.sha256()
    count = 0
    with path.open("wb") as raw:
        with gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=0) as compressed:
            for obj in iterable:
                line = (json.dumps(obj, separators=(",",":"), allow_nan=False)+"\n").encode("ascii")
                hasher.update(line)
                compressed.write(line)
                count += 1
    compressed_hash = hashlib.sha256()
    with path.open("rb") as data:
        for block in iter(lambda: data.read(1<<20), b""):
            compressed_hash.update(block)
    return dict(path=path.name, rows=count, jsonl_sha256=hasher.hexdigest(),
                gzip_sha256=compressed_hash.hexdigest(), gzip_bytes=path.stat().st_size)

def build(out):
    rows, slope = full_rows()
    zero = box(0)
    def whole(key):
        return sum((DX*row[key] for row in rows),zero)
    x0, y0 = whole("ex"), whole("ey")
    zspan, ktot = whole("dz"), whole("ak")
    z0 = (-L*(1-slope.square()).sqrt()+zspan)/2
    # Integrate x backwards from x(pi/2)=0 to avoid cancellation at that axis.
    acc = zero
    for row in reversed(rows):
        step = DX*row["ex"]
        row["x"] = partial(acc, step)
        acc += step
    yy = zz = kk = zero
    for row in rows:
        sy, sz, sk = DX*row["ey"], DX*row["dz"], DX*row["ak"]
        row["y"] = partial(yy, sy)
        row["z"] = z0-partial(zz, sz)
        kval = partial(kk,sk)
        row["kabs"] = kval
        loww = -R*kval
        highw = L+R*(ktot-kval)
        slope_w = (row["rhot"]-row["rho"])/L
        offset = R*row["af"]*(1+row["p"].square())
        row["core_at_low"] = row["rho"]+slope_w*loww-offset
        row["core_at_high"] = row["rho"]+slope_w*highw-offset
        row["px"] = row["x"]-R*row["ell"]*row["cu"]
        row["py"] = row["y"]-R*row["ell"]*row["su"]
        row["pz"] = row["z"]-R*row["dphi"]
        yy += sy; zz += sz; kk += sk

    raw_rows = write_exact_rows(out/"quadrant-512.jsonl.gz",
        (dict(cell=i, directed={key:val.pair() for key,val in row.items()}) for i,row in enumerate(rows)))
    coords = [(x["px"].abs_upper(),x["py"].abs_upper(),x["pz"].lo,x["pz"].hi)
              for x in rows]
    maxima = [(-1,-1,-1),(-1,-1,-1)]
    def pairs():
        for i,(xi,yi,li,hi) in enumerate(coords):
            for j,(xj,yj,lj,hj) in enumerate(coords):
                dz_same = max(abs(hi-lj),abs(hj-li))
                dz_other = max(abs(hi+hj),abs(li+lj))
                same = (xi+xj)**2+(yi+yj)**2+dz_same**2
                other = (xi+yj)**2+(yi+xj)**2+dz_other**2
                if same > maxima[0][0]:
                    maxima[0] = (same,i,j)
                if other > maxima[1][0]:
                    maxima[1] = (other,i,j)
                yield [i,j,same,other]
    raw_pairs = write_exact_rows(out/"ordered-core-endpoint-pairs.jsonl.gz",pairs())
    all_sq = max(m[0] for m in maxima)
    root = isqrt(all_sq)
    core_d_upper = root+int(root*root < all_sq)
    body_d_upper = core_d_upper+2*R.hi
    tau_abs = max(row["tau"].abs_upper() for row in rows)
    tau_prime_abs = max(row["tauprime"].abs_upper() for row in rows)
    m = I(0,tau_abs)
    dl = I(0,tau_prime_abs)
    trans = 1-m.square()*dl.square()-m.square().square()
    witnesses = dict(fixed_point_scale=S, total_quadrant_cells=N, first_octant_cells=HALF,
        full_angular_sectors_by_reflection=4, interval_iterations=ITERATIONS,
        actual_ordered_cell_pairs_per_class=N*N, classes=2,
        tangent_at_lower_major=slope.pair(), period_pi=PI.pair(), perimeter_mean=(2*whole("h")/PI).pair(),
        minimum_obstacle_margin=min(row["obstacle"].lo for row in rows),
        minimum_compensated_core_weight=min(min(row["core_at_low"].lo,row["core_at_high"].lo) for row in rows),
        minimum_ruling_height_velocity=min(row["rz"].lo for row in rows),
        maximum_abs_tau=tau_abs,maximum_abs_tau_prime=tau_prime_abs,
        normal_zero_transversality_margin=trans.lo, x_major=x0.pair(), y_minor=y0.pair(),
        physical_material_half_chord_lower=x0.lo-y0.hi, signed_inner_radius=R.pair(),
        two_class_squares_and_indices=maxima, full_center_diameter_upper=core_d_upper,
        closed_parallel_body_diameter_upper=body_d_upper,
        five_material_minus_closed_diameter_lower=5*(x0.lo-y0.hi)-body_d_upper,
        ten_radius_minus_closed_diameter_lower=10*R.lo-body_d_upper,
        cells=raw_rows, ordered_pairs=raw_pairs)
    checks = ("minimum_obstacle_margin","minimum_compensated_core_weight",
        "minimum_ruling_height_velocity","normal_zero_transversality_margin",
        "five_material_minus_closed_diameter_lower","ten_radius_minus_closed_diameter_lower")
    witnesses["strict_comparisons"] = {key:witnesses[key]>0 for key in checks}
    witnesses["all_strictly_positive"] = all(witnesses["strict_comparisons"].values())
    return witnesses

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--out",required=True,type=Path)
    args=cli.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    answer=build(args.out)
    (args.out/"full-certificate.json").write_text(json.dumps(answer,indent=2,allow_nan=False)+"\n",
                                                  encoding="utf-8")
    print(json.dumps(answer,sort_keys=True,allow_nan=False),flush=True)
    return 0 if answer["all_strictly_positive"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
