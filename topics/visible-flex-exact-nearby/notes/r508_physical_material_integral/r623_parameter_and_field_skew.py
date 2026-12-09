"""Read parameter coordinates and their transposed field observables in both true material comparisons."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import math
import sys


ORDER = "22aeed09d0d489fcf2ff55dd4347383a4e39bd557e6d35f7f58160489008b028"
CORNERS = "97cc91b99584e6c7713630771baf26412ca2f08cf9dd4fcbcb1a4d2b1467b3a5"
OUTPUTS = ("scaled metric coordinate", "curvature coordinate", "physical metric field action", "physical curvature field action")
INPUTS = ("encoded corrected difference w+", "encoded corrected difference w-", "unit mean", "unit amplitude", "true metric column", "true curvature column")
BUDGET = [Q(".025"), Q(".000002"), Q(".00000002"), Q(".00000002")]
RAYS = [(Q(33,64), Q(1)), (Q(1), Q(-5,8))]


def get_json(folder, name, expected):
    found = list(folder.rglob(name))
    if len(found) != 1:
        raise ValueError(("expected one input", name, len(found)))
    data = found[0].read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(("input digest", name))
    return json.loads(data)


def zeros(n):
    return [Q(0)] * n


def exact_matrix(obj):
    return [[Q(v) for v in row] for row in obj]


def dot(a, b):
    return sum((x*y for x, y in zip(a, b, strict=True)), Q(0))


def eliminate(a, count):
    # A standard row pivot is sufficient. The active form has both signs.
    rows = [r.copy() for r in a[:count]]
    for k in range(count):
        i = next(j for j in range(k, count) if rows[j][k])
        rows[k], rows[i] = rows[i], rows[k]
        rows[k] = [v/rows[k][k] for v in rows[k]]
        for j in range(count):
            if j != k:
                c = rows[j][k]
                rows[j] = [x-c*y for x, y in zip(rows[j], rows[k], strict=True)]
    out = [[-a[i][j] + sum(a[i][k]*rows[k][j] for k in range(count))
            for j in range(count, len(a))] for i in range(count, len(a))]
    if any(out[i][j] != out[j][i] for i in range(len(out)) for j in range(i)):
        raise ArithmeticError("asymmetric ordered Schur calculation")
    return out


def affine_columns():
    # The original two scalar sector arrays use upper-field input with opposite
    # sign. Multiplying a true parameter column by a scalar passive coefficient
    # changes the physical parameter allowance on both faces.
    cols = []
    for i in range(6):
        b = zeros(14)
        b[i] = 1
        cols.append((b, zeros(2), zeros(2), zeros(4)))
    for i in range(4):
        left, right, direct = zeros(2), zeros(2), zeros(4)
        if i < 2:
            direct[i] = 1
        else:
            left[i-2], right[i-2] = Q(1,2), Q(-1,2)
        cols.append((zeros(14), left, right, direct))
    for i in range(6):
        b, left, right, direct = zeros(14), zeros(2), zeros(2), zeros(4)
        if i < 2:
            a,c = RAYS[i]
            d = [-a,-c,a,c]
            b[6:10] = [v/2 for v in d]
            b[10:14] = [-v/2 for v in d]
        elif i < 4:
            direct[i] = 1
        else:
            left[i-4] = right[i-4] = Q(1,2)
        cols.append((b, left, right, direct))
    return cols


def frame(end, old):
    # Reproduce exactly the published finite columns before adjoining the two
    # independent copies of each physical coefficient. Preserve all arithmetic,
    # parameter and witness debits as quadratic forms of the shifted columns.
    raw = exact_matrix(end["matrix"])
    n = len(raw)
    m = [[(raw[i][j]+raw[j][i])/2 for j in range(n)] for i in range(n)]
    mult = 1 if n == 16 else -1
    for i in range(n):
        m[i][i] -= mult*Q(float(end["portCharges"][i]))
    for i, fee in enumerate(BUDGET[:2]):
        m[i][i] -= mult*fee
    if n == 16:
        idx = [0,1,14,15,3,5,10,11,12,13,None,None,None,None]
        signs = [1]*14
    elif n == 8:
        idx = [0,1,6,7,None,None,None,None,None,None,2,3,4,5]
        signs = [1,1,-1,-1,0,0,0,0,0,0,-1,-1,-1,-1]
    else:
        raise ValueError(("wrong scalar frame", n))
    result = []
    for x,left,right,direct in old:
        v = zeros(n)
        for a,i,sign in zip(x,idx,signs,strict=True):
            if i is not None:
                v[i] += a*sign
        shift = left if n == 16 else right
        b = v.copy()
        for i in range(2):
            b[i] += shift[i]
        result.append((v,b))
    return m,result,mult


def augmented(corner, ends):
    cols = affine_columns()
    frames = [frame(e, cols) for e in ends]
    n = len(cols)
    a = [[Q(0) for _ in range(n)] for _ in range(n)]
    for i,(v,_,_,d) in enumerate(cols):
        for j,(w,_,_,f) in enumerate(cols[:i+1]):
            c = dot(v,[dot(row,w) for row in corner])+dot(v[:4],f)+dot(w[:4],d)
            for matrix, both, sign in frames:
                vi,wi = both[i]
                vj,wj = both[j]
                c += sign*(dot(wi,[dot(row,wj) for row in matrix])
                           -dot(vi,[dot(row,vj) for row in matrix]))
            a[i][j] = a[j][i] = c
    if [v[:6] for v in a[:6]] != [v[:6] for v in corner[:6]]:
        raise ArithmeticError("altered witness or original physical port")
    return eliminate(a,6)


def sqrt_upper(x):
    if x < 0:
        raise ArithmeticError("negative squared amount")
    scale = 2**100
    return Q(math.isqrt(x.numerator*scale**2//x.denominator)+1,scale)


def upper(x):
    return math.nextafter(float(x), math.inf)


def interval(lo, hi):
    return [math.nextafter(float(lo), -math.inf), upper(hi)]


def bounds(forms, i, j, debit=Q(0)):
    # For the two independent probes the true inverse form is t*s*reaction,
    # with both pure self actions identically zero. Use the same active epsilon
    # before optimizing the two real passive amplitudes. Each fixed-angle
    # quadratic estimate is covered by the maximum over the two actual corners.
    aa = max(m[i][i] for m in forms)
    cc = max(m[j][j] for m in forms)+debit
    if aa == 0 or cc == 0:
        return interval(2*min(m[i][j] for m in forms),2*max(m[i][j] for m in forms))
    if aa < 0 or cc < 0:
        raise ArithmeticError(("nonpositive one-sided probe bound", i,j,aa,cc))
    z = sqrt_upper(cc/aa)
    bu = max(m[i][i]*z+2*m[i][j]+(m[j][j]+debit)/z for m in forms)
    bl = -max(m[i][i]*z-2*m[i][j]+(m[j][j]+debit)/z for m in forms)
    return interval(bl,bu)


def main(base, out):
    order = get_json(base,"encoded-two-turn-ordered-reactions.json",ORDER)
    ends = [get_json(base,f"ordered-terminal-{sign}.json",sha)
            for sign,sha in zip((-1,1),order["emittance"],strict=True)]
    if [d["negative"] for d in ends] != [50588,50585]:
        raise ArithmeticError("incorrect separate scalar inertias")
    common = get_json(base,"native-two-root-source-and-witness-corners.json",CORNERS)
    corners = common["corners"][str(Q("2.1e-6"))]["terminalCorners"]
    forms = [augmented(exact_matrix(m),ends) for m in corners]
    if len(forms)!=2:
        raise ArithmeticError("the two endpoints of the common witness error are required")
    reads = [[bounds(forms,i,j) for j in range(4,10)] for i in range(4)]
    for i in range(4):
        for k in range(2):
            v = int(i==k)
            lo,hi = reads[i][4+k]
            if not lo<=v<=hi:
                raise ArithmeticError(("physical normalization failed: B^{-1}P",i,k,lo,hi,v))
    # For a further *pure* normal source purchased by an extra passive
    # diagonal E, its absolute interaction is at most 2*sqrt(U_ii*E).
    gains = [upper(2*sqrt_upper(max(z[i][i] for z in forms)))
             for i in range(4)]
    report = dict(inputHashes=order['emittance'],commonCorners=CORNERS,outputs=OUTPUTS,inputs=INPUTS,
                  exactRationalUpperForms=[[[str(v) for v in r] for r in z] for z in forms],
                  signedReads=reads,additionalPureNormalSqrtDebitMultipliers=gains,
                  scope="Two original physical controls and two gauges on the complete physical meridian. Encoded passive differences only; their weak and zero-node remainder, true constraint residual, and final compact phase/control feedback enter independently.")
    out.mkdir(parents=True,exist_ok=True)
    dest=out/"actual-parameter-and-field-skew-readers.json"
    dest.write_text(json.dumps(report,sort_keys=True,allow_nan=False)+"\n")
    print("R623_TYPED_PARAMETER_READS",hashlib.sha256(dest.read_bytes()).hexdigest(),
          json.dumps(dict(reads=reads,gains=gains),sort_keys=True))


if __name__ == "__main__":
    main(Path(sys.argv[1]),Path(sys.argv[2]))
