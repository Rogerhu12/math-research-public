# Five independent integral rows on the whole seventh level and an explicit box for exact changes

**Proved.** For the [seventeen actual seventh-level positions](./R940-seventeen-whole-thick-positions-with-four-exact-integrals-and-both-displacements.md) write $I=(A,L_x,L_y,L_w,M)$ for area, the two meridian lengths, waist length and integrated mean curvature with $H=\operatorname{tr}(dN)/2$. The largest absolute value of $M(18)/M(j)-1$ in ppm is strictly between **5.825043 and 5.825045**, attained at 6 and its exchange. The fifth row has full rank together with the four intrinsic rows at all positions, for just the six ambient columns used below.

At every label one can independently prescribe **all five** values within $.05$ ppm relatively of their respective original values and attain them exactly by a $C^2$ embedding. These positions retain reach greater than $.1 D_0$, Gram error below $115.004$ ppm relative to the original physical middle, and both required displacements at label 36, with an optional small adjustment preserving the five values. In particular one may take the area and three lengths exactly common and still have the whole interval of choices of $M$ on each position. These are centered at different values of $M$. The intervals do not all overlap, so a smaller mismatch in the physical fields or another correction is still needed for a common fifth value by this estimate. There is no interpolation in time here.

## Computing the fifth row

Use [the five-row integrator](https://github.com/Rogerhu12/math-research-public/blob/6e817b3c85cb673ebce2942f7099b4a10de4f665/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/6e817b3c85cb673ebce2942f7099b4a10de4f665/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49075593525, archive 16664370849 SHA-256 344b2c806a296a70aa83a47441964c526b210f8ee725542fa1a0a8af2c6f0f76, sections.json SHA-256 09620db53e83d579882268883c928b8f7dc785a5075bad3e9914bcd0b03d6ad7, quadrature.json SHA-256 4463091b80fb053f2bccbdb846fa4d2a3d9c454bf2a8d8cf3b11527522cb17b9. Use the same two input archives and controls as in the [four-row seventh-level proof](./R940-the-seventh-physical-field-reduces-all-three-true-mirror-errors-below-0-02921-ppm.md). The 240 panels per quadrant accommodate all seven angular partitions. Use 256-bit balls, angular order 21, Gauss order 16. All four residue classes contribute. The radial Bernstein coefficients of every coordinate over every angular panel have absolute value below 1.8 in units of the common scale $s$. Thus this bound holds on the complete maps.

In these units let $X$ be the position, $U,V$ the radial and angular derivatives, $p,b,d$ the three second derivatives in that order. On the final polar span write $r=1-v$ for the remaining radial parameter. There divide $V$ by $r$, use $(rX_{v\phi}+X_\phi)/r^2$ for $b$, and $(X_{\phi\phi}-rX_v)/r^2$ for $d$. These changes to the second derivatives are tangent terms and frame rescalings, with the area factor $r$ restored in quadrature. The polar two-jet gives the polynomial divisibilities as in the geometric verification. With $q=V\times U$ outward, $a=U^2,t=U\cdot V,c=V^2$, $P=q\cdot p,B=q\cdot b,D=q\cdot d$, the extra seven entries integrated before restoration of $r$ are
$$
 -\frac{cP-2tB+aD}{2q^2},\qquad
 Kq_i X_i,\qquad Kq_i X_i^3/3,\qquad
 K=\frac{PD-B^2}{(q^2)^2}.
$$
Indeed the first is $H$ times area density. The other six are the first variations in the coordinate fields $X_i e_i,X_i^3 e_i/3$ by the [closed-surface variation](./R940-the-mixed-second-variation-of-integrated-mean-curvature-and-the-fifth-ambient-row.md). All seven acquire the same factor $8s$ from scale and mirrors.

Here are details of the error estimates in addition to the first four rows. On a subcell use normalized variables in $[-1,1]$. Select fixed real coefficients in each Taylor ball for each power of each field. Summing the absolute values of nonconstant coefficients weighted by $2^{i+j}$ bounds variation on the complex bidisk of radius two. The acceptance test on each leaf implies that $q$ varies from its central value by at most $2w_0/5$, where $w_0$ is the Euclidean norm at the center. In the script the central values themselves range over balls. Thus $|q|\le 7w_0/5$ in Hermitian norm, and
$$
 |q\cdot q|\ge(1-4/5-4/25)w_0^2=w_0^2/25
$$
for the bilinear dot product. On the real cell the lower bound improves to $9w_0^2/25$. These estimates also apply to pointwise coefficient selections enclosing the actual Taylor remainders on the real cell.

For each derivative or position component use the sum of the coefficient diameters to bound the real-cell change to such a selection. This gives vector bounds in Euclidean norm after combining three components. In particular if $e_U,e_V$ are the change bounds and $n_U,n_V$ the absolute bounds, then $e_q=e_U n_V+n_U e_V$ is valid. The reciprocal of $q\cdot q$ has analytic bound $25/w_0^2$ and change bound $2(7w_0/5)e_q/(9w_0^2/25)^2$. Propagate pairs of absolute and change bounds for each product or dot product by
$$
                    (a,e)(b,f)\longmapsto (ab,eb+af).
$$
Add bounds for sums or differences. This is geometric_error in the script. The analytic bound is multiplied by $8\rho^{-32}/(1-1/\rho)$ for $\rho=7/2$ plus a separate addition of the real change bound. Indeed the Bernstein ellipse has semimajor axis below two. In either variable the Chebyshev coefficients are bounded by twice the analytic bound times $\rho^{-k}$ by the Laurent integral on $|z|=\rho$. Truncate at degree 31, apply positivity and unit mass of the normalized Gauss rule, and telescope in the two variables. On the last span one also multiplies both bounds by twice the largest real remaining radius on the cell, bounding its linear continuation on the ellipse. Quadrature ball values already contain the values for the fixed selection. Thus one addition of the real-cell integral change suffices. The Gauss nodes are bracketed by the Legendre recurrence, with 16 disjoint sign changes, and the normalized weights are $1/((1-x^2)P_{16}'(x)^2)$.

## Bounds and application

The table shows enclosing intervals for the relative fifth-row difference in ppm and upper bounds on the maximum absolute row sum of $P_5=J^T(JJ^T)^{-1}$ and on $10^6\|P_5 d\|_\infty$, where $J$ is the five-row derivative divided rowwise by the original integrals and $d=I(18)/I(j)-1$ componentwise. All nine Gram inverses exist by the ball operations. The other eight positions exchange the two meridian rows and coordinate columns. The absolute values of $M$ exceed 18 at all labels. For example $M(6)\in[18.00369467794\pm2.46\cdot10^{-12}]$ and $M(18)\in[18.00379955025\pm1.64\cdot10^{-12}]$.

| label | fifth difference | inverse | first full step |
| --- | --- | --- | --- |
| 0 | $[-.376573,-.376570]$ | 63.634 | 13.917 |
| 2 | $[2.419458,2.419460]$ | 70.660 | 86.527 |
| 4 | $[1.304,1.316]$ | 91.256 | 57.265 |
| 6 | $[5.8250437,5.8250443]$ | 83.816 | 188.656 |
| 9 | $[4.996757,4.996759]$ | 88.261 | 152.302 |
| 11 | $[.259546,.259554]$ | 92.976 | 8.369 |
| 14 | $[1.070557,1.070559]$ | 93.450 | 35.399 |
| 16 | $[1.521959,1.521961]$ | 91.148 | 50.182 |
| 18 | $0$ | 87.156 | 0 |

For independent relative prescriptions of norm at most $5\cdot10^{-8}$, take $C=93.45$, $m=1.8$, $\delta=.0000205$, $\eta=1.31\cdot10^{-9}$, $p=C(5\cdot10^{-8}+\eta)$. On the fixed-point box the absolute coefficient bound $p$ gives derivative change at most $(1+m^2)p<\delta$ and second derivative norm at most $2mp/s$. Thus, with $s>.93233$, $A<23.071$ and original reach at least $.298743$, the fifth-row test in the linked variation proof has
$$
 R_*\ge\frac{(1-\delta)^2}{(1+\delta)/.298743+2mp/.93233}>.2987229,
 \quad Q<4.30,\quad
 3.1\delta^2<\eta,\quad 6.3(1+m^2)C\delta<.052.
$$
This proves exact attainability. The common targets of the first four rows fit by the preceding four-row result. The Gram cost is at most $(1+74\cdot10^{-6})(1+\delta)^2-1$. The initial diameter is below $2.98716(1+\delta)$, which is below $10R_*$. The intercepts from the seventh-level verification and the ambient slope change at each of the two endpoint labels give
$$
 \delta_{\rm mat}/D_0>
 \frac{.8962098875-1.775\delta}{2.98716(1+\delta)}>.3000023
$$
by the same pair of material antipodes. The endpoint with exchanged axes is still nonround by these intercepts. If needed, apply the [off-mirror independent volume change](./R940-independent-volume-area-mean-curvature-and-mirror-lengths-on-every-nonround-sphere.md) there with area and $M$ fixed, giving unequal volume to the initial body. Use a sufficiently small change to preserve all strict bounds. The two images then have positive unmarked distance even after rigid alignment by compactness of the rotations and boundedness of the relevant translations.
