# The two actual intercepts separate every positive time on the sixteen-piece quartic chain

**Proved from the stored coefficients.** On the [sixteen quartic pieces with repaired common endpoints](../notes/R940-paired-and-crossing-material-directions-on-the-seventeen-physical-positions.md), take the eight pieces indexed $j=0,\ldots,7$ from the middle toward the original initial pose, with coordinate $s=j+\sigma$, $0\le\sigma\le1$. Their exchanged copies give the other half. Denote the positive horizontal intercepts on this first half by $x(s),y(s)$.

* Throughout all eight pieces, including both one-sided endpoint rates, $x'>.001$ and $y'<-.001$. Both intercepts are positive, and $x(0)=y(0)$.
* Any two distinct parameters in $0<s\le8$ at which the specified maps are embeddings give noncongruent images. No interval of embeddings between those two parameters is required.
* Start at $s=8$, and compare with the **exchanged** pose at $7+1023/1024\le s<8$. The marked distance is greater than $.89640645$. At the same parameters the registered image distance is positive whenever the two maps are embeddings. In particular this meets the marked ratio if $D_0\le 2.98802$. An initial diameter upper bound is a separate test.

This conclusion holds also for any modifications preserving the intercept curves and the coordinate half-turn symmetries, with the same exchange rule. It does not assert immersion, a normal tube or a full metric comparison for the quartics.

## Why this resolves image separation without placing the two surfaces in space

The center is invariant under simultaneous material and spatial exchange. Hence for $0<s<t\le8$ one has
$$
                 y(t)<y(s)<x(s)<x(t).
$$
For an embedded sphere the coordinate half-turn axis cuts the image in exactly the two indicated antipodal points. If the two images were congruent, their half-turn symmetries would give four distinct axial chord lengths on one image. This contradicts the [three-length theorem](./R940-three-axial-chord-lengths-suffice-to-test-image-change-on-any-symmetric-embedded-sphere.md). Exchange leaves the image unchanged up to a rigid motion. The positive marked bound uses the two material antipodal pairs, giving the lower bound
$$
        \max\{x(8)-y(s),\ x(s)-y(8)\}
$$
after any registration by the triangle inequality. Each difference separately exceeds the claimed lower bound.

## Independent ball calculation of the actual curves

[Run 49247090949](https://github.com/Rogerhu12/math-research-public/actions/runs/49247090949), [verifier](https://github.com/Rogerhu12/math-research-public/blob/28b39efe8cde0c1521f8ec1ff5defe95205d320c/topics/visible-flex-new-mechanism/scripts/r940_certify_the_two_physical_intercepts_on_the_entire_quartic_time_chain.py), [environment and file digests](https://github.com/Rogerhu12/math-research-public/blob/28b39efe8cde0c1521f8ec1ff5defe95205d320c/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml). Use the original thirteen levels and all the physical controls through the endpoint replacement of run 49246027595. No later bump fields enter the definition here. All files are checked by SHA-256 in the workflow. Dyadic coefficients are exact, decimal constants stand for their displayed values. The operator and header selectors are taken at commit 7d10aa45a61f4cafab77267db5e03f5d0b8532a3.

The original angular primitive is evaluated from its defining integral. With $w_i$ the stored angle coefficients and $c=1.0477\exp(x_0)$, the two original intercepts before corrections are
$$
  c\int_0^{\pi/2}(\sin\alpha,\cos\alpha)\,d\theta,\qquad
  \alpha=\theta+\sum_{i=1}^{m}w_i\frac{\sin(2i\theta)}{2i}.
$$
Split the interval into 256 equal parts. In each part use its center and half-width $h$ to normalize to $[-1,1]$. Taylor coefficients through degree 13 come from the exact center with Arb precision 176, and the degree 14 remainder uses the corresponding derivative over the entire closed part. The two derivative recurrences use $\alpha'=1+\sum_i w_i\cos(2i\theta)$ and the factor $h$ for the normalized coordinate. Odd powers integrate out. This checks the real functions, independently of floating quadrature during fitting.

For each cubic field, apply the exact signed entry-selection matrix. Its rows have at most one nonzero, equal to $1$ or $-1$. At either horizontal axis take the corresponding angular endpoint combination $(1,4,1)/6$. With the first two positive radial knots $h_1,h_2$ the first three radial coefficients are combined with weights
$$
          \frac{(h_1,2h_2,h_1)}{2(h_1+h_2)}
$$
from the reflected cubic basis at zero. All additional polar terms vanish at the waist.

For each interval first form its two original ends $X,Z$ and stored corrected midpoint $Y$. The two intermediate values before their own corrections are $(3X+6Y-Z)/8$ and $(3Z+6Y-X)/8$. Add the quarter fields, then the first and second joint corrections at the three inner times. Replace the two ends only by their repaired values. This agrees exactly with the cardinal endpoint replacement. Solve the five-by-five Bernstein evaluation system for $0,1/4,1/2,3/4,1$ in ball arithmetic, and difference consecutive controls times four to get the derivative controls.

All eight lines returned true for the lower bounds on both rates, the intercept positivity test and the strictly increasing difference test. The following derivative entries are the displayed floating diagnostics rounded to five decimals. The signs and $.001$ margin come from the separate ball comparisons.

| Piece | Pose numbers | Minimum derivative control of $x$ | Maximum derivative control of $y$ |
|---:|---|---:|---:|
| 0 | 18 to 16 | 0.06089 | -0.06143 |
| 1 | 16 to 14 | 0.06110 | -0.05973 |
| 2 | 14 to 11 | 0.06514 | -0.06352 |
| 3 | 11 to 9 | 0.07232 | -0.06304 |
| 4 | 9 to 6 | 0.03469 | -0.03445 |
| 5 | 6 to 4 | 0.03799 | -0.03625 |
| 6 | 4 to 2 | 0.03786 | -0.03345 |
| 7 | 2 to 0 | 0.07016 | -0.07221 |

At the initial end the two intercepts are $1.3350602953912101$ and $.4385721679866278$ to within $10^{-16}$. Restricting the last quartic to $[1023/1024,1]$ by de Casteljau gives the smallest controls of the two marked differences within $10^{-15}$ of $.8964064559402849$ and $.8964196024148205$. This proves the claimed strict comparisons for the entire closed subinterval, with the single endpoint $s=8$ excluded only for the image-separation statement.
