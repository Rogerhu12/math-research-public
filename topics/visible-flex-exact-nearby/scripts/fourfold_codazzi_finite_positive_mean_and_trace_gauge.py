"""Actual positive-family scalar mean response and the signed trace-removing radial weight."""
import gzip
import hashlib
import json
from math import isqrt
import platform
import subprocess
import tempfile
from fractions import Fraction as F
from pathlib import Path

import ijson
import fourfold_codazzi_finite_signed_unbounded_positive_energy as base

SCALE = 1 << 80
ROLE_NAMES = ("ordinary_mean", "full_nonmean", "tail33_nonmean")


def up(q):
    return F(-((-q.numerator * SCALE) // q.denominator), SCALE)


def down(q):
    return -up(-q)


def exp_up(x):
    if x == 0:
        return F(1)
    a = abs(x)
    k = 0
    while a > F(1,4):
        a /= 2
        k += 1
    term = F(1)
    total = F(1)
    for j in range(1, 17):
        term = term * a / j
        total += term
    if x > 0:
        total += (term*a/17) / (1-a/18)
    else:
        total = 1/total
    total = up(total)
    for _ in range(k):
        total = up(total*total)
    return total


def sqrt_up(x):
    n = (x.numerator*SCALE*SCALE)//x.denominator
    a = isqrt(n)
    if a*a*x.denominator < x.numerator*SCALE*SCALE:
        a += 1
    return F(a,SCALE)


def hull(rec):
    b = base.interval(rec)
    l = base.interval({"ball":rec["lower"]})[0]
    h = base.interval({"ball":rec["upper"]})[1]
    return min(l,b[0]), max(h,b[1])


def absup(rec):
    l,h = hull(rec)
    return max(abs(l),abs(h))


def load_root():
    manifest = json.loads(base.MANIFEST.read_bytes())
    r = next(x for x in manifest["historical_inputs"] if x["role"]=="original_complete_root_budget_and_saved_exact_offsets")
    base.require(r["sha256"]=="10ff6db82cece6c72ae8a6726c07c188922cf6b307f5af5f50a691ade0abb33f",
                 "whole original signed-family root budget")
    subprocess.run(["git","fetch","--quiet","--depth=1","--no-tags","--filter=blob:none","origin",r["commit"]],check=True)
    data = subprocess.check_output(["git","show",r["commit"]+":"+r["path"]])
    base.require(len(data)==r["bytes"] and base.sha(data)==r["sha256"] and
                 hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()==r["git_blob_sha"],
                 "frozen whole root native")
    b = json.loads(gzip.decompress(data))
    base.require(b["complete"] and b["proved"] and b["failure"] is None and all(g["passed"] for g in b["gates"])
                 and b["actual_independent_even_mean_preserved"] and b["actual_R31_selected_parameter_included"]
                 and F(b["exact_complex_parameter_radius"]) == F(1,10**8)
                 and tuple(map(F,b["exact_root_interval"])) == (base.LOW_ROOT,base.HIGH_ROOT),
                 "same selected full mean, direction and implicit root")
    return b


def records(stream,root):
    beta = absup(root["beta_abs_upper"])
    k = min(F(61,100000),absup(root["K_abs_upper"]))
    m = absup(root["full_complex_mean_abs_upper"])
    U,V = (absup(root[n][0]) for n in ("full_family_U_angular_norms","full_family_V_angular_norms"))
    eu,ev = (absup(root[n][0])/10**8 for n in ("direction_angular_norms_u","direction_angular_norms_v"))
    s = U*U+k*V*V
    cm = beta*(1+s+2*k*m*m)
    # Whole enclosing collar length, retaining the true root in its inequalities.
    yield dict(length=base.BODY-base.LOW_ROOT,cm=-cm,roles=(F(1),2*beta*m*(U+k*V),2*beta*m*(eu+k*ev)),
               gauge=(-4*beta*s,4*beta*s))
    left = base.BODY
    jumps = 0
    count = 0
    for row in ijson.items(stream,"inflated_rows.item"):
        lo,hi = map(F,row["interval"])
        base.require(lo==left<hi and row["index"]==count,"all original closed positive cells")
        b = row["complete_delta_bounds"]
        intr = row["original_intrinsic_enclosure"]
        c = hull(b["mean_own_rate"])[0]
        B = hull(intr["beta"])
        kl,ku = hull(intr["K"])
        ku = min(ku,F(4))
        base.require(max(kl,F(1,2000))<=ku,"same true positive body")
        S0 = hull(b["full_S_mean"])
        S0 = (max(S0[0],F(0)),S0[1])
        base.require(S0[0]<=S0[1],"nonnegative true S mean")
        products = [4*x*y for x in B for y in S0]
        total = absup(b["mean_nonmean_feedback_L2"])
        e0 = absup(row["full_delta_A0"])
        tail = 2*max(map(abs,B))*absup(b["mean_v"])*(1+ku)*e0
        yield dict(length=hi-lo,cm=c,roles=(F(1),total,min(total,tail)),gauge=(min(products),max(products)))
        count += 1
        left = hi
        jumps += int(row["original_right_interface"] is not None)
    base.require(count==4650 and jumps==3594 and left==base.R,"correct physical whole positive domain")


def execute(data,root):
    root_prefix = F(1)
    column = F(0)
    jump_body = F(0)
    jump_root = F(0)
    root_sq = [F(0)]*3
    hs_sq = [F(0)]*3
    gl = gh = mn = mx = F(0)
    with gzip.GzipFile(fileobj=data) as stream:
        for row in records(stream,root):
            length,c = row["length"],row["cm"]
            p = exp_up(up(-length*c))
            q = max(F(1),p)
            for i,w in enumerate(row["roles"]):
                common = up(length*q*q*w*w)
                root_sq[i] = up(root_sq[i]+common*root_prefix*root_prefix)
                hs_sq[i] = up(hs_sq[i]+common*(column+length/2))
            jump_body = max(jump_body,up(q*q*(column+length)))
            jump_root = max(jump_root,up(q*root_prefix))
            column = up(p*p*column+length*q*q)
            root_prefix = up(p*root_prefix)
            low,high = row["gauge"]
            mn = min(mn,down(gl+min(F(0),low*length)))
            mx = max(mx,up(gh+max(F(0),high*length)))
            gl,gh = down(gl+low*length),up(gh+high*length)
    result = dict(cells=4650,original_interfaces=3594,original_full_family_native=base.WHOLE,old_targets_called=0,
        body={k:base.outward(sqrt_up(hs_sq[i]),True) for i,k in enumerate(ROLE_NAMES)},
        root={k:base.outward(sqrt_up(root_sq[i]),True) for i,k in enumerate(ROLE_NAMES)},
        terminal_to_body=base.outward(sqrt_up(column),True),terminal_to_root=base.outward(root_prefix,True),
        jump_sum_to_body=base.outward(sqrt_up(jump_body),True),jump_sum_to_root=base.outward(jump_root,True),
        log_weight_min_lower=base.outward(mn),log_weight_max_upper=base.outward(mx,True),
        log_weight_terminal_lower=base.outward(gl),log_weight_terminal_upper=base.outward(gh,True),
        maximum_weight_ratio=base.outward(exp_up(mx-mn),True))
    raw = json.dumps(result,sort_keys=True,separators=(",",":"))
    print("R150_MEAN_GAUGE",raw,flush=True)
    print("R150_MEAN_GAUGE_SHA256",base.sha(raw.encode()),flush=True)


if __name__=="__main__":
    base.require(platform.python_version()=="3.12.14" and ijson.__version__=="3.4.0.post0","fixed receiver")
    base.require(base.sha(Path(base.__file__).read_bytes())=="91c7262f2f7955ee22446971596740dd5c09a8343e83f7ee362a9e1b5e855bbf",
                 "verified body restoration helpers")
    with tempfile.TemporaryFile() as native:
        base.restore(native)
        root = load_root()
        execute(native,root)
