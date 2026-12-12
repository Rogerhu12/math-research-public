# R2377. A common exact isometric collar on the entire physical waist for the full fixed motion

**Computer-assisted theorem.** On the R2151 sphere keep the same initial metric $g_*$, the complete interval $[0,1]$, and the original normalized waist Cauchy data of [R2365](R2365-an-exact-circular-waist-collar-through-three-quarters-of-the-fixed-motion.md). There exists $a>0$ and a family $Y_t$ of $C^2$ embeddings of the whole two-sided material collar $|x|\le a$ such that $Y_t^*e=g_*$ there, $\sup|\kappa_i(Y_t)|<3.0229$, and $t\mapsto Y_t$ is continuous in spatial $C^2$. At time zero $Y_0=F_0$ throughout this collar. After aligning a single waist point at each time, the central curves of $Y_t$ and $F_t$ differ by less than $1.924\cdot10^{-8}$ uniformly. The positive $a$ is uniform and is obtained by compactness.

**The last quarter of the original motion.** Let $\gamma=F_t(0,\cdot)$, $s_t=|\gamma'|$, $N=\det(\gamma',\gamma'')$, and $\beta_t'=s_0\gamma'/s_t$. With the transverse derivative $A_0(q)e_3$ the angular principal curvature is $\kappa_\beta$ up to sign, the mixed second form vanishes, and the Gauss equation dictates transverse absolute curvature $|K_*|/|\kappa_\beta|$. R2365 supplies the exact rational-quadratic expression
$$
 \frac{|I_2 I_3|s_t^2}
 {I_0 I_1^{3/2}|N|},
 \qquad I_0=A_0^2,\quad I_1=s_0^2 .
$$
For the late time slab the two barycentric clock denominators are cleared exactly as in R2365. Let $J_2,J_3$ be the resulting cosine polynomials for $s_t^2,N$, both with the same squared denominator removed, so their quotient is unchanged. All initial $I_i$ depend only on longitude. For each finite cosine array $c_{kl}$, at the center of a cell in the time/longitude cosine angles of radii $H_t,H_q$, bound the value by its center value plus or minus
$$
 H_t|\partial_t c|+H_q|\partial_q c|
 +\frac12\sum_{k,l}|c_{kl}|
 (k^2 H_t^2+2kl H_tH_q+l^2H_q^2).
$$
This is Taylor's formula along the segment to any point of the cell. The program forms the center derivatives from the actual coefficients, after the 320-bit Arb contraction and cosine transform, with the R2365 outward floating allowances. The test lower-bounds $|J_3|,I_0,I_1$ away from zero, then takes a directed upper bound for the displayed ratio. From the initial $64$ by $32$ cover it splits only failing cells into four. The successive counts of cells requiring another split were $384,693,1034,1493,986,0$. Across 20,408 tested cells the smallest accepted lower bound for $|J_3|$ was greater than $.636886$, and the largest accepted bound for the transverse curvature was below $3.022896$. The other absolute curvature is below $3.022002$ by the all-time speed and angular-curvature bounds of R2365.

Together with the R2365 transverse bounds $3.010318$ and $3.022883$ on the first two slabs, these strict inequalities give nonzero turning and the required margin on the entire closed time interval. The periodic Gauss–Codazzi Cauchy development and reflection argument of R2365 now applies over the full compact set $[0,1]\times S^1$. Compactness gives a common analytic strip on either one-sided initial cell, then a common smaller positive material width for embeddedness and the strict curvature bound. The actual one-sided initial surface has the same Cauchy curve, frame and second-form data at $t=0$, so uniqueness gives the asserted initial equality.

**Distance from the physical waist.** [R2259](R2259-a-whole-surface-parts-per-billion-metric-bound-on-the-fixed-fine-sphere.md) gives $1-d\le s_t^2/s_0^2\le1+d$ for $d=7.400849\cdot10^{-9}$. Hence $|\beta_t'-\gamma_t'|\le s_0d/(1+\sqrt{1-d})$. Both curves close. From the aligned base point integrate on the arc of smaller initial length, at most half the initial perimeter. Its strictly convex planar waist has perimeter at most $\pi D_0$ by the planar projection formula for length. [R2194](R2194-reach-transfer-from-length-distortion-and-a-short-chord-test.md) gives $D_0<3.30655$, proving the stated displacement estimate.

[Immutable late-slab solver](https://github.com/Rogerhu12/math-research-public/blob/f0b9ba428a8edc5bf84a6a039427fff7279ca975/.github/workflows/larger-6b811939-spatial-four-fans-1661.yml) · [Public run 48917796970](https://github.com/Rogerhu12/math-research-public/actions/runs/48917796970), job 150449064752. Recomputed JSON SHA-256 `026d446a27521a5c467880857e06cb62e65ebbf5f1a6f96a0073616fa7bf334c`. The extension through the shoulders and polar disks is a separate global problem.
