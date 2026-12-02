"""Fifth work with radial jets reconstructed from the meridian equations.

SpectralGrid still solves the finite half-line problems in double precision.
All three Gram strains are also measured by differentiating the reconstructed
positions independently on that grid.  This is a numerical method, not a
pole or continuum enclosure.
"""

import numpy as np
from scipy.linalg import lu_factor, lu_solve

from r935_two_secondary_pole_balanced_fifth_work import SpectralFifth


class _Strain(tuple):
    """Keep the three tensor components and the two jets that produced them."""

    def __new__(cls, components, left, right, tensor, pure):
        obj = super().__new__(cls, components)
        obj.left = left
        obj.right = right
        obj.tensor = tensor
        obj.pure = pure
        return obj


class OdeSpectralFifth(SpectralFifth):
    """Drop-in objective for the four-mode graph and its frozen-input readings.

    Internally a full field has (xi, p, xixi, xip, pp, position) rows. The
    cubic complementary field and residue fields require only the first two.
    """

    @property
    def rho_xx(self):
        g = self.g
        return g.rho * (g.potential - 2*g.z*g.l + 2*g.z*g.z - 1)

    def strain(self, left, right, tensor, pure=False):
        parts = super().strain(left[:2], right[:2], tensor, pure)
        return _Strain(parts, left, right, tensor, pure)

    def _source_derivatives(self, strain, need_gxx):
        # Exact product rules. Only a raw prescribed tensor without the
        # source jets uses pseudospectral differentiation as a fallback.
        if (not isinstance(strain, _Strain) or
                len(strain.left) < 5 or len(strain.right) < 5):
            E, J, G = strain
            ex = self.radial(E, 1)
            jx = self.radial(J, -1)
            gx = self.radial(G, 1)
            return (ex, jx, gx), (self.radial(gx, -1) if need_gxx else None)

        x, p, xx, xp = strain.left[:4]
        v, w, vx, wx = strain.right[:4]  # vx and wx are (xi,xi) and (xi,p)
        def dot(a, b):
            return np.einsum("ijk,k,ijk->ij", a, strain.tensor, b, optimize=False)

        if strain.pure:
            ex = 2*dot(xx, x)
            jx = dot(xx, p) + dot(x, xp)
            gx = 2*dot(xp, p)
            gxx = 2*(dot(xp, xp) + dot(self.angle(xx), p)) if need_gxx else None
        else:
            ex = 2*(dot(xx, v) + dot(x, vx))
            jx = dot(xx, w) + dot(x, wx) + dot(xp, v) + dot(p, vx)
            gx = 2*(dot(xp, w) + dot(p, wx))
            gxx = None
            if need_gxx:
                gxx = 2*(dot(self.angle(xx), w) + 2*dot(xp, wx) +
                         dot(p, self.angle(vx)))
        return (ex, jx, gx), gxx

    def _harmonic(self, j, position, rate, acceleration=None):
        a, b, c = position
        ax, bx, cx = rate
        co = np.cos(j*self.p)
        si = np.sin(j*self.p)

        def cart(rad, azi, vertical, radial_phase, azimuthal_phase, height_phase):
            r = rad[:, None]*radial_phase
            s = azi[:, None]*azimuthal_phase
            return np.stack((r*self.cp-s*self.sp, r*self.sp+s*self.cp,
                             vertical[:, None]*height_phase), axis=-1)

        def angle_derivative(rad, azi, vertical):
            return cart(-j*rad-azi, rad+j*azi, -j*vertical, si, co, si)

        rows = [cart(ax, bx, cx, co, si, co), angle_derivative(a, b, c)]
        if acceleration is not None:
            rows.extend((cart(*acceleration, co, si, co),
                         angle_derivative(ax, bx, cx),
                         cart(-(1+j*j)*a-2*j*b, -(1+j*j)*b-2*j*a,
                              -j*j*c, co, si, co),
                         cart(a, b, c, co, si, co)))
        return np.stack(rows)

    def _mode(self, j, beta, rhs, residual, e, ex, jmix, G, gx,
              second=None):
        # H_j beta = rhs - residual. The residual must remain in c_x for
        # bordered and detuned fields; suppressing it changes their positions.
        g = self.g
        bx0 = self.der(beta, 1)
        b = g.u*beta
        bx = g.u*(bx0-g.z*beta)
        ratio = G/g.rho
        ratio_x = (gx-g.rhox*ratio)/g.rho
        a = -ratio/2-j*b
        ax = -ratio_x/2-j*bx
        c = (g.rho*bx-g.rhox*(j*a+b)+jmix)/(j*g.u**2)
        cx = (-e/2-g.rhox*ax)/g.u**2 + g.V*residual/j
        acceleration = None
        if second is not None:
            gxx, residual_x = second
            beta_xx = (j*j-(j*j-1)*g.potential)*beta-rhs+residual
            bxx = g.u*(beta_xx-2*g.z*bx0+(2*g.z*g.z-1)*beta)
            rxx = self.rho_xx
            ratio_xx = (gxx-rxx*ratio-2*g.rhox*ratio_x)/g.rho
            axx = -ratio_xx/2-j*bxx
            cxx = (-ex/2-rxx*ax-g.rhox*axx+2*g.z*(-e/2-g.rhox*ax))/g.u**2
            cxx += g.V*(g.l*residual+residual_x)/j
            acceleration = axx, bxx, cxx
        return self._harmonic(j, (a, b, c), (ax, bx, cx), acceleration)

    def first_field(self, j):
        g = self.g
        y = self.y[j]
        lam = g.mode(j, self.indices[j])[0]
        zero = np.zeros_like(y)
        # The conventional primary normalization has a=u*y and b=-a/j.
        return self._mode(j, -y/j, zero, lam*y/j, zero, zero, zero, zero,
                          zero, second=(zero, lam*self.ys[j]/j))

    def _scalar_data(self, j, T, rates, gxx):
        g = self.g
        E, J, G = self.h(T, j)
        ex, jx, gx = self.h(rates, j)
        rhs = (j*(E+(g.potential-1)*G)/2+jx+2*g.z*J)/(g.V*g.u**2)
        Gxx = None
        if gxx is not None:
            co = np.cos(j*self.p)
            Gxx = gxx @ (co*((2 if j else 1)/len(co)))
        return E, ex, J, G, gx, rhs, Gxx

    def second(self, T):
        g = self.g
        rates, gxx = self._source_derivatives(T, True)
        result = np.zeros_like(self.first[3])
        zero = np.zeros(g.n)
        for j in self.even:
            E, ex, J, G, gx, rhs, Gxx = self._scalar_data(j, T, rates, gxx)
            if j:
                beta = g.solve_regular(j, rhs)
                field = self._mode(j, beta, rhs, zero, E, ex, J, G, gx,
                                   second=(Gxx, zero))
            else:
                a = -G/(2*g.rho)
                ax = (-gx/2-g.rhox*a)/g.rho
                axx = (-Gxx/2-self.rho_xx*a-2*g.rhox*ax)/g.rho
                cx = (-E/2-g.rhox*ax)/g.u**2
                c = g.odd_primitive(cx)
                cxx = (-ex/2-self.rho_xx*ax-g.rhox*axx)/g.u**2+2*g.z*cx
                field = self._harmonic(0, (a, zero, c), (ax, zero, cx),
                                       (axx, zero, cxx))
            result += field
        return result

    def response(self, T):
        g = self.g
        rates, _ = self._source_derivatives(T, False)
        total = np.zeros_like(self.first[3][:2])
        zero = np.zeros(g.n)
        units, reports = {}, {}
        for j in range(1, 44, 2):
            E, ex, J, G, gx, rhs, _ = self._scalar_data(j, T, rates, None)
            residual = zero
            if j in self.indices:
                lam = g.mode(j, self.indices[j])[0]
                yc = self.y[j]
                y = yc*np.sqrt(g.dx)
                projection = float(np.sum(y.astype(np.longdouble)*rhs, dtype=np.longdouble))
                residual = projection*y
                matrix = g.matrix(j)
                factor = lu_factor(matrix+(1-lam)*np.outer(y, y), check_finite=False)
                beta = lu_solve(factor, rhs-residual, check_finite=False)
                beta -= y*(y@beta)
                physical = projection*np.sqrt(g.dx)
                ibp = self.pair(T, j)
                reports[str(j)] = dict(eigenvalue=lam, rhs_projection=physical,
                    ibp_projection=ibp, discrepancy=physical-ibp,
                    border_orthogonality=float(y@beta),
                    linear_residual=float(np.linalg.norm(matrix@beta+residual-rhs, np.inf)/
                                          max(1., np.linalg.norm(rhs, np.inf))))
                units[j] = self._mode(j, yc, zero, -lam*yc, zero, zero, zero, zero, zero)
            else:
                beta = g.solve_regular(j, rhs)
            total += self._mode(j, beta, rhs, residual, E, ex, J, G, gx)
        return total, units, reports

    def cofactor(self, V, W, P):
        # The bordered eigenproblems are double precision. Use the extended
        # accumulator for cancelling cofactor terms and all work integrals.
        scale = np.sqrt(P.astype(np.longdouble))
        A = [np.asarray(self.reference_fields(P), dtype=np.longdouble),
             V[:5].astype(np.longdouble)*scale, W[:5].astype(np.longdouble)*scale]
        N = [sum(np.cross(A[i][0], A[k-i][1]) for i in range(k+1))
             for k in range(3)]
        delta = [sum(self.dot(N[i], N[k-i]) for i in range(k+1)) for k in range(3)]
        C = []
        for k in range(3):
            raw = [sum(self.dot(N[i], A[k-i][j]) for i in range(k+1)) for j in (4,3,2)]
            C.append([(raw[h]-sum(delta[i]*C[k-i][h] for i in range(1,k+1)))/delta[0]
                      for h in range(3)])
        return C, dict(delta1_relative=float(np.max(np.abs(delta[1]/delta[0]))),
                       delta2_relative=float(np.max(np.abs(delta[2]/delta[0]))))

    def _independent_gram(self, V, W, P):
        # Differentiate the actual stored position grids, including vertical
        # heights. This deliberately does not use the ODE rate identities.
        def independent(jet):
            pos = jet[5]
            dx = np.stack([self.radial(pos[:,:,k], 1 if k<2 else -1)
                           for k in range(3)], axis=-1)
            return np.stack((dx, self.angle(pos)))
        ref = np.asarray(self.reference_fields(P)[:2])
        one = np.ones(3)
        g0 = self.strain(ref, ref, one, True)
        denom = (g0[0], np.sqrt(g0[0]*g0[2]), g0[2])
        out = {}
        for tag, dv, dw in (("ode", V[:2], W[:2]),
                            ("position_dct", independent(V), independent(W))):
            v = dv*np.sqrt(P)
            w = dw*np.sqrt(P)
            first = self.strain(ref, v, one)
            linear_w = self.strain(ref, w, one)
            quad_v = self.strain(v, v, one, True)
            second = [a+b for a,b in zip(linear_w,quad_v,strict=True)]
            out[tag] = {}
            for name, parts in (("first", first), ("second", second)):
                r = np.stack([np.abs(a/b) for a,b in zip(parts,denom,strict=True)])
                out[tag][name] = dict(whole_truncated=np.max(r, axis=(1,2)).tolist(),
                    compact_x_le_4=np.max(r[:,self.g.x<=4,:],axis=(1,2)).tolist())
        return out

    def value(self, x, q, extra):
        P = np.array([self.sigma+q,self.sigma-q,1.])
        if np.min(P) <= 0:
            raise ValueError("the actual physical tensor is not positive")
        V = self.first[3]+x*self.first[13]
        W = self.second(self.strain(V, V, P, True))
        U, units, reports = self.response(self.strain(V, W, P))
        C, defect = self.cofactor(V, W, P)
        defect["gram_components"] = self._independent_gram(V, W, P)
        measure = 4*np.arccos(np.longdouble(-1))*self.g.dx/len(self.p)
        QW = self.strain(W, W, P, True)
        def density(Z, include_quadratic):
            mix = self.strain(V, Z, P)
            if include_quadratic:
                mix = [a+b for a,b in zip(mix,QW,strict=True)]
            return (2*self.contract(C[2], mix) +
                    self.contract(C[1], self.strain(W, Z, P)))
        base = density(U, True)
        regular = measure*np.sum(base, dtype=np.longdouble)
        residues, extended = {}, {}
        for j in extra:
            unit = measure*np.sum(density(units[j], False), dtype=np.longdouble)
            a = np.longdouble(reports[str(j)]["rhs_projection"])
            extended[j] = a*unit
            residues[str(j)] = dict(projection=float(a), unit_work=float(unit),
                residue=float(extended[j]),
                residue_square_ratio=float(unit/((j*j-1)*a)) if a else None)
        k, l = extra
        lk, ll = (np.longdouble(reports[str(j)]["eigenvalue"]) for j in extra)
        H = lk*ll*regular+ll*extended[k]+lk*extended[l]
        full = None if min(abs(lk), abs(ll))<1.e-8 else float(
            regular+extended[k]/lk+extended[l]/ll)
        return dict(x=float(x), q=float(q), regular=float(regular),
            regular_absolute=float(measure*np.sum(np.abs(base),dtype=np.longdouble)),
            last_four_rows_regular=float(measure*np.sum(base[-4:],dtype=np.longdouble)),
            residues=residues, projections=reports, product_objective=float(H),
            restored_full_work=full, low_order_metric=defect,
            axis_geometry=self.radius_check(q))
