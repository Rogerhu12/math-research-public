"""Exact Volterra reception of archived ASQ27R and R133 data. No producer calls."""
import base64
from fractions import Fraction as F
import gzip
from hashlib import sha256
import io
import json
from math import isqrt
from pathlib import Path
import re
import struct
import subprocess

TOP = Path(__file__).resolve().parents[1]
Q = 10**42
C = F("6.531704")
U = F("8.22")
CUT = F(2333968743003, 10**13)
END = F(2383968743003, 10**13)
ALPHA = F(6890507429876859, 9007199254740992)
REPAIR = F(883)*F("3.861e-18") + F(155)*F("1.970e-17")
RECORD = TOP / "notes/fixed_negative_Newton_checkpoint_ci/run-46152299586-1"
SHA = "64f6aa13c0d528f54ceda6744be66d825c43d11dc3fded6c83a2a6bcef61350f"


def digest(data):
    return sha256(data).hexdigest()


def read_checked(path, expected):
    raw = path.read_bytes()
    if digest(raw) != expected:
        raise ValueError(f"Changed input at {path}")
    return json.loads(raw)


def ceil_to(x, scale):
    return F(-((-x.numerator*scale)//x.denominator), scale)


def sqrt_up(x):
    z = isqrt((x.numerator*Q**2)//x.denominator)
    return F(z + (z*z*x.denominator < x.numerator*Q**2), Q)


def source_ball(x):
    text = x["upper"]
    match = re.fullmatch(r"\[([^ ]+) \+/- ([^ ]+)\]", text)
    val = F(match[1])+F(match[2]) if match else F(text)
    if val < 0:
        raise ValueError("negative norm upper")
    return ceil_to(val,Q)


def endpoint(record):
    assert record["kind"] == "complete_decimal_ball_v1" and record["mathematical_direction"] == "upper"
    return (int(record["midpoint_integer"])+int(record["radius_integer"]))*F(10)**int(record["decimal_exponent"])


def raw_rows():
    manifest = read_checked(TOP/"notes/2026-11-15-R133-complete-core-residual-restriction-CI-inputs.json",
        "88a732839ec83e5661efdf7417d163b46784c7f4865f658463ba4b6540aabbf9")
    parts = []
    for desc in manifest["historical_native_receipts"]:
        blob = subprocess.check_output(["git","show",desc["commit"]+":"+desc["path"]], cwd=TOP)
        assert len(blob) == desc["bytes"] and digest(blob) == desc["sha256"]
        payload = gzip.decompress(blob)
        assert len(payload) == desc["payload_bytes"] and digest(payload) == desc["payload_sha256"]
        assert desc["original_offset"] == sum(map(len,parts))
        parts.append(payload)
    raw = b"".join(parts)
    assert digest(raw) == "6f52030b7954f049a8e42a5a513a1f69b553819065b0c8b2245fa173e514cbb1"
    # The pinned original has indented top-level row objects. Stream only this
    # new negative restriction, without allocating the 44.9 MB expanded tree.
    with gzip.open(io.BytesIO(raw),"rt",encoding="utf-8") as stream:
        header = []
        for line in stream:
            if line == '  "rows": [\n':
                break
            header.append(line)
        meta = json.loads("".join(header).rstrip().removesuffix(",")+"}")
        assert meta["complete"] and meta["complete_residual_support"] == 96
        assert F(meta["exact_amplitude"]) == ALPHA
        for line in stream:
            if line.startswith("  ],"):
                break
            assert line == "    {\n"
            block = [line]
            for field in stream:
                if field in ("    },\n","    }\n"):
                    block.append("}")
                    break
                block.append(field)
            yield json.loads("".join(block))


def real_pair_weight(j):
    low,high = 0,6*10**6
    while high-low > 1:
        mid = (low+high)//2
        if 8*mid**6 >= (1+16*j*j)*10**36:
            high = mid
        else:
            low = mid
    return F(high,10**6)


def affine_majorants(even):
    weights = [F(even)] + [real_pair_weight(j) for j in range(1,97)]
    ans = []
    for slope in [F(0)] + [F(1,2**k) for k in range(13)]:
        intercept = max(F(0), *(w-slope*(1+4*j) for j,w in enumerate(weights[:33])))
        tail = max(F(0), *(weights[j]-slope*(1+4*j)-intercept for j in range(33,97)))
        ans.append((intercept,slope,tail))
    return ans


def proof():
    actual = read_checked(RECORD/"fixed-negative-Newton-trajectory.json",SHA)
    execution = read_checked(RECORD/"execution.json",
        "c348503bcab66f2c44399767ebd9f51e5d58523f13d330e2054d9bb7d7362d01")
    assert actual["complete"] and actual["proved"] and actual["actual_returncode"] == 0
    assert execution["complete"] and str(execution["run_id"]) == "46152299586"
    assert execution["scientific_files"][0]["sha256"] == SHA
    assert actual["complete_cells"] == 3550 and actual["analytic_integral_fallbacks"] == {"residual":3550,"trial":0}
    assert not actual["new_records"][actual["completed_targets"][1]]["body_below_2e_minus14"]
    suffix = actual["complete_suffix"]
    assert suffix["completed_original_cells"] == 3073 and F(suffix["lower_radius"]) == 0
    binary = base64.b64decode(suffix["physical_trace_f64_le_base64"],validate=True)
    assert digest(binary) == suffix["physical_trace_sha256"] == "7a12b284f42755814363e75999f76409a8b0a1feca0c173518e6d2d911996d6b"
    vector = [F.from_float(v) for v in struct.unpack("<193d",binary)]
    waist_trial = sqrt_up(sum(v*v for v in vector))
    trial = sqrt_up(sum(endpoint(pair[1]) for pair in suffix["quadratic_integrals"].values()))
    pieces = []
    costs = [affine_majorants(even) for even in (False,True)]
    assert F("0.707107")**2 > F(1,2) and F("7.269")**6 > 1+384**2
    used = 0
    for row in raw_rows():
        left,right = map(F,row["interval"])
        if left >= END:
            break
        assert row["index"] == used and row["exact_angular_support_index"] == 96
        used += 1
        cuts = sorted({left,min(right,END)} | ({CUT} if left<CUT<right else set()))
        for a,b in zip(cuts,cuts[1:]):
            assert a == (pieces[-1][1] if pieces else 0) and a<b
            values = []
            for ix,key in enumerate(("U","V")):
                a0 = source_ball(row["complete_residual_A0"][key])
                if b<=CUT:
                    values.append(a0*(F("0.707107") if ix==0 else 1))
                else:
                    a1 = source_ball(row["complete_residual_A1"][key])
                    hi = source_ball(row["complete_unretained_residual_A0"][key])
                    values.append(min(d*a0 + m*a1 + t*hi for d,m,t in costs[ix]))
            fee = (1 if b<=CUT else F("7.269"))*REPAIR
            pieces.append((a,b,ceil_to(ALPHA*sqrt_up(sum(v*v for v in values))+fee,Q)))
    assert pieces[-1][1] == END
    right_bound = F(0)
    integrated = F(0)
    at_cut = None
    for a,b,forcing in reversed(pieces):
        if b == CUT:
            at_cut = right_bound
            right_bound *= U
        left_bound = right_bound + (b-a)*forcing*(U if b<=CUT else C)
        integrated += (b-a)*(right_bound**2+right_bound*left_bound+left_bound**2)/3
        right_bound = left_bound
    assert at_cut is not None
    base_body = sqrt_up(integrated)
    body = base_body + F("1.019e-15")
    waist = right_bound + F("2.12e-15")
    raw_error = waist + waist_trial
    values = dict(base_body=base_body,base_waist=right_bound,base_cut=at_cut,selected_body=body,
                  selected_raw_waist=waist,trial_body=trial,trial_waist=waist_trial,
                  trial_mean_signed=vector[96],selected_body_minus_trial=body+trial,
                  selected_waist_minus_trial=raw_error)
    for label,factor in (("x","0.251"),("x_high","0.025"),("Theta","0.456"),("TinvTheta","0.457"),("each_mean","0.681")):
        values["selected_"+label] = waist*F(factor)
        values["centered_"+label] = raw_error*F(factor)
    return {"old_rows_used":used,"negative_intersections":len(pieces),"root_intersections":sum(a>=CUT for a,_,_ in pieces),
            "rational_upper_or_exact_signed_mean":{k:str(ceil_to(v,10**24) if k!="trial_mean_signed" else v) for k,v in values.items()}}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    print(json.dumps(proof(),sort_keys=True,separators=(",",":")))
