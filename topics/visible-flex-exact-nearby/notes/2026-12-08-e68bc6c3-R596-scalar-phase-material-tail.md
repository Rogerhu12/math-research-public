# Scalar phase tests at the matched physical rotation

At the R596 solution fix the radial metric and use the material variable $X=3\theta$. The row below is the constant Fourier component of the differentiated characteristic conjugacy equation, in cycles. The independent radial metric variation and its moving endpoints are the separate columns in the [physical phase calculation](2026-12-08-e68bc6c3-R596-complete-meridional-phase-column.md).

Write $t=\sqrt{-KW}$, $c_\sigma=(-M+\sigma t)/C$, and let $H_\sigma(\tau,\theta)$ be the terminal northern coordinate of the actual foot running from $(\tau,\theta)$, up to its constant translation. It satisfies the material transport equation. With $\lambda_\sigma=(\partial_\theta H_\sigma)^2/(6\pi)$, the physical row is the integral in material time and normalized angle of $\lambda_+\delta c_+-\lambda_-\delta c_-$. Indeed the variation-of-constants formula for the foot has the factor $f'/F_\tau'$, with $F_\tau$ the partial incoming foot. Substituting $H_N'f'=H_S'$ and changing from the initial label to the current material angle gives the second factor of $\partial_\theta H_\sigma$. The period of the physical angle is $2\pi/3$, the period of the normalized angle is $2\pi$, and the final row divides angle by $2\pi$ to give cycles. Changes of the southern endpoint coordinate cancel between the two feet; those of the common northern coordinate have zero mean.

For an arbitrary scalar field increment $h$, differentiating the type-fixed characteristic velocity gives
$$
 \delta c_\sigma=-\{h_{\tau\theta}-u h_\theta+c_\sigma(h_{\theta\theta}+u h_\tau)\}/(w^2 C)
 +\sigma t\{h-(p h_\tau+a h_\theta)/w^2\}/(WC).
$$
One integration by parts in the periodic angle writes each signed leg as $A_\tau h_\tau+A_\theta h_\theta+A_0h$, where
$$
 A_\tau=[(\lambda/C)_\theta-\lambda c_\sigma u/C-\sigma\lambda tp/(WC)]/w^2,\quad
 A_\theta=[\lambda u/C+(\lambda c_\sigma/C)_\theta-\sigma\lambda ta/(WC)]/w^2,\quad
 A_0=\sigma\lambda t/(WC).
$$
These coefficients extend to both physical turning circles. The field row is bounded on the full material $H^1$, including functions whose second angular derivative is only a distribution. It is a linearized row at the locked solution; in the nonlinear solve the full conjugacy equation and its adjustable metric column remain present.

## Directed strip and Fourier norm

Use the [R592 complete physical observer](../results/R592-analytic-characteristic-coordinates-at-the-forty-seven-mode-rotation-root.md) on the [R596 inclusion](2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md). The stored rows of the actual observer contain the upper $Q_i$ for each initial material circle, as well as $1/(w^2|C|), |M/C|,z,1/|Q|,z/|W|$. For the forward part of either physical leg the exact flow derivative is $Q_{\rm in}e^{\int H}/Q_{\rm out}$. Put $T_i=Q_i e^{.006102}$, $N_i=T_i/.739814705$. Launch in the material strip
$$
 R_i=.999999\min\{.0029, .02999/(2.356 T_i), .00401975/(1.138N_i)\}.
$$
The second term keeps the complete trajectory in the certified Möbius strip of width .030, since the observer bounds $|(dy/dX)/Q|<2.356$. This is a continuation from the real trajectory on the vertical input segment. The last term keeps the northern polynomial input inside the disk of the actual analytic conjugacy. The first term puts the initial material sample inside the .008 Möbius chart for the bounds $|p|<4.92, |a|<4.35$; each Möbius direction has modulus of derivative below 2.57 here. Both feet have $|\lambda|\le (3\cdot1.042496\cdot1.138N_i)^2/(6\pi)$. The derivative in $\theta$ costs $3/d$ between widths $R_i$ and $R_i-d$. For the value term use $|t/(WC)|=(z/|W|)/|Q|$. The remaining terms use $|c|\le |M/C|+z/|Q|$, the actual radial box for $u$, and $1/w<1.112$.

For $j\ge J$ take $d_i=\min(R_i/2,1/J)$, with $R_i/2$ at $J=0$. Parseval on both displaced circle contours gives a squared factor $2e^{-2J(R_i-d_i)}$ for both signed angular frequency tails together. The trace and its angular derivative share one material Sobolev norm. If the three legwise coefficient bounds are $b_1,b_2,b_0$, their contribution is at most $\sqrt{b_1^2+(b_2+b_0/\sqrt{1+9J^2})^2}$. The sum over all 2952 physical widths uses a factor of eight for the two displaced contours and the squared sum of the signed legs.


The two other tests in the new calculator use $H_N=h\circ H_0$ on the same true feet. Write the squared north-density multiplier as the sum of its $H_0$ part and its remainder with $h'^2-1$. The former allows the wider physical terminal ordinate .01640, on which $|H_0'|<1.138$. The narrower remainder has absolute multiplier at most $(1+.042496)^2-1$ times the squared $H_0$ majorant. Time and angular norms are combined separately for these two summands, then added. The calculator takes the smaller of this sum and the unsplit true-label bound.

The [complete coefficient consumer](r508_physical_material_integral/matched_phase_material_tail.py) in [run 47992489521, job 147234285156](https://github.com/Rogerhu12/math-research-public/actions/runs/47992489521) gives $Q_i<5.224934$ and $R_i>.00049710540$ throughout the negative band. These are strict bounds on the absolute norm of the scalar mean row on material inputs supported at $|j|\ge J$:

| $J$ | Full dual-norm upper bound | $J$ | Full dual-norm upper bound |
|---:|---:|---:|---:|
| 0 | 440172 | 20480 | 43.481844 |
| 47 | 420287 | 32768 | .138701 |
| 355 | 314468 | 65536 | $1.965663\,10^{-8}$ |
| 4096 | 40559 | 131072 | $2.345132\,10^{-22}$ |
| 8192 | 9411.045 | 262144 | $2.012803\,10^{-50}$ |
| 16384 | 279.787461 | 1048576 | $9.710830\,10^{-220}$ |

Artifact 16138742432 has ZIP SHA256 `37515547a1667483806637ed45809115d92db72a680cef3877f5110a0f5b0bae`. The small-frequency rows are absolute strip bounds; the signed physical Schur pivot for the meridional response uses the separate, much tighter directional calculation linked above.
