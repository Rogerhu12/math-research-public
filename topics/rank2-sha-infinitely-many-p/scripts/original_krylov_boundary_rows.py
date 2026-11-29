"""Complete canonical-row witnesses obtained from original Krylov boundary coefficients."""
import os
if (os.environ.get("GITHUB_ACTIONS") != "true" or
        os.environ.get("GITHUB_REPOSITORY") != "Rogerhu12/math-research-public"):
    raise SystemExit("Only the named public research Actions may execute this module.")

from contextvars import ContextVar
import numpy as np
from sage.all import identity_matrix, matrix, vector

from original_short_graph_field import PackedField
from original_short_graph_multichain import OriginalChains, StandardQuotient
from original_short_graph_popov import (PackedRow, admit_compact_pair, change_coefficients,
                                       complete_popov, divide_into_rows)
import original_short_graph_outer as outer
import original_complete_quadratic_returns as quadratic
from original_ys_divisor_ideal_tools import polynomial_matrix_digest


def report(progress, stage, **data):
    if progress is not None:
        progress("original complete Krylov boundary " + stage, **data)


def decode_table(field):
    if field.f == 1:
        return [field.k(a) for a in range(field.p)]
    return [field.k(a) + field.k(b)*field.k.gen()
            for b in range(field.p) for a in range(field.p)]


def packed_indices(array, field):
    out = np.asarray(array[0], dtype=np.int64)
    if field.f == 2:
        out = out + field.p*np.asarray(array[1], dtype=np.int64)
    return out


def lower_solve_and_return(chain, progress):
    """The three full matrix identities of OriginalChains.solve_dependencies, with stages."""
    f, n, length = chain.S.shape
    left = chain.S.copy()
    answer = np.zeros((f, n, length), dtype=np.float64)
    hi = length
    report(progress, "triangular solve started", rows=n, length=length)
    blocks = 0
    while hi:
        lo = max(0, hi-chain.block_size)
        diag = chain.K[:, lo:hi, lo:hi]
        coef = chain.field.product(left[:, :, lo:hi], chain.field.inverse_lower(diag))
        answer[:, :, lo:hi] = coef
        left[:, :, lo:hi] = (left[:, :, lo:hi]-chain.field.product(coef, diag)) % chain.field.p
        if lo:
            left[:, :, :lo] = (left[:, :, :lo] -
                               chain.field.product(coef, chain.K[:, lo:hi, :lo])) % chain.field.p
        hi = lo
        blocks += 1
        if blocks % 8 == 0 or not hi:
            report(progress, "triangular solve block returned", low=lo, length=length)
    if np.any(left):
        raise ArithmeticError("Triangular dependency solve left a nonzero full residual")
    for lo in range(0, length, chain.block_size):
        hi = min(length, lo+chain.block_size)
        actual = chain.field.product(chain.K[:, lo:hi, :hi], chain.B[:, :hi, :])
        if not np.array_equal(actual, chain.A[:, lo:hi, :]):
            raise ArithmeticError("The full original accepted Krylov vectors did not return")
        if lo % (8*chain.block_size) == 0 or hi == length:
            report(progress, "all submitted K times B rows returned", through=hi, length=length)
    if not np.array_equal(chain.field.product(answer, chain.K), chain.S):
        raise ArithmeticError("Dependency coordinates did not return the full normalized basis")
    report(progress, "all dependency coordinates returned to normalized basis", length=length)
    if not np.array_equal(chain.field.product(answer, chain.A), chain.targets):
        raise ArithmeticError("Dependency coordinates did not return the full original targets")
    report(progress, "all dependency targets returned to original vectors", length=length)
    return answer


class BoundaryPlan:
    """W[i,s] comes from the accepted NORMAL remainder, not from the pivot-reduced form."""
    def __init__(self, ring, degrees, eta, rows):
        self.ring = ring
        self.degrees = tuple(degrees)
        self.eta = tuple(eta)
        self.active = tuple(i for i, degree in enumerate(degrees) if degree)
        self.rows = tuple(tuple(items) for items in rows)
        if len(self.eta) != len(self.degrees) or len(self.rows) != len(self.eta):
            raise ValueError("Incomplete original chain data")

    @classmethod
    def from_chains(cls, Q, chain, table, progress):
        eta = [entry[0] for entry in chain.closed]
        offsets = {}
        offset = 0
        for i in reversed(range(Q.n)):
            count = eta[i]
            if chain.labels[offset:offset+count] != [(i, a) for a in range(count)]:
                raise ArithmeticError("The boundary does not follow the accepted original labels")
            offsets[i] = offset
            offset += count
        if offset != Q.length:
            raise ArithmeticError("The complete boundary has the wrong coordinate length")
        rows = []
        for i, count in enumerate(eta):
            row = []
            if count:
                cut = slice(offsets[i], offsets[i]+count)
                for s in Q.active:
                    top = Q.offset[s]+Q.degrees[s]-1
                    values = packed_indices(chain.A[:, cut, top], Q.field)
                    row.append(Q.R([table[int(j)] for j in values[::-1]]))
            rows.append(row)
        report(progress, "every accepted quotient boundary retained", length=Q.length,
               active_columns=len(Q.active), source_rows=Q.n)
        return cls(Q.R, Q.degrees, eta, rows)

    def in_ring(self, ring):
        if ring is self.ring:
            return BoundaryPlan(ring, self.degrees, self.eta, self.rows)
        source = self.ring.base_ring()
        target = ring.base_ring()
        if (source.degree() != 1 or target.degree() != 2 or
                target.characteristic() != source.characteristic() or
                ring.variable_name() != self.ring.variable_name()):
            raise ValueError("Only the admitted canonical prime-subfield extension is valid")
        embedding = target.coerce_map_from(source)
        if embedding is None or embedding(source.one()) != target.one():
            raise ArithmeticError("The actual constant-field embedding is absent")
        rows = [[ring([embedding(c) for c in w.list()]) for w in row] for row in self.rows]
        return BoundaryPlan(ring, self.degrees, self.eta, rows)

    def coordinates(self, source):
        R = self.ring
        if len(source) != len(self.degrees) or source.base_ring() is not R:
            raise ValueError("Wrong original polynomial row or coefficient ring")
        result = [u if not degree else R.zero() for u, degree in zip(source, self.degrees)]
        for i, (u, count) in enumerate(zip(source, self.eta)):
            if u and u.degree() > count:
                raise ArithmeticError("A canonical source exceeds its actual first dependency")
            if not u or u.degree() <= 0:
                continue
            # Monomial division takes only coefficients at/above count.  Terms
            # discarded here are the remainder of the exact polynomial division.
            for s, w in zip(self.active, self.rows[i]):
                if w and u.degree()+w.degree() >= count:
                    result[s] += (u*w).shift(-count)
        return vector(R, result)


class CompleteRowProducts:
    """Keep each actual compact right matrix immutable and packed at most once per view."""
    def __init__(self, B):
        self.B = B if B.is_immutable() else outer.freeze_matrix(B)
        self.ring = self.B.base_ring()
        self.native = None
        if quadratic._supported(self.ring):
            quadratic.prepare_backend()
            self.native = quadratic.NATIVE.CompleteQuadraticMatrix(self.ring, self.B)

    def __call__(self, row):
        if row.base_ring() is not self.ring or len(row) != self.B.nrows():
            raise ValueError("Wrong complete input row")
        if self.native is None:
            return row*self.B
        return quadratic.NATIVE.complete_product(matrix(self.ring, [row]), self.native).row(0)


def interval(i, n):
    return i == 0 or (i+1) % 16 == 0 or i+1 == n


def certified_hermite(B, degree_bound=None, progress=None, block_size=32):
    Q = StandardQuotient(B)
    R, field, n, length = Q.R, Q.field, Q.n, Q.length
    if degree_bound is not None and length > degree_bound:
        raise ArithmeticError("The complete original quotient exceeded its proven degree")
    if not length:
        H = identity_matrix(R, n)
        if B != H:
            raise ArithmeticError("Zero-length original projection is not the complete unit ideal")
        plan = BoundaryPlan(R, [0]*n, [0]*n, [[] for _ in range(n)])
        return H, dict(complete_quotient_length=0, accepted_classes=0, first_dependencies=n,
                       hermite_pivot_degrees=[0]*n, all_original_rows_returned=True,
                       both_original_row_module_inclusions_verified=True,
                       full_hermite_sha256=polynomial_matrix_digest(H)), plan
    chain = OriginalChains(Q, block_size)
    for j in reversed(range(n)):
        v = Q.units[:, j, :].copy()
        a = 0
        while chain.insert(v, j, a):
            v = Q.next(v)
            a += 1
        if progress is not None and (j % 16 == 0 or j+1 == n):
            progress("original full quotient coordinate chain closed", original_coordinate=j,
                     actual_degree=a, accepted_classes=len(chain.labels), complete_quotient_length=length)
    if (len(chain.labels) != length or len(set(chain.pivots)) != length or
            any(e is None for e in chain.closed)):
        raise ArithmeticError("The complete multichain failed to span all classes")
    coeff = lower_solve_and_return(chain, progress)
    table = decode_table(field)
    plan = BoundaryPlan.from_chains(Q, chain, table, progress)
    if sum(plan.eta) != length:
        raise ArithmeticError("Closed complete chain lengths do not sum to the whole quotient")
    rows = []
    for j in range(n):
        terms = [[field.k.zero()]*count for count in plan.eta]
        values = packed_indices(coeff[:, j, :], field)
        for r in np.flatnonzero(values):
            i, a = chain.labels[r]
            if r >= chain.closed[j][1] or i < j or a >= plan.eta[i]:
                raise ArithmeticError("Dependency uses an unavailable/unreduced original class")
            terms[i][a] = -table[int(values[r])]
        row = [R(values) for values in terms]
        row[j] += R.gen()**plan.eta[j]
        rows.append(row)
        if interval(j, n):
            report(progress, "complete polynomial Hermite row assembled", through=j+1, total=n)
    H = matrix(R, rows)
    del rows, chain, coeff
    if not H.is_hermite() or any(H[j, j].degree() != plan.eta[j] for j in range(n)):
        raise ArithmeticError("Full first dependencies did not give the canonical Hermite basis")
    times_B = CompleteRowProducts(B)
    for j, h in enumerate(H.rows()):
        if times_B(plan.coordinates(h)) != h:
            raise ArithmeticError("A canonical boundary row failed its actual complete B product")
        if interval(j, n):
            report(progress, "canonical row full polynomial B product returned", through=j+1, total=n)
    if not outer._hermite_remainder_rows(B, H).is_zero():
        raise ArithmeticError("Canonical rows missed part of the original full Popov projection")
    report(progress, "reverse B to H inclusion returned", length=length, rows=n)
    return H, dict(complete_quotient_length=length, original_popov_pivots=Q.degrees,
                   accepted_classes=length, first_dependencies=n, hermite_pivot_degrees=list(plan.eta),
                   complete_target_coordinates_verified=True, every_accepted_original_class_reconstructed=True,
                   both_original_row_module_inclusions_verified=True, last_original_unit_assumed_cyclic=False,
                   complete_constant_degree=field.f, full_hermite_sha256=polynomial_matrix_digest(H)), plan


# Only one unfinished negative projection per sequential graph in a context.
# The owner is checked by object identity. Positive projections never replace it.
_pending = ContextVar("original_boundary_negative_projection", default=None)
_legacy_projection = outer.projection_return
_legacy_source = outer.PairedSource


def projection_return(Y, X, bound, progress=None, try_prime=True):
    R = Y.base_ring()
    y, x, admission = admit_compact_pair(Y, X, try_prime=try_prime)
    B, C, pop = complete_popov(y, x)
    H, chains, plan = certified_hermite(B, degree_bound=bound, progress=progress)
    if B.base_ring() is not R:
        B = change_coefficients(B, R)
        C = None if C is None else change_coefficients(C, R)
        H = change_coefficients(H, R)
        plan = plan.in_ring(R)
    field = PackedField(R.base_ring())
    pivot = [int(B[i, i].degree()) for i in range(int(B.nrows()))]
    if tuple(pivot) != plan.degrees:
        raise ArithmeticError("Original embedded pivot degrees changed")
    # Low raw generators need not obey the bounds on canonical H columns.
    # Keep their independent original Popov solve and verify BOTH actual products.
    rows = [PackedRow(R, field, row) for row in B.rows()]
    times_B = CompleteRowProducts(B)
    times_C = None if C is None else CompleteRowProducts(C)
    total = int(B.nrows())
    for i, start in enumerate(Y.rows()):
        r = divide_into_rows(start, rows, pivot)
        if times_B(r) != start or (times_C is not None and times_C(r) != X.row(i)):
            raise ArithmeticError("The entire original-domain projected pair did not round-trip")
        if interval(i, total):
            report(progress, "raw original Y and attached X row returned", through=i+1, total=total,
                   attached=times_C is not None)
    for i, h in enumerate(H.rows()):
        if times_B(plan.coordinates(h)) != h:
            raise ArithmeticError("A canonical source failed its entire original-domain Popov product")
        if interval(i, total):
            report(progress, "original-domain boundary row returned", through=i+1, total=total)
    if not outer._hermite_remainder_rows(Y, H).is_zero():
        raise ArithmeticError("A raw original projected row is outside H")
    report(progress, "original Y to H inclusion returned", total=total)
    if not outer._hermite_remainder_rows(B, H).is_zero():
        raise ArithmeticError("A complete original Popov row is outside H")
    report(progress, "original B to H inclusion returned", total=total)
    if C is not None:
        _pending.set((B, plan, progress))
    return H, B, C, dict(admission=admission, popov=pop, multichain=chains,
                         original_hnf_sha256=polynomial_matrix_digest(H),
                         complete_krylov_boundary=dict(
                             actual_original_H_rows=int(H.nrows()),
                             actual_original_Y_rows=int(Y.nrows()),
                             all_full_original_B_products_returned=True,
                             actual_attached_X_returned=C is not None,
                             actual_complete_quotient_length=chains["complete_quotient_length"]))


class PairedSource:
    def __init__(self, H, B, C):
        state = _pending.get()
        if state is None or state[0] is not B:
            raise ArithmeticError("No boundary witness for this actual complete paired projection")
        _, plan, self.progress = state
        if H.base_ring() is not B.base_ring() or B.base_ring() is not C.base_ring():
            raise ValueError("Different original coefficient rings in the physical graph")
        self.H, self.B, self.C = (outer.freeze_matrix(A) for A in (H, B, C))
        self.R, self.n = self.B.base_ring(), int(self.B.nrows())
        self.plan = plan.in_ring(self.R)
        self.times_B = CompleteRowProducts(self.B)
        self.times_C = CompleteRowProducts(self.C)
        self.count = 0

    def decode(self, h):
        r = self.plan.coordinates(h)
        if self.times_B(r) != h:
            raise ArithmeticError("Canonical row failed the actual immutable B product")
        x = self.times_C(r)
        self.count += 1
        if interval((self.count-1) % self.n, self.n):
            report(self.progress, "immutable physical rB and rC row returned",
                   through=(self.count-1) % self.n+1, total=self.n, view=id(self))
        return x


def bind():
    """Install before constructing any endpoint; original projected-pair body stays unmodified."""
    if outer.projection_return is not _legacy_projection or outer.PairedSource is not _legacy_source:
        raise RuntimeError("A different endpoint projection or source is already installed")
    outer.projection_return = projection_return
    outer.PairedSource = PairedSource
    return dict(method="full actual Krylov boundary convolution for canonical rows",
                actual_original_row_products_retained=True,
                scalar_projection_and_scalar_source_interfaces_unchanged=True,
                mathematical_instances_executed_by_binding=0)
