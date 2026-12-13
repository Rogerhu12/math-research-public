# Integrated mirror lengths force over fourteen ppm after the area solve

**Proved.** For the [seventeen complete sixth-level spheres](./R940-seventeen-complete-thick-spheres-below-72-ppm-with-a-physical-sixth-level-middle.md), even with a fresh choice of common metric and arbitrary new material parametrizations preserving the three mirror circles individually as sets, the relative Gram error must exceed $14.98815$ ppm. This holds also after the exact common-area normalization there. If the three circles may be permuted independently in every pose, the error still exceeds $10.2769$ ppm before area normalization. With the actual physical middle as comparison metric the required error exceeds $20.55409$ ppm when the circles are preserved individually. The estimates concern these physical images and these classes of markings. The seventh field in the [coupled four-integral solve](../notes/R940-physical-middle-corrections-and-cubic-paths-on-the-refined-disks.md#thirty-two-line-and-area-conditions-on-nine-moving-physical-disks) changes the images.

Along the way we also certify all four rows and six columns of the [ambient correction](./R940-a-six-column-ambient-correction-with-full-time-control-of-area-and-three-mirror-lengths.md). At every pose the least-norm right inverse exists and has induced max norm below 38.60. For the middle targets the norm of its first correction is below $34.319$ parts per million. This last bound is on the coefficient vector, not the pointwise cost.

## Closed curves and necessary inequalities

Denote the full lengths of the $xz,yz,xy$ mirrors by $L_x,L_y,L_w$ respectively. The following strict enclosures suffice.
$$
\begin{aligned}
 9.14845308332 &< L_x(0)<9.14845308348,\\
 9.14831596573 &< L_y(0)<9.14831596587,\\
 9.1483590655 &< L_x(18)= L_y(18)<9.1483590657,\\
 6.137967058 &< L_w(18)<6.137967060 .
\end{aligned}
$$
These are actual arc lengths including the reflected parts. A material circle may be traversed under an arbitrary regular change of parameter in either orientation. If its two lengths are $a>b$ and the two Gram forms are relatively within $\epsilon<1$ of a common metric, integration along this same circle gives
$$
                 \epsilon\ \ge\ (a^2-b^2)/(a^2+b^2).
$$
At 36 the $x$-length equals the $y$-length at 0. Apply the inequality to this exchange for the first claim. The area multipliers for those poses coincide. Even under permutations the material circle attaining $L_x(0)$ goes at 18 to a circle of length at most $9.1483590657$. This proves the second claim. Finally, for comparison to the metric of 18 use $L_x(0)^2/L_x(18)^2-1$. No pointwise identification between the analytic coordinates on the mirrors is used.

## Directed quadrature and the right inverse

Use [the moment integrator](https://github.com/Rogerhu12/math-research-public/blob/5399d7982112665a2989fb6812948261958a46d6/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/5399d7982112665a2989fb6812948261958a46d6/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49054491916, archive 16653515058 SHA-256 cd2812c9a794fc73c0fdb56b32c31f400a12a8dd1a1c52c01ae7313af82d5b2b, quadrature.json SHA-256 5a4abe74299a0f8d8dd2c8450a32817f8604c602e72d1186d2e6b2ba488b6963. The two source files coincide with those of the linked sixth-level proof. The angular count is 240 per quadrant, the Taylor order is 17 and the radial mesh has 104 spans. Use the same binary control and decimal knot conventions, scaled derivatives, polar division and analytic waist enclosure as in the [area proof](./R940-complete-area-integrals-for-the-seventeen-physical-maps-after-the-coupled-area-solve.md). In dimensionless positions $x=X/s$, $s=\exp(\mathrm{raw.x}[0])$, write $u=x_v$ and $v'=x_\phi$ with $v'$ divided by $1-v$ only on the final polar span. For the area set $q=u\times v'$. On the two meridians evaluate $u,x$ at normalized angular argument $-1$ on the first panel and $1$ on the last. Use $q=u$ there. On the waist take $q=v'$ at the first radial endpoint together with $x$ there. Scale the area by $8s^2$ and all lengths by $4s$, using the three reflections and full parameter widths.

For each row integrate the seven entries
$$
        d=|q|,\qquad t_i=q_i^2/d\ \text{(curve)}
                 \quad\text{or}\quad t_i=d-q_i^2/d\ \text{(area)},
                 \qquad x_i^2 t_i .
$$
All area terms on the polar span have the same extra linear weight $1-v$. The error proof for $d$ in the area calculation extends as follows. Freeze any admissible polynomial coefficients. With $w=|q(0)|$ at the center of the normalized interval or square, require on the complex radius-two polydisk $\|q-q(0)\|<.4w$ by the sums of absolute nonconstant coefficients weighted by $2^{i+j}$, using the cross-product bound of the area proof when needed. Subdivide if needed. Then $|q\cdot q-w^2|<.96w^2$, so the analytic branch has $|d|<2w$ and $|1/d|<5/w$. This gives $|t_i|<12w$ and $|x_i^2 t_i|<12R_i^2w$ for $R_i$ the corresponding full sum for $x_i$, including the constant. Multiply each bound by
$$
          \frac{8(7/2)^{-24}}{1-2/7}
$$
for the normalized order-12 Gauss error by the same ellipse estimate. This upper bound works also in the single active variable for a curve. Include a multiplier of twice the maximum real linear weight for divided polar cells, one otherwise.

To account for point-dependent Taylor remainders, use twice the sum of the interval radii in a component to enclose its departure from the frozen polynomial on the real cell. Denote the resulting position bounds by $e_i$ and the Euclidean error bound on $q$ by $E$, using bilinearity for area vectors. Real $d$ is 1-Lipschitz and each $t_i$ is 3-Lipschitz. In fact the gradient of $q_i^2/|q|$ has squared norm $4z-3z^2$ for $z=q_i^2/|q|^2$, and the continuous extension by zero at zero suffices. Also $0\le t_i\le1.4w$ for the frozen data. Thus add $E,3E,3R_i^2 E+3R_i e_i w$ respectively, with the same linear weight bound. This proves the enclosures with no assumption of one constant remainder across the cell.

Divide the last six integrals by the first in each row. For the resulting matrix $J$ compute $P=J^T(JJ^T)^{-1}$ and $d_\alpha=I_\alpha(18)/I_\alpha(i)-1$ from the true masses. The calculation uses 184-bit balls, encloses the inverse in each case, and gives the following upper bounds rounded outward. The rows on the other half are permuted.

|Label|$\|P\|_\infty$|$10^6\|Pd\|_\infty$|
|---:|---:|---:|
|0|21.101|21.839|
|2|23.602|16.489|
|4|24.978|2.707|
|6|25.684|21.875|
|9|25.760|34.319|
|11|31.162|15.017|
|14|35.173|23.601|
|16|37.757|30.571|
|18|38.597|0 exactly|

At the middle the true target discrepancy vanishes by definition. The large cost here despite the very small area residual is why the next physical solve treats all three lengths as active conditions.