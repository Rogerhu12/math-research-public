"""New complex-angle coefficient discs for the existing complete R607 material field.

Only reads original scalar, field and metric arrays. It does not solve or
regenerate any physical field/trajectory. Ball centers remain real; radii
enclose complex discs. No real-interval clipping is applied to such discs.
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

from r508_material_scalar import Ball, Scalar, root_table, ballstack, dot_matrix, EPS, TINY
from r508_material_inner import J
from root_density_derivatives import diff
from nonlinear_optical_exterior_mass import field_rows
from r617_signed_turn_profiles import one, perturbation

ROOT = (4.671418214845624, 6.230920331077978)
SIGMA = .00114
ANGLES = 1024
W_FLOOR = .6119
C_FLOOR = .2419


def upper(x):
    return np.nextafter(np.asarray(x.c) + np.asarray(x.r), np.inf)


def lower(x):
    return np.nextafter(np.asarray(x.c) - np.asarray(x.r), -np.inf)


def exp_upper(x):
    """Positive Taylor polynomial and a geometric tail, all in original balls."""
    x = Ball(np.asarray(x, dtype=float))
    if np.any(x.c < 0) or np.any(upper(x) >= 2):
        raise ValueError("exponential argument outside the certified small interval")
    term = Ball(np.ones_like(x.c))
    ans = term
    for k in range(1, 41):
        term = term*x/k
        ans = ans+term
    first = term*x/41
    tail = first/(1-x/42)
    return upper(ans+tail)


def inverse_floor(x, floor, sign):
    """Disc inverse using an independent complex modulus lower bound.

    |1/z-1/c| <= radius/(|c|*max(floor,|c|-radius)).
    The physical complex floor is not used to intersect with a real interval.
    """
    c0, r0 = np.broadcast_arrays(np.asarray(x.c), np.asarray(x.r))
    c = np.where(np.abs(c0) > floor/2, c0, sign*floor)
    r = r0+np.abs(c-c0)+(np.abs(c)+np.abs(c0)+r0)*EPS+TINY
    d = np.maximum(floor, np.abs(c)-r)*(1-EPS)-TINY
    inv = 1/c
    rad = np.abs(inv)*r/d
    return Ball(inv, rad+(np.abs(inv)+rad)*EPS+TINY)


def sqrt_positive_floor(x, floor):
    """Principal sqrt on Re z >= floor > 0, with a real positive center."""
    c0, r0 = np.broadcast_arrays(np.asarray(x.c), np.asarray(x.r))
    c = np.maximum(c0, floor)
    r = r0+np.abs(c-c0)+(np.abs(c)+np.abs(c0)+r0)*EPS+TINY
    z = np.sqrt(c)
    den = (np.sqrt(floor)+z)*(1-4*EPS)
    rad = r/den
    return Ball(z, rad+(np.abs(z)+rad)*4*EPS+TINY)


def j_inverse(x, floor, sign):
    b = inverse_floor(x.a[0], floor, sign)
    c = -x.a[1]*b*b
    return J(b, c, -(x.a[2]*b+x.a[1]*c)*b)


class ComplexAngular:
    def __init__(self, scalar, n=ANGLES, sigma=SIGMA):
        if not 0 < sigma <= .00171:
            raise ValueError("physical strip")
        self.Z, self.N, self.sigma = scalar, n, sigma
        self.tab = root_table(n)
        self.grid = np.arange(n)
        self.rad = np.nextafter(np.pi/n+1e-14, np.inf)
        # dy/dtheta=3(A+B cos y), A=(1+a^2)/(1-a^2), B=2a/(1-a^2).
        # For |Im y|<=.013, cosh(.013)<=1+.013^2/[2(1-.013^2/12)].
        # The resulting derivative is <7.527 and 7.527*.00171<.013.
        aa = Ball(.43)
        A = (1+aa*aa)/(1-aa*aa)
        B = 2*aa/(1-aa*aa)
        yy = Ball(.013)
        ch = 1+yy*yy/(2*(1-yy*yy/12))
        if not float(upper(3*(A+B*ch))) < 7.527:
            raise ArithmeticError("Moebius strip bootstrap derivative")
        if not float(upper(Ball(7.527)*.00171)) < .013:
            raise ArithmeticError("Moebius strip bootstrap exit")
        self.imag_y = float(upper(Ball(7.527)*sigma))
        self.last = None
        self.bubbles = self.project([scalar.ca, scalar.cb])

    def project(self, arrays):
        out = []
        for order in range(5):
            k = np.arange(len(arrays[0].c))
            ix = (k[:, None]*self.grid[None, :]) % self.N
            tr = self.tab[order % 2]
            # For any real y in the closed arc and |eta|<=imag_y:
            # |cos/sin(k(y+i eta))-cos/sin(k y_center)|
            # <=min(2,k*arc_radius)+exp(k*imag_y)-1.
            vertical = np.maximum(0., exp_upper(k*self.imag_y)-1)
            rad = (tr.r[ix]+np.minimum(2., self.rad*k[:, None])
                   +vertical[:, None])*(1+16*EPS)+1e-290
            out.append(dot_matrix(ballstack(arrays), Ball(tr.c[ix], rad)))
            if order < 4:
                arrays = [diff(z, order % 2 == 1) for z in arrays]
        return out

    def base(self, i):
        if i != self.last:
            v, p, _, co = self.Z.data(i)
            self.current = self.project([v, p, *co])
            self.last = i
        return self.current


def complex_coefficient(V, error, metric, sigma):
    """Same signed physical B as the original counter-regular observer.

    Algebraically cancels Q^{-2} and Q sqrt(W) before evaluation. Only the
    additional pure third radial jet is omitted from D0 X. Its derivative
    is omitted in the corresponding derivative of this designated B.
    """
    def interval(k):
        return Ball.endpoints(*metric[k])
    u0, q0, qt0, q20, q30, w0 = [
        interval(k) for k in ("u", "q", "qt", "q2", "q3", "w")]
    xi = 1.699863e-7
    pulse = (.00342**2, .00342, 1., 2*2048*5.91, 2*2048**2*5*5.91)
    pulse_growth = float(exp_upper(9*sigma))
    field_growth = float(exp_upper(1062*sigma))
    error = error*field_growth*(1+16*EPS)+1e-124

    def base(i, j):
        x = V[j][min(i, 2)].a[max(i-2, 0)]*(2 if i == 4 else 1)
        active = metric["on"] if i <= 2 else metric["edge"]
        rad = xi*pulse[i]*2.32*9.**j*pulse_growth if active else 0.
        return x+Ball(0., rad*(1+1e-10)+1e-45)

    def full(i, j):
        return base(i, j)+Ball(0., error[i, j])

    v0, p0, a0, pp0, pa0, aa0 = [
        full(i, j) for i, j in ((0,0), (1,0), (0,1), (2,0), (1,1), (0,2))]
    W0 = 2*v0-(p0*p0+a0*a0)/(w0*w0)
    C0 = (aa0+u0*p0)/(w0*w0)-1
    M0 = (pa0-u0*a0)/(w0*w0)
    ci0 = inverse_floor(C0, C_FLOOR, -1)
    sw0 = sqrt_positive_floor(W0, W_FLOOR)
    z_upper = np.sqrt(max(0., float(upper(q0))))*(1+16*EPS)+1e-20
    velocity = -M0*ci0-Ball(0., z_upper)*sw0*ci0/w0
    dr = Ball(np.array([[1.], [0.]]))
    da = Ball(np.stack((velocity.c, np.ones_like(velocity.c))),
              np.stack((velocity.r+np.zeros_like(velocity.c), np.zeros_like(velocity.c))))

    def jet(i, j):
        return J(full(i, j), dr*full(i+1, j)+da*full(i, j+1))

    v, p, ang, pp, pa, aa = [
        jet(i, j) for i, j in ((0,0), (1,0), (0,1), (2,0), (1,1), (0,2))]
    ppa, paa, aaa = [jet(i, j) for i, j in ((2,1), (1,2), (0,3))]
    q = J(q0, dr*qt0)
    qp = J(qt0, dr*q20)
    qpp = J(q20, dr*q30)
    w = J(w0, dr*w0*u0)
    u = J(u0, dr*q0)
    ww = w*w
    W = 2*v-(p*p+ang*ang)/ww
    S = (pp-u*p)/ww-1
    M = (pa-u*ang)/ww
    C = (aa+u*p)/ww-1
    wi, ci = j_inverse(W, W_FLOOR, 1), j_inverse(C, C_FLOOR, -1)
    sa, ma, ca = (ppa-u*pa)/ww, (paa-u*aa)/ww, (aaa+u*pa)/ww
    drift = -M*ci
    wa = -2*(p*M+ang*C)
    waa = -2*(pa*M+p*ma+aa*C+ang*ca)
    Wd = -2*(p*S+ang*M)+drift*wa
    angular_term = (-waa+wa*wa*wi+ca*wa*ci)*ci*ci/(2*ww)
    T = S-M*M*ci
    F = C*T+q*W/ww
    g = 2*p*T*wi-u
    H = u*S*ci+p*F*ci*wi
    top = J(base(3,0), dr*base(4,0)+da*base(3,1))
    sd = (top-q*p-u*pp)/ww-2*u*(S+1)+drift*sa
    md = sa-q*ang/ww-2*u*M+drift*ma
    cd = ma+u*(S-C)+q*p/ww+drift*ca
    td = sd+2*drift*md+drift*drift*cd
    gd = 2*((pp+drift*pa)*T+p*td-p*T*Wd*wi)*wi-q
    volume = 2*q*ci-3*ww*F*ci*wi
    B = -gd/2-g*g/4-H*g/2+q*angular_term+volume
    return H, B, q, qp, qpp, W.a[0], C.a[0]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(root, notes, out, count, part):
    cert_path = one(notes, "2026-12-08-e68bc6c3-R617-reflected-ad-receipt.json")
    cert = json.loads(cert_path.read_text())
    scalar = Scalar(one(root, "meta.json"), one(root, "jets.bin"))
    field = one(root, "actual-r607-bivariate-jets.npz", cert["fieldSHA256"])
    clock = one(root, "r607-wave-clock.json", cert["metricSHA256"])
    waves = json.loads(clock.read_text())
    with np.load(field) as f:
        tape = [f[k] for k in ("nodes", "regular", "sleeve", "sl", "sr", "lowGrid", "low")]
    cuts = np.unique(np.concatenate((tape[0], tape[3], tape[4], tape[5])))
    angle = ComplexAngular(scalar)
    select = np.array_split(np.arange(len(waves)), count)[part]
    if len(select) == 0:
        raise ValueError("empty clock shard")
    core = [{k: 0. for k in ("B", "H", "DH", "Btheta", "Htheta")} for _ in range(2)]
    rows = []
    for number, index in enumerate(select):
        m = waves[int(index)]
        left, right, i = m["l"], m["r"], m["i"]
        if not scalar.times[i] <= left < right <= scalar.times[i+1]:
            raise ValueError("unaligned original scalar clock")
        points = np.r_[left, cuts[(cuts > left) & (cuts < right)], right]
        for a, b in zip(points, points[1:]):
            err = perturbation(tape, float(a), float(b))
            H, B, q, qp, qpp, W, C = complex_coefficient(
                field_rows(angle, i, float(a), float(b)), err, m, SIGMA)
            mag = lambda v: float(np.max(v.mag()))*(1+16*EPS)+1e-120
            vals = dict(B=mag(B.a[0]), H=mag(H.a[0]), DH=mag(H.a[1].at(0)),
                        Btheta=mag(B.a[1].at(1)), Htheta=mag(H.a[1].at(1)))
            side = int(m["side"])
            if min(abs(a-ROOT[side]), abs(b-ROOT[side])) < .00030001:
                for key in core[side]:
                    core[side][key] = max(core[side][key], vals[key])
            rows.append((int(index), float(a), float(b), side,
                         float(lower(q.a[0])), float(upper(q.a[0])),
                         vals["B"], vals["H"], vals["DH"], vals["Btheta"], vals["Htheta"],
                         float(np.min(np.asarray(W.c)-np.asarray(W.r))),
                         float(np.max(np.asarray(C.c)+np.asarray(C.r)))))
        if (number+1) % 100 == 0:
            print("R627_COMPLEX_PROGRESS", part, number+1, len(rows), flush=True)
    table = np.asarray(rows, dtype="<f8")
    if not np.isfinite(table).all():
        raise ArithmeticError("nonfinite complex coefficient disc")
    out.mkdir(parents=True, exist_ok=True)
    target = out/f"complex-r607-coefficients-{part}.npz"
    np.savez_compressed(target, rows=table)
    receipt = dict(part=part, parts=count, first=int(select[0]), end=int(select[-1])+1,
                   originalClockRows=len(waves), splitRows=len(rows),
                   physicalThetaWidth=SIGMA, moebiusWidth=angle.imag_y, angles=ANGLES,
                   core=core, columns=["clock","a","b","side","qlo","qhi","B","H","DH","Btheta","Htheta",
                                      "unclippedWRealLower","unclippedCRealUpper"],
                   independentComplexFloors=dict(W=W_FLOOR,C=C_FLOOR),
                   provenance=dict(field=digest(field), clock=digest(clock),
                                   scalarMeta=digest(one(root,"meta.json")),
                                   scalarJets=digest(one(root,"jets.bin")),
                                   originalReceipt=digest(cert_path)),
                   npzSHA256=digest(target),
                   scope="Complex physical B,H and their indicated derivatives only; no whole parent norm is asserted.")
    (out/f"complex-r607-coefficients-{part}.json").write_text(json.dumps(receipt)+"\n")
    print("R627_COMPLEX_COEFFICIENTS", json.dumps(receipt), flush=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
