# Both complete positive caps on the physical phase and weak-projection parameter rectangle

Use the final 7232-node degree-96 scalar of [R494](../results/R494-complete-geometry-transfer-to-the-final-phase-corrected-threefold-scalar.md), with state SHA256 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203`. Take $v=v_b+c$ and $g_\nu=e^{2\gamma}g_b$, where $|c|\le10^{-7}$, $|\nu|\le9\cdot10^{-7}$ and $\gamma=\nu d$ is the positive-only southern column of [R507](../results/R507-a-signed-phase-column-on-the-exact-annular-gauss-mean-level.md). This includes the joint two-projection graph of [R511](../results/R511-two-projections-of-the-complete-nonlinear-weak-equation-vanish-at-the-same-physical-collar-parameter.md). Both true regular caps carry the actual Dirichlet trace at this same $c$.

For the self-adjoint fixed-type comparison operator of R495 the same piecewise radial logarithmic supersolution on each positive annular piece is valid on the **entire** parameter rectangle. The genuine cap comparison and interface sign also hold. Thus the transformed far-end operators remain nonnegative, and the original whole-cap lower Robin bounds $-1.720 I$ and $-1.399 I$ apply at the southern and northern turns. This statement treats the self-adjoint comparison form. Additional linear terms from the frozen physical forcing and the nonlinear output normalization have their own prices.

## The signed buffers in the existing comparison

Use the notation $w,u,K,W$ of the base field and $S=B_{ss}$, $T=B_{\theta\theta}$, $M=B_{s\theta}$ in its orthonormal frame, $b=-T>0$, $p=v_\tau$. The orientation $\sigma$ is $+1$ in the south and $-1$ in the north. For a potential $V$, the nonquadratic part of the Riccati right side is
$$
 A-Cz=\frac{w^2 V+\sigma z\{u(S-T)+pV\}}{b}.
$$
The [original angular checker](2026-12-06-e68bc6c3-R487-positive-tail-supersolution.mjs) encloses $V$ in $2K+[-.005,.005]/W$ at every point on a closed box. For this angular box it **separately saves** an upper bound for $A=w^2V/b$ and a lower bound for $C=-\sigma[u(S-T)+pV]/b$. It evolves the maximum of $A_{\rm hi}-C_{\rm lo}z$ for $z\ge0$. The value $V=2K+.005/W$ alone pays the increase $.005 w^2/(Wb)$ in $A$. In the independently saved lower endpoint for $C$ one may choose either sign, giving a further increase $.005|p|z/(Wb)$ in $-Cz$. Consequently at every true base point, with $e=w^2+|p|z$, the original angular upper bound exceeds the value at $V=2K$ by at least $.005e/(Wb)$. This uses the actual two terms of the certified angular maximum. The positive time slope padding of the old Riccati integrator is additional.

## The southern metric support

On $T_S-2.5<\tau<T_S-.05$, the base is the explicit spherical part of R507, with $K=(.998)^2<.9961$, $w>.15349$, $w<1.01$, $|u|\le1$, $0\le z<1.276$. The exact lower radius on this interval is $(\cosh(2.5)+\sqrt{1-(.998)^2}\sinh(2.5))^{-1}$. The profile has $0\le d/w^2\le1$, $|d|<.313$, $|d'|/w<1.108$ and $|d''|/w^2<10.45$. Write $D=e^{2\gamma}-1$, $q=\gamma''/w^2$, $t=\gamma'p/w^2-D$. In the new frame $-B_{\theta\theta,\nu}=e^{-2\gamma}(b-t)$ and
$$
 S_\nu-T_\nu=e^{-2\gamma}(S-T-2\gamma' p/w^2),\qquad
 K_\nu=e^{-2\gamma}(K-q).
$$
The actual potential is $V_\nu=2K_\nu+3F_\nu/W_\nu$. The exact R507 determinant expansion acquires the additional term $-2c e^{2\gamma}(K-q)$ in $e^{4\gamma}F_\nu$. Indeed at fixed metric a constant shift changes $W_\nu$ by $2c$, leaving both Hessian entries fixed. The R494/R497 bounds give
$$
 |F_\nu|<.000077916,\quad |W_\nu-W|<.000001635,\quad
 W|V_\nu-2K|<.000321936,\quad |V_\nu|<1.993.
$$
For this expansion use $|S|+|T|<15.678$, $|M|<1.141$, $b>.38823$, $W>.631575$, $W,2v_b<4.4243$, $|p|/w<1.511$, $|v_\theta|/w<.512$. In particular $|t|<.000002071$.

Put $N_0=2K(w^2+\sigma pz)+\sigma u(S-T)z$. After multiplication by $e^{2\gamma}$ the numerator and denominator of $A_\nu-C_\nu z$ are
$$
 N_\nu=e^{4\gamma}w^2V_\nu+
 \sigma z\{(u+\gamma')(S-T-2\gamma'p/w^2)+e^{2\gamma}pV_\nu\},
 \qquad b-t.
$$
Let $a=|\gamma'|/w^2\le1.108|\nu|/.15$. Since $|p|z/e\le1$ and $w^2/e\le1$,
$$
 \frac{|N_\nu-N_0|}{e}\le
 |V_\nu-2K|+|V_\nu|(e^{4|\gamma|}-1)
 +z a|S-T|+2(|u|+|\gamma'|)a.
$$
Also $|t|\le a|p|+2.001|\nu|w^2$. This gives the denominator estimate
$$
 \frac{|tN_0|}{(b-|t|)e}\le
 \frac{2K|t|+|u|\,|S-T|(a+2.001|\nu|z)}{b-|t|}.
$$
The complete displacement of the Riccati right side, in units $e/(Wb)$, is therefore at most
$$
 \left(1+\frac{|t|}{b-|t|}\right) W\frac{|N_\nu-N_0|}{e}
 +W\frac{|tN_0|}{(b-|t|)e}<.000979106+.001645361<.002625.
$$
This is strictly below the signed $.005$ buffer. Both estimates refer to the same physical point and the same $z$ of the original affine Riccati path, with no perturbation propagation through time. [Directed Q160 calculator](2026-12-06-e68bc6c3-amplitude-positive-cap-parameter-transfer.mjs) · [Receipt](2026-12-06-e68bc6c3-amplitude-positive-cap-parameter-transfer-receipt.json)

## The rest of each cap and the boundary

Outside the support $w,u,K,S,T,p$ are unchanged, $W_\nu=W+2c$ and $F_\nu=F_b-2Kc$. The final-field bounds $|F_b|<1.885\cdot10^{-9}$ and $|K|<2.477$ imply $3W|F_\nu|/W_\nu<.000001492$. The potential itself belongs to the old signed $V$ interval throughout these positive pieces. Near either cut the two alternatives in the principal determinant are positive: the uncorrected $\det_g B$ remains as checked in R495, and $K W_\nu>0$. On the metric support the fixed-type cutoff is one, with $K_\nu>.995994$ by R507. The actual simple turning circles and the entire intervening negative metric are unchanged. Relative to the field with the **same** $c$ and $\nu=0$, every coefficient on both positive turning collars of length $1/16$ is identical. Relative to $c=0$, the scalar $W$ does change by $2c$ there, and its normalized divergence coefficients and regular part of the potential change accordingly.

At the two small circles the R478 radial germs and complete mean-free traces agree exactly with the final base traces. The mean changes by at most $10^{-7}$ inside the full paid $2\cdot10^{-5}$ mean neighborhood. The [true polar bounds](2026-12-06-e68bc6c3-R487-low-schur-true-green-polar-support.md) keep $2.09<|d_0|<2.12$ throughout. The broad regular R478 curvature and support bounds and the true polar comparison $f_0=1-1.2s^2$ of R495 apply after normalizing $f_0$ at each cut. Its flux bound uses the unchanged radius and the same strict $2.41(.235)$ coefficient. The annular conormal changes by the factor $(W/(W+2c))^{3/2}$ at each cut. Even the lower rate $.06(1+2\cdot10^{-7}/.631575)^{-3/2}$ therefore retains $16d_a>2.41(.235)$. The supersolutions join with the required flux sign. At either turning circle the boundary multiplier $-d_a z$ changes by at most the same reciprocal factor in magnitude. The actual R495 values thus give magnitudes below $1.718873$ and $1.398099$, still inside the stated Robin bounds. The full far-cap nonnegative forms follow from the ground-state identity.
