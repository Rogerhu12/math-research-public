"""Signed angular coercivity of the full real-family positive body on all modes j >= N."""
import gzip
import hashlib
import json
import platform
import re
import subprocess
import tempfile
from fractions import Fraction as F
from pathlib import Path

import ijson

TOP = Path("topics/visible-flex-exact-nearby")
MANIFEST = TOP / "notes/2026-11-28-full-physical-multiple-shooting-inputs.json"
MANIFEST_SHA = "fb7f1470d9c7f3ad9463a2135d4864be4f97bac1e89966575423cf3f7496de9d"
WHOLE = "1f3e5fa630f39a667a96102f103ac8977d00e580f698a83904f361c5a05c6f3c"
LOW_ROOT = F(1191984371497, 5000000000000)
HIGH_ROOT = F(2383968743003, 10000000000000)
BODY = F(1192029371497, 5000000000000)
R = F(25, 8)
CAPS = tuple(F(1, n) for n in (8, 16, 32, 64))
BANDS = (97, 129, 193, 257, 385, 513, 769, 1025, 2049, 4097, 16385, 65537)
DECIMAL = re.compile(r"^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$")


def require(test, what):
    if not test:
        raise ValueError(what)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def checked_spec(spec):
    raw = Path(spec["path"]).read_bytes()
    require(sha(raw) == spec["sha256"] and len(raw) == spec["bytes"], spec["path"])
    return json.loads(raw)


def restore(out):
    raw = MANIFEST.read_bytes()
    require(sha(raw) == MANIFEST_SHA, "immutable original 120-file input manifest")
    m = json.loads(raw)
    files = {x["role"]: x for x in m["files"]}
    summ = checked_spec(files["body_summary"])
    parts = checked_spec(files["body_parts_manifest"])
    require(summ["complete"] and summ["failure"] is None and summ["full_delta_positive_high_inverse_proved"]
            and len(summ["gates"]) == 11 and all(g["passed"] for g in summ["gates"]),
            "complete original full degree96-family positive result")
    require(summ["native_sha256"] == parts["original_sha256"] == WHOLE
            and parts["native_complete"] and parts["native_failure"] is None
            and summ["complete_original_rows"] == 4650
            and summ["original_right_interfaces_preserved"] == 3594
            and tuple(map(F, summ["exact_radial_interval"])) == (BODY, R)
            and summ["derived_definition_sha256"] == "440866a368f68b472bc904c90fbe9862f2ff13e9f884ffced6a4819c04866a47"
            and summ["explicit_direction_definition_sha256"] == "6a71cb8109b095cd242823d181e7c1ef525355b9b90bf8c59f88668b68231d04",
            "same region, complete repair and full direction")
    hist = [x for x in m["historical_inputs"] if x["role"].startswith("original_positive_native_part_")]
    require(len(hist) == len(parts["parts"]) == 13, "all 13 native pieces")
    commits = {x["commit"] for x in hist}
    require(commits == {"12b06502f2e4d522ca5dc16d6064267859b3a0a1"}, "original byte carrier")
    subprocess.run(["git", "fetch", "--quiet", "--no-tags", "--depth=1", "--filter=blob:none",
                    "origin", next(iter(commits))], check=True)
    whole = hashlib.sha256()
    for i, (x, p) in enumerate(zip(hist, parts["parts"])):
        require(i == p["index"] == x["index"] and p["offset"] == x["offset"] == out.tell()
                and Path(x["path"]).name == p["file"], "typed byte order")
        data = subprocess.check_output(["git", "show", x["commit"] + ":" + x["path"]])
        identity = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        require(len(data) == x["bytes"] == p["compressed_bytes"]
                and sha(data) == x["sha256"] == p["compressed_sha256"]
                and identity == x["git_blob_sha"], "complete historical part")
        original = gzip.decompress(data)
        require(len(original) == p["bytes"] == x["uncompressed_chunk_bytes"]
                and sha(original) == p["sha256"] == x["uncompressed_chunk_sha256"], "original chunk")
        whole.update(original)
        out.write(original)
    require(whole.hexdigest() == WHOLE and out.tell() == parts["original_bytes"] == 25507783,
            "prior entire compressed native before scientific arithmetic")
    out.seek(0)


def decimal(token):
    token = token.strip()
    require(DECIMAL.fullmatch(token), "finite base-ten scalar " + token)
    return F(token)


def interval(record):
    text = str(record["ball"]).strip().strip("[]").strip()
    if "+/-" not in text:
        z = decimal(text)
        return z, z
    mid, radius = text.split("+/-")
    mid = decimal(mid) if mid.strip() else F(0)
    radius = decimal(radius)
    require(radius >= 0, "nonnegative printed Arb radius")
    return mid - radius, mid + radius


def outward(value, upwards=False):
    # Exact rational input to directed dyadic serialization; no binary floating point.
    scaled = value * (1 << 40)
    integer = -((-scaled.numerator) // scaled.denominator) if upwards else scaled.numerator // scaled.denominator
    return str(F(integer, 1 << 40))


def execute(f):
    # Each profile uses the common variable t = r-rstar on the collar AND body.
    minima = {(cap, n): [F("1.245"), F("4.65"), None, None] for cap in CAPS for n in BANDS}
    unpaid_principal = {cap: None for cap in CAPS}
    cross = {n: F(0) for n in BANDS}
    chain = hashlib.sha256(b"R150-full-degree96-signed-positive-body-v1").digest()
    count = 0
    jumps = 0
    left = BODY
    with gzip.GzipFile(fileobj=f) as stream:
        for row in ijson.items(stream, "inflated_rows.item"):
            lo, hi = map(F, row["interval"])
            require(row["index"] == count and lo == left < hi, "consecutive original cell")
            left = hi
            jumps += int(row["original_right_interface"] is not None)
            b = row["complete_delta_bounds"]
            intrinsic = row["original_intrinsic_enclosure"]
            kl, ku = interval(intrinsic["K"])
            kl = max(kl, F(1, 2000))
            ku = min(ku, F(4))
            eta = interval(b["radial_speed"])[0]
            require(eta > 0 and 0 < kl <= ku, "original full-family positive geometry")
            upper = lambda name: interval(b[name])[1]
            al, el, bl = (upper(name) for name in ("local_a_sup", "local_e_sup", "local_b_sup"))
            reaction = al + el + (1 + ku) * bl
            prim = upper("primitive_raw_L2")
            drift = upper("drift_phi_A0")
            d0 = upper("drift_A0")
            tl, th = lo - HIGH_ROOT, hi - LOW_ROOT
            require(tl > 0 and th >= tl and min(reaction, prim, drift, d0) >= 0, "raw body bounds")
            numbers = []
            for cap in CAPS:
                rho = cap / 8
                bmax = cap * th / (rho + th)
                dbmin = cap * rho / (rho + th) ** 2
                q = 1 + bmax
                c = 2 * kl - bmax ** 2
                # If c<0, eta_lower*c would be an invalid lower product and
                # the asymptotic sufficient test for this profile already fails.
                if c <= 0:
                    if unpaid_principal[cap] is None:
                        unpaid_principal[cap] = count
                    numbers.append("unpaid_principal")
                    continue
                c *= eta
                for n in BANDS:
                    M = 4 * n
                    # Every input |j|>=n times the true degree96 first primitive
                    # multiplier still has intermediate |k|>=n-96.
                    primitive_loss = 2 * q * prim / (n - 96)
                    raw_loss = q * (2 * reaction + drift) + primitive_loss
                    cu_raw = eta - raw_loss / M
                    v_raw = raw_loss
                    # The two opposite-parity local multipliers are +/- the
                    # same skew Toeplitz matrix in the positive frequencies.
                    # Their diagonal Q-symmetric pieces vanish exactly.
                    off = al + el + bmax * bl + drift
                    cu_refined = 3 * eta / 4 - primitive_loss / M
                    v_refined = (bmax * (2 * el + drift) + primitive_loss
                                 + 4 * off ** 2 / (eta * M))
                    pairs = ((cu_raw, v_raw), (cu_refined, v_refined))
                    # Take a joint pair, not independently optimistic u and v
                    # components from two different quadratic inequalities.
                    candidates = []
                    for cu_trial, loss_v in pairs:
                        numerator = dbmin - loss_v + M * c
                        edge = numerator / (1 + M * (th if numerator >= 0 else tl))
                        cv_trial = min(c / th, edge)
                        candidates.append((cu_trial, cv_trial))
                    cu, cv = max(candidates, key=lambda pair: min(pair))
                    u = minima[cap, n]
                    if cu < u[0]:
                        u[0], u[2] = cu, count
                    if cv < u[1]:
                        u[1], u[3] = cv, count
                    numbers.extend((outward(cu), outward(cv)))
            for n in BANDS:
                # For crossings from the complement retain the complete
                # original primitive norm; the incoming band can include index 0.
                cross[n] = max(cross[n], 4 * (n - 1) * d0 + reaction + prim)
            chain = hashlib.sha256(chain + json.dumps([count, numbers], separators=(",", ":")).encode()).digest()
            count += 1
    require(count == 4650 and left == R and jumps == 3594, "all actual radial cells and interfaces")
    result = dict(cells=count, original_interfaces=jumps, native=WHOLE, bounds={},
                  radial_signed_row_chain=chain.hex(), source="complete_delta_bounds",
                  root_bounds=list(map(str, (LOW_ROOT, HIGH_ROOT))), old_science_called=0)
    for cap in CAPS:
        result["bounds"][str(cap)] = [dict(first_mode=n, u=(outward(minima[cap, n][0]) if unpaid_principal[cap] is None else None),
            v=(outward(minima[cap, n][1]) if unpaid_principal[cap] is None else None),
            first_unpaid_principal=unpaid_principal[cap], worst_u=minima[cap, n][2], worst_v=minima[cap, n][3],
            body_crossing=outward(cross[n], upwards=True),
            full_crossing=outward(max(cross[n], 4 * (n - 1) * F(11, 500) + F("1.232276") + F(".359852")),
                                  upwards=True)) for n in BANDS]
    raw = json.dumps(result, sort_keys=True, separators=(",", ":"))
    print("R150_FULL_HIGH_BODY", raw, flush=True)
    print("R150_FULL_HIGH_SHA256", sha(raw.encode()), flush=True)


if __name__ == "__main__":
    require(platform.python_version() == "3.12.14" and ijson.__version__ == "3.4.0.post0", "fixed reader")
    with tempfile.TemporaryFile() as native:
        restore(native)
        execute(native)
