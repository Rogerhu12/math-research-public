# R935: restore the actual horizontal mean before the four-mode search

**已证明的代数修复；新数值结果另记。** The prior run 46763930007 stopped in all three jobs before its spectral search, because its driver required the authenticated parent value sigma to equal one. The input contract and the [mixed quartic formula](R935-two-genuine-angular-jacobi-modes-and-a-degree-five-equation-for-a-mixed-cubic-compatible-velocity.md) allow every positive $\sigma>|q|$. The actual stored value must be preserved.

For a fixed circular meridian and its normalized 3/13 fields, write
$$P=P_0+qD,\quad P_0=\operatorname{diag}(\sigma,\sigma,1),\quad
D=\operatorname{diag}(1,-1,0).$$
The second-order correction is linear in $P$, and the projected cubic work is quadratic in $P$: its second contraction supplies one further copy of $P$. The angular weights 3,13 of the amplitudes and weight 2 of $q$ exclude every term linear in $q$ from the resulting invariant quartic. Thus, in the common normalization of the source,
$$
\Phi_P(w,v)=\Phi_{P_0}(w,v)+q^2\Phi_D(w,v).
$$
The first term has only $|w|^4,|w|^2|v|^2,|v|^4$. The second also has the permitted resonant $w^3\bar v$ term. Consequently the old quintic elimination still applies after replacing its mean coefficients by those recomputed at $P_0$. Its admissibility test must be $0<s<\sigma^2$, where $s=q^2$. All second fields and cubic pairings for a signed axis use the actual physical tensor $\operatorname{diag}(\sigma+q,\sigma-q,1)$; the actual affine axis lengths for curvature are $(\sigma+q)^{-1/2},(\sigma-q)^{-1/2}$.

This is not equivalent to changing the old input to sigma=1. It changes the polynomial coefficients, the permitted roots and the physical curvature readings together, while preserving the circular meridian, the authenticated sigma and each candidate's material metric.

The additive successor module performs precisely these replacements. It also recomputes the quartic at $P_0\pm(\sigma/3)D$ and reports the quadratic identity residual, forbidden Fourier coefficients and reciprocal-gradient discrepancy. These floating diagnostics distinguish the exact algebraic identity from discretization error. The parent ray ratio is reported in its approximate equatorial normalization, since the half-line eigensolver uses unit $L^2$ normalization instead of the parent's exact equatorial normalization. No printed approximate ratio is identified with the original isolated exact root.

The new driver first reads the original input contract, including its three exact mixed-ray boxes, and uses the original group assignment. No accepted spectral candidate existed in the failed run. Its original group costs, 45084, 41763 and 40340 ns, are retained separately from every new run. The original static archive 15537688429 and its 1591161247252 ns are received rather than regenerated. Both predecessor modules remain unchanged; existing source pins retain their meaning.

Reproduction: scripts/r935_actual_horizontal_mean_in_the_four_mode_work.py and scripts/r935_resume_four_mode_crossings_with_the_received_horizontal_mean.py, with computations/run-r935-four-mode-actual-mean-20261202.json and workflow visible-r935-four-mode-actual-mean-20261202.yml. The workflow prints its immutable checkout commit and new source SHA-256 values, checks the inherited source hashes, and verifies the received static archive's bytes and SHA-256. New outputs remain floating diagnostics until an independent mathematical certificate is actually supplied; no fixed-g family or completed sphere is inferred here.
