# R1598. An unrestricted terminal saddle placement fails on a fixed full S4 initial metric

**Status: proved within the stated scope.**

Use the middle of R1591's three frozen reciprocal-annulus initial control sets, with $n=16$ radial control rows, seven angular Fourier pairs and the stored angular mixing parameter $.64$. Keep the original R1591 hard annulus and saddle material trajectories at $h_0=3/16$ and $h_1=7/8$. Once this initial cap metric is fixed, **no rigid placement of the entire terminal saddle**, including arbitrary translation and either orthogonal orientation, can extend it to a common metric while retaining the hard endpoint labels. The result holds for the three Gram entry tolerances of one part per million in a reference-orthonormal basis. It uses neither a curvature restriction nor a particular terminal shape or parametrization of the connecting annulus.

Four explicit paths on the actual initial material annulus suffice. The conclusion applies to this fixed initial free-annulus metric and the indicated terminal hard and saddle shapes. R1595 gives a different free-annulus completion of these same prescribed pieces. The possible common metric on that completion remains open.

## The four actual material paths

Give the annulus its original R1591 coordinates $s\in[0,1]$ and $q\in\mathbb R/2\pi\mathbb Z$, beginning on the saddle and ending on the hard rim. Use angular denominator $Q=80$. For the indicated indices let $q_d=2\pi i/Q$, and let $k$ be the representative of $j-i$ in $[-Q/2,Q/2)$. The path is
$$
 (s,q(s)),\qquad q(s)=q_d+2\pi k s/Q+b\sin(\pi s).
$$
The displayed bows are the exact binary coefficients of the original finite path specification. Their interval integration encloses the corresponding literal binary reals. The table gives true continuous length upper bounds.

| Saddle $i$ | Hard $j$ | $b$ | Integer weight | Initial path length |
|---:|---:|---:|---:|---:|
| 14 | 29 | $.2$ | 17450479 | $<.817388$ |
| 54 | 69 | $.2$ | 17450455 | $<.891472$ |
| 5 | 73 | $-.2$ | 32549539 | $<.650728$ |
| 45 | 33 | $-.2$ | 32549526 | $<.620090$ |

Normalize the four integer weights by their sum. Let $X_i$ denote the actual terminal saddle position of the first label in each row in the nominal aligned frame, and $Y_i$ the terminal hard position of the second label. For any $T\in O(3)$ and $a\in\mathbb R^3$, a common metric implies
$$
 |T X_i+a-Y_i|\le L_i
$$
for every true initial path length $L_i$. The moving free region can deform arbitrarily between these prescribed endpoint labels.

## Minimizing over all positions and orientations

Write bars for weighted means and set
$$
 V=\sum_i w_i(|X_i-\bar X|^2+|Y_i-\bar Y|^2),\qquad
 C=\sum_i w_i(X_i-\bar X)(Y_i-\bar Y)^T .
$$
For each $T$ the minimizing translation is $\bar Y-T\bar X$. Expanding after centering and applying the singular value decomposition gives the minimum weighted sum of squared chords over the whole Euclidean group,
$$
 \min_{T,a}\sum_i w_i|T X_i+a-Y_i|^2=V-2\|C\|_* .
$$
Here the nuclear norm sums all three singular values. The interval computation gives $V>.81584019$ and $\|C\|_*<.11784036$. To certify the second inequality without any eigenvector regularity assumption, choose a dyadic positive-definite matrix $H$ near the numerical square root of $CC^T$. For any representative of the interval entries,
$$
 \|C\|_*\le\tfrac12\operatorname{tr}(H+C^T H^{-1}C).
$$
This follows by applying the squared Frobenius norm to $H^{1/2}U-H^{-1/2}C$ and maximizing the trace pairing over orthogonal $U$. The three leading principal minors verify positive definiteness. The adjugate and the interval determinant give an enclosure of the right-hand side.

At each point and time errors at most $10^{-6}$ in three Gram entries in an orthonormal reference basis give operator error at most $2\times10^{-6}$. Initial and terminal path lengths of the same material curve could therefore differ by the factor $\sqrt{(1+2\times10^{-6})/(1-2\times10^{-6})}<1.000002001$. With the unrounded four interval length upper bounds, the computation returns
$$
 V-2\|C\|_*-(1.000002001)^2\sum_i w_iL_i^2>.06189819 .
$$
At least one transported path would have endpoint separation greater than its allowed length in every single terminal placement. The argument is invariant under an independent overall rigid registration of the hard piece.

## Verifying the continuous initial chart

The input is R1591's one continuous two-rim position with the original finite coefficient net. The physical hard data are the R1524 Frenet root and the R1534 axis alignment. With the true upper hard position $H(q)$ and saddle position $D(q)$ put $w_1=H/|H|$, $w_0=D/|D|$ and $d=\arccos(w_0\cdot w_1)$. The angular surface direction on each meridian is
$$
 w(s,q)=\frac{\sin((1-s)d)w_0+\sin(sd)w_1}{\sin d}.
$$
The saddle material clock is the fixed initial mixture of the elliptically scaled hard azimuth and the uniformly advancing angle from the same starting phase. R1534's strict initial azimuth monotonicity and half-turn symmetry lift the scaled phase unambiguously. The implementation subtracts the phase of the nearest multiple of $\pi$, computes the relative angle there, and adds its known half-turn increment. All four paths use that same material clock at both times.

At either edge choose the actual consistent surface normal $N$ and second form $II$. The reciprocal radial height $U$ and its first two transverse jets there obey
$$
 U=1/|X|,\quad U_s=\frac{N\cdot w_s}{N\cdot X},\quad
 X_s=(w_s-U_sX)/U,\quad
 U_{ss}=\frac{N\cdot w_{ss}-U\,II(X_s,X_s)}{N\cdot X}.
$$
For the hard strip the world ruling direction and the normalized fixed-ruling angular direction have second-form entries $0,-\tau/(1+s_b^2\tau^2),\kappa/(1+s_b^2\tau^2)^{1/2}-s_b\tau'/(1+s_b^2\tau^2)^{3/2}$, where $s_b=\ell(q)+.08$ is its true upper ruling coordinate. These entries use the inward Frenet normal. In the initial upward saddle graph the numerator of $II(V,V)$ is $.34V_x^2-[.4^2/(.4^2-y^2)^{3/2}]V_y^2$ in unrotated horizontal components, divided by the graph gradient factor. Each edge formula uses its own consistent normal and second form.

The degree-five open B-spline has knot spacing $1/(n-5)$. At the first edge its three control values are $U$, $U+U_s/[5(n-5)]$, and $U+3U_s/[5(n-5)]+U_{ss}/[10(n-5)^2]$. At the other edge the first derivative terms change sign. Each interior control value is the original linear interpolation of the two height values plus its frozen Fourier row. These are exactly the initial edge equations and the inner coefficient rows of R1591. Use the same positive $C^2$ reciprocal-height floor as its scalar development, with the two original binary parameters $.972$ and $.012$. The true spatial map is $w/U$ with this floor applied.

The directed producer differentiates the single combined path, including its angular bow, the true edge frames, both reciprocal two-jets, the de Boor recursion and the positive floor. For the clipped floor any interval crossing an endpoint includes the neighboring formula and derivative. Since $w$ has unit length,
$$
 \left|\frac{d}{ds}\frac{w}{U}\right|^2
 =\frac{|w'|^2}{U^2}+\frac{|U'|^2}{U^4}.
$$
The integration starts with the full knot intervals and bisects them. Every accepted term is its entire closed interval's speed upper bound times its exact rational width, including any leaf at the fixed depth limit. Each of the four paths finishes with respectively 35795, 39725, 34181 and 28722 accepted cells. A high-speed-width leaf weakens a bound and remains counted.

The two exact endpoint parameters use 32768 validated midpoint steps per quarter, the R1524 root residual slope bound, and 4096 enclosed quarter nodes for the path boxes. At arbitrary angles the nearest node is extended using the Frenet system on the whole angular interval between it and the requested point. For instance $P'=T$, $T'=\kappa H$, $H'=-\kappa T+\tau B$, $B'=-\tau H$. A coordinate variation allowance $7|\Delta q|$ encloses the frame before applying the integral of these equations once. It follows from $|\kappa|<5$, $|\tau|<2.6$ for these parameters. The improper quarter reverses the Frenet binormal. The centered point, tangent and principal normal transform by the quarter matrix itself. At the terminal saddle, the short horizontal primitive uses its circular inverse-sine formula, and the long primitive uses monotone lower and upper sums for $\sqrt{1-\sin^2\theta/16}$ on the actual interval. All square roots, lengths, denominator signs, initial variances and the final lower bound are checked with outward intervals.

The numerical full-placement search that selected the labels and weights is archived with R1595. The companion note gives the original data needed to reproduce the directed budgets for all three control sets.