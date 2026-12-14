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
