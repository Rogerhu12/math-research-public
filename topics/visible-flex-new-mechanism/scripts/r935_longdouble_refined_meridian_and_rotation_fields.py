"""Fixed-profile long-double DCT operator and residual-refined meridian fields.

The dense double matrix and its LU factors serve only as preconditioners.
Every acceptance test applies the same long-double DCT-IV kinetic operator
and the physical potential evaluated at the original collocation points.
"""
from fractions import Fraction

import numpy as np
from scipy.fft import dct, dst
from scipy.linalg import eigh, lu_factor, lu_solve

from r935_missing_regular_harmonics_at_the_certified_double_octic import inputs
from r935_spectral_half_line_and_consistent_polar_work import SpectralGrid
from r935_seventh_work_from_the_global_rotation_action import ActionSeventh


LD = np.longdouble


def _fraction(q):
    q = Fraction(q)
    return LD(str(q.numerator))/LD(str(q.denominator))


def _dct(x):
    return dct(np.asarray(x, dtype=LD), type=4, norm="ortho")


def _dot(x, y):
    return np.sum(x*y, dtype=LD)


def _norm(x):
    return np.sqrt(_dot(x, x))


def _json_numbers(x):
    # Older Gram diagnostics call .tolist() on NumPy long doubles; their
    # scalar objects are not JSON numbers on extended-precision platforms.
    if isinstance(x, dict):
        return {k: _json_numbers(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_json_numbers(v) for v in x]
    if isinstance(x, np.floating):
        return float(x)
    if isinstance(x, np.integer):
        return int(x)
    return x


class LongDoubleRefinedGrid(SpectralGrid):
    max_corrections = 8

    def __init__(self, old, cfg, count, length):
        inputs(old, cfg)
        self.length = length
        self.n = count
        L = _fraction(str(length))
        self.dx = L/count
        half_indices = np.arange(count, dtype=LD)+LD(".5")
        self.x = half_indices*self.dx
        self.frequency = np.arccos(LD(-1))*half_indices/L
        self.freq2 = self.frequency*self.frequency
        self.z = np.tanh(self.x)
        self.u = 1/np.cosh(self.x)
        S = self.u*self.u
        t = self.z*self.z
        # Do all combinations of the original rational coefficients first,
        # then round once into this calculation's floating representation.
        a = Fraction(old["profile_a"])
        b, d = (sum(map(Fraction, row))/2 for row in old["static_proof"]["rectangle"])
        p0, p1, p2, p3 = map(_fraction, (b, 1-b+a-d, 3*d-a, -2*d))
        val = ((p3*t+p2)*t+p1)*t+p0
        pt = (3*p3*t+2*p2)*t+p1
        ptt = 6*p3*t+2*p2
        tx = 2*self.z*S
        txx = 2*S*(1-3*t)
        self.log0 = np.log(val)/2
        self.log1 = pt*tx/(2*val)
        self.log2 = (ptt*tx*tx+pt*txx)/(2*val)-2*self.log1*self.log1
        # Joint Chebyshev recurrence, with derivatives here taken in w=2t-1.
        coord = cfg["search"]["coordinates"]
        w = 2*t-1
        one, zero = np.ones_like(t), np.zeros_like(t)
        prev, curr = (zero, zero, zero), (one, zero, zero)
        basis, d1, d2 = [], [], []
        for i in range(coord):
            T, Tw, Tww = curr
            ft, ftt = 2*Tw, 4*Tww
            h = S*T
            ht = -T+S*ft
            htt = -2*ft+S*ftt
            divisor = (1+i)**2
            basis.append(h/divisor)
            d1.append(ht*tx/divisor)
            d2.append((htt*tx*tx+ht*txx)/divisor)
            if i == 0:
                nxt = w, one, zero
            else:
                nxt = (2*w*T-prev[0], 2*T+2*w*Tw-prev[1],
                       4*Tw+2*w*Tww-prev[2])
            prev, curr = curr, nxt
        self.basis, self.d1, self.d2 = map(np.array, (basis, d1, d2))
        # Binary64 preconditioning only. The inversion/energy target is
        # apply()/the coefficient residual, never a product by this K.
        basis64 = dct(np.eye(count), type=4, axis=0, norm="ortho")
        K64 = (basis64*np.asarray(self.freq2, dtype=float)[None, :]) @ basis64.T
        self.K = (K64+K64.T)/2
        q = float(1/self.dx**2)
        self.kinetic = np.full(count, 2*q)
        self.kinetic[0] -= q
        self.kinetic[-1] += q
        self.off = np.full(count-1, -q)
        self.set(np.zeros(coord))

    def set(self, coefficients):
        # A received float keeps its exact binary64 value on promotion.
        # Neither a parameter fit nor decimal re-rounding occurs here.
        c = np.asarray(coefficients, dtype=LD)
        g = self.log0+c@self.basis
        if np.max(np.abs(g)) > 2:
            raise ArithmeticError("inadmissible trial logarithmic radius")
        self.V = np.exp(g)
        self.l = self.log1+c@self.d1
        self.potential = self.log2+c@self.d2+self.l*self.l
        self.dp = self.d2+2*self.l*self.d1
        self.rho = self.u*self.V
        self.rhox = self.rho*(self.l-self.z)
        self._matrices, self._pairs, self._factors, self._borders = {}, {}, {}, {}
        self._potentials, self.energy_records, self.solve_records = {}, {}, {}

    def _pot(self, j):
        if j not in self._potentials:
            self._potentials[j] = j*j-(j*j-1)*self.potential
        return self._potentials[j]

    def matrix(self, j):
        if j not in self._matrices:
            A = self.K.copy()
            A[np.diag_indices(self.n)] += np.asarray(self._pot(j), dtype=float)
            self._matrices[j] = A
        return self._matrices[j]

    def apply(self, j, v):
        v = np.asarray(v, dtype=LD)
        return _dct(self.freq2*_dct(v))+self._pot(j)*v

    def _residual(self, j, v, rhs):
        # Form in the orthonormal transform basis. Multiplication by the
        # differential operator never uses the ill-cancelling dense K.
        return _dct(_dct(rhs-self._pot(j)*v)-self.freq2*_dct(v))

    def derivative(self, v, parity):
        v = np.asarray(v, dtype=LD)
        if parity == 1:
            return -dst(self.frequency*_dct(v), type=4, norm="ortho")
        if parity == -1:
            return _dct(self.frequency*dst(v, type=4, norm="ortho"))
        raise ValueError("parity must be plus or minus one")

    def odd_primitive(self, v):
        return dst(_dct(v)/self.frequency, type=4, norm="ortho")

    @staticmethod
    def _precondition(factor, rhs):
        return np.asarray(lu_solve(factor, np.asarray(rhs, dtype=float),
                                  check_finite=False), dtype=LD)

    def _ceiling(self, j):
        return self.freq2[-1]+np.max(np.abs(self._pot(j)))

    def _record(self, label, stat):
        if label not in self.solve_records:
            self.solve_records[label] = dict(calls=0, max_final_relative=0.,
                max_initial_relative=0., max_corrections=0, stops={})
        rec = self.solve_records[label]
        rec["calls"] += 1
        rec["max_final_relative"] = max(rec["max_final_relative"], stat["relative"])
        rec["max_initial_relative"] = max(rec["max_initial_relative"], stat["initial_relative"])
        rec["max_corrections"] = max(rec["max_corrections"], stat["corrections_attempted"])
        stop = stat["stop"]
        rec["stops"][stop] = rec["stops"].get(stop, 0)+1
        rec["last"] = stat

    def _refine(self, j, rhs, guess, residual, correction):
        # The optional last component of the state is a bordered multiplier.
        # Residual/correction use the actual coupled equations and orthogonality.
        rhs_norm = max(LD(1), _norm(rhs))
        initial = None
        histories = []
        best_size = LD(np.inf)
        best = guess
        best_step = stale = 0
        stop = "correction_limit"
        for step in range(self.max_corrections+1):
            r, c = residual(*guess)
            size = np.hypot(_norm(r), c)
            if not np.isfinite(size):
                raise ArithmeticError("nonfinite long-double solver residual")
            if initial is None:
                initial = size
            histories.append(float(size))
            if size < best_size:
                best_size, best, best_step, stale = size, guess, step, 0
            else:
                stale += 1
            # Record the floor as an estimate and keep the measured residual.
            # Always attempt one correction unless the initial residual is zero.
            floor = 4*np.finfo(LD).eps*(rhs_norm+self._ceiling(j)*_norm(guess[0])+abs(guess[1]))
            if size == 0 or (step and size <= floor):
                stop = "estimated_roundoff_floor"
                break
            if stale >= 2:
                stop = "stagnation"
                break
            if step < self.max_corrections:
                dv, da = correction(r, c)
                guess = guess[0]+dv, guess[1]+da
        r, c = residual(*best)
        denom = rhs_norm+self._ceiling(j)*_norm(best[0])+abs(best[1])
        stat = dict(initial_relative=float(initial/rhs_norm), relative=float(best_size/rhs_norm),
                    residual_l2=float(best_size), residual_max=float(np.max(np.abs(r))),
                    constraint_residual=float(c), backward_error=float(best_size/denom),
                    estimated_floor=float(4*np.finfo(LD).eps*denom),
                    corrections_attempted=len(histories)-1, best_step=best_step,
                    history_l2=histories, stop=stop)
        return best[0], best[1], stat

    def solve_regular(self, j, rhs):
        rhs = np.asarray(rhs, dtype=LD)
        if j not in self._factors:
            self._factors[j] = lu_factor(self.matrix(j), check_finite=False)
        pre = lambda r: self._precondition(self._factors[j], r)
        zero = LD(0)
        v, _, stat = self._refine(j, rhs, (pre(rhs), zero),
            lambda v, a: (self._residual(j, v, rhs), zero),
            lambda r, c: (pre(r), zero))
        self._record("regular_"+str(j), stat)
        return v

    def _energy(self, j, y):
        coeff = _dct(y)
        norm = _dot(y, y)
        kinetic = _dot(self.freq2, coeff*coeff)/norm
        potential = _dot(self._pot(j), y*y)/norm
        value = kinetic+potential
        residual = (value*coeff-self.freq2*coeff)-_dct(self._pot(j)*y)
        return value, kinetic, potential, residual

    def mode(self, j, index):
        key = j, index
        if key not in self._pairs:
            A = self.matrix(j)
            vals, vecs = eigh(A, subset_by_index=(index, index),
                              check_finite=False, driver="evr")
            raw = float(vals[0])
            y = np.asarray(vecs[:, 0], dtype=LD)
            y /= _norm(y)
            if y[0] < 0:
                y = -y
            best_y, best_size, best_step, stale = y, LD(np.inf), 0, 0
            hist, stop = [], "correction_limit"
            # H-lambda I+yy^T in double is an inverse preconditioner on
            # the tangent hyperplane. Evaluate Rayleigh and every defect in
            # long double, project the correction and renormalize there.
            pre_matrix = A.copy()
            pre_matrix[np.diag_indices(self.n)] -= raw
            y64 = np.asarray(y, dtype=float)
            pre_matrix += np.outer(y64, y64)
            factor = lu_factor(pre_matrix, check_finite=False)
            for step in range(self.max_corrections+1):
                value, kin, pot, r = self._energy(j, y)
                size = _norm(r)
                if not np.isfinite(size):
                    raise ArithmeticError("nonfinite long-double eigenpair residual")
                hist.append(float(size))
                if size < best_size:
                    best_y, best_size, best_step, stale = y, size, step, 0
                else:
                    stale += 1
                floor = 4*np.finfo(LD).eps*(self._ceiling(j)+abs(value))
                if size == 0 or (step and size <= floor):
                    stop = "estimated_roundoff_floor"
                    break
                if stale >= 2:
                    stop = "stagnation"
                    break
                if step < self.max_corrections:
                    dy = self._precondition(factor, _dct(r))
                    dy -= _dot(y, dy)*y
                    y = y+dy
                    y /= _norm(y)
            y = best_y
            value, kin, pot, residual = self._energy(j, y)
            grad = np.asarray(-(self.dp@(y*y)), dtype=float)
            self._pairs[key] = float(value), y, grad
            self.energy_records[key] = dict(raw_eigh=raw, rayleigh=float(value),
                raw_minus_rayleigh=float(LD(raw)-value), kinetic=float(kin), potential=float(pot),
                norm=float(_dot(y, y)), spectral_residual=float(_norm(residual)),
                initial_spectral_residual=hist[0], residual_history=hist,
                corrections_attempted=len(hist)-1, best_step=best_step, stop=stop,
                estimated_floor=float(4*np.finfo(LD).eps*(self._ceiling(j)+abs(value))))
        val, y, grad = self._pairs[key]
        return val, y/np.sqrt(self.dx), grad

    def solve_bordered(self, j, lam, y, rhs):
        # H v+a*y=rhs, y.v=0 with the supplied normalized discrete mode.
        # A Newton correction solves the full bordered residual, including
        # lambda/eigenvector inaccuracies; the reported multiplier need not
        # equal y.rhs to machine precision.
        rhs = np.asarray(rhs, dtype=LD)
        y = np.asarray(y, dtype=LD)
        y = y/_norm(y)
        key = j, float(lam)
        if key not in self._borders:
            y64 = np.asarray(y, dtype=float)
            B = self.matrix(j)+(1-float(lam))*np.outer(y64, y64)
            self._borders[key] = lu_factor(B, check_finite=False)
        factor = self._borders[key]
        def correction(r, c):
            scalar = _dot(y, r)
            v = self._precondition(factor, r-scalar*y)
            v += (c-_dot(y, v))*y
            return v, scalar-LD(lam)*c
        def residual(v, a):
            return self._residual(j, v, rhs-a*y), -_dot(y, v)
        guess = correction(rhs, LD(0))
        v, a, stat = self._refine(j, rhs, guess, residual, correction)
        stat["multiplier_minus_dot_rhs"] = float(a-_dot(y, rhs))
        self._record("bordered_"+str(j), stat)
        return v, a, stat

class RefinedAction(ActionSeventh):
    def __init__(self, grid, angles, modes, indices, sigma):
        super().__init__(grid, angles, modes, indices, sigma)
        # Build the same material angle nodes from pi in the target precision.
        # All arrays from the inherited first construction were provisional.
        self.p = 2*np.arccos(LD(-1))*np.arange(angles, dtype=LD)/angles
        self.cp, self.sp = np.cos(self.p), np.sin(self.p)
        self.first.clear()
        self.first = {j: self.first_field(j) for j in (3, 13)}

    @staticmethod
    def angle(a):
        return ActionSeventh._angular_rate(a)

    def response(self, strain):
        # Preserve ActionSeventh's independent reconstruction of the actual
        # positions by emitting the bordered unit before the regular field.
        capture = getattr(self, "_capture_source", False)
        if capture:
            self._regular_position = np.zeros_like(self.first[3][5], dtype=LD)
            self._regular_position_modes = []
            self._unit_positions = {}
            self._record_cubic = True
        try:
            result = self._refined_response(strain)
        finally:
            if capture:
                self._record_cubic = False
        if capture:
            if (set(self._unit_positions) != set(self.indices) or
                    self._regular_position_modes != list(range(1, 44, 2))):
                raise RuntimeError("incomplete long-double cubic position stream")
            self._cubic_response = result
        return result

    def _refined_response(self, T):
        g = self.g
        rates, _ = self._source_derivatives(T, False)
        total = np.zeros_like(self.first[3][:2], dtype=LD)
        zero = np.zeros(g.n, dtype=LD)
        units, reports = {}, {}
        for j in range(1, 44, 2):
            E, ex, J, G, gx, rhs, _ = self._scalar_data(j, T, rates, None)
            residual = zero
            if j in self.indices:
                lam = g.mode(j, self.indices[j])[0]
                yc = self.y[j]
                y = yc*np.sqrt(g.dx)
                y = y/_norm(y)
                beta, multiplier, info = g.solve_bordered(j, lam, y, rhs)
                residual = multiplier*y
                physical = multiplier*np.sqrt(g.dx)
                bare = _dot(y, rhs)*np.sqrt(g.dx)
                ibp = self.pair(T, j)
                reports[str(j)] = dict(eigenvalue=float(lam), rhs_projection=float(physical),
                    unbordered_dot_projection=float(bare), ibp_projection=float(ibp),
                    discrepancy=float(physical-ibp), border_orthogonality=float(_dot(y, beta)),
                    linear_residual=info["relative"], refinement=info)
                units[j] = self._mode(j, yc, zero, -LD(lam)*yc, zero, zero, zero, zero, zero)
            else:
                beta = g.solve_regular(j, rhs)
            total += self._mode(j, beta, rhs, residual, E, ex, J, G, gx)
        return total, units, reports

    def data(self, extra):
        return _json_numbers(super().data(extra))

    def value(self, x, q, extra):
        result = super().value(x, q, extra)
        result["longdouble_solver"] = dict(
            longdouble_mantissa_bits=int(np.finfo(LD).nmant+1),
            machine_epsilon=float(np.finfo(LD).eps),
            energy={str(j):self.g.energy_records[j, i] for j, i in self.indices.items()},
            solves=self.g.solve_records)
        return _json_numbers(result)
