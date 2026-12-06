"""Certify the complete doubled Gaussian theta on its specified CM frame."""
from collections import Counter
from flint import acb, arb, ctx


def main():
    ctx.prec = 384
    ell = 137
    limit = 160
    # beta=11+4i. The output Schrödinger Gaussian line is j=I*t.
    root = (11 * pow(4, -1, ell)) % ell
    assert root * root % ell == ell - 1
    character = [0] * ell
    for value in range(1, ell):
        residue = pow(value, (ell - 1) // 2, ell)
        character[value] = 1 if residue == 1 else -1
    assert character[5] == -1
    by_norm = Counter()
    for t in range(-limit, limit + 1):
        for j in range(-limit, limit + 1):
            sign = -1 if (t * j) % 2 else 1
            by_norm[t * t + j * j] += sign * character[(j - root * t) % ell]

    pi = arb.pi()
    a = pi / (2 * ell)
    radius = (
        4 * (1 + arb(2 * ell).sqrt()) * (-a * (limit + 1) ** 2).exp()
        / (1 - (-a * (2 * limit + 3)).exp())
    )
    for new_norm in (1, 5):
        phase = -new_norm * pow((4 * root) % ell, -1, ell)
        value = acb(0)
        for norm, multiplicity in sorted(by_norm.items()):
            if not multiplicity:
                continue
            angle = 2 * pi * ((phase * norm) % ell) / ell
            value += multiplicity * acb(-a * norm, angle).exp()
        nonzero = abs(value) > radius
        print("N(lambda) =", new_norm)
        print("truncated real part =", value.real)
        print("truncated imaginary part =", value.imag)
        print("absolute tail at most", radius)
        print("proved nonzero =", nonzero)
        if new_norm == 1:
            # This is the known P_137(0)*U(0)=0 comparison.
            assert not nonzero


if __name__ == "__main__":
    main()
