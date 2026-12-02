# R469. The complete residual-stress Hessian and exact quartic for fixed-metric position increments

**Proved.** This is an identity for the numerical target and a finite-dimensional search. The reference, material coordinates, phase interval, and stationary marked patches are those of R435. Nothing in the calculation provides a new full-domain reach or convergence certificate.

## Exact second variation

At material sample $i$ write $H_i=[X_v/\sqrt{E},X_u/\sqrt{G}]$, where $\operatorname{diag}(E,G)$ is the prescribed metric in the active chart, and $R_i=H_i^T H_i-I$. Fix positive sample weights $w_i$ using the current field, and keep them fixed along a trial. They may be chosen again at the next outer iteration. For a genuine allowed Cartesian position increment $z$, let $D_i=[z_v/\sqrt{E},z_u/\sqrt{G}]$. Set $S_i=H_i^TD_i+D_i^TH_i$ and $T_i=D_i^TD_i$. By multiplying the matrices,
$$
R_i(X+az)=R_i+aS_i+a^2T_i.
$$
In particular, the weighted energy $\Phi(X)=\tfrac14\sum_i w_i\|R_i\|_F^2$ on the actual nonlinear position is a quartic with coefficients
$$
c_0=\tfrac14\sum_iw_i R_i:R_i,\quad
c_1=\tfrac12\sum_iw_i R_i:S_i,\quad
c_2=\tfrac14\sum_iw_i (S_i:S_i+2R_i:T_i),\quad
c_3=\tfrac12\sum_iw_i S_i:T_i,\quad
c_4=\tfrac14\sum_iw_i T_i:T_i .
$$
Here $A:B=\mathrm{tr}(A^TB)$. For two trial displacements $z,y$, polarization yields the full Hessian
$$
D^2\Phi[z,y]=\sum_iw_i\left[\tfrac12S_{i,z}:S_{i,y}
+R_i:\operatorname{sym}(D_{i,z}^TD_{i,y})\right].
$$
The first term is positive semidefinite. The second is the signed residual-stress term. In particular compressive principal strains can yield negative curvature even when the Gauss--Newton term is nonnegative. A negative eigenvalue is a statement about this **weighted sampled quartic** in the tested physical span. If the first derivative along an eigenvector is nonzero, one of its two orientations is already a descent direction. If the first derivative is zero and its second derivative is negative, both signs give strict local decrease, by the Taylor expansion. Neither conclusion alone implies that the maximum Gram strain or any geometry criterion improves. If the tested spectrum is positive, other physical directions remain possible.

## Native physical directions and exact search along them

From local maxima of compression on the training mesh select separated sites. At each site choose the eigenvector $b=(\cos\theta,\sin\theta)$ of the smallest eigenvalue of $R$. For an active meridian parameter $q$ with derivative $q_v$, a scalar wave with local phase $k_q(q-q_*)+k_u(u-u_*)$ has normalized gradient $(k_q q_v/\sqrt E,k_u/\sqrt G)$. Choose the wavenumber ratio so that this vector is proportional to $b$. Independently window sine and cosine waves in both coordinates. Multiply by the current physical unit normal and project in weighted positional least squares onto the original symmetry-admissible B-spline/Fourier space. This uses all native coefficients with the original boundary jets. The resulting finite coefficients define the actual positions. The projected directions need not remain purely normal.

An additional direction projects the whitened material derivative frame $H$ to $Q=H(H^TH)^{-1/2}$. At each sample $Q^TQ=I$ and $Q$ minimizes $\|Q-H\|_F$ among orthonormal two-frames. This follows by taking a thin singular value decomposition and maximizing the trace of the cross term. The two columns of $Q-H$ need not form the derivatives of a globally defined displacement. Scale this frame residual pointwise by the specified frozen stress weight, then least-squares project onto the Cartesian derivatives of a single native displacement. Angular quadrature on the uniform threefold fundamental sector is diagonal in the native channels, as checked by the code, and the degree-five radial bandwidth is five. A small relative diagonal damping is used in both positional and derivative projections. The Stiefel frame therefore supplies a direction, while the actual candidate always remains a single native position.

Use the generalized eigensystem of the complete Hessian against the positive derivative norm $\sum_i w_i D_i:D_i$ restricted to the computed physical span. Remove only numerical null directions of this normalization. For selected lowest eigenvectors, the Stiefel direction, and a shifted Newton direction in the same span, compute the true quartic and find its minimizing real stationary points by the scalar cubic. Apply the declared fractions of the improving stationary scales. Check the quartic independently against direct nonlinear Gram at a nonzero test scale and check $2c_2$ against the independently assembled Hessian.

For each trial score all three original R435 grids and all six subsequent observation grids, keep their individual values and locations, and compare the joint maximum. Use the original sampled geometry and the actual material witness for acceptance. No change in the meridian cutoff, angular symmetry, initial material frame, or metric is part of this step. In particular it gives no automatic removal of the R436 endpoint coorientation obstruction and no comparison to another branch unless the fields are scored against the same grids.

The first actual finite-span trial and its measured limits are in [the execution note](../notes/2026-12-02-fdae-residual-stress-first-position-step.md). Its first generalized eigenvalue was positive, although the residual-stress contribution was negative. The proof does not assert a negative mode in that trial.
