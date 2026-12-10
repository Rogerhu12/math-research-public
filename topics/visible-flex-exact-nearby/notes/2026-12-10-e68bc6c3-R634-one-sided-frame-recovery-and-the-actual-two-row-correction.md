# One-sided recovery from the two conservative rows, with actual R607 allowances

**R634, proved.** Use the notation of the [physical frame](2026-12-10-e68bc6c3-R634-curvature-evolution-and-reconstruction-of-the-same-physical-scalar.md). Keep the R607 metric on the original annulus. Start with the original southern frame section $z_b(S,\theta)$ and change $(a_b,m_b,q_b)$ by the [two-row solution with fixed cuts](2026-12-10-e68bc6c3-R634-solving-both-codazzi-equations-with-the-two-physical-cuts-fixed.md), denoted by $\delta$, then by a further continuous triple $e=(e_a,e_m,e_q)$ in the kernel of those two rows. Allow a change $b$ of starting section in uniform Euclidean norm. Define
$$
 D=\sup_\theta\int_S^T \sqrt{e_a^2+e_m^2}\,d\tau,\quad
 E=b+4.982\,10^{-6}+3.183D,\qquad
 L=\sup\frac{\max(|e_a|,|e_q|)+|e_m|}{w}.
$$
Integrate the real first frame equation from the southern end. The resulting section differs from $z_b$ by at most $E$. In particular the part $4.982\,10^{-6}$ of this allowance for the original two-row correction applies **before** imposing Gauss. Its contribution to the quadratic Gauss remainder is bounded by
$$
 |\delta a\,\delta q-(\delta m)^2|\le
 (1.140\cdot1.609+.6109^2)10^{-14}<2.208\,10^{-14}.
$$
This last estimate does not include the original residual or the linear term of the first correction.

For the first assertion use $|z_b|\le\sqrt{7.278+1.531^2+.709^2}<3.183$ from the [actual physical bounds](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md). On subtraction, the coefficient of $z-z_b$ is the **new** skew matrix and the forcing is $(U-U_b)z_b$. The norm of the matrix difference is $\sqrt{(\Delta a)^2+(\Delta m)^2}$, independently of $\Delta q$. Thus the loss of the two-row correction is at most
$3.183(12.1)\sqrt{1.140^2+.6109^2}\,10^{-7}<4.982\,10^{-6}$.
Integration here is at each fixed physical angle; a maximum taken after the time integral suffices.

## When the last row is exact

Suppose the complete Gauss equation holds, and use the section supplied by a compatible south cap. Then the angular frame equation follows throughout the annulus. For continuous coefficients satisfying the three distributional equations, convolve on inner rectangles: the curvature of the smoothed affine system converges uniformly to zero, since its derivative combination is a continuous quadratic expression. Integrating transport around a rectangle gives zero limiting error, exactly as in the [closed development](2026-12-08-e68bc6c3-R473-the-closed-gripped-phase-and-geometric-margins.md), or by differentiating the affine transport with respect to the transverse variable and using bounded lengths and translations. Take limits to the cut and use continuity. The radial construction is periodic by uniqueness and gives the same section. Thus $v=|z|^2/2$ is $C^2$; when $E<\sqrt{.612}$ its support remains positive.

With all tensors expressed in the original orthonormal frame let
$B=-w^{-1}\left(\begin{smallmatrix}a&-m\\-m&q\end{smallmatrix}\right)$.
Then
$$
 |v-v_b|\le(3.183+E/2)E,\qquad
 |\nabla(v-v_b)|\le E,\qquad
 \|\nabla^2(v-v_b)\|\le
 E\|B_b\|+(\sqrt{7.278}+E)(2.30\,10^{-5}+L).
$$
Indeed $\nabla v=(\pi,\beta)$, $\nabla^2v-I=\rho B$ also for the original off-equation field, and $w>.00970$ in the original [physical window](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md). The directly paid part is $(1.609+.6109)10^{-7}/.00970<2.30\,10^{-5}$. For example
$b+3.183D\le2.8\,10^{-6}$ gives $|v-v_b|<2.478\,10^{-5}$ and $|\nabla(v-v_b)|<7.783\,10^{-6}$. These are relative to **R607**. A comparison to a different reference must include its discrepancy.

If the metric and continuous second form already extend to both physical disks with Gauss and Codazzi, there is no independent choice of a northern origin. Indeed the corresponding connection on the closed sphere is flat. Identify it with Euclidean space by the southern development and integrate the tangent-valued inclusion there: its exterior derivative vanishes by torsion-freeness and symmetry of the second form. The result is single valued since the sphere is simply connected. At the north it agrees with any local development of the given fundamental forms up to a single isometry, which is fixed by this continuation. This does not require identifying the numerical northern scalar with the one about the resulting global origin. If the two forms have the threefold symmetry, that symmetry acts by one ambient isometry, so the [common-axis construction](2026-12-08-e68bc6c3-R473-the-closed-gripped-phase-and-geometric-margins.md) applies when its disk and geometric hypotheses hold. Neither the projected triple nor the radial integration alone proves the last Gauss row or supplies the two gripped disks.
