# The pressure price at every polynomial tube radius and two integrated bounds

**Proved.** Use [the fixed polynomial seed](./R940-a-fixed-short-seed-can-retain-a-lower-chord-test-at-every-spatial-scale.md) $X$, enlarged middle $H=1.000055 X_{1/2}$ and $g=H^*e$. Put
$$
             B=.2987728,\qquad R=.2987721,\qquad\beta=.99989150 .
$$
Define $x(r)$ for $0\le r\le R$ by the unique positive root in $(0,\pi/2)$
$$
 \frac{\sin x}{x}=\beta\operatorname{sinc}(\beta r x/B),\qquad
     c(r)=\sec x(r)-1,\qquad \operatorname{sinc}(0)=1 .                       \tag{1}
$$
Use the same hypotheses as in the [small-radius pressure estimate](./R940-less-than-327-millionths-of-the-stress-budget-for-small-tube-pressure.md), **allowing all** $0<r_j\le R$.

* The closed $C^{1,1}$ surfaces $S_j$ have reach at least $r_j$ and are marked by homeomorphisms from the material sphere. Intrinsic distances agree with those of $g$ up to factors $1+o(1)$ uniformly in the pair. The marked spatial chords are at least $1-o(1)$ times those of $X$ at the chosen times.
* Finite nonnegative focal pressures, finite tangent matrix stresses and vector loads satisfy (1) of that estimate at $r_j$.

Then
$$
          F_j(1)\le \big(c(r_j)+o(1)\big)
                           (\|T_j\|_*+r_j\|\lambda_j\|).                         \tag{2}
$$
This applies also to actual records admitting the [positive focal replacement](./R940-every-actual-double-contact-can-be-spread-as-positive-focal-pressure-on-its-entire-short-arc.md). The error term tends to zero uniformly as the two comparison errors tend to zero. No spatial derivative bounds on the marking are required. For a single exactly distance-preserving marking with the exact lower chord test one can omit $o(1)$.

The function $c$ is increasing. Two integral estimates with the same upper radius are
$$
  \int_0^R c(r)\,dr <.000677,\qquad
  \int_a^R c(r)\,\frac{dr}{r} <.002171+.00032565\log(.2/a)
                              \quad(0<a\le .2).                                \tag{3}
$$
These estimate a scalar price in a pressure inequality. Integrating it does not by itself continue an approximately isometric family to a larger radius.

## Chords at the limiting radius

First suppose a marked $C^{1,1}$ surface with reach at least $r>0$ is an exact intrinsic isometry for $g$ and its chords dominate those of a single time of $X$. For any two feet on one supporting ball of radius $r$, let their central angle be $2x\in(0,\pi]$. Radial projection to the ball gives an intrinsic distance at least $2rx$. The seed intrinsic distance for this pair is at least $2\beta rx$, since its differential has lower factor $\sqrt{.999893}/1.000055>\beta$. By the reach bound $B$ for the seed, exactly as in [the antipodal comparison](./R940-excluding-antipodal-normal-contacts-at-every-radius-in-the-price-problem.md),
$$
                   2r\sin x\ \ge\ 2 B\sin(\beta rx/B).
$$
The ratio of the right side to the left is strictly increasing in $x$ by decrease of $z\cot z$, and decreases with $r$. It tends to $\beta$ as $x\downarrow0$ and exceeds one at $x=1.56$ even at $r=R$ by the Taylor bounds below. This proves the root assertion, continuity and monotonicity, and gives $x\le x(r)$.

Since all the angles are below $\pi$, each center fiber is closed under the shorter great arcs and lies in an open hemisphere as in the same comparison proof. In detail, a chord shorter than $2r$ permits an intrinsic path of length at most $2r\arcsin(\mathrm{chord}/(2r))$ by the short chord estimate. For a $C^{1,1}$ surface this also follows by moving one endpoint along the negative tangential gradient of distance to the other at unit speed. The two rolling inequalities bound the tangential gradient norm below by $\sqrt{1-(\mathrm{distance}/(2r))^2}$, so integration reaches the endpoint in the claimed length. For equal-center chords the radial lower bound is identical, forcing the shorter arc itself. If zero lay in the convex hull of the unit directions, a minimal positive relation would give an antipodal pair by grouping all but one vector and using the shorter arcs. Separation now gives the open hemisphere.

For this isometric image the intrinsic curvature of $g$ is the a.e. Gauss curvature, as justified below. Since $H$ has reach at least $1.000055B$,
$$
                         r^2 |K|\le (R/(1.000055 B))^2<1 .
$$
The [positive-radius arc estimate](./R940-an-exact-price-on-genuine-contact-arcs-at-positive-radius.md) with $d=2x(r)$ gives (2) with no error.

## Compactness with only the two distance comparisons

Pass to a subsequence of convergent radii and seed times. If the limiting radius is positive, translate by the position of one fixed mark. The upper intrinsic comparison gives uniform subsequential convergence of the markings, and the lower chord comparison gives injectivity of the limiting marking $U$. Its image is compact. On short pairs the upper chord bound by intrinsic distance and the lower sine bound just discussed are uniform. Thus on every smooth unit speed $g$-geodesic,
$$
  |U(s)-U(t)|\le |s-t|,\qquad
  |U(s)-U(t)|\ge 2r\sin(|s-t|/(2r))
$$
locally, after passing to the limit. For the second bound use the lower intrinsic comparison before passing to the limit and take geodesic segments of length less than a fixed sufficiently small normal radius. These chord inequalities show that the intrinsic metric of $U$ is exactly that of $g$, by length on fine partitions in both directions.

Here are regularity details. Apply the chord bounds to the midpoint and endpoints of a geodesic segment of length $2h$. The parallelogram identity bounds the centered second difference of $U$ by $O(h^2)$, uniformly, since its squared norm is at most $4h^2-4r^2\sin^2(h/r)$. In smooth coordinates a geodesic with prescribed initial velocity has coordinate error $O(h^2)$ from the tangent line. Since $U$ is Lipschitz the same second difference estimate holds on coordinate lines and on all diagonal lines. Interior mollification gives bounded second derivatives by taking difference quotients, hence $U$ is $C^{1,1}$. Gram equality follows from the chord inequalities. The limit rolling inequalities hold at every site. Indeed every subsequential limit of marked unit normals there satisfies them against all limiting chords and thus is perpendicular to $DU$. By compactness the tangent planes converge uniformly at corresponding sites. Normal signs can be chosen continuously to agree on the whole material sphere, interchanging the two pressure signs if necessary. These ball inequalities give reach at least $r$, since a normal segment of length less than $r$ has strictly unique nearest point.

The Gauss equation for the $C^{1,1}$ isometry can be read as in (3)–(4) of [the single-arc proof](./R940-a-single-saturated-circular-geodesic-forces-a-Jacobi-inequality-and-a-second-equality-test.md). Choose local Fermi coordinates for the smooth metric starting from any short geodesic. The Lipschitz frame equations and commutation of distributional derivatives give $ac-b^2=-J_{yy}/J$ a.e. on the whole chart, without imposing any circle hypothesis.

If (2) fails by a fixed excess in the multiplier, normalize $F_j(1)=1$. The other two masses are now bounded on this subsequence. All measures have subsequential weak limits with limiting tangent constraints and with the full pressure mass, by the uniform convergence just proved. The ambient identity passes to the limit because the coefficients use only the positions, normals, directions and radius. By lower semicontinuity of stress and load variation the exact positive-radius estimate contradicts the excess.

If $r_j\to0$, the [small-radius proof](./R940-less-than-327-millionths-of-the-stress-budget-for-small-tube-pressure.md) applies with its constant $.02555$ replaced throughout by $x(0)$. Indeed its limiting cylinder has lower chord factor $\sqrt{.999893}/1.000055>\beta$, ruling out a unit circle arc of angular length $2x(0)$ by (1). This is the only strict test on that constant in the proof, and $2x(0)<.05110$ by the alternating sine series. This completes (2).

## Numerical bounds with integer verification

For $0\le r\le.2$ put $C=.00032554>3\log(1/\beta)$ and $z=\beta r/B$. The function $\log(\operatorname{sinc} t)+t^2/6$ is decreasing for $0<t\le\pi/2$. Indeed $(1-t^2/3)\sin t-t\cos t$ has derivative $t(\sin t-t\cos t)/3>0$. Thus (1) gives $(1-z^2)x^2\le 6\log(1/\beta)$ and
$$
        c(r)\le\frac{x^2}{2-x^2}\le \frac{C}{1-C-z^2}.
$$
Writing $P=C/(1-C)<.00032565$ and $q=.2\beta/(B\sqrt{1-C})<.66945$ gives
$$
 \int_a^{.2} c(r)\frac{dr}{r}
 \le P\log(.2/a)-\tfrac12P\log(1-q^2)
 <.00032565\log(.2/a)+.0000969,\qquad
 \int_0^{.2}c(r)dr\le .2 P\,\frac{\operatorname{atanh}q}{q}<.0000788 .
$$
For these elementary comparisons one can sum the first 30 terms in $-\log(1-t)$ and $\operatorname{atanh} t$, bounding the tails by the first omitted power divided by $1-t$ and $1-t^2$ respectively.

The [integer verifier](../scripts/r940_integrate_the_stress_price_up_to_the_full_polynomial_tube.js) runs with no arguments in a JavaScript engine with BigInt. It checks the remaining upper sums and the following values of the upper bound, with the last column rounded upward.

| $r$ | $c(r)$ less than |
|---:|---:|
| .1 | .000367 |
| .2 | .000590 |
| .25 | .001086 |
| .28 | .002676 |
| .29 | .005629 |
| .295 | .012980 |
| .297 | .027544 |
| .298 | .063149 |
| .2985 | .179326 |
| .2987 | .678394 |
| .29875 | 2.194562 |
| .29877 | 18.158468 |
| .2987721 | 73.154089 |

The mesh starts at $.2$ and takes $99/100$ of the remaining distance to $B$, rounding that distance down to the grid $10^{-12}$, with the last right endpoint clipped to $R$. There are 1180 cells. At each right endpoint $r$ the script keeps a verified upper trial angle $x$ by testing $B\sin(\beta r x/B)>r\sin x$ with the degree 19 lower sine polynomial on the left and degree 17 upper polynomial on the right. It starts at $1.56$. Unsuccessful tests never lower the upper angle. Degree 18 gives a lower bound for its cosine. In each case the powers through the indicated degree are evaluated exactly, and the alternating tails have the stated signs on $[0,1.56]$.

Upper sums on $[.2,R]$ multiply the right-end price by cell width and, for the logarithmic integral, divide further by the **left** radius. Price and cell contributions are rounded up at resolution $10^{-32}$. The sums are less than $.0005979$ and $.0020735$, respectively. With the small-radius terms this proves (3). Near the upper end the cost rises rapidly, so the integrated bounds use the actual radius dependence instead of the worst endpoint.
