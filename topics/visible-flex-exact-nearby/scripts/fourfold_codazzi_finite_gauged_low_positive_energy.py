"""True low-cutoff physical energy with a cell-selected continuous trace gauge."""
import gzip
import hashlib
import json
import platform
import tempfile
from fractions import Fraction as F
from pathlib import Path

import ijson
import fourfold_codazzi_finite_signed_unbounded_positive_energy as base
import fourfold_codazzi_finite_positive_mean_and_trace_gauge as mean

BANDS = (1, 2, 3, 5, 9, 17, 25, 32, 33, 41, 49, 57, 64)
PROFILES = ((64, 0, False), (64, 16, True), (128, 4, True), (512, 16, False))
RATIOS = (F(1, 2), F(1), F(3, 2), F(7, 4), F(31, 16))
GAUGE = (F(0), F(1, 2), F(1))


def profile(tl, th, spec):
    den, decay, compact = spec
    C = F(1, den)
    rho = C/8
    b = C*th/(rho+th)
    derivative = C*rho/(rho+th)**2
    if compact:
        low = max(F(0), 1-decay*th)
        high = max(F(0), 1-decay*tl)
        return mean.up(b*high**2), mean.down(derivative*low**2-2*decay*b*high)
    return mean.up(b/(1+decay*tl)), mean.down(derivative/(1+decay*th)-decay*b/(1+decay*tl)**2)


def radials(stream):
    count = 0
    left = base.BODY
    jumps = 0
    for row in ijson.items(stream, "inflated_rows.item"):
        lo, hi = map(F, row["interval"])
        base.require(row["index"] == count and lo == left < hi, "original closed physical rows")
        left = hi
        jumps += int(row["original_right_interface"] is not None)
        yield count, lo, hi, row
        count += 1
    base.require(count == 4650 and left == base.R and jumps == 3594, "whole body and actual interfaces")


def upper(rec, key):
    return mean.up(base.interval(rec[key])[1])


def execute(native):
    stats = {(pf, n): dict(u=F(".415"), v=F("4.07"), iu=None, iv=None, gl=F(0), gh=F(0),
               mn=F(0), mx=F(0), choices=[0]*3, failed=[]) for pf in PROFILES for n in BANDS}
    chain = hashlib.sha256(b"R150-true-adaptive-gauge-low-v1").digest()
    with gzip.GzipFile(fileobj=native) as stream:
        for i, lo, hi, row in radials(stream):
            b = row["complete_delta_bounds"]
            bc, fees = row["original_complete_repaired_bounds"], row["complete_delta_fees"]
            intr = row["original_intrinsic_enclosure"]
            kl0, ku0 = mean.hull(intr["K"])
            kl, ku = max(mean.down(kl0),F(1,2000)), min(mean.up(ku0),F(4))
            eta = mean.down(base.interval(b["radial_speed"])[0])
            base.require(0 < kl <= ku and eta > 0,"positive geometry")
            beta = mean.hull(intr["beta"])
            beta_abs = mean.up(max(map(abs,beta)))
            sl, sh = mean.hull(b["full_S_mean"])
            base.require(sh >= max(F(0),sl), "real nonnegative background square")
            trace = [4*x*y for x in beta for y in (max(F(0),sl),sh)]
            tau_l, tau_h = mean.down(min(trace)), mean.up(max(trace))
            tau_abs = max(-tau_l,tau_h)
            A, E, L, D1 = (upper(b,k) for k in ("local_a_sup","local_e_sup","local_b_sup","drift_phi_A0"))
            diag_fee = upper(fees,"local_a")+upper(fees,"local_e")
            drift_fee, odd_fee = upper(fees,"drift_phi"), upper(fees,"local_b")
            P0, P = upper(bc,"primitive_raw_L2"), upper(b,"primitive_raw_L2")
            U,V,U1,V1 = (upper(bc,k) for k in ("U_A0","V_A0","U_phi_A0","V_phi_A0"))
            e0 = mean.up(base.interval(row["full_delta_A0"])[1])
            e1 = mean.up(base.interval(row["full_delta_angular_A0"])[1])
            DP = mean.up(beta_abs*(2*e1*(U+e0+ku*(V+e0))+(U1+V1)*(1+ku)*e0)/2)
            U,V,U1,V1 = U+e0,V+e0,U1+e1,V1+e1
            B0,B1 = U+ku*V,U1+ku*V1
            common = beta_abs*(U*U1+ku*V*V1)
            nonmean = {}
            for n in BANDS:
                # Positive and negative angular signs and the zero-killing
                # primitive use the same lower distance to the input band.
                prim = P
                for k in (2,4,8,12,16,24,32,48):
                    if k <= n:
                        prim = min(prim, beta_abs*(U1+V1)*(B0/k+B1/(4*(n-k+1)))/2)
                # A supremum of an odd multiplier bounds neither its absolute
                # coefficient sum nor a truncated tail. The Hankel block is a
                # product of two orthogonal sign projections and multiplication.
                Lh = min(L,2*beta_abs*(U1*V+U*V1)/(8*n))
                Dh = min(D1,2*common/(8*n))
                Eh = min(A+E,4*common/(8*n))
                if n >= 33:
                    prim = min(prim,P0/(n-32)+DP)
                    Lh, Dh, Eh = min(Lh,odd_fee),min(Dh,drift_fee),min(Eh,diag_fee)
                nonmean[n] = tuple(mean.up(x) for x in (prim,Lh,Dh,Eh))
            numbers = []
            tl,th = lo-base.HIGH_ROOT, hi-base.LOW_ROOT
            base.require(0 < tl <= th, "complete original root")
            for pf in PROFILES:
                bm, db = profile(tl,th,pf)
                for n in BANDS:
                    M = 4*n
                    p,Lh,Dh,Eh = nonmean[n]
                    P2 = mean.up(2*(1+bm)*p)
                    Du = (P2+2*Lh)/M
                    Dv = P2+2*ku*Lh+bm*(2*E+D1)
                    splits = []
                    for r in RATIOS:
                        c = mean.down(eta*(2*kl-bm**2/r))
                        if c > 0:
                            splits.append((r,c,mean.down((2-r)*eta-Du)))
                    base.require(splits,"at least one paid principal splitting")
                    best = None
                    for idx,s in enumerate(GAUGE):
                        O = mean.up(min((1-s)*tau_abs+3*D1+Eh,A+E+D1+s*tau_abs)+bm*L+Dh)
                        D = mean.up(2*bm*O+O**2/(eta*M))
                        d = db-Dv+min(F(0),bm*s*tau_l)
                        for r,c,cu in splits:
                            num = d-D/r+M*c
                            cv = mean.down(min(c/th,num/(1+M*(th if num>=0 else tl))))
                            score = min(cu,cv)
                            if best is None or score > best[0]:
                                best = (score,idx,cu,cv)
                        if best[2] >= F(1,100) and best[3] >= F(1,10000):
                            break
                    score, idx, cu, cv = best
                    st = stats[pf,n]
                    if cu < st["u"]:
                        st["u"],st["iu"] = cu,i
                    if cv < st["v"]:
                        st["v"],st["iv"] = cv,i
                    st["choices"][idx] += 1
                    if score <= 0:
                        runs = st["failed"]
                        if runs and runs[-1][1] == i:
                            runs[-1][1] = i+1
                        else:
                            runs.append([i,i+1])
                    s = GAUGE[idx]
                    da,dbound = mean.down(s*tau_l*(hi-lo)),mean.up(s*tau_h*(hi-lo))
                    st["mn"] = min(st["mn"],st["gl"]+min(F(0),da))
                    st["mx"] = max(st["mx"],st["gh"]+max(F(0),dbound))
                    st["gl"] += da
                    st["gh"] += dbound
                    numbers.extend((idx,base.outward(cu),base.outward(cv)))
            chain = hashlib.sha256(chain+json.dumps([i,numbers],separators=(",",":")).encode()).digest()
            if i % 1000 == 999:
                print("R150 gauge rows retained",i+1,flush=True)
    out = dict(cells=4650,original_interfaces=3594,native=base.WHOLE,chain=chain.hex(),profiles={})
    for pf in PROFILES:
        rows = []
        for n in BANDS:
            st = stats[pf,n]
            rows.append(dict(n=n,cu=base.outward(st["u"]),cv=base.outward(st["v"]),iu=st["iu"],iv=st["iv"],
                  tau_use=st["choices"],failed=st["failed"],log_min=base.outward(st["mn"]),
                  log_max=base.outward(st["mx"],True),log_R_lo=base.outward(st["gl"]),log_R_hi=base.outward(st["gh"],True)))
        out["profiles"][str(pf)] = rows
    raw = json.dumps(out,sort_keys=True,separators=(",",":"))
    print("R150_TRUE_GAUGED_LOW",raw,flush=True)
    print("R150_TRUE_GAUGED_LOW_SHA256",base.sha(raw.encode()),flush=True)


if __name__ == "__main__":
    base.require(platform.python_version()=="3.12.14" and ijson.__version__=="3.4.0.post0","verified parser")
    for module,sha in ((base,"91c7262f2f7955ee22446971596740dd5c09a8343e83f7ee362a9e1b5e855bbf"),
                       (mean,"619507a5a8fe9cc86cf78de86458b33411c935285a2cde617bca4ceb5e8b7234")):
        base.require(base.sha(Path(module.__file__).read_bytes())==sha,"verified input restoration/interval helpers")
    with tempfile.TemporaryFile() as native:
        base.restore(native)
        execute(native)
