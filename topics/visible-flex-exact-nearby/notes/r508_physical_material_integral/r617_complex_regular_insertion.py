"""Integrate real-to-complex regular insertion bounds using the saved signed R607 wave cells."""
import json
import sys
from decimal import Decimal
from pathlib import Path

from r607_signed_action_mass import Box, ROOT, box, digest, read

D = Decimal
CUT = D(".00015")
WIDTH = D(".38")
ROOT_ERROR = D("3e-12")
MIDPOINT_SHA = "8c235a7e80db8fd370c8fab35d61dbf6ae86e408c794ac9cdb4410df8fe76758"


def pospow(x, exponent):
    """Upper bound of x^exponent for positive Decimal x and nonnegative exponent."""
    if exponent < 0 or x < 0:
        raise ValueError("nonnegative power required")
    if not x:
        return D(1) if not exponent else x
    return ((x.ln().next_plus() * exponent).next_plus().exp()).next_plus()


def three_lines(real, broad):
    """Hadamard on physical theta, at .00171 between 0 and .0045."""
    a = pospow(real.mag(), D(1) - WIDTH)
    return box((a * pospow(D(broad), WIDTH)).next_plus())


def side_budget(rows, side):
    regular, hqp, radial = [box(0) for _ in range(3)]
    q_inv_34_time = box(0)
    n = 0
    for row, frame in rows:
        l, r, _, ql, qh, hl, hh, _, _, bl, bh = row
        tb = box(r) - box(ROOT[side]) if side == 0 else box(ROOT[side]) - box(l)
        if tb.hi + ROOT_ERROR < CUT:
            continue
        dt = box(r) - box(l)
        width = min(dt.hi, (tb.hi + ROOT_ERROR - CUT).next_plus())
        if width <= 0:
            continue
        # The true material q is at least 2.1964 t on both first .0008
        # and at least 1/625 outside them. Intersect only on t >= CUT.
        low = max(box(ql).lo, (D("2.1964") * CUT).next_minus())
        if box(qh).hi < low:
            continue
        q = Box(low, box(qh).hi)
        z = q.sqrt()
        weight = box(width) / (z*z.sqrt())
        q_inv_34_time += weight
        regular += weight * three_lines(Box(bl,bh), "4.04e8")
        hqp += weight * three_lines(Box(hl,hh), "40") * Box(*frame["qt"]).mag() / (4*q)
        # A radial-only alternative over all complete and partial outer cells.
        q2 = Box(*frame["q2"]); qp = Box(*frame["qt"])
        radial += weight * (-q2/(4*q)+5*qp*qp/(16*q*q)).mag()
        n += 1
    return dict(cells=n, regular=str(regular.hi), Hqp=str(hqp.hi),
                directRadial=str(radial.hi), inversePowerTime=str(q_inv_34_time.hi))


def main(root, receipt, pilot, dest):
    index = json.loads(receipt.read_text())
    if index["totalSplitRows"] != 13364 or digest(pilot) != MIDPOINT_SHA:
        raise ValueError("wrong wave cells or finite midpoint certificate")
    rows = read(root, index)
    ans = [side_budget(s, i) for i,s in enumerate(rows)]
    jets = json.loads(pilot.read_text())["alignedPhysicalRootJets"]
    part = dict(physicalThetaWidth=".00171", broadPhysicalWidth=".0045",
                core=".00015", sides=ans, alignedPhysicalRootJets=jets,
                reflectedReceiptSHA256=digest(receipt), midpointSHA256=digest(pilot))
    dest.write_text(json.dumps(part,separators=(",",":"))+"\n")
    print("R617_COMPLEX_REGULAR_MASS", json.dumps(part,separators=(",",":")), digest(dest), flush=True)


if __name__ == "__main__":
    main(*(Path(s) for s in sys.argv[1:]))
