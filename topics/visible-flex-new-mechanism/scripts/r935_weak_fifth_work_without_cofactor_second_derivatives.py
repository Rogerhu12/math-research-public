"""Fifth work from the two primary solvability pairings on a fixed meridian.

The inherited data(extra) computes the actual-mean quartic and the same rays.
value(x,q,extra) also evaluates the independently formed cofactor work on
the identical fields. No metric parameter or eigenvector is selected here.
"""
import numpy as np
from scipy.fft import dct, dst, irfft, rfft

from r935_ode_radial_jets_for_the_two_pole_fifth_work import OdeSpectralFifth


LD = np.longdouble


class WeakFifth(OdeSpectralFifth):
    @staticmethod
    def _dot_p(left, right, tensor):
        return np.einsum("ijk,k,ijk->ij", left, tensor, right,
                         dtype=LD, optimize=False)

    def _bilinear(self, left, right, tensor):
        x, p = left[:2]
        v, w = right[:2]
        return (2*self._dot_p(x, v, tensor),
                self._dot_p(x, w, tensor) + self._dot_p(p, v, tensor),
                2*self._dot_p(p, w, tensor))

    def _pure(self, field, tensor):
        x, p = field[:2]
        return (self._dot_p(x, x, tensor), self._dot_p(x, p, tensor),
                self._dot_p(p, p, tensor))

    @staticmethod
    def _sum_strains(left, right):
        return tuple(a+b for a, b in zip(left, right, strict=True))

    @staticmethod
    def _angular_rate(field):
        data = rfft(field, axis=1)
        k = np.arange(data.shape[1], dtype=LD)
        if field.shape[1] % 2 == 0:
            k[-1] = 0
        return irfft(data*(1j*k[None, :, None]), n=field.shape[1], axis=1)

    def _angular_projection(self, field, j, sine=False):
        # These are the material-angle nodes used to construct the fields.
        # Do not replace the existing mesh by a rotated or resampled mesh.
        phase = LD(j)*self.p.astype(LD)
        weights = np.sin(phase) if sine else np.cos(phase)
        weights *= LD(2 if j else 1)/len(weights)
        return np.einsum("ij,j->i", field, weights, dtype=LD, optimize=False)

    def _parts(self, strain, j):
        E, J, G = strain
        return (self._angular_projection(E, j),
                self._angular_projection(J, j, sine=True),
                self._angular_projection(G, j))

    def _fourth(self, strain, G_x):
        # Only even modes m in self.even can pair with a 3/13 primary on BOTH
        # sides of B(V,Z). In polar coordinates the horizontal anisotropy has
        # angular spins 0,+2,-2. These are exactly the existing quadratic
        # modes, so every positive-m solve uses the quadratic LU already cached.
        g = self.g
        eta = 1/(g.V.astype(LD)*g.u.astype(LD)**2)
        zero = np.zeros(g.n, dtype=LD)
        result = np.zeros(self.first[3][:2].shape, dtype=LD)
        for j in self.even:
            E, J, G = self._parts(strain, j)
            gx = self._angular_projection(G_x, j)
            if j == 0:
                # The sine coefficient of the mixed strain vanishes; the odd
                # primitive fixes the equatorial height, whose derivative
                # alone enters the order-five source.
                a = -G/(2*g.rho)
                ax = (-gx/2-g.rhox*a)/g.rho
                cx = (-E/2-g.rhox*ax)/g.u**2
                c = g.odd_primitive(cx)
                field = self._harmonic(0, (a, zero, c), (ax, zero, cx))
            else:
                # For D Z = -strain, H_j beta has POSITIVE RHS
                # eta*[j(E+(p-1)G)/2 + ell*J] + (eta*J)'.
                # E,G are even and J is odd in xi. DCT-IV test functions
                # phi=cos(omega*xi) vanish at L, while J(0)=0. Thus
                # int phi*(eta J)' = -int phi'*(eta J)
                #                    = +omega*int sin(omega*xi)*eta J.
                # This weak RHS requires neither J_x nor U_xixi.
                algebra = eta*(j*(E+(g.potential-1)*G)/2+g.l*J)
                coeffs = dct(algebra, type=4, norm="ortho")
                coeffs += g.frequency*dst(eta*J, type=4, norm="ortho")
                rhs = dct(coeffs, type=4, norm="ortho")
                beta = g.solve_regular(j, rhs)
                field = self._mode(j, beta, rhs, zero, E, zero, J, G, gx)
            result += field
        return result

    def _primary_density(self, strain, j, affine_factor):
        g = self.g
        E, J, G = self._parts(strain, j)
        y = self.y[j].astype(LD)
        integrand = j*y*(E+(g.potential-1)*G)/2 + (g.l*y-self.ys[j])*J
        # C'[V_j]:strain integrated on the full reflected sphere. The cosine
        # angular projection uses 2/N and xi covers the northern half only.
        # With a=u*y, b=-a/j, the factor is +4*pi*(j^2-1)/(j*det L).
        return (affine_factor*LD(j*j-1)/j * integrand /
                (g.V.astype(LD)*g.u.astype(LD)**2))

    @staticmethod
    def _integrals(density, measure):
        return dict(total=measure*np.sum(density, dtype=LD),
                    absolute=measure*np.sum(np.abs(density), dtype=LD),
                    last=measure*np.sum(density[-4:], dtype=LD))

    def value(self, x, q, extra):
        k, ell = extra
        if len({3, 13, k, ell}) != 4:
            raise ValueError("two distinct secondary modes are required")
        P = np.array([self.sigma+q, self.sigma-q, 1.])
        if np.min(P) <= 0:
            raise ValueError("the actual physical tensor is not positive")
        V = self.first[3]+x*self.first[13]
        W = self.second(self.strain(V, V, P, True))
        U, units, reports = self.response(self.strain(V, W, P))
        C, defect = self.cofactor(V, W, P)
        defect["gram_components"] = self._independent_gram(V, W, P)
        pi4 = 4*np.arccos(LD(-1))
        dx = LD(self.g.dx)
        affine = pi4*np.sqrt(LD(P[0])*P[1])
        area_measure = pi4*dx/len(self.p)
        QW = self._pure(W, P)
        QW_G_x = 2*self._dot_p(W[3], W[1], P)

        def reading(direction, base):
            # For a linear change of the cubic coefficient by Y, omit Q(W)
            # from E4. B(W,Y) and B(V,Z_Y) both remain in E5.
            E4 = self._bilinear(V, direction, P)
            U_xp = (direction[3] if len(direction) >= 4
                    else self._angular_rate(direction[0]))
            G_x = 2*(self._dot_p(V[3], direction[1], P) +
                     self._dot_p(V[1], U_xp, P))
            if base:
                E4 = self._sum_strains(E4, QW)
                G_x += QW_G_x
            BWU = self._bilinear(W, direction, P)
            cofactor = self._integrals(2*self.contract(C[2], E4) +
                                       self.contract(C[1], BWU), area_measure)
            Z = self._fourth(E4, G_x)
            E5 = self._sum_strains(self._bilinear(V, Z, P), BWU)
            h3, h13 = (self._primary_density(E5, j, affine) for j in (3, 13))
            weak = self._integrals(h3+LD(x)*h13, dx)
            return dict(weak=weak, cofactor=cofactor,
                        h3=dx*np.sum(h3, dtype=LD),
                        h13=dx*np.sum(h13, dtype=LD))

        base = reading(U, True)
        responses = {j: reading(units[j], False) for j in extra}
        transverse = reading(self.first[13], False)
        eig = {j: LD(reports[str(j)]["eigenvalue"]) for j in extra}
        proj = {j: LD(reports[str(j)]["rhs_projection"]) for j in extra}
        away = min(abs(eig[k]), abs(eig[ell])) >= LD("1e-8")

        def restore(regular, unit):
            if not away:
                return None
            return regular + sum(proj[j]*unit[j]/eig[j] for j in extra)

        def assemble(method):
            regular = base[method]["total"]
            unit = {j: responses[j][method]["total"] for j in extra}
            residue = {j: proj[j]*unit[j] for j in extra}
            H = eig[k]*eig[ell]*regular + eig[ell]*residue[k] + eig[k]*residue[ell]
            full = restore(regular, unit)
            residues = {str(j): dict(projection=float(proj[j]), unit_work=float(unit[j]),
                                    residue=float(residue[j]),
                                    residue_square_ratio=(float(unit[j]/((j*j-1)*proj[j]))
                                                          if proj[j] else None))
                        for j in extra}
            return dict(regular=float(regular), regular_absolute=float(base[method]["absolute"]),
                        last_four_rows_regular=float(base[method]["last"]), residues=residues,
                        product_objective=float(H),
                        restored_full_work=None if full is None else float(full))

        weak, cofactor = (assemble(method) for method in ("weak", "cofactor"))
        difference = {key: (None if weak[key] is None else weak[key]-cofactor[key])
                      for key in ("regular", "product_objective", "restored_full_work")}
        difference["units"] = {str(j): float(responses[j]["weak"]["total"] -
                                              responses[j]["cofactor"]["total"]) for j in extra}
        regular = {str(j): float(base["h"+str(j)]) for j in (3, 13)}
        unit_components = {str(m): {str(j): float(responses[m]["h"+str(j)]) for j in (3, 13)}
                           for m in extra}
        restored = {}
        for j in (3, 13):
            key = "h"+str(j)
            h = restore(base[key], {m: responses[m][key] for m in extra})
            restored[str(j)] = None if h is None else float(h)
        d3, d13 = transverse["h3"], transverse["h13"]
        correction = None if not away or d13 == 0 else -LD(restored["13"])/d13
        primary = dict(regular=regular, units=unit_components, restored=restored,
                       ratio_direction={"3": float(d3), "13": float(d13),
                                        "radial": float(d3+LD(x)*d13)},
                       cubic_primary13_correction=None if correction is None else float(correction),
                       radial_after_correction=(None if correction is None else
                           float(LD(restored["3"])+LD(x)*restored["13"]+
                                 correction*(d3+LD(x)*d13))))
        return dict(x=float(x), q=float(q), **weak, projections=reports,
                    cofactor_work=cofactor, weak_minus_cofactor=difference,
                    primary_fifth=primary, low_order_metric=defect,
                    axis_geometry=self.radius_check(q))
