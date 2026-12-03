"""Restore only the authenticated original meridian JSON and evaluate R209 primitives.

No field is solved.  The original microscopic template remains in the definition;
its already proved positive height bound is retained as an interval in these
finite preview evaluations.
"""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import argparse
import hashlib
import io
import json
import tarfile
import zipfile
import mpmath as mp

GEOMETRY = "80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30"
DEEP = "e6f243400a8fbd3e432ee25dd1a01ad9dc0aa55d7ca9feb3d1c75e1c0aeaacdb"
METRIC = "c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159"
R = Q(5314247560297185, 18014398509481984)
K = Q(2304076008151647, 5668530730983664)
R0 = Q(2951479051793529, 295147905179352825856)
RO = Q(1, 100000)
B = Q(6651308478187641903, 10**17)

def digest(b):
    return hashlib.sha256(b).hexdigest()

def candidate(name, data):
    return name.endswith(".json") and digest(data) == GEOMETRY

def restore(root):
    visited = []
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        if p.name.endswith(".json") and p.stat().st_size < 16_000_000:
            b = p.read_bytes()
            if candidate(p.name, b):
                return b, str(p.relative_to(root)), visited
        if p.name.endswith((".tar.gz", ".tgz", ".tar")):
            visited.append(str(p.relative_to(root)))
            with tarfile.open(p, "r|*") as arc:
                for item in arc:
                    if item.isfile() and item.name.endswith(".json") and item.size < 16_000_000:
                        b = arc.extractfile(item).read()
                        if candidate(item.name, b):
                            return b, str(p.relative_to(root)) + "::" + item.name, visited
        if p.name.endswith(".zip"):
            visited.append(str(p.relative_to(root)))
            with zipfile.ZipFile(p) as arc:
                for item in arc.infolist():
                    if item.filename.endswith(".json") and item.file_size < 16_000_000:
                        b = arc.read(item)
                        if candidate(item.filename, b):
                            return b, str(p.relative_to(root)) + "::" + item.filename, visited
    raise RuntimeError("The paid artifact does not contain the authenticated original geometry JSON")

def qiv(x):
    x = Q(x)
    return mp.iv.mpf(x.numerator) / x.denominator

def endpoint(x):
    sign, mantissa, exponent, _ = x
    return Q((-1 if sign else 1) * mantissa) * Q(2)**exponent

def bounds(x):
    return tuple(endpoint(t) for t in x._mpi_)

def interval(a, b):
    return mp.iv.mpf([qiv(a).a, qiv(b).b])

def horner(c, t):
    z = mp.iv.mpf(0)
    for x in reversed(c):
        z = z*t + qiv(x)
    return z

def coefficients(c):
    n = len(c)-1
    return [sum(c[i]*comb(n,i)*comb(n-i,k-i)*(-1)**(k-i)
                for i in range(k+1)) for k in range(n+1)]

def primitive(r):
    return K*(r*r/2-r**4/(6*R**2)+r**6/(30*R**4))

def cells(geo):
    rows = []
    for left, right, controls in geo["log_bernstein"]:
        left, right = Q(left), Q(right)
        c = coefficients(list(map(Q, controls)))
        v = [Q(0)]*len(c)
        h = right-left
        for j in reversed(range(len(c))):
            v[j] = (c[j] - ((j+1)*v[j+1]/h if j+1<len(c) else 0))/2
        assert all(2*v[j] + ((j+1)*v[j+1]/h if j+1<len(c) else 0) == c[j]
                   for j in range(len(c)))
        rows.append((left,right,c,v))
    assert len(rows)==59 and rows[0][0]==0 and rows[-1][1]==B
    assert all(a[1]==b[0] for a,b in zip(rows,rows[1:]))
    return rows

def original_integral(r, rows, deep):
    """The exact integral from r to R0, enclosed with the true micro-template term."""
    assert 0 <= r <= R0
    if r >= RO:
        p = primitive(R0)-primitive(r)
        return p,p
    xlo,xhi = bounds(mp.iv.log(qiv(r)/qiv(RO))+qiv(B)) if r else (Q(-1),Q(-1))
    total = qiv(primitive(R0)-primitive(RO))
    for lo,hi,c,v in rows:
        x = interval(max(lo,min(hi,xlo)), max(lo,min(hi,xhi)))
        t = (x-qiv(lo))/qiv(hi-lo)
        if max(lo,min(hi,xlo)) < hi:
            def F(x, t):
                return qiv(RO*RO)*mp.iv.exp(2*(x-qiv(B)))*horner(v,t)
            total += F(qiv(hi),qiv(1))-F(x,t)
    if xlo <= 0:
        ri_hi = bounds(qiv(RO)*mp.iv.exp(-qiv(B)))[1]
        cuff_lo = Q(deep["fixed_cuff_bounds"][0])
        W = Q(deep["background_abs_w"])
        total += interval(0,W*max(Q(0),ri_hi-max(r,cuff_lo)))
    return bounds(total)

def words(a):
    # Directed dyadic endpoints, preserving the original microscopic uncertainty.
    N = 1 << 500
    lo,hi = a
    return [str(Q(lo.numerator*N//lo.denominator,N)),
            str(Q(-((-hi.numerator*N)//hi.denominator),N))]

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--artifact-root", type=Path, required=True)
    p.add_argument("--deep", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    mp.iv.dps = 140
    deep_bytes = a.deep.read_bytes()
    assert digest(deep_bytes)==DEEP
    deep = json.loads(deep_bytes)
    assert deep["metric"]==METRIC and Q(deep["exact_cut_B"])==B
    raw, member, visited = restore(a.artifact_root)
    geo = json.loads(raw)
    C = cells(geo)
    assert digest(raw)==GEOMETRY
    # Original fixed labels, not a change of any physical parameter or support.
    radii = sorted(set([Q(0), Q(1,64*10**36), Q(1,32*10**36),
                        Q(7,32*10**36),Q(1,4*10**36),Q(9,32*10**36),
                        Q(1,5*10**34),*[Q(1,10**k) for k in [34,30,25,20,15,10,7,6,5]],R0]))
    out = []
    for r in radii:
        lo,hi = original_integral(r,C,deep)
        z = (lo-primitive(R0),hi-primitive(R0))
        out.append({"radius_exact":str(r),"integral_r_to_R0":words((lo,hi)),
                    "rotational_height_from_macro_zero":words(z),
                    "midpoint_display":float((z[0]+z[1])/2),
                    "interval_width_upper_display":float(z[1]-z[0])})
    pole = out[0]
    lo,hi = map(Q,pole["integral_r_to_R0"])
    assert lo>0 and hi-lo<Q(8,10**69)
    assert abs((lo+hi)/2-Q("2.016894925191208e-11"))<Q(1,10**25)
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/"original-geometry.json").write_bytes(raw)
    (a.out/"original-deep.json").write_bytes(deep_bytes)
    result={"schema":"HELD10-ORIGINAL-POLAR-PRIMITIVE-PREVIEW-v1",
            "source_sha256":digest(Path(__file__).read_bytes()),"original_geometry_sha256":GEOMETRY,
            "original_deep_sha256":DEEP,"fixed_metric_sha256":METRIC,
            "source_artifact_id":15604015282,"source_member":member,
            "inspected_archive_count":len(visited),"radial_zero_macro":str(R0),"original_R":str(R),"original_K":str(K),
            "true_cuff_bounds":deep["fixed_cuff_bounds"],"native_cut_bounds":words(bounds(qiv(RO)*mp.iv.exp(-qiv(B)))),
            "cutoff_definition":"rho_star=(0.295_binary64-0.245_binary64)*(10^-5*exp(-B))/0.295_binary64; H=S5(log(r/rho_star)/6)",
            "rows":out,
            "scope":"Only the authenticated original meridian is evaluated. The genuine 1152-stage microscopic template is retained in the exact definition and enclosed by its already proved height bound; all 59 log primitives and the original macro interval are evaluated. Add the current own macro height origin and the common exterior placement exactly once. No primal field solve, new physical parameter, or refinement layer."}
    b=(json.dumps(result,indent=2,allow_nan=False)+"\n").encode()
    (a.out/"primitive-preview.json").write_bytes(b)
    print(json.dumps({"complete":True,"source_member":member,"geometry":GEOMETRY,"report_sha256":digest(b),
                      "log_cells":len(C),"radii":len(out),"pole_integral":pole["integral_r_to_R0"],
                      "pole_rotational_offset":pole["rotational_height_from_macro_zero"]},allow_nan=False),flush=True)

if __name__=="__main__":
    main()
