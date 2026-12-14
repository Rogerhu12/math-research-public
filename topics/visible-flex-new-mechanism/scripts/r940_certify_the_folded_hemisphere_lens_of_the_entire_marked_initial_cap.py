"""Enclose the physical parabolic start and a full interval of spindle lens data."""
from flint import arb, ctx
import r940_certify_the_parabolic_initial_cap_area_at_fixed_diameter_and_marked_distance as prelude

ctx.prec = 128
pi = arb.pi()
rho = arb(204) / 1000
target = arb(12157) / 1000
rear_constant = arb(2814) / 1000
mark = arb(17) / 10


def angle(a):
    """Invert on (1.7, 2) where the derivative is positive."""
    rhs = (rear_constant - rho * pi) / (a - rho)
    lo, hi = arb(17) / 10, arb(2)
    assert lo + lo.sin() < rhs and hi + hi.sin() > rhs
    for i in range(76):
        mid = (lo + hi) / 2
        residual = mid + mid.sin() - rhs
        if residual < 0:
            lo = mid
        elif residual > 0:
            hi = mid
        else:
            raise ArithmeticError("uncertain angle sign")
    return lo.union(hi)


class Dual:
    def __init__(self, value, rate=0):
        self.v = arb(value)
        self.d = arb(rate)

    @staticmethod
    def lift(x):
        return x if isinstance(x, Dual) else Dual(x)

    def __add__(self, other):
        other = self.lift(other)
        return Dual(self.v+other.v, self.d+other.d)

    __radd__ = __add__

    def __neg__(self):
        return Dual(-self.v, -self.d)

    def __sub__(self, other):
        return self + (-self.lift(other))

    def __rsub__(self, other):
        return self.lift(other) - self

    def __mul__(self, other):
        other = self.lift(other)
        return Dual(self.v*other.v, self.d*other.v+self.v*other.d)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.lift(other)
        ratio = self.v/other.v
        return Dual(ratio, (self.d-ratio*other.d)/other.v)

    def __rtruediv__(self, other):
        return self.lift(other) / self

    def __pow__(self, n):
        return Dual(self.v**n, n*(self.v**(n-1))*self.d)

    def sqrt(self):
        val = self.v.sqrt()
        return Dual(val, self.d/(2*val))

    def atan(self):
        return Dual(self.v.atan(),self.d/(1+self.v**2))

    def acos(self):
        return Dual(self.v.acos(),-self.d/(1-self.v**2).sqrt())


def area_rate(q,c,steps):
    """Interval automatic differentiation of the three physical sheets."""
    b=Dual(1-rho);R=Dual(rho);q=Dual(q);c=Dual(c,1)
    h=Dual(1)-2*q*c
    zm=(2*(b*b-q*q)/(h+(h*h+4*c*c*(b*b-q*q)).sqrt())).sqrt()
    val=Dual(4*pi)*(1-zm/b)
    dt=pi/(2*steps)
    for j in range(steps):
        t=(j*dt).union((j+1)*dt)
        sn=Dual(t.sin());cs=Dual(t.cos());z=zm*sn;zd=zm*cs
        x=q-c*z*z
        f=(h+c*c*(zm*zm+z*z)).sqrt()
        y=zm*cs*f
        yd=-zm*sn*f+zm*cs*c*c*z*zd/f
        W=(1+4*c*c*z*z).sqrt()
        speed=((W*zd)**2+yd**2).sqrt()
        n12=-(q+c*z*z)/(b*W)
        beta=n12.acos()
        half=((1-n12)/(1+n12)).sqrt()
        sheet=4*zd/b*(Dual(pi)-(y/(-x)).atan())
        face=4*zd*y*(W-2*c*R/W**2)
        edge=4*R*speed*(beta+R*half*(1/b-2*c*(zd/speed)**2/W))
        val+=Dual(dt)*(sheet+face+edge)
    return val.d


def main():
    phi = angle(arb(1))
    q = (1-rho) * phi.cos()
    bounds = []
    for c in [arb(1075)/1000, arb(1095)/1000]:
        prelude.C = c
        for steps in [4096, 16384, 65536, 262144]:
            area = prelude.lower_area(q, steps)
            if (c < arb(108)/100 and area < target) or (c > arb(108)/100 and area > target):
                break
        else:
            raise ArithmeticError((c, area))
        bounds.append(area)
        print("PARABOLIC_TENSOR_AREA", str(c), steps, str(area.lower()), str(area.upper()), flush=True)
    rates=[]
    for j in range(8):
        lo=arb(1075)/1000+arb(j)/400
        hi=lo+arb(1)/400
        rate=area_rate(q,lo.union(hi),1536)
        assert rate > arb(1)/5
        rates.append(rate.lower())
    print("INITIAL_AREA_SLOPE",str(min(rates)),flush=True)
    for j in range(100):
        lo = 1 - arb(3*(j+1))/10000
        hi = 1 - arb(3*j)/10000
        a = lo.union(hi)
        interval = angle(hi).union(angle(lo))
        Y = (a-rho)*interval.sin()
        # Unwrap s in the interval [1.697,1.703] on each side.
        max_half = rear_constant - arb(1697)/1000
        req = 2*max_half/pi
        assert Y > req and a > req and a*interval.sin() > req
        assert interval > (arb(1735)/1000)/a
    print("EXACT_MARKED_REAR_GEODESIC", str(phi), str(q), 100, [str(v) for v in bounds], flush=True)


if __name__ == "__main__":
    main()
