"""Positive block secant directions from accepted TOTAL gradient changes.

This is an optimization model only. It samples no new material state, calls no
contact solver, accepts no point and changes no physical loading condition.
"""
from hashlib import sha256

import numpy as np


def digest(a):
    return sha256(np.ascontiguousarray(a).tobytes()).hexdigest()


def norm(a):
    return float(np.linalg.norm(a))


def check(ok, message):
    if not ok:
        raise ValueError(message)


class BlockSecants:
    """Block BFGS completion on observed positive modes with an isotropic complement."""
    def __init__(self, steps, changes, *, rel_cut=1.e-6, seed=1., positive_cut=1.e-9):
        check(steps.shape == changes.shape and steps.ndim == 2 and
              1 <= steps.shape[0] <= 70 and steps.shape[1] >= 2*steps.shape[0]+1
              and steps.dtype == changes.dtype == np.float64
              and np.isfinite(steps).all() and np.isfinite(changes).all()
              and 0 < rel_cut < 1 and 0 < positive_cut < 1 and seed > 0
              and np.isfinite(seed), 'Invalid measured step and gradient difference history')
        length = np.linalg.norm(steps, axis=1)
        check(np.all(length > 0), 'Zero accepted displacement')
        # The gradient changes must share the scaling of the physical steps.
        X, D = steps.T/length, changes.T/length
        U, s, Vh = np.linalg.svd(X, full_matrices=False)
        keep = s > rel_cut*s[0]
        U = U[:,keep]
        J = (D @ Vh[keep].T) / s[keep]
        measured = U.T @ J
        sym = 0.5*(measured+measured.T)
        e, R = np.linalg.eigh(sym)
        threshold = positive_cut*max(1.,float(abs(e).max()))
        positive = e > threshold
        check(np.any(positive), 'No usable positive projected curvature')
        R = R[:,positive]
        sq = np.sqrt(e[positive])
        self.Q = U@R
        tail = J-U@measured
        self.B = self.Q*sq + (tail@R)/sq
        self.coefficients = (Vh[keep].T/s[keep]) @ R
        self.length = length
        self.seed = float(seed)
        check(np.isfinite(self.B).all(), 'Nonfinite material model')
        # This checks the symmetric projected completion, not a physical tangent.
        target = self.Q*e[positive] + tail@R
        identity = norm(self.apply(self.Q)-target) / max(norm(target), np.finfo(float).tiny)
        self.info = dict(width=len(length), retained_step_rank=U.shape[1],
            retained_positive_rank=self.Q.shape[1], rel_cut=rel_cut, seed=self.seed,
            positive_cut=positive_cut, positive_floor=threshold, compressed_spectrum=e.tolist(),
            skew_relative=norm(measured-sym)/max(norm(sym),np.finfo(float).tiny),
            transverse_ratio=norm((tail@R)/sq)/norm(sq),
            step_condition=float(s[0]/s[keep][-1]), discarded_nonpositive=int((e<=0).sum()),
            projected_completion_error=identity,
            symmetry_correction_relative=norm(target-J@R)/max(norm(J@R),np.finfo(float).tiny),
            symmetry_correction_max_column=float(np.max(np.linalg.norm(target-J@R,axis=0)/
                np.maximum(np.linalg.norm(J@R,axis=0),np.finfo(float).tiny))),
            fit_error=norm(self.apply(X)-D)/norm(D),
            steps=digest(steps), total_changes=digest(changes))
        check(np.isfinite(identity) and identity <= 1.e-7,
              'Unresolved block completion identity; use original search')

    def apply(self, v):
        return self.B@(self.B.T@v) + self.seed*(v-self.Q@(self.Q.T@v))

    def quadratic(self, v):
        # Use nonnegative squares rather than subtracting nearly equal energies.
        r = v-self.Q@(self.Q.T@v)
        w = self.B.T@v
        return float(w@w + self.seed*(r@r))

    def trust(self, g, radius):
        """Solve the Euclidean trust ball by an orthonormal projection and scalar secular solve."""
        check(g.shape == (self.B.shape[0],) and g.dtype == np.float64 and np.isfinite(g).all()
              and norm(g) > 0 and np.isfinite(radius) and radius > 0, 'Invalid measured gradient or radius')
        C = np.column_stack((self.Q,self.B,g))
        C /= np.linalg.norm(C,axis=0)
        # Economic QR retains even a dependent column's complement. Extra columns
        # are harmless; do not drop tiny components of the current load by threshold.
        P, _ = np.linalg.qr(C,mode='reduced')
        span = float(np.max(np.linalg.norm(C-P@(P.T@C),axis=0)))
        dim = P.shape[1]
        orth = norm(P.T@P-np.eye(dim))
        check(max(orth,span) < 1.e-9, 'Unresolved orthogonal projection')
        # A Gram construction avoids cancellation in the orthogonal complement.
        w = self.B.T@P
        r = P-self.Q@(self.Q.T@P)
        H = w.T@w + self.seed*(r.T@r)
        ev, vec = np.linalg.eigh(0.5*(H+H.T))
        d = vec.T@(P.T@g)
        check(np.isfinite(ev).all() and ev[0] > 0, 'Unresolved reduced positive model')
        def solution(shift):
            return -(P@(vec@(d/(ev+shift))))
        lam, p = 0., solution(0.)
        if norm(p) > radius:
            lo, hi = 0., 2*norm(g)/radius
            check(np.isfinite(hi) and norm(solution(hi)) <= radius, 'Unresolved trust bracket')
            for _ in range(96):
                mid = .5*lo+.5*hi
                if mid == lo or mid == hi:
                    break
                if norm(d/(ev+mid)) > radius:
                    lo = mid
                else:
                    hi = mid
            lam, p = hi, solution(hi)
            # Protect the original ball against the last orthogonal transform ulps.
            if norm(p) > radius:
                p *= np.nextafter(radius/norm(p),0.)
        length = norm(p)
        action = self.apply(p)
        residual = action+g+lam*p
        slope, curvature = float(g@p), self.quadratic(p)
        gain = -slope-.5*curvature
        kkt = norm(residual)/norm(g)
        comp = float(lam*(radius-length))
        check(np.isfinite(p).all() and np.isfinite([kkt,comp,curvature,gain,lam]).all()
              and length <= radius*(1+1.e-12) and lam >= 0 and slope < 0 and curvature > 0 and gain > 0
              and kkt < 1.e-5 and abs(comp) < 1.e-8*norm(g), 'Unreliable candidate; use the original direction')
        coords = self.Q.T@p
        weights = self.coefficients@coords
        return p, dict(step_unobserved_fraction=norm(p-self.Q@coords)/length,
            accepted_weight_l1=float(abs(weights/self.length).sum()),
            scaled_weight_l1_over_length=float(abs(weights).sum())/length,
            reduced_dimension=dim, normalized_span_error=span, orthogonality=orth,
            reduced_min=float(ev[0]), reduced_max=float(ev[-1]),
            full_min=min(self.seed,float(ev[0])), full_max=max(self.seed,float(ev[-1])),
            radius=radius,norm=length,relative_stationarity_of_quadratic=kkt,
            shift=float(lam),complementarity=comp, slope_Nmm=slope, curvature_Nmm=curvature,
            predicted_decrease_Nmm=gain,predicted_gradient_inf=float(np.max(np.abs(g+action))),
            predicted_gradient_l2=norm(g+action),step=digest(p))
