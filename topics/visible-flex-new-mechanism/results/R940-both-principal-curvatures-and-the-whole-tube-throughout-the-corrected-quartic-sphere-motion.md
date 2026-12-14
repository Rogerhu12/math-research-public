# Both principal curvatures and the whole tube throughout the corrected quartic sphere motion

**Proved by interval arithmetic.** For all times of the [continuous corrected family](./R940-the-five-compact-correction-files-retain-full-embedding-both-displacements-and-cylindrical-support.md), on the entire closed material sphere, the actual principal curvatures satisfy
$$
  .298\,|\kappa_j|<1 \quad (j=1,2).
$$
Together with the [cylindrical support bound](./R940-only-the-principal-curvature-test-remains-for-the-tube-of-the-sixteen-embedded-quartics.md) this proves
$$
   \operatorname{reach}(X_t)\ge .298>.0997723D_0,\qquad D_0<2.9868
$$
throughout the sixteen pieces, including all their junctions. Indeed the same five correction files change each regularized first-order quantity by less than $.001501$, within the $.003$ window for support. The initial position and both polar heights on every pose are unchanged by these files. Thus the hypotheses of the [full normal tube criterion](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) hold.

The initial position is $s=8$ on the unexchanged half. Throughout $7+1023/1024\le s<8$ on the exchanged half the true marked and image distances simultaneously satisfy
$$
 \delta_{\rm mat}>.89640645>.30012268D_0,\qquad \delta_{\rm E}>0 .
$$
The [intercepts and diameter](./R940-the-true-initial-diameter-and-the-third-axis-on-all-sixteen-physical-quartic-pieces.md) and the [registered distance argument](./R940-registered-image-distance-through-corners-of-the-physical-time-chain.md) apply by the corrected embedding result. The calculation here does not prove a one-ppm common metric or convergence to an isometry.

## Interval test for both signs

Write $X$ for the physical position and $\rho=1-v$. Away from the last radial cell fix $\rho_0$ at the midpoint value of $\rho$ on the cell. Form the two columns and the three second derivative vectors
$$
 J=\left(\frac{X_v}{L},\frac{X_\theta}{C\rho_0}\right),\qquad
 H=\left(\frac{X_{vv}}{L^2},\frac{X_{v\theta}+X_\theta/\rho_0}{LC\rho_0},
                 \frac{X_{\theta\theta}-\rho X_v}{C^2\rho_0^2}\right).
$$
The added terms are tangential. On the last span take $\rho_0=\rho$ instead, using exact division before forming the controls. For $X=\sum_i P_i(\theta)y^i$ with $\rho=h_v y$, the three angular expressions after division and before the $L,C$ scaling have coefficients
$$
 \frac{P_{i+1,\theta}}{h_v},\qquad
 -\frac{(i+1)P_{i+2,\theta}}{h_v^2},\qquad
 \frac{P_{i+2,\theta\theta}+(i+2)P_{i+2}}{h_v^2}.
$$
Here $P_0$ is constant in angle, and $P_1$ is a scalar times $(\cos\theta,\sin\theta,0)$ by the true polar differential. This justifies omitting the canceled lower terms even when interval arithmetic alone would leave some width. The regularized limits give the test at the poles as well.

With $N$ the unit normal of the two columns, the inequalities are
$$
  J^TJ\ \pm\ R\,(N\cdot H)\succ0,\qquad R=.298,
$$
where three entries represent a symmetric matrix. The direct interval test multiplies by the length of the column cross product and checks both signs. The alternative affine bound is as follows.

Take a point matrix $J_0$ from the hull midpoints, and let $\sigma^2$ be a positive lower bound for $\lambda_{\min}(J_0^T J_0)$ by the smaller diagonal minus the absolute off-diagonal. Require a bound $\delta\ge\|J-J_0\|_F/\sigma$ with $\delta<1$. Along the segment from $J_0$ to $J$ the projection onto the reference tangent plane stays nonsingular. Hence the normal angle is acute, and its sine is at most $\delta$ since $J^TN=0$. For the corresponding reference normal $N_0$ this gives
$$
  \|N-N_0\|\le\sqrt2\,\delta,\qquad 1-N\cdot N_0\le\delta^2 .
$$
For each vector $H_i$ take point coefficients $w_i$ and $\alpha_i$ from the midpoint tangential least squares fit and normal component. Write $H_i-Jw_i=\alpha_iN_0+r_i$. Thus
$$
 |N\cdot H_i - N_0\cdot(H_i-Jw_i)|
 \le\sqrt2\,\delta\,\|r_i\|+\delta^2|\alpha_i|.
$$
Bound this right-hand side from the hull of the whole box. Use the simultaneous lower support $J_0^TJ+J^TJ_0-J_0^TJ_0\preceq J^TJ$. The resulting two matrix tests are affine in all first and second derivative entries with the displayed interval errors. Positivity at all $5\cdot8\cdot4$ joint controls therefore suffices. If necessary the kernel subdivides by de Casteljau along one axis and checks both children. A subdivision decision cannot cause acceptance by itself.

## Recovering the positions on the combined cells

Use the exact data of the [corrected motion](./R940-the-five-compact-correction-files-retain-full-embedding-both-displacements-and-cylindrical-support.md) with all five sparse correction files. The archive and inner-file digests are pinned by the workflow and script linked below. The constants are $L=2.285732426255858$ and $C=1.0477$. Use the decimal radial knots of each original spline layer, those of the later Cartesian fields, the rational mesh of 768 equal radial spans, and the two actual transition knots $.58,.91$. The union has 967 spans. The union of the angular knots, expressed as rational fractions of a quadrant, has 1080 spans. Both include the real knots of every layer. The time sectors on one side, in order, have endpoint identifiers
$$
 18,16,14,11,9,6,4,2,0.
$$
Each of the eight quartics uses the following coefficients. Denote the two original endpoints by $X,Z$. Use $Y$ for the archived combination of the seventeen original positions plus its two Cartesian midpoint increments. Take the five values
$$
 X+E_0,\quad (3X+6Y-Z)/8+D_1,\quad Y+D_2,\quad
 (3Z+6Y-X)/8+D_3,\quad Z+E_1 .
$$
Here $E_i$ are the endpoint corrections. The $D_i$ contain the stored quarter corrections at the outer two interior nodes, the subsequent Cartesian increments at all three interior nodes and finally all compact fields assigned to that piece. The three corner rules and all mirror parities are those of the corrected motion. The five values are converted to Bernstein form by inverting evaluation at $0,1/4,1/2,3/4,1$. The code does this on 23 weights, the first 17 for the original fields and the last six for the two endpoint increments, the single combined midpoint increment inside $Y$ and the three $D_i$. All data are in physical units. The half on the other side follows by horizontal exchange and angular reflection. The center with no endpoint correction is invariant under this exchange.

The local radial variable $y$ lies in $[0,1]$, with $v=v_0+h_v y$ except on the last span, where $v=1-h_v y$. The angular variable $x$ is centered on the containing one of 480 equal sectors of a quadrant and scaled by $h_\theta=\pi/(4\cdot480)$, so the actual angular span is a subinterval of $[-1,1]$. Restricted cubic B-splines are evaluated as power polynomials by the exact Cox–de Boor recurrence. Their coefficient multiplication separates the radial and angular axes. The initial quintic radial pieces are first evaluated on the original knots in Bernstein form, then restricted directly to the power basis in $y$. For a vertical correction with coefficients $a,b,c$ (taking $c=0$ when missing), put $\rho=1-v$ and use
$$
 s(v)\left(a+\tfrac12 L^2\rho^2(b+c\cos(2\theta))\right).
$$
The function $s$ equals zero up to $.58$, equals one from $.91$ on, and uses $10u^3-15u^4+6u^5$ in between for $u=(v-.58)/.33$. The highest radial degree is thus seven.

For the initial angular functions use the [interval Taylor evaluator](https://github.com/Rogerhu12/math-research-public/blob/5e520b72d99c135b98a11bd85e537f3fa5f49e06/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) of order twelve. Its last Taylor coefficient encloses the scaled derivative on the entire sector, also for the integrated waist coordinates, which use the derivative of order eleven of their tangents. For any such expansion with coefficients $b_\ell$ retain orders $0$ through $3$ and enclose the remaining terms by radius
$$
 B=\sum_{\ell\ge4} \ell(\ell-1)|b_\ell|/12 .
$$
For each of the first two angular derivatives with respect to $x$, use $4B,12B$. This follows by applying Taylor's formula separately to each derivative with the corresponding last derivative bound. For the added cosine the same rule uses $B=(2h_\theta)^4/24$. The tail slot has zero center and this radius, so multiplication by a signed weight uses its absolute value in the radius. For the retained cubic and both derivatives, conversion on the true angular subinterval $[a_0,a_1]$ uses values at both ends and their first derivatives times $(a_1-a_0)/3$. The corresponding tail is included in all four controls. Thus at each angle the actual remainder can be represented by the same error at all angular indices. The enclosing control arrays remain valid after subdivision even though the selected errors can depend on the evaluation point.

The checks below therefore use arrays of four angular controls, eight radial controls and five time controls. Radial power coefficients convert via the weights $\binom{i}{l}/\binom{7}{l}$ for $0\le l\le i\le7$. No difference across a numerically short cell is used to differentiate two sampled positions.

## Arithmetic

Arb runs at 184 bits and each midpoint-radius conversion checks strict enclosure there. The original binary64 data stand for exact dyadic rationals. Signed extraction of spline controls uses at most one nonzero of magnitude one per row. Compact products have errors covered by the pad below. The special corner combinations use absolute allowance $10^{-15}$, which suffices by the [stored bounds](./R940-the-five-compact-correction-files-retain-full-embedding-both-displacements-and-cylindrical-support.md) $|x|<20$, $|h|<.001$ and the stated fixed coefficients of magnitude at most one half. In this paragraph $x,h$ are sparse archive entries.

The binary64 array operations use a guard $(|u|+10^{-240})\,2\cdot10^{-12}$. For signed addition the scales of both inputs are included. For a matrix product with input centers $A,B$ and radii $a,b$, the unrounded radius estimate is $|A|b+a(|B|+b)$. A guard on $|A||B|$ covers cancellation in the center product. Each inner dimension is at most 2000 with at most four nonzero entries per row in the sparse products. Even 4000 elementary roundings give a relative error bound below $4.5\cdot10^{-13}$ times the absolute product sum. The final radius guard covers rounding in the nonnegative propagation and summations. All guard floors dominate gradual underflow. The C++ kernel uses endpoint intervals and expands by $2^{-49}$ times the larger absolute resulting endpoint plus $2^{-1000}$ after each binary operation. Floating contraction and fast math are disabled. The kernel checks that loaded values and radii are finite, and all accepted inequalities use interval bounds. The choices of subdivisions need no accuracy assumption.

## The second angular enclosure and the three passes

The first pass uses the cubic enclosure above. The second and third use a different cubic for each angular derivative. Let
$$
       D=\sum_{\ell\ge6}\ell(\ell-1)|b_\ell|/30.
$$
For the additional cosine this is bounded by $(2h_\theta)^6/720$ by the direct Taylor remainder. Keep the cubic beginning at $b_0$ for position, that beginning at $b_1$ for its first derivative, and that beginning at $2b_2$ for its second derivative. Thus the latter two retain the terms $4b_4 x^3$ and $20b_5 x^3$, respectively. The three error radii, before the angular scale factors, are
$$
           D+|b_4|+|b_5|,\qquad 6D+5|b_5|,\qquad 30D.
$$
The bound for each derivative follows directly from its own Taylor expansion. The resulting arrays have the same $5\cdot8\cdot4$ controls as before.

Each scan writes a ledger of whole cells indexed by time piece, angular span and radial span. A cell enters the next scan if the previous scan did not finish its entire proof. The next scan reconstructs the same physical positions, not the previous subinterval controls. Each input ledger is checked against its SHA-256. Scans 2 and 3 check that the number of distinct requested triples agrees with the number left over in scans 1 and 2. Groups are six adjacent angular intervals, starting at a multiple of six. The output list is checked for exact group coverage.

| Scan | Requested cells | Unresolved | Accepted leaves visited | Maximum angle, radius, time depths |
|---|---:|---:|---:|---|
| 1 | 8354880 | 14679 | 18565039 | 13, 14, 17 |
| 2 | 14679 | 16 | 497605 | 11, 14, 14 |
| 3 | 16 | 0 | 723 | 5, 9, 10 |

In scans 1 and 2 the leaf counts include partial attempts inside unresolved cells. Scan 3 reports the final trial of each group and piece, with the successful radius in its RADIUS line. The first two scans use $.298699$. For the last 16 cells scan 3 tests a descending list of radii, stopping on the first certified radius for each pair of group and piece. Here are all eight successes, with zero as the first index on every axis.

| Piece | Angular index | Two radial indices | Certified radius |
|---:|---:|---|---:|
| 3 | 74 | 27, 28 | .2980 |
| 7 | 416 | 163, 164 | .29862 |
| 7 | 83 | 230, 231 | .2980 |
| 7 | 8 | 13, 14 | .298694 |
| 6 | 416 | 163, 164 | .29862 |
| 7 | 663 | 183, 184 | .2980 |
| 2 | 1030 | 32, 33 | .2980 |
| 6 | 663 | 183, 184 | .2980 |

Taking the minimum gives $.298$ everywhere. The unsuccessful attempts to use a larger radius on the last cells are inconclusive at those radii.

- [Scan 1, run 49259435670](https://github.com/Rogerhu12/math-research-public/actions/runs/49259435670), [source](https://github.com/Rogerhu12/math-research-public/blob/688c0082437e70bc10af087f0ee81a87a7c542c2/topics/visible-flex-new-mechanism/scripts/r940_all_eight_corrected_quartics_on_every_spatial_knot_and_both_principal_curvatures.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/688c0082437e70bc10af087f0ee81a87a7c542c2/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), archive 16739652071 SHA-256 2451084b0accb08213b5b07aedece5f647ba6cd03bda588ced2140c4b15e3449, tube-ledger.json SHA-256 7b9127e53a5b995864ee0ee0f859008a10819c0de3d7e12d32a100ce5bb1b501.
- [Scan 2, run 49263816607](https://github.com/Rogerhu12/math-research-public/actions/runs/49263816607), [source](https://github.com/Rogerhu12/math-research-public/blob/da6ecb87178762ff343d84883547a274a60d8b28/topics/visible-flex-new-mechanism/scripts/r940_a_separate_cubic_angular_enclosure_for_each_derivative_of_the_corrected_quartics.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/da6ecb87178762ff343d84883547a274a60d8b28/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), archive 16740290357 SHA-256 1a2fef123b79ab911c05b13851de098597fcc5d7c41e2f7e19ce737a732c31af, tube-ledger.json SHA-256 4c5af755bcfdb4fc8406fdac3f898e6ecc29f73515f044985eb708cf7dbbc03a.
- [Scan 3, run 49265635404](https://github.com/Rogerhu12/math-research-public/actions/runs/49265635404), [source](https://github.com/Rogerhu12/math-research-public/blob/01ef92be389b836dde67825093ee6767f0bf61a1/topics/visible-flex-new-mechanism/scripts/r940_the_last_sixteen_cells_of_the_physical_quartic_tube_on_both_sides_of_the_radial_knots.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/01ef92be389b836dde67825093ee6767f0bf61a1/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), archive 16738829028 SHA-256 144722b75c6be76a281631beef1c5cc69ee914e01e2f46d160d334672dcfae10, tube-ledger.json SHA-256 f8befb6b3c9988544aa8f8af5bd5cc8facd4c9ae42462d5925f8ee96e0d1ac0f.

The same family has the [global 360 ppm comparison](./R940-a-single-explicit-central-metric-on-the-entire-corrected-motion-of-embedded-spheres.md). Uniform one ppm, a full tenth-diameter tube and refinement for fixed input remain open for this construction.
