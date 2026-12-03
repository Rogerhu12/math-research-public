# One linear polar Green solve reads the actual squared-radius graph and its fixed-material derivative

Consider the **unmarked** sphere with the same three material reflection symmetries and waist/axis incidence as in the [three-mirror conformal chart theorem](three-mirrors-select-the-only-conformal-waist-circle-and-preserve-four-true-material-marks.md). Choose a positive metric \(g\) and scalar \(w\), both invariant under the three reflections. Put \(r=\sqrt{2w}\), \(s=(2w-|dw|_g^2)^{1/2}>0\), \(h=(g-dr^2)/r^2\) and \(E=\det(I-g^{-1}\nabla^2w)-K_gs^2\). Assume smooth inputs in this statement about differentiating trial fields. Each material hemisphere is a disk whose waist is the equator and whose pole is the meeting point of the two vertical mirrors inside that hemisphere.

Solve the **linear** Dirichlet Green problem for \(h\) on the upper hemisphere with \(H=0\) on the waist and a \(\log|z|\) singularity of unit strength at the actual pole. The flux through the boundary is \(2\pi\), for the convention \(\Delta\log|z|=2\pi\delta_0\). Fix the additive constant of its harmonic conjugate \(\theta\) modulo \(2\pi\) by one vertical mirror ray, and orient the other ray consistently. The anchored conformal unit-disk map has coordinate \(z=e^{H+i\theta}\), where \(\theta\) is obtained from \(\pm *_h dH\) with the chosen orientation. This follows by the Riemann mapping theorem and uniqueness of the normalized Green function. Its derivative is nonzero away from the pole. Reflection across the waist gives a complete sphere map \(\omega\), with hemisphere radius latitude \(\tanh(-H)\) and horizontal radius \(\operatorname{sech}H\). Smoothness at the pole is that of the genuine disk coordinate. For \(Q=|\nabla_h H|^2\),
\[
 e^{2q}=\operatorname{sech}^2(H)Q,\qquad \omega^*\sigma=e^{2q}h .
\]
The product is continued through the pole in its regular chart, not evaluated by dividing two singular sampled numbers. This is the three-mirror construction on the **radius metric \(h\)**. A Green solve already performed on \(g\), or on a physically different bridge, does not supply this \(q\). Each of the three material reflections acts as an ordinary coordinate reflection of the anchored round unit sphere, after one common orthogonal choice.

For any such positive \(h\), even far from curvature one, \(X=r\omega\) is a genuine complete embedded radial graph with
\[
 g_X-g=(e^{2q}-1)(g-dr^2),\qquad
 \|g_X-g\|_{g,\mathrm{op}}=|e^{2q}-1|\quad\text{at every point}.
\]
Indeed the eigenvalues of \(g^{-1}(g-dr^2)\) are \(1\) and \(s^2/r^2\). Thus \(q\) is an exact scalar measurement of the whole position's discrepancy from the single prescribed \(g\). If \(g\) is rotational, the full material phase family before marks has the same global supremum by pullback. For prescribed rigid donors use the [complete-donor correction](effective-uniformization-of-the-squared-radius-metric-restores-a-closed-thick-material-sphere.md); the resulting error can be read again from that corrected physical position. A small directly verified \(\|q\|_{C^1(h)}\) suffices for its argument with the stated geometric slack and collar constants. It need not first be derived from a bound on \(E\). A sequence changing \(g\) can select an object but cannot certify refinement on a fixed object.

### Symmetry removes the three-dimensional Jacobi kernel

Let a smooth one-parameter trial vary \(w\), or both \(w\) and \(g\), on **the same marked sphere**, preserving the three reflections. Then \(q\) is the invariant normalized solution of
\[
 -\Delta_h q+K_h=e^{2q},\qquad K_h=1-(r/s)^4 E .
\]
For \(H_{ij}=\dot h_{ij}\) (a tensor distinct from the Green function) its derivative \(v=\dot q\) solves
\[
 \mathcal L v=(\dot\Delta_h)q-\dot K_h,\qquad
 \mathcal L=-\Delta_h-2e^{2q},
\]
\[
 (\dot\Delta_h)q=-\langle H,\nabla_h^2q\rangle_h-
 \left\langle\operatorname{div}_h H-\tfrac12d\operatorname{tr}_h H,dq\right\rangle_h,\qquad
 \dot K_h=-\partial_\tau[(r/s)^4E] .
\]
The derivative in the last formula is in the trial parameter, at fixed material labels including both poles. For fixed \(g\) it involves no spatial derivative of the scalar perturbation above order two. Define the scaled operator \(L=e^{-2q}\mathcal L\), selfadjoint in \(L^2(e^{2q}dA_h)\). Through \(\omega\) this is exactly \(-\Delta_\sigma-2\). Its nullspace on the whole sphere is the span of the three Cartesian coordinate functions of \(\omega\). Each of these is odd under one of the true mirror reflections. On the subspace even under all three, the nullspace therefore vanishes. On constants its eigenvalue equals \(-2\); all other eigenvalues are at least \(4\), by the ordinary round spherical harmonic eigenvalues \(\ell(\ell+1)\). In particular \(\|L^{-1}\|_{2\to2}\le1/2\) on the even sector, for **every** regular trial in this class. The local implicit function theorem in the mirror-even Hölder spaces now gives differentiability and the stated unique solution; arbitrary conformal translations cannot enter the derivative. The actual normalized Green solution agrees locally with this branch, equivalently by parameter dependence of the regular normalized Dirichlet map or uniqueness among mirror-invariant factors. For the latter, round metrics produced by any two factors differ via a Möbius map; its nonconstant scale factor is determined by a single boost vector in the round three-space. Invariance under all three coordinate reflections forces that vector to vanish.

For example fix a smooth positive even reference measure \(d\mu_0\) on the material sphere and take \(J=\tfrac12\int q^2d\mu_0\). One even adjoint solve
\(\mathcal L\psi=q\,d\mu_0/dA_h\) gives
\[
 \dot J=\int_M\psi\big((\dot\Delta_h)q-\dot K_h\big)\,dA_h .
\]
This uses selfadjointness of \(\mathcal L\) in the unscaled measure \(dA_h\); changing \(d\mu_0\) would add its own variation. The factor and its first derivative, the same full material metric, and the reconstructed actual curvature must all be retained if the calculation is used as an optimization step. A small \(J\) alone supplies neither a supremum nor a reach certificate. The method never assumes \(K_h>0\) to perform the Green solve. Only the sufficient estimate that replaces an explicit solve by a small uniform Darboux residual needs curvature pinching.
