"""Exact length compatibility floor for the second frozen .148-radian trial."""
from fractions import Fraction as Q
from math import comb


def beta(i, j):
    return Q(1, (i+j+1)*comb(i+j, i))


def main():
    a, b, height, angle = Q(1), Q(19, 10), Q(3, 200), Q(37, 250)
    width = b-a
    arch = (192*height/width)**2 * (beta(4, 4)-4*beta(5, 4)+4*beta(6, 4))
    clock = (30*angle/width)**2 * (beta(4, 4)+2*width*beta(5, 4)+width**2*beta(6, 4))/2
    length_squared_upper = width**2*(1+arch+clock)
    chord_squared_lower = width**2+2*a*b*(angle**2/2-angle**4/24)
    floor = chord_squared_lower/length_squared_upper-1
    assert arch == Q(128, 86625)
    assert clock == Q(3193877, 77962500)
    assert floor == Q(258489477457, 30476841375000) > Q(".0084815")
    for name, value in [("mean_arch", arch), ("mean_clock", clock),
                        ("length_squared_upper", length_squared_upper),
                        ("chord_squared_lower", chord_squared_lower), ("relative_gram_floor", floor)]:
        print(name, str(value), float(value))


if __name__ == "__main__":
    main()
