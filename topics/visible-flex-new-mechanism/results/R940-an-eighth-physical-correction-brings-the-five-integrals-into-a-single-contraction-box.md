# An eighth physical correction brings the five integrals into a single contraction box

**Proved.** For seventeen $C^2$ sphere immersions in the eighth field below, the largest relative discrepancy of true integrated mean curvature to the middle in the convention $M(18)/M(j)-1$ has absolute value between **.109869 and .109871 ppm**. The first four relative discrepancies are below $.029258$ ppm. The maximum first linear correction to the **same five values at once** is below $4.14515$ ppm in the six ambient coefficients. This replaces the [seventh-level](./R940-five-true-rows-and-independent-exact-changes-on-every-seventh-level-sphere.md) maximum fifth discrepancy of $5.825043$ to $5.825045$ ppm and linear step above $188$ ppm.

Here is the geometric implication proved below. If the original embeddings have reach at least $.29876$, the five corrections to the middle are simultaneously possible and keep reach above $.2987424$. With original Gram bound 77 ppm relative to the middle and initial diameter below $2.98708$ this gives below $113.004$ ppm and initial diameter below $2.987134$. **The three geometric premises are separate checks** on this eighth field. The integral computation itself requires no such premises. No continuous path between the seventeen positions is inferred.

## Data and enclosures

Use [the integral script on this input](https://github.com/Rogerhu12/math-research-public/blob/7cf591d10b38eb2752e275c722e8c4833116aea5/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/7cf591d10b38eb2752e275c722e8c4833116aea5/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49077941952, archive 16668640882 SHA-256 ca0e6a1d850c16e462c3b8bdc9df5f285b9399f2c9d47e5df76e3688e8c39bf7, sections.json SHA-256 499f31b676ed41f8b33a5f7a7e699583830862726804f26d1510b6508d167088, quadrature.json SHA-256 eb151ae67972ec6397b967f5f0b44db8d638333ffd534f54013eee7aefb88049. Use the same pivot-3.npz as before and local-0.npz SHA-256 94da10bfc5a8c9b7aebebd4cee3f312a05cb8a58645863a4219aa7ed31cba6b8. Take all eight Cartesian fields, with angular counts $24,40,80,120,40,60,60,60$. The script is unchanged from the seventh-level proof. The added cubic has the same reflected jets and second-order vanishing conditions at the pole. The 240 angular panels accommodate all fields. Use the same 256-bit arithmetic, angular Taylor order 21 and 16-point Gauss rules with subdivision on all common refined spans. In particular the complex disk test, real coefficient variation and removable polar factors in the seventh-level proof apply unchanged. The nonvanishing real cross products, regularized at the pole, give immersions. Use the orientation in that test for $M$. The coefficient test on every radial span and angular panel gives $|X_i|/s<1.8$. The same pivot fixes $s>.93233$.

Write $I=(A,L_x,L_y,L_w,M)$, $d_j=I(18)/I(j)-1$ rowwise, $P=J^T(JJ^T)^{-1}$ for the normalized five-by-six variation matrix $J$ in the cited proof. The four independent panel classes covered the whole quadrant. The following table gives enclosures for the fifth discrepancy and upper bounds for the infinity norms of $P$ and $10^6P d_j$. All inversions were in balls. The eight remaining positions are given by exchange of the first two axes and meridians.

| label | fifth discrepancy in ppm | inverse | maximum coefficient in ppm |
|---|---|---|---|
| 0 | $[.1098695,.1098705]$ | 63.636 | 4.14515 |
| 2 | $[.054932,.054934]$ | 70.657 | 2.03166 |
| 4 | $[.07918,.08082]$ | 94.925 | 3.81778 |
| 6 | $[-.032299,-.032297]$ | 83.810 | 1.00793 |
| 9 | $[.051445,.051447]$ | 88.255 | 1.72408 |
| 11 | $[.031115,.031125]$ | 92.974 | .98436 |
| 14 | $[.021706,.021708]$ | 93.451 | .72642 |
| 16 | $[-.003742,-.003740]$ | 91.148 | .11328 |
| 18 | $0$ | 87.159 | 0 |

For example $M(0)\in[18.00376977614\pm 2.43\cdot10^{-12}]$ and $M(18)\in[18.00377175422\pm2.15\cdot10^{-12}]$. All values exceed 18 and all original areas are below 23.071. The componentwise first four maxima in ppm are below $.001501,.029258,.029258,.017960$, including exchange.

## Exact correction with the stated geometric premises

Apply the [five-row variation and contraction](./R940-the-mixed-second-variation-of-integrated-mean-curvature-and-the-fifth-ambient-row.md) with
$$
   \eta=1.005\cdot10^{-9},\quad
   p=4.14515\cdot10^{-6}+94.925\eta,\quad \delta=.000018 .
$$
Use the actual linear step for the prescribed change and the inverse norm only for the remaining box. Thus the coefficient bound on that box is $p$, derivative change below $(1+1.8^2)p<\delta$ and second derivative norm at most $3.6p/.93233$. With the assumed original reach,
$$
 R_*\ge\frac{(1-\delta)^2}{(1+\delta)/.29876+3.6p/.93233}>.2987424,
 \qquad Q<4.30,\qquad 3.1\delta^2<\eta,
 \qquad 6.3\,(4.24)(94.925)\delta<.046 .
$$
Hence the same fixed point solves the five prescribed equations at each position, with zero correction at the middle. The derivative bound multiplies the diameter by at most $1+\delta$ and gives Gram upper distortion at most $(1+.000077)(1+\delta)^2-1$ with the claimed lower estimate by the reverse factors. This gives all the conditional numerical bounds stated above. In particular the size of the common fifth correction no longer requires a different middle at each position.