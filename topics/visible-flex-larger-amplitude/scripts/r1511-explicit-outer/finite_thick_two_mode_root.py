"""Validated two-mode matching on the finite-width thick reference of R1588.

The decimal approximation only chooses the center. The existence proof uses
the interval Taylor matrices, their two parameter derivatives, and a closed
two-dimensional contraction box. All pieces use the physical radius integral.
"""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import root
from flint import arb, arb_mat, arb_series, ctx
from smooth_normal_drop_controls import Shape
from two_drop_sphere_23 import actual

ctx.prec = 192
OUT = Path("thick_root_native")
OUT.mkdir(exist_ok=True)
R = arb("3.2061")
L1 = arb("2.0134")
G = arb(".6")
B = arb(".72") * R
E = arb(".09")
KNOTS = [arb(0), E, 1-E, arb(1)]


def divide(a, b):
    # Handle the zero numerator as a regular series too (python-flint 0.8).
    if not isinstance(b, arb_series):
        return a / b
    aa = a if isinstance(a, arb_series) else arb_series([a])
    q = []
    for n in range(ctx.cap):
        residual = aa[n]
        for k in range(1, n+1):
            residual -= b[k] * q[n-k]
        q.append(residual / b[0])
    return arb_series(q)


class Dual:
    """Value and two partial derivatives, with scalar or local series entries."""
    def __init__(self, value, dl=0, dt=0):
        self.v, self.l, self.t = value, dl, dt

    def __add__(self, other):
        o = as_dual(other)
        return Dual(self.v+o.v, self.l+o.l, self.t+o.t)

    __radd__ = __add__

    def __neg__(self):
        return Dual(-self.v, -self.l, -self.t)

    def __sub__(self, other):
        return self + (-as_dual(other))

    def __rsub__(self, other):
        return as_dual(other) + (-self)

    def __mul__(self, other):
        o = as_dual(other)
        return Dual(self.v*o.v, self.l*o.v+self.v*o.l,
                    self.t*o.v+self.v*o.t)

    __rmul__ = __mul__

    def inv(self):
        inv = divide(arb(1), self.v)
        return Dual(inv, -self.l*inv*inv, -self.t*inv*inv)

    def __truediv__(self, other):
        o = as_dual(other)
        den = o.v
        val = divide(self.v,den)
        return Dual(val, divide(self.l-val*o.l,den), divide(self.t-val*o.t,den))

    def __rtruediv__(self, other):
        return as_dual(other) * self.inv()

    def sqrt(self):
        val = self.v.sqrt()
        return Dual(val, divide(self.l,2*val), divide(self.t,2*val))

    def atan(self):
        den = 1 + self.v*self.v
        return Dual(self.v.atan(), self.l/den, self.t/den)

    def sin_cos(self):
        s, c = self.v.sin(), self.v.cos()
        return Dual(s, c*self.l, c*self.t), Dual(c, -s*self.l, -s*self.t)

    def map(self, fun):
        return Dual(fun(self.v), fun(self.l), fun(self.t))

    def components(self):
        return (self.v, self.l, self.t)


def as_dual(x):
    return x if isinstance(x, Dual) else Dual(x)


def const(x):
    return Dual(arb(x), arb(0), arb(0))


def as_series(x):
    return x if isinstance(x, arb_series) else arb_series([x])


def coeff(x, k):
    return x.map(lambda y: as_series(y)[k])


def ease(x, zone):
    if zone == 1:
        return (x - E/2)/(1-E)
    u = (x if zone == 0 else 1-x)/E
    val = E*u**4*(arb("2.5") - 3*u + u*u)
    return (val if zone == 0 else 1-E-val)/(1-E)


def normal(slope):
    return slope/(1+slope*slope).sqrt()


def geometry(section, x0, zone, r0, w1, w2):
    # The polynomial knot is fixed by the caller even at its shared endpoint.
    x = arb_series([x0, 1])
    h = ease(x, zone)
    if section == 5:
        theta0 = w2.atan()
        theta = theta0 + (const(arb.pi()/2)-theta0)*h
        sn, cs = theta.sin_cos()
        speed = cs*B
        radius = r0 + speed.map(lambda a: as_series(a).integral())
        return radius, sn, cs, const(B), speed
    r = Dual((arb(".75") if section == 1 else R-arb(".25")) + x/2)
    if section == 1:
        start, end = normal(r*G), normal(w1)
    else:
        start, end = normal(w1), normal(w2)
    sn = start*(1-h) + end*h
    cs = (1-sn*sn).sqrt()
    return r, sn, cs, const(arb(".5"))/cs, None


def matrices(geom, j, order):
    r, c, p, ds, _ = geom
    a = -ds*p*(j*j-1)/r
    b = -ds*c*(j*j)/r
    ratio = -p/c
    cells = [a, b, ratio*a, ratio*b]
    columns = [[as_series(v) for v in cell.components()] for cell in cells]
    blocks = []
    for k in range(order):
        out = arb_mat(6, 6)
        for n, triplet in enumerate(columns):
            i, h = divmod(n, 2)
            val, dl, dt = [v[k] for v in triplet]
            out[i,h]=val
            out[i+2,h+2]=val
            out[i+4,h+4]=val
            out[i+2,h]=dl
            out[i+4,h]=dt
        blocks.append(out)
    return blocks


def coefficients(m, order):
    # D^k U(s)/k! = C_k(s) U(s) for every fundamental matrix U.
    cs = [arb_mat([[int(i == j) for j in range(6)] for i in range(6)])]
    for k in range(order):
        z = m[0]*cs[k]
        for h in range(1, k+1):
            z += m[h]*cs[k-h]
        cs.append(z / (k+1))
    return cs


def norm_inf(mat):
    return max(sum(mat[i,j].abs_upper() for j in range(6)).upper() for i in range(6))


def pair_product(mats):
    while len(mats) > 1:
        mats = [mats[i+1]*mats[i] if i+1 < len(mats) else mats[i]
                for i in range(0, len(mats), 2)]
    return mats[0]


def horner(vals, dx):
    z = vals[-1]
    for y in reversed(vals[:-1]):
        z = z*dx + y
    return z


def transfer(section, j, r0, w1, w2, order, sides, middle):
    mats = []
    rleft = r0
    for zone, n in enumerate((sides, middle, sides)):
        step = (KNOTS[zone+1]-KNOTS[zone])/n
        for i in range(n):
            x0 = KNOTS[zone]+i*step
            slab = x0 + arb(step/2, step/2)
            gp = geometry(section, x0, zone, rleft, w1, w2)
            gs = geometry(section, slab, zone, rleft, w1, w2)
            if section == 5:
                sup = coeff(gs[4], 0).map(lambda v: arb(0,step*v.abs_upper()))
                gs = geometry(section, slab, zone, rleft+sup, w1, w2)
                # Verified radius integral and both parameter derivatives.
                values = [coeff(gp[4], k)*(1/arb(k+1)) for k in range(order-1)]
                last = coeff(gs[4], order-1)*(step**order/order)
                rleft = rleft + horner(values,step)*step + last
            mp = matrices(gp, j, order)
            ms = matrices(gs, j, order)
            c = coefficients(mp, order-1)
            last = coefficients(ms, order)[-1]
            error = (step**order)*norm_inf(last)*(step*norm_inf(ms[0])).exp()
            mat = horner(c, step)
            # Taylor error is bounded in the induced maximum norm on all
            # three two-vector blocks. Preserve their exact derivative structure.
            for row in range(6):
                for col in range(6):
                    if row//2 == col//2 or col < 2:
                        mat[row,col] = mat[row,col] + arb(0,error)
            mats.append(mat)
    return pair_product(mats)


def cone(a, f, j, w, ri, ro):
    fp = ((j*j-1)*a/w + j*j*f)/ri
    last = f + fp*(ro-ri)
    return w*(fp*ro-last*(j*j))/(j*j-1), last


def apply(mat, a, f):
    vec = arb_mat([[v] for v in (a.v, f.v, a.l, f.l, a.t, f.t)])
    v = mat*vec
    return Dual(v[0,0],v[2,0],v[4,0]), Dual(v[1,0],v[3,0],v[5,0])


def shoot(x, dx, resolution):
    lam = Dual(arb(x[0], dx), arb(1), arb(0))
    t = Dual(arb(x[1], dx), arb(0), arb(1))
    w1 = const(G/L1)
    w2 = w1/lam
    rturn = (t+1)*R+arb(".25")
    res = []
    for j in (2,3):
        f = const(arb(".75")**j)
        a = f*(-G*arb(".75")*j/(j+1))
        dw1 = transfer(1, j, const(0), w1, w2, *resolution)
        a,f = apply(dw1,a,f)
        a,f = cone(a,f,j,w1,arb("1.25"),R-arb(".25"))
        dw2 = transfer(3, j, const(0), w1, w2, *resolution)
        a,f = apply(dw2,a,f)
        a,f = cone(a,f,j,w2,R+arb(".25"),rturn)
        rot = transfer(5, j, rturn, w1, w2, *resolution)
        a,f = apply(rot,a,f)
        res.append((a,f))
    return res


def newton_center():
    def fun(v):
        model = Shape(.6,.25,.72,np.log([2.0134,3.2061,v[0],v[1]]))
        vals = actual(model,np.ones(2))[0]
        return vals[[1,3]]
    result = root(fun, [1.79329,.28353],tol=1e-11)
    print("FLOAT seed only",result.x.tolist(),fun(result.x).tolist(),flush=True)
    return [arb(format(v, ".16f")) for v in result.x]


def certify(center, res, width):
    ctx.cap = res[0]+3
    point = shoot(center,arb(0),res)
    box = shoot(center,width,res)
    f0 = arb_mat([[f.v] for a,f in point])
    j0 = arb_mat([[f.l.mid(),f.t.mid()] for a,f in point])
    J = arb_mat([[f.l,f.t] for a,f in box])
    # Exact dyadic midpoint matrix times its rigorous inverse enclosure.
    P = j0.inv()
    identity = arb_mat([[1,0],[0,1]])
    defect = identity-P*J
    contraction = max(sum(defect[i,j].abs_upper() for j in range(2)).upper()
                      for i in range(2))
    disp = P*f0
    displacement = max(disp[i,0].abs_upper() for i in range(2))
    bound = displacement + contraction*width
    inside = (center[0]-width > arb("1.78") and center[0]+width < arb("1.81")
              and center[1]-width > arb(".275") and center[1]+width < arb(".295"))
    return dict(resolution=res,boxRadius=str(width),insideThick=inside,
                center=[str(v) for v in center],physicalParameters=["2.0134","3.2061",".6",".25",".72"],
                endpointAtCenter=[str(f.v) for a,f in point],
                endpointJacobians=[[str(f.l),str(f.t)] for a,f in box],
                horizontalAtRoot=[str(a.v) for a,f in box],
                determinant=str(J.det()),contraction=str(contraction),
                displacement=str(displacement),imageRadiusUpper=str(bound),
                proved=bool(inside and contraction < 1 and bound < width))


if __name__ == "__main__":
    # Use the already returned original independent DOP853 center.
    center = [arb("1.7932809356078756"), arb(".2835615931524743")]
    rows = []
    for res, radius in [((14,12,48),"1e-6"),((18,18,72),"1e-8")]:
        row = certify(center,res,arb(radius))
        rows.append(row)
        (OUT/"receipt.json").write_text(json.dumps(rows,indent=2))
        print("CERT",json.dumps(row),flush=True)
