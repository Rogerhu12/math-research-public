"""Verify the frozen receipts and the new uniform 81/32-through-R bound."""
import argparse
from fractions import Fraction as Q
import gzip
import hashlib
import json
from pathlib import Path
import re


def read_pinned(path, sha, compressed=False):
    payload = Path(path).read_bytes()
    assert hashlib.sha256(payload).hexdigest() == sha
    return json.loads(gzip.decompress(payload) if compressed else payload)


def sqrt_upper(x):
    from math import isqrt
    scale = 10**30
    return Q(1 + isqrt(x.numerator * scale**2 // x.denominator), scale)


def exp_upper(x):
    total = term = Q(1)
    for j in range(1, 52):
        term *= x / j
        total += term
    assert x < 6
    return total + term * x / 52 / (1 - x / 53)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ("native", "r219", "r185"):
        cli.add_argument(name)
    args = cli.parse_args()
    rates = read_pinned(args.native, "ad6efc2a226131245ff4197a0b5da2843578224368a340f7a50d383c03a1819b", True)
    orders = read_pinned(args.r219, "43a40084c4ffbcbce6ad59aabfff31363a88a8cd733ca7a608b1a70f271a5a64")
    ordinary = read_pinned(args.r185, "4c4a7fcb3fcf9f891798705635597a143c5ca8c96bea4b2987db5c6007b70e3d")
    left, right = Q(81, 32), Q(25, 8)
    pos, opt = Q(9, 10), Q(0)
    assert rates["complete"] and len(rates["reference_rows"]) == 949
    for row in rates["reference_rows"]:
        a, b = map(Q, row["interval"])
        assert pos == a < b
        pos = b
        ball = row["bounds"]["C_rate"]["lower"]
        m = re.fullmatch(r"\[([-+0-9.eE]+) \+/- ([-+0-9.eE]+)\]", ball)
        assert m is not None
        center, radius = map(Q, m.groups())
        assert center > radius >= 0
        opt += max(0, b - max(a, left)) * (center + radius)
    assert pos == right and opt < Q("1.453")
    assert exp_upper(2 * Q("1.453")) < 19 and exp_upper(4 * Q("1.453")) < 335

    assert orders["complete"] and len(orders["observations"]) == 34
    obs = {Q(r["radial_interval"][0]): r for r in orders["observations"]}
    mainrow, earlier = obs[Q(45, 16)], obs[Q(33, 16)]
    support, larger = [list(map(Q, r["starts_in_original_radius"])) for r in (mainrow, earlier)]
    assert larger[2] < support[1] < support[2] < left
    v0, v1, v2, _ = map(Q, mainrow["weighted_physical_orders"])
    _, _, d2, d3 = map(Q, earlier["weighted_physical_orders"])
    assert v0 < Q("4.36e-9") and v1 < Q("1.600e-8") and v2 < Q("5.840e-8")
    g0 = Q(".683") * 14 * d3 / (4 * Q("2.74") * (d2 - Q("1e-24")))
    assert g0 < Q("3.22")
    assert ordinary["complete"] and Q(ordinary["weighted_selected_source"]) < Q("1.48e-13")
    assert Q(ordinary["exact_physical_reference_attenuation"]) < Q("3.702e-9")

    a, b, c = Q("4.36e-9"), Q("1.60e-8"), Q("5.84e-8")
    V0, V1 = Q("3.2")*a, Q("3.2")*b
    B = Q("3.2")*Q(".683")*c + Q("4.14")*Q("3.22")*V1/Q("2.1")
    V2 = B/Q(".682") + Q("2e-10")
    assert Q("3.5e-14")*1728 < Q("2e-10") / sqrt_upper(1/(Q(".682")*Q(".15")))
    N0, N1, N2 = [value*sqrt_upper(1/Q("2.1")) for value in (V0, V1, V2)]
    G = Q("3.2")*Q(".683")*c*sqrt_upper(1/Q("2.1"))/Q("2.062")
    H1 = Q("2.025")*N1 + Q("24.4")*Q(".057")*N0
    H2 = (Q("2.025") + 3*Q("24.4")*Q("3.09e-7"))*N2 + G
    src = Q(".683")*c*sqrt_upper(Q(14))/2 + (Q(".454")*Q(".334")*N2+Q("2.07")*N1)*Q("3.22")
    Dr = 14*(H2+N2+3*N1+H1)+src
    H = sqrt_upper(N1*N2/(right-left)+2*N2*Dr)
    assert Dr < Q("2.322e-5") and H < Q("4.62e-6")
    x = Q("2e-7")
    q = Q("3.562e-6")*19*x + Q("6.001")*Q("2.022")*(x*x+Q("2e-9")**2)
    g = sqrt_upper(Q(128))*335*Q("1.48e-13")
    d = Q("5.5e-12")+Q("1.431")*38*q+Q(".72")*Q("2.39")*g
    y = Q(".824")*d + Q("3.702e-9")*335*16*Q("1.06e-7")+Q("4.899")*38*q+Q(".72")*(Q(".824")+1+Q("1.39")*Q(".824"))*g
    cost = Q("6.01")*d+(42+Q("6.01")*Q("1.39"))*y + sqrt_upper(42**2+Q("6.01")**2)*H/1024 + Q("36.5")*Q("6.553e-10")+Q("1e-10")
    assert cost < Q("4.90e-7")
    print("81/32 <= r <= 25/8, full true pointwise body < 4.90e-7")


if __name__ == "__main__":
    main()
