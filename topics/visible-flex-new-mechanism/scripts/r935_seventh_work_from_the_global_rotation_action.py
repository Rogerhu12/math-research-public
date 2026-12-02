"""Direct and stationary eighth-degree rotation actions on a fixed fifth-work input.

ActionSeventh.value(x,q,extra) keeps the WeakFifth outputs and appends
rotation_action. The caller supplies its selected fixed profile through the
existing grid. No search, meridian update, or pole retuning takes place here.
"""

import numpy as np
from scipy.fft import dct, dst

from r935_weak_fifth_work_without_cofactor_second_derivatives import LD, WeakFifth


class ActionSeventh(WeakFifth):
    @staticmethod
    def _dot(a, b):
        return np.einsum("...k,...k->...", a, b, dtype=LD, optimize=False)

    def _cart_position(self, j, a, b, c):
        co = np.cos(j*self.p)
        si = np.sin(j*self.p)
        radial = a[:, None]*co
        tangent = b[:, None]*si
        return np.stack((radial*self.cp-tangent*self.sp,
                         radial*self.sp+tangent*self.cp, c[:, None]*co), axis=-1)

    def _mode_position(self, j, beta, J, G):
        g = self.g
        b = g.u*beta
        bx = g.u*(self.der(beta, 1)-g.z*beta)
        a = -G/(2*g.rho)-j*b
        c = (g.rho*bx-g.rhox*(j*a+b)+J)/(j*g.u**2)
        return self._cart_position(j, a, b, c)

    def _mode(self, j, beta, rhs, residual, e, ex, jmix, G, gx, second=None):
        field = super()._mode(j, beta, rhs, residual, e, ex, jmix, G, gx, second)
        if getattr(self, "_record_cubic", False):
            position = self._mode_position(j, beta, jmix, G)
            # OdeSpectralFifth.response emits the unit before the regular
            # solution of each bordered channel. All remaining calls are the
            # meridian solutions that W3 actually sums.
            if j in self.indices and j not in self._unit_positions:
                self._unit_positions[j] = position
            else:
                self._regular_position += position
                self._regular_position_modes.append(j)
        return field

    def response(self, strain):
        if not getattr(self, "_capture_source", False):
            return super().response(strain)
        self._regular_position = np.zeros_like(self.first[3][5], dtype=LD)
        self._regular_position_modes = []
        self._unit_positions = {}
        self._record_cubic = True
        try:
            response = super().response(strain)
        finally:
            self._record_cubic = False
        if (set(self._unit_positions) != set(self.indices) or
                self._regular_position_modes != list(range(1, 44, 2))):
            raise RuntimeError("the cubic position stream disagrees with the bordered response")
        self._cubic_response = response
        return response

    def second(self, strain):
        field = super().second(strain)
        if getattr(self, "_capture_source", False):
            self._quadratic_field = field
        return field

    def _fourth_complete(self, V, W, U, P):
        g = self.g
        E4 = self._sum_strains(self._bilinear(V, U, P), self._pure(W, P))
        G_x = 2*(self._dot_p(V[3], U[1], P) +
                 self._dot_p(V[1], self._angular_rate(U[0]), P) +
                 self._dot_p(W[3], W[1], P))
        eta = 1/(g.V.astype(LD)*g.u.astype(LD)**2)
        zero = np.zeros(g.n, dtype=LD)
        field = np.zeros_like(V[:2], dtype=LD)
        position = np.zeros_like(V[5], dtype=LD)
        for j in range(0, 59, 2):
            E, J, G = self._parts(E4, j)
            gx = self._angular_projection(G_x, j)
            if j:
                # DCT-IV Neumann/Dirichlet tests vanish at L and J is odd
                # at zero. Weak differentiation of eta*J therefore supplies
                # +omega times its sine coefficient; H_j beta has this sign
                # when the required linear strain is -E4.
                algebra = eta*(j*(E+(g.potential-1)*G)/2+g.l*J)
                coeffs = dct(algebra, type=4, norm="ortho")
                coeffs += g.frequency*dst(eta*J, type=4, norm="ortho")
                rhs = dct(coeffs, type=4, norm="ortho")
                beta = g.solve_regular(j, rhs)
                field += self._mode(j, beta, rhs, zero, E, zero, J, G, gx)
                position += self._mode_position(j, beta, J, G)
            else:
                a = -G/(2*g.rho)
                ax = (-gx/2-g.rhox*a)/g.rho
                cx = (-E/2-g.rhox*ax)/g.u**2
                c = g.odd_primitive(cx)
                field += self._harmonic(0, (a, zero, c), (ax, zero, cx))
                position += self._cart_position(0, a, zero, c)
        return field, position

    def _position_derivatives(self, position):
        # Material equatorial reflection sends an ordinary displacement
        # to diag(1,1,-1) times itself. Rotation is an axial vector and
        # its radial derivative uses the opposite three parities below.
        rx = np.stack([self.radial(position[:, :, k], 1 if k<2 else -1)
                       for k in range(3)], axis=-1)
        return np.stack((rx, self._angular_rate(position)))

    def _gram_reading(self, reference, derivatives, denominator):
        x, p = reference
        out = {}
        for n in range(1, 5):
            # Include both linear terms with the reference and every ordered
            # lower product. For the mixed component use the unsymmetrized
            # sum x_i.p_{n-i}; it already includes both polarizations.
            current = derivatives[n]
            E = 2*self._dot(x, current[0])
            J = self._dot(x, current[1])+self._dot(p, current[0])
            G = 2*self._dot(p, current[1])
            for i in range(1, n):
                left, right = derivatives[i], derivatives[n-i]
                E += self._dot(left[0], right[0])
                J += self._dot(left[0], right[1])
                G += self._dot(left[1], right[1])
            rel = [np.abs(a/b) for a, b in zip((E, J, G), denominator, strict=True)]
            out[str(n)] = dict(whole=[float(np.max(v)) for v in rel],
                               compact_x_le_4=[float(np.max(v[self.g.x<=4])) for v in rel])
        return out

    def _rotations(self, reference, fields):
        Xx, Xp = reference
        xlen = np.sqrt(self._dot(Xx, Xx))
        e1 = Xx/xlen[..., None]
        lateral = self._dot(Xp, e1)
        orthogonal = Xp-lateral[..., None]*e1
        plen = np.sqrt(self._dot(orthogonal, orthogonal))
        e2 = orthogonal/plen[..., None]
        normal = np.cross(e1, e2)
        rotations, defects = {}, {}
        for n in range(1, 5):
            Tx = fields[n][0].astype(LD, copy=True)
            Tp = fields[n][1].astype(LD, copy=True)
            for i in range(1, n):
                Tx -= np.cross(rotations[i], fields[n-i][0])
                Tp -= np.cross(rotations[i], fields[n-i][1])
            # dY = w x (2dX + dY). Gram-compatible columns therefore solve
            # 2 w_n x e_i = T_i in the material orthonormal tangent basis.
            # The explicit least-squares inverse is also used on near-jets;
            # the full residual is retained as a separate check.
            t1 = Tx/xlen[..., None]
            t2 = (Tp-lateral[..., None]*t1)/plen[..., None]
            s = np.cross(e1, t1)+np.cross(e2, t2)
            w = (s-normal*(self._dot(normal, s)/2)[..., None])/2
            rotations[n] = w
            error1 = np.sqrt(self._dot(t1-2*np.cross(w, e1), t1-2*np.cross(w, e1)))
            error2 = np.sqrt(self._dot(t2-2*np.cross(w, e2), t2-2*np.cross(w, e2)))
            error = np.maximum(error1, error2)
            scale = max(LD(1), np.max(np.sqrt(self._dot(t1, t1))),
                        np.max(np.sqrt(self._dot(t2, t2))))
            defects[str(n)] = dict(whole=float(np.max(error)),
                                   compact_x_le_4=float(np.max(error[self.g.x<=4])),
                                   relative_to_peak=float(np.max(error)/scale))
        return rotations, defects

    def _action_reading(self, reference, w):
        Xx, Xp = reference
        area = np.sqrt(self._dot(np.cross(Xx, Xp), np.cross(Xx, Xp)))
        wx, wp, linear, K, G = {}, {}, {}, {}, {}
        for j in range(1, 5):
            wx[j] = np.stack([self.radial(w[j][:, :, k], -1 if k<2 else 1)
                              for k in range(3)], axis=-1)
            wp[j] = self._angular_rate(w[j])
            linear[j] = self._dot(wx[j], Xp)-self._dot(wp[j], Xx)
            K[j] = np.cross(wx[j], Xp)-np.cross(wp[j], Xx)
        defects = {}
        for j in range(1, 5):
            G[j] = np.zeros_like(w[1])
            for i in range(1, j):
                m = j-i
                # (w_i x dw_m) x.wedge dX from the vector triple product.
                G[j] += (wx[m]*self._dot(w[i], Xp)[..., None] -
                         wp[m]*self._dot(w[i], Xx)[..., None] -
                         w[i]*linear[m][..., None])
            err = K[j]-G[j]
            norm = np.sqrt(self._dot(err, err))/area
            size = max(LD(1), np.max(np.sqrt(self._dot(G[j], G[j]))/area))
            defects[str(j)] = dict(whole=float(np.max(norm)),
                                   relative_to_peak=float(np.max(norm)/size),
                                   compact_x_le_4=float(np.max(norm[self.g.x<=4])))

        def density(degree, last):
            # Formal numerator and (1+|w|^2)^(-1) in the action.
            square = {}
            numerator = {}
            for i in range(1, last+1):
                numerator[i] = linear[i].copy()
            for i in range(1, last+1):
                for j in range(1, last+1):
                    k = i+j
                    square[k] = square.get(k, 0)+self._dot(w[i], w[j])
                    numerator[k] = numerator.get(k, 0)-self._dot(w[i], K[j])
            inverse = {0: LD(1)}
            for k in range(1, degree+1):
                inverse[k] = -sum(term*inverse[k-i] for i, term in square.items() if i<=k)
            return 2*sum(term*inverse[degree-k] for k, term in numerator.items()
                         if k<=degree)

        # dx*dtheta on this coordinate pair. The action is a two-form, so
        # no additional area density multiplies it. The reflected half adds
        # an equal integral: angular-material degree and axial-vector parity
        # have both been included.
        measure = 4*np.arccos(LD(-1))*LD(self.g.dx)/len(self.p)
        def stats(a, multiplier):
            a = a*multiplier
            return dict(signed=float(measure*np.sum(a, dtype=LD)),
                        absolute=float(measure*np.sum(np.abs(a), dtype=LD)),
                        last_four_rows=float(measure*np.sum(a[-4:], dtype=LD)),
                        last_four_rows_absolute=float(measure*np.sum(np.abs(a[-4:]), dtype=LD)))
        actions = {}
        for d, label, factor in ((3, "fifth", 12), (4, "seventh", 16)):
            direct = density(2*d, d)
            reduced = density(2*d, d-1)
            correction = 2*self._dot(w[d], G[d])
            stationary = reduced+correction
            actions[label] = dict(direct=stats(direct, factor),
                                  stationary=stats(stationary, factor),
                                  truncated=stats(reduced, factor),
                                  stationary_correction=stats(correction, factor),
                                  direct_minus_stationary=stats(direct-stationary, factor))
        return actions, defects

    def value(self, x, q, extra):
        if len(self.p) <= 116:
            raise ValueError("at least 117 angle nodes are required for the 58th harmonic")
        self._capture_source = True
        try:
            result = super().value(x, q, extra)
        finally:
            self._capture_source = False
        Ureg, units, reports = self._cubic_response
        eta = result["primary_fifth"]["cubic_primary13_correction"]
        if eta is None:
            result["rotation_action"] = dict(status="secondary pole or transverse denominator prevents restoration")
            return result
        P = np.array([self.sigma+q, self.sigma-q, 1.])
        scale = np.sqrt(P.astype(LD))
        V = self.first[3]+x*self.first[13]
        W = self._quadratic_field
        U = Ureg.astype(LD, copy=True)
        Upos = self._regular_position.copy()
        multipliers = {}
        for j in extra:
            a = LD(reports[str(j)]["rhs_projection"])/LD(reports[str(j)]["eigenvalue"])
            multipliers[str(j)] = float(a)
            U += a*units[j]
            Upos += a*self._unit_positions[j]
        U += LD(eta)*self.first[13][:2]
        Upos += LD(eta)*self.first[13][5]
        Z, Zpos = self._fourth_complete(V, W, U, P)
        # Solver displacements are in circular dual-affine variables. The
        # action is physical: dX=L dX_c, dW_i=L^(-T) dW_i,c, with distinct
        # horizontal scales. The inherited reference already includes L.
        reference = np.asarray(self.reference_fields(P)[:2], dtype=LD)
        deriv = {i: field[:2]*scale for i, field in enumerate((V, W, U, Z), start=1)}
        E0, G0 = (self._dot(a, a) for a in reference)
        denominator = E0, np.sqrt(E0*G0), G0
        grams = {"reconstructed_rates": self._gram_reading(reference, deriv, denominator)}
        independent = {i: self._position_derivatives(pos)*scale
                       for i, pos in enumerate((V[5], W[5], Upos, Zpos), start=1)}
        grams["differentiated_positions"] = self._gram_reading(reference, independent, denominator)
        del independent
        rotations, reconstruction = self._rotations(reference, deriv)
        actions, equation = self._action_reading(reference, rotations)
        weak = result["primary_fifth"]["radial_after_correction"]
        cofactor = result["cofactor_work"]["restored_full_work"]
        fifth = actions["fifth"]
        for method in ("direct", "stationary"):
            fifth[method+"_minus_weak_after_correction"] = fifth[method]["signed"]-weak
            fifth[method+"_minus_cofactor_before_correction"] = fifth[method]["signed"]-cofactor
        result["rotation_action"] = dict(
            status="fixed-input numerical action; lower-order closure is reported separately",
            restored_secondary_coefficients=multipliers, cubic_primary13=float(eta),
            fourth_modes=list(range(0, 59, 2)), gram=grams,
            cayley_column_defect=reconstruction, rotation_equation_defect=equation,
            actions=actions)
        return result
