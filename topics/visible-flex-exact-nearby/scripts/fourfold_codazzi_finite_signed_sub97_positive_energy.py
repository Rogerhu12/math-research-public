"""Unbounded true-family positive compression below the old 97 cutoff."""
import gzip
import hashlib
import json
import platform
import tempfile
from pathlib import Path
from fractions import Fraction as F

import ijson
import fourfold_codazzi_finite_signed_unbounded_positive_energy as base

BANDS = (33, 49, 65, 81, 96, 97, 129, 160, 192)
PROFILES = tuple((F(1,d), l) for d in (64,128,256,512) for l in (0,4,16))


def execute(native):
    minima = {(cap, n): [F("1.228"), F("4.08"), None, None] for cap in PROFILES for n in BANDS}
    unpaid = {cap: None for cap in PROFILES}
    crossings = {n: F(0) for n in BANDS}
    chain = hashlib.sha256(b"R150-signed-true-hankel-low65-first-v1").digest()
    count = 0
    jumps = 0
    left = base.BODY
    with gzip.GzipFile(fileobj=native) as stream:
        for row in ijson.items(stream, "inflated_rows.item"):
            lo, hi = map(F, row["interval"])
            base.require(row["index"] == count and lo == left < hi, "complete closed row order")
            left = hi
            jumps += int(row["original_right_interface"] is not None)
            b, bc = row["complete_delta_bounds"], row["original_complete_repaired_bounds"]
            fees = row["complete_delta_fees"]
            intrinsic = row["original_intrinsic_enclosure"]
            def upper(record, key):
                return base.interval(record[key])[1]
            def magnitude(record, key):
                l, h = base.interval(record[key])
                return max(abs(l), abs(h))
            kl, ku = base.interval(intrinsic["K"])
            kl, ku = max(kl, F(1, 2000)), min(ku, F(4))
            eta = base.interval(b["radial_speed"])[0]
            base.require(eta > 0 and 0 < kl <= ku, "same positive physical geometry")
            beta, gamma = magnitude(intrinsic, "beta"), magnitude(intrinsic, "gamma")
            al, el, bl = (upper(b, key) for key in ("local_a_sup", "local_e_sup", "local_b_sup"))
            reaction = al + el + (1 + ku) * bl
            d_hankel = upper(fees, "local_a") + upper(fees, "local_e")
            full_mean = magnitude(b, "full_S_mean")
            d1, d0 = upper(b, "drift_phi_A0"), upper(b, "drift_A0")
            dd1, dell = upper(fees, "drift_phi"), upper(fees, "local_b")
            e0 = base.interval(row["full_delta_A0"])[1]
            e1 = base.interval(row["full_delta_angular_A0"])[1]
            U, V, U1, V1 = (upper(bc, k) for k in ("U_A0", "V_A0", "U_phi_A0", "V_phi_A0"))
            prim0, primfull = upper(bc, "primitive_raw_L2"), upper(b, "primitive_raw_L2")
            dprim = beta * (2*e1*(U + e0 + ku*(V + e0)) + (U1 + V1)*(1 + ku)*e0) / 2
            mean_cross = gamma * (1 + ku) * e1
            tl, th = lo - base.HIGH_ROOT, hi - base.LOW_ROOT
            base.require(tl > 0 and th >= tl and min(dell, dd1, e0, e1, prim0, primfull) >= 0,
                         "full-family Hankel error and primitive")
            numbers = []
            for cap in PROFILES:
                C, decay = cap
                rho = C/8
                base_up = C*th/(rho+th)
                bmax = base_up/(1+decay*tl)
                dbmin = C*rho/((rho+th)**2*(1+decay*th)) - decay*base_up/(1+decay*tl)**2
                q = 1 + bmax
                for n in BANDS:
                    M = 4*n
                    prim = 2*q*min(primfull, prim0/(n-32) + dprim)
                    # All large n>M32, only the explicit full-family increment
                    # contributes Hankel frequencies k+j >= 66.
                    raw = q*(2*reaction+d1) + dd1 + prim
                    # The nonzero Toeplitz coefficients of A+E plus the
                    # symmetric drift are -3 beta S_l; the zero coefficient
                    # is -4 beta S_mean. Keep either valid full offdiag bound.
                    off = min(al+el+d1, 4*beta*full_mean+3*d1+d_hankel) + bmax*bl + dd1
                    pairs = []
                    for principal_pay, lower_pay in ((F(1),F(1,4)),(F(1,4),F(3,2)),(F(1),F(3,4))):
                        c = 2*kl - bmax**2/principal_pay
                        if c <= 0:
                            continue
                        c *= eta
                        if principal_pay == 1 and lower_pay == F(1,4):
                            raw_num = dbmin - raw + M*c
                            raw_v = min(c/th, raw_num/(1+M*(th if raw_num >= 0 else tl)))
                            pairs.append((eta-raw/M, raw_v))
                        cu = (2-principal_pay-lower_pay)*eta - (prim+2*dell)/M
                        loss = 2*ku*dell + bmax*(2*el+d1) + prim + off**2/(lower_pay*eta*M)
                        num = dbmin - loss + M*c
                        pairs.append((cu, min(c/th,num/(1+M*(th if num >= 0 else tl)))))
                    if not pairs:
                        if unpaid[cap] is None:
                            unpaid[cap] = count
                        numbers.append("unpaid_principal")
                        continue
                    cu, cv = max(pairs, key=lambda z: min(z))
                    u = minima[cap, n]
                    if cu < u[0]:
                        u[0], u[2] = cu, count
                    if cv < u[1]:
                        u[1], u[3] = cv, count
                    numbers.extend((base.outward(cu), base.outward(cv)))
            for n in BANDS:
                crossings[n] = max(crossings[n], 4*(n-1)*d0 + reaction + primfull + (mean_cross if n <= 96 else 0))
            chain = hashlib.sha256(chain + json.dumps([count, numbers], separators=(",", ":")).encode()).digest()
            count += 1
    base.require(count == 4650 and left == base.R and jumps == 3594, "all original full-family cells/interfaces")
    result = dict(cells=count, interfaces=jumps, native=base.WHOLE, bounds={},
                  radial_signed_row_chain=chain.hex(), old_targets_computed=0)
    for cap in PROFILES:
        rows = []
        for n in BANDS:
            u, v, iw, jw = minima[cap, n]
            good = unpaid[cap] is None
            # The full existing collar mean-rank fee is paid for crossing;
            # its input has not been zeroed after moving the cutoff.
            rc = 4*(n-1)*F(11,500)+F("1.232276")+F(".359852")+(F("2.929323") if n <= 96 else 0)
            rows.append(dict(first_mode=n, u=base.outward(u) if good else None,
                             v=base.outward(v) if good else None, worst_u=iw, worst_v=jw,
                             first_unpaid_principal=unpaid[cap], whole_crossing=base.outward(max(rc,crossings[n]),True)))
        result["bounds"][str(cap[0]) + ":" + str(cap[1])] = rows
    raw = json.dumps(result, sort_keys=True, separators=(",", ":"))
    print("R150_SIGNED_HANKEL", raw, flush=True)
    print("R150_SIGNED_HANKEL_SHA256", base.sha(raw.encode()), flush=True)


if __name__ == "__main__":
    base.require(platform.python_version() == "3.12.14" and ijson.__version__ == "3.4.0.post0", "fixed reader")
    base.require(base.sha(Path(base.__file__).read_bytes()) == "91c7262f2f7955ee22446971596740dd5c09a8343e83f7ee362a9e1b5e855bbf",
                 "only validated prior byte-restoration and exact-display helpers")
    with tempfile.TemporaryFile() as native:
        base.restore(native)
        execute(native)
