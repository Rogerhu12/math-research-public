# The sixteen whole quartic pieces form an embedded motion with a uniform first derivative margin

**Proved by interval arithmetic.** The [quartics with repaired common endpoints](./R940-the-two-actual-intercepts-separate-every-positive-time-on-the-sixteen-piece-quartic-chain.md) form a continuous motion in $C^2$ of embedded spheres, with no gaps in space or time. The statement here uses the actual fields up through run 49246027595. The subsequent compact changes to inner poses are separate inputs. A uniform first derivative window for such changes is included below.

In particular, [the diameter and three intercepts](./R940-the-true-initial-diameter-and-the-third-axis-on-all-sixteen-physical-quartic-pieces.md) give, throughout the punctured terminal range $7+1023/1024\le s<8$ on the exchanged side,
$$
 D_0<2.9868,\qquad \delta_{\rm mat}>.89640645>.30012268D_0,\qquad
 \delta_{\rm E}>0
$$
**at the same times**. Here the initial surface is the unexchanged $s=8$ position. More generally the [corner estimate](./R940-registered-image-distance-through-corners-of-the-physical-time-chain.md) gives upper and positive lower bounds for registered distance proportional to the absolute difference of the two unsigned parameters. This does not give a tenth-diameter normal tube. The curvature and common metric requirements are still open.

## Projection test

On the north half of the sphere let $v$ run from the waist to the pole, $\rho=1-v$, $\theta$ be material angle and $(X,Y,Z)$ the physical position. Use the same constants $L=2.285732426255858$ and $C=1.0477$ as in the input. Set
$$
 (x,y)=\frac{(X,Y)}{\rho},\quad (U,W)=\frac{(X_v,Y_v)}{L},\quad
 z=\frac{Z_v}{L\rho},\qquad
 (a,b)=\frac{(X_\theta,Y_\theta)}{C\rho},\quad c=\frac{Z_\theta}{C\rho^2}.
$$
Over the full motion the two strict bounds
$$
 \begin{aligned}
      z&>.03497,\\
      S=x(bz-cW)+y(cU-az)&>.0364
 \end{aligned}                                                        \tag{1}
$$
hold **even after independent changes up to $.010$ in each of these eight quantities**. Thus the projection test applies as well to $C^2$ maps inside this window with the same waist and pole conditions used here. Those conditions are zero waist height with smooth reflection across the waist, constant height at the north pole and a regular horizontal polar differential equal to a positive scalar times the identity in the chart $(\rho\cos\theta,\rho\sin\theta)$. The waist positions and polar heights may vary.

For a fixed time, height is strictly increasing on each meridian up to the pole. At every lesser nonnegative height each longitude therefore occurs once. The horizontal image on this circle misses the origin by (1). Its polar angle has derivative at fixed height
$$
                  \frac{C S}{z(x^2+y^2)}>0 .
$$
Thus the immersion test holds and the circle covers the angle circle with positive degree. The degree is one near the pole by the polar differential, hence one at every height by homotopy. This gives global injectivity in the north, and the south follows by reflection. Pole regularity and compactness give an embedding of the entire sphere.

For the actual curves, each original position has a common leading horizontal polar term $\exp(x_0)L\rho(\cos\theta,\sin\theta)$. Angular reflection together with exchange preserves this term. All cubic fields used here have the final three radial control rows zero. Their Cartesian two-jets vanish at the pole. Additional polar terms are vertical and exactly quadratic plus constant near that pole. The sum of the original-position weights in each quartic Bernstein control exceeds $.999$ by the separate ball comparison in the script. This gives the required polar differential. The reflected cubic bases and the prescribed waist jets match to order two at each mirror. Joint poses are literally the same at either end of adjacent pieces, including the central exchange. Polynomial time dependence on the finitely many closed pieces therefore gives continuity in $C^2$.

## Reproduction and interval construction

[Run 49254319526](https://github.com/Rogerhu12/math-research-public/actions/runs/49254319526), [source](https://github.com/Rogerhu12/math-research-public/blob/09c0729f54da0f6440e3a4741af229efcf69104e/topics/visible-flex-new-mechanism/scripts/r940_subdivide_the_polar_annulus_in_the_full_cylindrical_embedding_test.py), [environment and all digests](https://github.com/Rogerhu12/math-research-public/blob/09c0729f54da0f6440e3a4741af229efcf69104e/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml). Use the physical configuration at 7d10aa45a61f4cafab77267db5e03f5d0b8532a3 and the Bernstein and Taylor routines at 5e520b72d99c135b98a11bd85e537f3fa5f49e06. All binary field entries specify exact dyadics. The physical angular sectors and absence of extra harmonics are as in the earlier diameter computation. Interval arithmetic uses 184-bit Arb and the padded conversion below.

Use every original radial knot in the thirteen-level union and add the numbers obtained from $j/320$, $100\le j<320$, interpreted through their shortest decimal strings as are all knots in the script. There are 417 spans. A quadrant has 480 equal angular intervals. All 200160 panels in each of the eight independent pieces passed on the original time interval at the full window, with zero unresolved panels. The following lower bounds are rounded down.

| Piece | Height derivative $z$ | Cylindrical quantity $S$ |
|---:|---:|---:|
| 0 | 0.073844 | 0.302641 |
| 1 | 0.06933 | 0.277103 |
| 2 | 0.072701 | 0.259007 |
| 3 | 0.083087 | 0.199045 |
| 4 | 0.080639 | 0.175922 |
| 5 | 0.074563 | 0.13849 |
| 6 | 0.034977 | 0.097015 |
| 7 | 0.034977 | 0.036415 |

1. **Radial quotients.** For a numerator of Bernstein degree $d$ between distances $r,s$ from the pole the denominator controls for $\rho,\rho^2$ at index $i$ are respectively
$$
 \frac{(d-i)r+is}{d},\quad
 \frac{(d-i)(d-i-1)r^2+2i(d-i)rs+i(i-1)s^2}{d(d-1)} .
$$
Take coefficientwise quotients and use their convex hull, since the weights are the original basis times the denominator controls, normalized by their sum. Omit zero denominator controls at the pole. The corresponding numerators vanish by the prescribed jets, including the order-two vanishing of $Z_\theta$. Repeating the preceding quotient for an omitted entry preserves the hull. Radial differentiation uses the consecutive control differences before division.

2. **Original positions.** Use the degree-five radial Bernstein coefficients and the order-14 angular expansions with a last derivative interval, as in the diameter proof. For first angular derivatives the same enclosure is read as the order-13 Taylor formula for the derivative, with its own last coefficient given by the same higher derivative interval. The constant angular column is removed before differentiating. Compute all eight components in physical scale.

3. **Corrections.** On each radial span the four local cubic basis functions are converted to Bernstein form by inversion at the four strictly interior points $(2i+1)/8$. Apply the same radial quotient rule. In angle take the hull over the cubic controls of every overlapping span. Angular differentiation instead uses consecutive differences multiplied by $2m/(\pi C)$ on a quadrant with $m$ uniform spans, and the quadratic hull. Apply the signed entry selection of the original mirror operator in each field, including the different central block. For the extra vertical term
$$
        H(v)\left(A+\tfrac12 L^2\rho^2(B+D\cos(2\theta))\right)
$$
the only changes are
$$
 \Delta z=\frac{H'}{L\rho}A+L(\rho H'/2-H)(B+D\cos(2\theta)),\qquad
 \Delta c=-\frac{L^2}{C}HD\sin(2\theta).
$$
As before, $H$ is zero up to $.58$, one from $.91$ and $10w^3-15w^4+6w^5$ between, with $w=(v-.58)/.33$. Here $H'$ is evaluated as $30w^2(1-w)^2/.33$ on the transition and the constant cases are handled separately.

4. **Time.** Per piece keep 23 fields, namely the seventeen originals including exchanges, two endpoint increments, the midpoint increment shared with the quarter interpolation, and three independent inner changes. Combine their weights at the five interpolation nodes exactly as in the intercept calculation, then solve the fixed quartic Bernstein evaluation system in balls. Use the same weights on all eight components. Take the full hull of the five controls and enlarge every radius by at least $.010$. Take the better of the two interval lower bounds from the displayed expression for $S$ and $z(xb-ya)-c(xW-yU)$. The exchanges reverse the angular derivative signs while exchanging the horizontal coordinates and preserve the test.

5. **Outward padding.** Conversion of a ball to binary midpoint and radius is checked directly against both ball bounds in Arb. Subsequent array calculations use binary64 and midpoint-radius arithmetic. With $p(t)=3\cdot10^{-11}(|t|+10^{-4})$, every packed sum or product adds $p$ of its computed midpoint and radius. Sums and endpoint differences also include padding from the operands, covering cancellation. In a matrix product of midpoint matrices $A,B$ and radius matrices $P,Q$, the propagated radius before rounding guards is $(|A|+P)Q+P|B|$. The midpoint dot products receive additional padding from $|A||B|$. All inner dimensions are at most 2000, so the usual product and sum error estimate with binary unit roundoff $2^{-53}$ has relative coefficient below $5\cdot10^{-13}$ on the sum of absolute products, even charging two roundings per term. The nonnegative radius terms have the same bound up to a few further scalar roundings. Their padding and the absolute floor $3\cdot10^{-15}$ also cover underflow. The hull and lower-endpoint routines pad both inputs to each endpoint including when signs cancel. This verifies (1) on the whole real panels.
