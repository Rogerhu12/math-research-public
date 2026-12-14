# Positive turning and the true transverse speed in the eleven-change position fields

Use the [eleven-region quartic motion](./R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#the-motion-with-eleven-disjoint-changes) as guide $X$. Its 71 first-half links are indexed from zero. We change the common comparison as well as the physical positions. This construction uses the guide before any additional center correction. The aim is to impose positive signed waist curvature throughout, keep the two marked half-chord changes large and freeze the full tangential metric along the waist while solving for the remaining positions.

## The actual input and search

[Coefficient search](https://github.com/Rogerhu12/math-research-public/blob/7aa10a21ff82abd234d55f76ab6f7e950aa57482/topics/visible-flex-new-mechanism/scripts/r940_positive_cubic_turning_controls_at_the_true_quarter_clocks_of_the_eleven_change_motion.py), run 49395125326, job 152029509508. Read the positions and their two jets at all 285 quarter clocks. Some sampled minima of signed curvature are $-.27994$ at time zero, $-.50135$ at 35.5, $-.34600$ at 44.5 and $+.01368$ at 71. This last time is the old middle position *before* adding the field that defines the [previous realized comparison](./R940-one-real-comparison-surface-and-a-certified-bridge-at-the-middle-of-the-quartic-motion.md).

Set $N=960$, $L=1.534398$ and $h=L/N$. For a material trial curve in the positive quadrant, use increasing arclength normalized to length $L$. At $s_i=ih$ take the angle of the tangent with the positive $y$ axis, lifted continuously with positive sense towards the negative $x$ direction. Subtract $m s_i$, project by isotonic regression, clip to $[0,\pi/2-mL]$, restore the linear term, and mix toward the circular profile if needed to bound first differences above. Use these values as coefficients of the centered cardinal cubic spline with odd endpoint extensions around $0,\pi/2$. Symmetrize the final row by the horizontal axis exchange. The stored inputs are [native archive 16809633070](https://github.com/Rogerhu12/math-research-public/actions/runs/49395125326), archive SHA-256 f2130ca74712b5191ca4c4a32a62d91a86165f9f6dd258c32312045f500ade61, positive-waist.npz SHA-256 8647a1aa8e31a1db479654e4953d530b6bf6f6a7dc2fb62f2904a0724498d18b.

The following numerical comparisons use 7680 angular steps in the old arclength evaluation. The maximum distance is at matched normalized arclength over the 285 old clocks and 961 stations. The first two columns use trapezoidal quadrature in the new tangent field.

| floor $m$ | initial half-chord difference | maximum distance | initial distance |
|---:|---:|---:|---:|
| .00005 | .89645737 | .000090142 | .000023486 |
| .005 | .89645533 | .000093341 | .000025525 |
| .03 | .89640807 | .000110864 | .000072740 |
| .08 | .89356073 | .002865636 | .002865636 |


## Exact input and full clock bounds

Use the array p5000. Interpret its binary numbers as exact dyadics except as follows. In each row fix the first coefficient to zero and the last to $\pi/2$. For row 284 retain the first 480 coefficients, put $\pi/4$ in the central one and define the right coefficients by $\pi/2$ minus their partners. Interpolate the coefficients linearly between successive rows, with row $i$ at time $i/4$. The other half of the clock is obtained by reversing and exchanging axes. The exact symmetry of row 284 guarantees continuity there. This interpolates **turning angles** in time. It does not require position to be polynomial in time.

Write $\alpha_t(s)$ for the resulting angle. Throughout all arcs and clocks,
$$
 .004999<\partial_s\alpha_t<3.339596,\qquad
 \gamma_t(s)=\left(\int_s^L\sin\alpha_t(a)\,da,\
                         \int_0^s\cos\alpha_t(a)\,da\right).
$$
Indeed the centered cubic derivative is a quadratic B-spline combination of the consecutive differences divided by $h$, with nonnegative weights summing to one. The odd extensions merely repeat the first and last differences. The lower and upper bounds for all $285\cdot960$ rates before interpolation are $.00499999999992$ and $3.339595177606$, rounded outwards. The arc has unit speed. Its reflections give a regular closed convex planar curve, with planar reach at least $.2994$. To see the latter, write $p(\theta)$ for its support function. The derivative bound gives $p+p''=1/\alpha_t'>.2994$. Thus $p-.2994$ is also a support function. In fact its positively homogeneous extension has nonnegative Hessian off zero and is convex even across zero by approximation of lines with lines missing zero. The original domain is the Minkowski sum of that convex set and the disk of radius $.2994$. Projection onto the convex summand now gives uniqueness of nearest points in the open two-sided tube.

At the initial time the positive $x,y$ intercepts are enclosed by
$$
 x\in(1.33520724491639,1.33520724491640),\qquad
 y\in(.43875190880358,.43875190880359).
$$
In particular $x-y>.8964553$ and $\sqrt{x^2+y^2}<1.41$. For the integral verification on each span expand sine and cosine of the cubic around the fixed left angle through degree eight in the angle increment. The increment has absolute value below $d_0=3.339596h$. Integrate the resulting polynomial exactly up to interval rounding and add $[-1,1]d_0^9/9!$ to each normalized integral. This bounds the actual endpoint coordinates even though the nonlinear integrands are not polynomials. The exchange at the final time makes the marked half-chord gain exceed $.8964553$. A pair of opposite endpoints then forces at least this much maximum displacement after any registration by a rigid motion. This is a planar assertion, independent of the diameter and reach of any extension across the caps.

[Verification source](https://github.com/Rogerhu12/math-research-public/blob/186dc62f49876a364f5a566f95b1db850595ecbe/topics/visible-flex-new-mechanism/scripts/r940_certify_the_new_positive_turn_and_two_exact_axis_coordinates_on_all_quartic_clocks.py), [run 49397459213, job 152037847053](https://github.com/Rogerhu12/math-research-public/actions/runs/49397459213/job/152037847053), archive 16812900449 SHA-256 7825bdec51b813b77e2064c091e2a429bcbe8c1f999d3dcbb649f7949896b115.


## Full-sphere change with the same waist tensor

Set $u=vL_{\rm ref}$ in the physical meridian coordinates of the reader. Parametrize the original waist of the actual clock 71 by $s(\phi)$, its arclength scaled to give exactly $L$ per quadrant. Use this same station at every time. Let $\gamma_t$ be the new planar arc and let $B_t(\phi)=X^z_{71,u}(0,\phi)-X^z_{t,u}(0,\phi)$. Set $\chi(u)=(1-u^2/d^2)_+^3$ and define
$$
 Z_t(u,\phi)=X_t(u,\phi)+\chi(u)
   \left[(\gamma_t(s(\phi)),0)-X_t(0,\phi)
           +u B_t(\phi)e_z\right].
$$
Use the existing coordinate reflections on the sphere and the reversed exchange for the other half in time. The waist tensors of $Z$ are all exactly
$$
        |X^z_{71,u}(0,\phi)|^2du^2 + s'(\phi)^2d\phi^2 .
$$
Indeed at zero the transverse unit direction is the vertical axis by reflection and $\chi'(0)=0$. Both first derivatives are nonzero there. The positive waist speed and smoothness of the actual reader imply $s\in C^2$. The angular functions in $B_t$ are $C^2$ by the tensor-product representation along the ordinary waist, including the compact fields, which do not touch it. These formulas respect the angular mirrors since the extended tangent angles are odd about their endpoint angles and the reference arclength has the corresponding reflection symmetry. The scale $\chi$ vanishes with its first two derivatives at the edge of its support. Thus the changed fields are continuous in spatial $C^2$. This proves the asserted restriction of the metric without presupposing global immersion.

[Full position reader](../scripts/r940_actual_positive_waists_and_the_common_transverse_speed_in_a_whole_surface_gram_test.py) at abcece6bd6002c8ac29a64ae3a4fff6757f80e86, run 49395829149, job 152032025295, archive 16811761030 SHA-256 1a76e00ffe10814750025ffb213d1a847ca937d86db8eb9c29b25475d455e4af. This numerical experiment uses Simpson quadrature for $s$, ten-node Gauss quadrature within each sampled angular span for the curve, and a differentiated cubic interpolant of $\partial_\phi B_t$ for the second angular derivative. It uses the stored double-precision angles. The physical comparison is the Gram tensor of $Z_{71}$, recalculated for each width. Use 720 angular steps and three radial samples per old cell, integer clocks everywhere, with the additional quarter clocks on links $0$ through $11$, $28$ through $50$ and $61$ through $70$.

| $d$ | sampled relative error in ppm | sampled focal ratio |
|---:|---:|---:|
| .018 | 1464.861 | 1.177347 |
| .030 | 884.934 | 1.167772 |
| .045 | 603.698 | 1.047793 |
| .065 | 398.952 | 1.022277 |
| .100 | 289.355 | 1.004156 |
| .140 | 293.175 | .998521 |
| .200 | 459.716 | 1.037094 |

At $d=.14$ the sampled waist discrepancy was below $10^{-8}$ ppm. The sampled initial maximum radius was 1.49321570 rounded up, and the difference of the two axial half-chords .8964553361. The largest spectral error occurred at clock 35 near $(v,\phi)=(.0263333,.7897615)$. All columns of this table are diagnostics. The largest measured curvature and the position samples give no full-sphere tube or metric certificate. In particular, this input does not meet the one ppm target.

