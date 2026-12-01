#!/usr/bin/env python3
"""Registered-only FIRST: whole triple-A 10-minor position ideals, two A charts.
Static source. No alternative mode, no pilot, no input-dependent target change.
"""
import time
START = time.monotonic()

import sys
import os
import json
import math
import signal
import resource
import hashlib
import itertools
import heapq
from fractions import Fraction

resource.setrlimit(resource.RLIMIT_AS, (1 << 30, 1 << 30))
signal.signal(signal.SIGALRM, signal.SIG_DFL)
signal.setitimer(signal.ITIMER_REAL,
                max(0.001, 120.0-(time.monotonic()-START)))
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

INPUT_BYTES = sys.stdin.buffer.read()
CFG = json.loads(INPUT_BYTES)
assert CFG["schema"] == "R150-unit311-triple-A-all-ten-position-S81-v1"
assert CFG["variables"] == ["s", "pi"]
assert CFG["minor_deleted_rows"] == list(range(10))
assert CFG["target_exponent"] == 81
assert CFG["chart_order"] == ["A_plus_2", "A_minus_6"]
assert CFG["algorithm"] == "integer-primitive-grevlex-buchberger-product-criterion"
assert CFG["pair_order"] == "increasing_lcm_total_degree_then_s_then_i_then_j"
assert CFG["division_order"] == "decreasing_grevlex_term_then_basis_insertion_index"
assert CFG["budget_seconds"] == 120
assert CFG["memory_bytes"] == 1 << 30
assert CFG["all_twenty_sources_before_solver"] is True
assert CFG["target_steps_without_early_stop"] == 81
assert CFG["outer_driver_seconds"] == 135
assert CFG["parameter_head_inversion"] is False
assert CFG["trace_pivot_basis_index"] == 0
assert CFG["trace_pivot_numerator"] == -1
assert CFG["trace_pivot_denominator"] == 64
assert CFG["f_coefficients"] == [
    [], [], [], [[0,0,1]], [[1,0,-1]], [[0,1,1]]]
assert CFG["matrix_row_order"] == [
    "center_0","center_1","center_2","center_3","center_4","center_5",
    "residue_0","residue_1","residue_2","residue_3"]

CHECKS = 0
def check(test, label):
    global CHECKS
    if not test:
        raise AssertionError(label)
    CHECKS += 1

def status(phase, **kw):
    out = {"phase": phase, "seconds": time.monotonic() - START,
           "checks": CHECKS}
    out.update(kw)
    print(json.dumps(out, sort_keys=True), flush=True)

def lcm_int(a, b):
    return abs(a // math.gcd(a, b) * b) if a and b else 0

def mkey(e):
    return (e[0] + e[1], e[0])

def leading(p):
    e = max(p, key=mkey)
    return e, p[e]

def clean(p):
    return {e: c for e, c in p.items() if c}

def padd(p, q):
    r = dict(p)
    for e, c in q.items():
        z = r.get(e, 0) + c
        if z:
            r[e] = z
        else:
            r.pop(e, None)
    return r

def pneg(p):
    return {e: -c for e, c in p.items()}

def pscale(p, c):
    return {e: a*c for e, a in p.items() if a*c} if c else {}

def pshift_scale(p, c, shift=(0, 0)):
    if not c or not p:
        return {}
    u, v = shift
    return {(e[0]+u, e[1]+v): c*a for e, a in p.items()}

def pmul(p, q):
    if not p or not q:
        return {}
    if len(p) > len(q):
        p, q = q, p
    r = {}
    for e, a in p.items():
        for f, b in q.items():
            k = (e[0]+f[0], e[1]+f[1])
            z = r.get(k, 0) + a*b
            if z:
                r[k] = z
            else:
                r.pop(k, None)
    return r

ONE = {(0, 0): 1}
def pdegree(p):
    return max((sum(e) for e in p), default=-1)

def primitive(p):
    if not p:
        return {}, 1
    g = 0
    for c in p.values():
        assert isinstance(c, int)
        g = math.gcd(g, abs(c))
    if leading(p)[1] < 0:
        g = -g
    return {e: c//g for e, c in p.items()}, g

def p_input(rows):
    p = {}
    for i, j, c in rows:
        e = (int(i), int(j))
        check(e not in p, "duplicate input monomial")
        c = int(c)
        if c:
            p[e] = c
    return p

def p_dump(p):
    return [[e[0], e[1], str(p[e])]
            for e in sorted(p, key=mkey)]

def q_dump(q):
    q = Fraction(q)
    return [str(q.numerator), str(q.denominator)]

def qp_dump(p):
    return [[e[0], e[1], *q_dump(p[e])]
            for e in sorted(p, key=mkey)]

def mat_zero(n, m):
    return [[Fraction(0) for _ in range(m)] for _ in range(n)]

def mat_identity(n):
    a = mat_zero(n, n)
    for i in range(n):
        a[i][i] = Fraction(1)
    return a

def mat_mul(a, b):
    n, h, m = len(a), len(b), len(b[0])
    assert len(a[0]) == h
    return [[sum((a[i][k]*b[k][j] for k in range(h)), Fraction(0))
             for j in range(m)] for i in range(n)]

def mat_inverse_constant(a):
    n = len(a)
    z = [[Fraction(x) for x in a[i]] + mat_identity(n)[i]
         for i in range(n)]
    det = Fraction(1)
    for j in range(n):
        k = next((k for k in range(j, n) if z[k][j]), None)
        check(k is not None, "constant K pivot")
        if k != j:
            z[j], z[k] = z[k], z[j]
            det = -det
        pivot = z[j][j]
        det *= pivot
        z[j] = [x/pivot for x in z[j]]
        for k in range(n):
            if k != j and z[k][j]:
                c = z[k][j]
                z[k] = [z[k][h]-c*z[j][h] for h in range(2*n)]
    inv = [r[n:] for r in z]
    check(mat_mul(a, inv) == mat_identity(n), "K Kinv exact")
    check(mat_mul(inv, a) == mat_identity(n), "Kinv K exact")
    return inv, det

def trace_product(a, b):
    return sum((a[i][j]*b[j][i]
                for i in range(len(a)) for j in range(len(a))),
               Fraction(0))

def conic_basis():
    out = []
    for entries in CFG["conic_basis_sparse"]:
        c = mat_zero(6, 6)
        for i, j, value in entries:
            value = Fraction(int(value))
            c[i][j] += value
            if i != j:
                c[j][i] += value
        for degree in range(11):
            check(sum((c[i][j] for i in range(6) for j in range(6)
                       if i+j == degree), Fraction(0)) == 0,
                  "full conic diagonal")
        out.append(c)
    check(len(out) == 10, "all ten conic basis matrices")
    return out

CONICS = conic_basis()
FVEC = [{}, {}, {}, {(0, 0): Fraction(1)},
        {(1, 0): Fraction(-1)}, {(0, 1): Fraction(1)}]

def residue_rows(jc):
    """All coefficients of R_f, including the degree-four consistency row."""
    rows = [{} for _ in range(10)]
    for ell in range(6):
        for j in range(6):
            a = jc[ell][j]
            if not a:
                continue
            for r in range(ell+1, 6):
                degree = r-ell-1+j
                rows[degree] = padd(rows[degree], pscale(FVEC[r], a))
            if j > ell:
                for r in range(6):
                    degree = r+j-ell-1
                    rows[degree] = padd(rows[degree], pscale(FVEC[r], -a))
    for degree in range(5, 10):
        check(not rows[degree], "Rf full high cancellation")
    return rows[:5]

def all_maximal_minors(a):
    """Division-free fixed last-column Laplace DP; all ten row-deletions."""
    prev = {(): dict(ONE)}
    transition_count = 0
    for k in range(1, 10):
        curr = {}
        for rows in itertools.combinations(range(10), k):
            z = {}
            for pos, row in enumerate(rows):
                child = rows[:pos] + rows[pos+1:]
                sign = -1 if (pos+k+1) % 2 else 1
                z = padd(z, pscale(pmul(prev[child], a[row][k-1]), sign))
                transition_count += 1
            curr[rows] = z
        prev = curr
    check(transition_count == 5110, "fixed whole exterior transition count")
    out = [prev[tuple(j for j in range(10) if j != i)] for i in range(10)]
    for col in range(9):
        z = {}
        for i in range(10):
            z = padd(z, pscale(pmul(a[i][col], out[i]), (-1)**i))
        check(not z, "full rectangular maximal-minor syzygy")
    return out

def form_chart(spec):
    q0, s0, r0, b3 = [int(spec[k]) for k in ("q0", "s0", "r0", "b3")]
    expected_k = [
        [0,0,0,-q0,5,-r0], [0,0,q0,b3,5*r0,-1],
        [0,q0,s0,-4*r0,5,0], [-q0,b3,-4*r0,-8,0,0],
        [5,5*r0,5,0,0,0], [-r0,-1,0,0,0,0]]
    check(spec["K"] == expected_k, "literal full K chart")
    k = [[Fraction(x) for x in row] for row in spec["K"]]
    jmat, det = mat_inverse_constant(k)
    check(det == -25600, "actual det K")
    tr = [trace_product(jmat, c) for c in CONICS]
    check(tr[0] == Fraction(-1, 64), "fixed trace pivot")
    dbasis = []
    for nu in range(1, 10):
        d = [[CONICS[nu][i][j] + 64*tr[nu]*CONICS[0][i][j]
              for j in range(6)] for i in range(6)]
        check(trace_product(jmat, d) == 0, "trace-free column")
        dbasis.append(d)
    nf = [sum_polys([pscale(FVEC[r], jmat[i][r]) for r in range(6)])
          for i in range(6)]
    raw = [[{} for _ in range(9)] for _ in range(10)]
    for nu, d in enumerate(dbasis):
        center = [sum_polys([pscale(nf[r], d[i][r]) for r in range(6)])
                  for i in range(6)]
        rr = residue_rows(mat_mul(jmat, d))
        check(padd(rr[4], center[5]) == {},
              "Rf top equals minus center fifth")
        for i in range(6):
            raw[i][nu] = center[i]
        for i in range(4):
            raw[i+6][nu] = rr[i]
    for row in raw:
        for p in row:
            check(pdegree(p) <= 1, "original position matrix affine degree")

    scaled, row_factors = [], []
    for row in raw:
        den = 1
        for p in row:
            for c in p.values():
                den = lcm_int(den, c.denominator)
        ints = [{e: int(c*den) for e, c in p.items()} for p in row]
        content = 0
        for p in ints:
            for c in p.values():
                content = math.gcd(content, abs(c))
        if not content:
            content = 1
        factor = Fraction(den, content)
        newrow = [{e: c//content for e, c in p.items()} for p in ints]
        for oldp, newp in zip(row, newrow):
            check(pscale(oldp, factor) == newp, "constant row normalization")
        scaled.append(newrow)
        row_factors.append(factor)
    determinants = all_maximal_minors(scaled)
    original, primitive_rows, source_factors, contents = [], [], [], []
    for i, p in enumerate(determinants):
        rowfactor = Fraction(1)
        for j in range(10):
            if j != i:
                rowfactor *= row_factors[j]
        rawminor = pscale(p, 1/rowfactor)
        pp, content = primitive(p)
        factor = rowfactor / content
        check(pscale(rawminor, factor) == pp,
              "primitive minor has literal original parent")
        check(pdegree(pp) <= 9, "all original minors degree at most nine")
        original.append(rawminor)
        primitive_rows.append(pp)
        source_factors.append(factor)
        contents.append(content)
    check(any(primitive_rows), "nonzero full ten-source ideal")
    check(any(p.get((0,0), 0) % 7 for p in primitive_rows),
          "unlocalized f=T3 nonzero witness only")
    delta = p_input(CFG["delta_position"])
    check(delta == {(2,0):1, (0,1):-4}, "whole discriminant support")
    dd = p_input(spec["D_d"])
    ww = p_input(spec["W_A"])
    dd_expected = {(0,2):q0*q0, (1,1):-5*q0, (2,0):q0*r0,
                   (0,1):25-2*q0*r0, (1,0):-5*r0, (0,0):r0*r0}
    w_expected = {(0,2):-q0*q0, (1,1):5*q0, (2,0):-q0*r0,
                  (0,1):5*b3+6*q0*r0, (1,0):-b3*r0-q0,
                  (0,0):5*(1-r0*r0)}
    check(dd == clean(dd_expected), "whole Dd original identity")
    check(ww == clean(w_expected), "whole W original identity")
    support = pmul(pmul(delta, dd), ww)
    check(pdegree(support) <= 6 and bool(support), "fixed support degree")
    return {"name":spec["name"], "K":spec["K"],
            "K_inverse":[[q_dump(x) for x in row] for row in jmat],
            "trace_values":[q_dump(x) for x in tr],
            "matrix_original":[[qp_dump(p) for p in row] for row in raw],
            "row_factors":[q_dump(x) for x in row_factors],
            "matrix_integer":[[p_dump(p) for p in row] for row in scaled],
            "minor_original":[qp_dump(p) for p in original],
            "minor_primitive":[p_dump(p) for p in primitive_rows],
            "minor_parent_factors":[q_dump(x) for x in source_factors],
            "minor_contents":[str(x) for x in contents],
            "support":p_dump(support),
            "_sources":primitive_rows, "_factors":source_factors,
            "_support":support}

def sum_polys(items):
    out = {}
    for p in items:
        out = padd(out, p)
    return out

# Rational polynomials are used only in exact local certificate verification.
# Each is a positive denominator and an integer numerator polynomial.
def rmake(den, numerator):
    den = int(den)
    assert den
    if den < 0:
        den, numerator = -den, pneg(numerator)
    numerator = clean(numerator)
    if not numerator:
        return (1, {})
    common = den
    for value in numerator.values():
        common = math.gcd(common, abs(value))
    if common != 1:
        den //= common
        numerator = {e:value//common for e,value in numerator.items()}
    return (den, numerator)

def rint(p):
    return (1, dict(p))

def rscale(r, scalar, shift=(0, 0)):
    scalar = Fraction(scalar)
    return rmake(r[0]*scalar.denominator,
                 pshift_scale(r[1], scalar.numerator, shift))

def radd(a, b):
    common = math.gcd(a[0], b[0])
    den = a[0]//common*b[0]
    return rmake(den, padd(pscale(a[1], den//a[0]),
                           pscale(b[1], den//b[0])))

def rmulpoly(r, p):
    return rmake(r[0], pmul(r[1], p))

def rdump(r):
    return {"denominator":str(r[0]), "numerator":p_dump(r[1])}

def q_read(pair):
    return Fraction(int(pair[0]), int(pair[1]))

class RowDAG:
    """Ordinary source rows, with only rational CONSTANT inverses."""
    def __init__(self, sources, support):
        self.sources = sources
        self.poly_library = [support]
        self.nodes = [{"op":"zero"}]
        self.intern = {("zero",):0}
        self.anchors = {0:rint({})}
        self.source_nodes = []
        for i, p in enumerate(sources):
            if p:
                node = self._put(("source",i), {"op":"source","index":i})
                self.anchors[node] = rint(p)
            else:
                node = 0
            self.source_nodes.append(node)

    def _put(self, key, node):
        if key in self.intern:
            return self.intern[key]
        index = len(self.nodes)
        for parent in self.parents(node):
            assert parent < index
        self.nodes.append(node)
        self.intern[key] = index
        return index

    @staticmethod
    def parents(node):
        op = node["op"]
        if op == "add":
            return [node["left"], node["right"]]
        if op in ("scale", "mulpoly"):
            return [node["parent"]]
        return []

    def add(self, a, b):
        if not a:
            return b
        if not b:
            return a
        if a > b:
            a, b = b, a
        return self._put(("add",a,b), {"op":"add","left":a,"right":b})

    def scale(self, node, scalar, shift=(0, 0)):
        scalar = Fraction(scalar)
        shift = tuple(shift)
        assert len(shift) == 2 and min(shift) >= 0
        if not node or not scalar:
            return 0
        if scalar == 1 and shift == (0, 0):
            return node
        key = ("scale",node,scalar.numerator,scalar.denominator,*shift)
        return self._put(key, {"op":"scale","parent":node,
                              "scalar":q_dump(scalar),"shift":list(shift)})

    def mulpoly(self, node, poly_id):
        if not node or not self.poly_library[poly_id]:
            return 0
        return self._put(("mulpoly",node,poly_id),
                         {"op":"mulpoly","parent":node,"poly_id":poly_id})

    def verify_local(self, root, expected, label, keep_anchor=False):
        # Previously checked basis rows are exact anchors, never assumptions.
        required = set()
        todo = [root]
        while todo:
            node_id = todo.pop()
            if node_id in self.anchors or node_id in required:
                continue
            required.add(node_id)
            todo.extend(self.parents(self.nodes[node_id]))
        values = {}
        def get(node_id):
            if node_id in self.anchors:
                return self.anchors[node_id]
            return values[node_id]
        for node_id in sorted(required):
            node = self.nodes[node_id]
            op = node["op"]
            if op == "zero":
                value = rint({})
            elif op == "source":
                value = rint(self.sources[node["index"]])
            elif op == "add":
                value = radd(get(node["left"]), get(node["right"]))
            elif op == "scale":
                value = rscale(get(node["parent"]), q_read(node["scalar"]),
                               tuple(node["shift"]))
            elif op == "mulpoly":
                value = rmulpoly(get(node["parent"]),
                                 self.poly_library[node["poly_id"]])
            else:
                raise AssertionError("unregistered row DAG operation")
            values[node_id] = value
        actual = get(root)
        check(actual == rmake(expected[0], expected[1]), label)
        if keep_anchor:
            self.anchors[root] = actual

def divides_monomial(a, b):
    return a[0] <= b[0] and a[1] <= b[1]

def reduce_primitive(original, basis, cert):
    """Return r, alpha, J with r = alpha*original + J(original ten sources)."""
    if not original:
        cert.verify_local(0, rint({}), "zero exact reduction")
        return {}, Fraction(1), 0, 0
    f, content = primitive(original)
    alpha = Fraction(1, content)
    ideal = 0
    steps = 0
    while f:
        chosen = None
        for term in sorted(f, key=mkey, reverse=True):
            for index, row in enumerate(basis):
                if divides_monomial(row["lm"], term):
                    chosen = (term, index)
                    break
            if chosen is not None:
                break
        if chosen is None:
            break
        term, index = chosen
        row = basis[index]
        coefficient = f[term]
        shift = (term[0]-row["lm"][0], term[1]-row["lm"][1])
        cross = padd(pscale(f, row["lc"]),
                     pshift_scale(row["poly"], -coefficient, shift))
        newf, content = primitive(cross)
        ideal = cert.scale(
            cert.add(cert.scale(ideal, row["lc"]),
                     cert.scale(row["rep"], -coefficient, shift)),
            Fraction(1, content))
        alpha *= Fraction(row["lc"], content)
        f = newf
        steps += 1
    expected = radd(rint(f), rscale(rint(original), -alpha))
    cert.verify_local(ideal, expected, "full exact reduction ordinary row")
    check(all(not divides_monomial(row["lm"], term)
              for term in f for row in basis),
          "remainder has no reducible term")
    return f, alpha, ideal, steps

def groebner_all_sources(sources, cert):
    basis = []
    pairs = []
    pair_heap = []
    initial_rows = []
    total_reductions = 0

    def append_basis(poly, rep):
        cert.verify_local(rep, rint(poly), "new basis original-source row",
                          keep_anchor=True)
        lm, lc = leading(poly)
        check(lc > 0, "positive primitive leading coefficient")
        index = len(basis)
        basis.append({"poly":poly,"rep":rep,"lm":lm,"lc":lc})
        for old in range(index):
            old_lm = basis[old]["lm"]
            common = (max(lm[0],old_lm[0]), max(lm[1],old_lm[1]))
            heapq.heappush(pair_heap,
                           (sum(common),common[0],old,index))
        return index

    # All ten original sources are retained, including zero and redundant ones.
    for i, source in enumerate(sources):
        remainder, alpha, ideal, count = reduce_primitive(source, basis, cert)
        total_reductions += count
        rep = cert.add(cert.scale(cert.source_nodes[i], alpha), ideal)
        cert.verify_local(rep, rint(remainder), "initial full source reduction")
        new_index = append_basis(remainder, rep) if remainder else None
        initial_rows.append({
            "source_index":i, "alpha":q_dump(alpha), "ideal_row":ideal,
            "remainder":p_dump(remainder), "remainder_row":rep,
            "new_basis_index":new_index, "reduction_steps":count})

    while pair_heap:
        _, _, i, j = heapq.heappop(pair_heap)
        f, g = basis[i], basis[j]
        lm_f, lm_g = f["lm"], g["lm"]
        common = (max(lm_f[0],lm_g[0]), max(lm_f[1],lm_g[1]))
        if min(lm_f[0],lm_g[0]) == 0 and min(lm_f[1],lm_g[1]) == 0:
            pairs.append({"i":i,"j":j,"criterion":"coprime leading monomials",
                          "lcm":list(common)})
            continue
        sf = (common[0]-lm_f[0], common[1]-lm_f[1])
        sg = (common[0]-lm_g[0], common[1]-lm_g[1])
        cross = padd(pshift_scale(f["poly"], g["lc"], sf),
                     pshift_scale(g["poly"], -f["lc"], sg))
        cross_rep = cert.add(cert.scale(f["rep"], g["lc"], sf),
                             cert.scale(g["rep"], -f["lc"], sg))
        cert.verify_local(cross_rep, rint(cross), "full pair original row")
        remainder, alpha, ideal, count = reduce_primitive(cross, basis, cert)
        total_reductions += count
        rep = cert.add(cert.scale(cross_rep, alpha), ideal)
        cert.verify_local(rep, rint(remainder), "full pair remainder row")
        new_index = append_basis(remainder, rep) if remainder else None
        pairs.append({
            "i":i,"j":j,"criterion":"full exact division","lcm":list(common),
            "cross_row":cross_rep,"alpha":q_dump(alpha),"ideal_row":ideal,
            "remainder":p_dump(remainder),"remainder_row":rep,
            "new_basis_index":new_index,"reduction_steps":count})
    check(len(initial_rows) == 10, "all ten source reductions returned")
    check(len(pairs) == len(basis)*(len(basis)-1)//2,
          "all final basis pairs have a recorded decision")
    check(len({(p["i"],p["j"]) for p in pairs}) == len(pairs),
          "no repeated or omitted queued pair")
    return basis, initial_rows, pairs, total_reductions

class CoefficientDAG:
    """Explicit polynomial cofactor circuits in QQ[s,pi], with no source leaves."""
    def __init__(self, library):
        self.library = library
        self.nodes = [{"op":"zero"}]
        self.intern = {("zero",):0}

    def _put(self, key, node):
        if key in self.intern:
            return self.intern[key]
        index = len(self.nodes)
        for parent in RowDAG.parents(node):
            assert parent < index
        self.nodes.append(node)
        self.intern[key] = index
        return index

    def constant(self, value):
        value = Fraction(value)
        if not value:
            return 0
        return self._put(("constant",value.numerator,value.denominator),
                         {"op":"constant","value":q_dump(value)})

    def add(self, a, b):
        if not a:
            return b
        if not b:
            return a
        if a > b:
            a, b = b, a
        return self._put(("add",a,b), {"op":"add","left":a,"right":b})

    def scale(self, node, scalar, shift=(0, 0)):
        scalar = Fraction(scalar)
        shift = tuple(shift)
        assert len(shift) == 2 and min(shift) >= 0
        if not node or not scalar:
            return 0
        if scalar == 1 and shift == (0, 0):
            return node
        key = ("scale",node,scalar.numerator,scalar.denominator,*shift)
        return self._put(key, {"op":"scale","parent":node,
                              "scalar":q_dump(scalar),"shift":list(shift)})

    def mulpoly(self, node, poly_id):
        if not node or not self.library[poly_id]:
            return 0
        return self._put(("mulpoly",node,poly_id),
                         {"op":"mulpoly","parent":node,"poly_id":poly_id})

def project_to_original_cofactors(cert, root, source_factors):
    """Bind every primitive leaf to its actual ORIGINAL minor, not a new tag."""
    needed = set()
    todo = [root]
    while todo:
        index = todo.pop()
        if index in needed:
            continue
        needed.add(index)
        todo.extend(cert.parents(cert.nodes[index]))
    coeff = CoefficientDAG(cert.poly_library)
    vectors = {}
    projection = []
    for index in sorted(needed):
        node = cert.nodes[index]
        op = node["op"]
        if op == "zero":
            value = [0]*10
        elif op == "source":
            value = [0]*10
            i = node["index"]
            check(0 <= i < 10, "literal original source index")
            value[i] = coeff.constant(source_factors[i])
        elif op == "add":
            value = [coeff.add(a,b) for a,b in
                     zip(vectors[node["left"]], vectors[node["right"]])]
        elif op == "scale":
            value = [coeff.scale(a,q_read(node["scalar"]),node["shift"])
                     for a in vectors[node["parent"]]]
        elif op == "mulpoly":
            value = [coeff.mulpoly(a,node["poly_id"])
                     for a in vectors[node["parent"]]]
        else:
            raise AssertionError("unbound cofactor operation")
        check(len(value) == 10, "all ten original cofactor coordinates")
        vectors[index] = value
        projection.append({"row_node":index,"coefficient_nodes":value})
    roots = vectors[root]
    check(len(roots) == 10, "ten final original cofactor roots")
    # Each displayed projection row is the coefficientwise linear homomorphism
    # of the corresponding fully bound RowDAG operation. Source normalizations
    # were checked as exact rational-polynomial identities in form_chart.
    return {"nodes":coeff.nodes,
            "polynomial_library":[p_dump(p) for p in coeff.library],
            "projection_rows":projection, "original_minor_roots":roots}

def fixed_target_81(basis, cert):
    support = cert.poly_library[0]
    remainder = dict(ONE)
    cumulative_scalar = Fraction(1)
    telescope = 0
    edges = []
    reductions = 0
    for exponent in range(1, 82):
        previous = remainder
        product = pmul(support, previous)
        remainder, alpha, ideal, count = reduce_primitive(product, basis, cert)
        reductions += count
        check(alpha != 0, "nonzero rational target scale")
        # Exact local row: alpha*S*R_(j-1)-R_j = -ideal.
        edge_row = cert.scale(ideal, -1)
        expected = radd(rscale(rint(product), alpha),
                        rscale(rint(remainder), -1))
        cert.verify_local(edge_row, expected, "exact fixed support edge")
        old_telescope = telescope
        telescope = cert.add(cert.scale(cert.mulpoly(telescope, 0), alpha),
                              edge_row)
        cumulative_scalar *= alpha
        edges.append({
            "exponent":exponent, "alpha":q_dump(alpha),
            "previous_remainder":p_dump(previous),
            "remainder":p_dump(remainder),
            "edge_row":edge_row, "previous_telescope":old_telescope,
            "telescope_row":telescope,
            "cumulative_scalar":q_dump(cumulative_scalar),
            "reduction_steps":count})
    check(len(edges) == 81 and edges[-1]["exponent"] == 81,
          "all eighty-one fixed target steps returned")
    check(cumulative_scalar != 0, "final scalar is a rational unit")
    final_row = cert.scale(telescope, 1/cumulative_scalar)
    final_remainder = rscale(rint(remainder), 1/cumulative_scalar)
    # By the 81 checked edges, S^81 = remainder/A_81 + telescope/A_81.
    # This is a complete ordinary finite circuit, not a claim that degree-486
    # target and every cofactor were independently expanded.
    check(all(not divides_monomial(row["lm"], term)
              for term in remainder for row in basis),
          "final target remainder is a complete Groebner normal form")
    return {"member":not bool(remainder),
            "target":{"polynomial_library_id":0,"fixed_exponent":81},
            "normal_remainder":rdump(final_remainder),
            "primitive_remainder":p_dump(remainder),
            "cumulative_scalar":q_dump(cumulative_scalar),
            "ordinary_row_root":final_row,
            "edges":edges, "reduction_steps":reductions,
            "verification":"81 exact polynomial edges and finite telescope",
            "expanded_target_verification_claimed":False}

def public_formation(chart):
    return {k:v for k,v in chart.items() if not k.startswith("_")}

def sha_file(path):
    value = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            part = handle.read(1 << 20)
            if not part:
                break
            value.update(part)
    return value.hexdigest()

def write_archive(path, value):
    temp = path + ".writing"
    with open(temp, "w", encoding="utf-8", newline="\n") as handle:
        json.dump(value, handle, sort_keys=True, separators=(",",":"))
        handle.write("\n")
    os.replace(temp, path)
    return {"path":path, "bytes":os.path.getsize(path), "sha256":sha_file(path)}

def main():
    check([x["name"] for x in CFG["charts"]] == CFG["chart_order"],
          "both complete chart inputs in fixed order")
    check(len(CFG["charts"]) == 2, "exactly two original A charts")
    check(CFG["output_directory"] ==
          "/tmp/r150-unit311-triple-A-all-ten-S81",
          "fixed temporary output directory")
    outdir = CFG["output_directory"]
    os.makedirs(outdir, exist_ok=True)
    metadata = {
        "schema":CFG["schema"], "source_sha256":sha_file(__file__),
        "input_sha256":hashlib.sha256(INPUT_BYTES).hexdigest(),
        "registered_source_blob":CFG["source_blob"],
        "original_bridge_blob":CFG["original_bridge_blob"],
        "variables":CFG["variables"], "order":"grevlex(s>pi)",
        "budget_seconds":120, "memory_bytes":1 << 30,
        "all_sources_before_solver":True, "fixed_target_exponent":81,
        "no_parameter_coefficient_inverted":True,
        "certificate_location":"temporary runner storage only"}
    charts = []
    for spec in CFG["charts"]:
        chart = form_chart(spec)
        charts.append(chart)
        status("WHOLE_CHART_FORMED", chart=chart["name"],
               original_source_degrees=[pdegree(p) for p in chart["_sources"]],
               whole_minor_count=10)
    formation = {"metadata":metadata,
                 "charts":[public_formation(c) for c in charts]}
    formation_file = write_archive(os.path.join(outdir,"formation.json"),formation)
    status("ALL_TWENTY_ORIGINAL_POSITION_SOURCES",
           chart_count=2, original_source_count=20,
           formation=formation_file)
    results = []
    result_files = []
    for chart in charts:
        cert = RowDAG(chart["_sources"], chart["_support"])
        basis, initial, pairs, count = groebner_all_sources(chart["_sources"],cert)
        status("WHOLE_CHART_GROEBNER_RETURNED", chart=chart["name"],
               initial_source_count=len(initial), basis_count=len(basis),
               pair_count=len(pairs), reduction_steps=count)
        target = fixed_target_81(basis, cert)
        coefficients = project_to_original_cofactors(
            cert, target["ordinary_row_root"], chart["_factors"])
        result = {
            "name":chart["name"], "formation":public_formation(chart),
            "basis":[{"poly":p_dump(row["poly"]),"row":row["rep"],
                      "leading_monomial":list(row["lm"]),
                      "leading_coefficient":str(row["lc"])} for row in basis],
            "all_ten_initial_source_reductions":initial,
            "all_final_basis_pair_decisions":pairs,
            "source_row_dag":{
                "nodes":cert.nodes,
                "primitive_source_polynomials":[p_dump(p) for p in cert.sources],
                "polynomial_library":[p_dump(p) for p in cert.poly_library],
                "source_nodes":cert.source_nodes,
                "verified_source_and_basis_anchor_nodes":sorted(cert.anchors)},
            "fixed_target_return":target,
            "all_ten_original_minor_cofactors":coefficients,
            "identity":"S^81 = normal_remainder + sum_i(cofactor_i*original_minor_i)",
            "all_polynomial_local_identities_exact":True,
            "parameter_denominators_introduced":False,
            "conditional_scope":"membership only; original bridge supplies physical pullback"}
        path = os.path.join(outdir, chart["name"]+"-certificate.json")
        file_info = write_archive(path, {"metadata":metadata,"result":result})
        results.append({"name":chart["name"],"member":target["member"],
                        "source_count":len(initial),"edge_count":len(target["edges"])})
        result_files.append(file_info)
        status("WHOLE_CHART_S81_ORDINARY_RETURNED", chart=chart["name"],
               member=target["member"], fixed_edges=81,
               original_cofactor_count=10, row_dag_nodes=len(cert.nodes),
               coefficient_dag_nodes=len(coefficients["nodes"]),
               result=file_info)
        # The complete certificate is durably in temporary runner storage.
        # Retain only its checked summary while processing the second chart.
        del result, coefficients, target, cert, basis, initial, pairs
    check(len(results) == 2, "both whole charts returned")
    check(all(r["source_count"] == 10 for r in results),
          "twenty original reductions retained")
    check(all(r["edge_count"] == 81 for r in results),
          "both complete fixed target telescopes")
    terminal = {
        "metadata":metadata, "checks":CHECKS,
        "formation":formation_file, "chart_certificates":result_files,
        "member_by_chart":[r["member"] for r in results],
        "both_members":all(r["member"] for r in results),
        "all_original_cofactor_counts":[10,10], "target_step_counts":[81,81],
        "scope":"full finite ordinary position-minor certificates; no unperformed claim"}
    terminal_file = write_archive(os.path.join(outdir,"terminal.json"),terminal)
    status("BOTH_WHOLE_CHART_S81_CERTIFICATES_RETURNED",
           member_by_chart=terminal["member_by_chart"],
           both_members=terminal["both_members"],
           original_source_count=20, target_steps=[81,81],
           terminal=terminal_file, chart_certificates=result_files)

if __name__ == "__main__":
    main()
