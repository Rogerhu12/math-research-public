# All smooth core balls and both edge fans against the lower solid on the smaller saddle

Use the [smaller raised moving body](R940-a-smaller-saddle-disk-and-a-new-reflected-lid-keep-one-percent-curvature-room-in-the-hard-geometry-and-a-strict-complete-initial-diameter.md) at \(q=.8352,\ H=2.0048,\ a=.9416,\ R=.47,\ r=.4699,\ S=R+r=.9399,\ r_s=.47005,\ \tau=.0001\). The new lift has width .50. Every ordinary outward core normal has an empty open ball of radius \(S\) against the entire assembled core. Both full edge normal fans clear the entire lower solid. These conclusions hold through the whole phase interval. The remaining test is the four ordered pairs of edges against the upper solid.

## Projection and upper fan against the lower solid

The true top-center projection bounds a Jordan domain \(D\), and contains the centered disk of radius \(m=q-2Rq/(1+q^2)-q^3/3>.178\), as proved for this input in the linked result. The [divided planar secant proof](R940-the-entire-raised-core-is-vertically-ordered-and-its-floor-and-curtain-have-global-exterior-ball-certificates.md) cancels both diagonal zeros from the actual chord exactly. Reusing its formula at the new \(q,R,r\), the signed squared planar gap divided by \(4\sin^2h\) is at least .01521129613236459. The certificate evaluated 1,276 rectangles; 670 terminal leaves cover exact normalized area one with no remainder. Therefore every planar exterior radius-\(S\) disk misses \(D\). In particular each wall center has radius at least \(S+m>a\).

Let \(g\) be the true quarter rise, \(r_s\le g\le r_s+\tau\), and \(p_0=a-g-R>0\). The meridian exterior ball with center \((p_0+S,g)\) misses the whole lower solid. Its radius is \(S\); since every point of this ball has positive coordinate along the center ray, displacing the center radially outwards and upwards preserves clearance against the nonincreasing lower-core profile. A second sufficient condition is center height at least \(g+S\), since the lower core has maximum height \(g\).

For the upper edge source \(C=(P,h)\), let \(W\) be the outward wall normal and \(N\) the true top normal. The unit positive combinations \(n=((1-\lambda)W+\lambda N)/|(1-\lambda)W+\lambda N|\), \(0\le\lambda\le1\), exhaust the minor arc. For \(B=C+Sn\), the [new directed calculation](../scripts/r940_direct_all_curtain_circles_and_upper_fan_balls_of_the_smaller_saddle_window.py) evaluated the true three-dimensional radial coordinate; it did not replace it by the radial component of \(n\). It proves everywhere that
\[
 \max\{B_z-r_s-\tau-S,\ \min(B_z-r_s-\tau,\ B_\rho-(a-r_s+r))\}
 \ \ge .015880002722137822 .
\]
Thus one of the two preceding sufficient conditions holds, on every source angle and for every allowed normal. The 1,250 rectangles leave 657 final leaves, exact area one and zero unresolved.

## The lower edge fan

With \(v=\cos2u,\ h=2Rq/(1+q^2),\ b=q^3/3\), put \(\nu=W\cdot e_\rho\), \(t=|P|\). Its numerator and two squared lengths are
\[
\begin{aligned}
 J &=q^2-h^2-3b^2-2qb+4hbv+4qbv^2,\\
 L &=t^2=q^2+h^2+b^2+2qb+(2qh-2hb)v-4qbv^2,\\
 V &=|P'|^2=q^2+h^2+9b^2-6qb-(2qh+6hb)v+12qbv^2,\qquad
 \nu=J/\sqrt{LV}.
\end{aligned}
\]
Here \(J(-.36)>.00088\), \(J(-.20)>.00023\), and its vertex \(-h/(2q)\) is strictly between those endpoints. Therefore \(\nu<0\) implies \(-.36<v<-.20\). Direct rational substitution there gives \(L>.976,\ V>.617,\ J>-.00360\): \(L\) is concave, \(V\) decreasing on this interval, and \(J\) is minimized at its vertex. In particular \(t>.987\), \(\nu>-.005\). Such radii already lie beyond the true aperture \(a=.9416\), where \(f_0=2g+R\).

For an arbitrary intermediate lower normal, using angular distance \(\theta\) from \(W\), the radial component is
\[
 n_\rho=\nu\cos\theta+
 \frac{y(1-\nu^2)}{\sqrt{1-\nu^2y^2}}\sin\theta .
\]
In the new negative sectors this is at least \(-.005\), so \(B_\rho\ge t-.005S>a>p_0+S\). The vertical center satisfies \(B_z\ge f_0-S=2g-r>g\). Hence the whole arc clears the lower solid. For \(\nu\ge0\), the angle to the floor normal is at most \(\pi/2\). The elementary [derivative of the squared center radius](R940-all-exterior-normal-directions-of-the-raised-lower-fan-clear-the-entire-lower-core.md) gives its minimum at an endpoint. At the wall it is at least \(S+m>a\); at the floor it is \(t+Sy\ge p_0+S\) by the original corridor and the nonnegative raise. Also \(B_z\ge f_0-S\sqrt{1-y^2}\ge g\), since \(f_0\ge g+(r_s+R)\sqrt{1-y_0^2}\), \(y\ge y_0\), and \(r_s>r\). This proves the other sector.

## The smooth normals on all pieces

* At an upper hard source, the normal ball center is \(F(p)+rN(p)\). The [whole-disk opposite half-radius inequality](R940-all-opposite-half-radius-balls-on-the-complete-Enneper-hard-disk-are-separated-by-399-exact-simplex-coefficients.md) applies because \(q^2<.751\) and \(R,r<.5\). Since \(D\) has full exterior planar disks, its intersection with any open radius-\(S\) disk is empty or connected by the unique-projection argument in that same result. The contact sign \(N_z>0\) therefore puts the complete upper solid below the lower hemisphere of the ball wherever the horizontal sections overlap. For the lower solid, \(B_z<g+S\) forces \(-p^2\cos 2u>.678\) by the explicit height \(H+p^2\cos 2u+r(1-p^2)/(1+p^2)\). It follows that \(p>.823\), \(-\cos2u>.97\), and \(B_\rho\ge 2rp/(1+p^2)+.97(p-p^3/3)>a\). Also \(B_z\ge H-q^2>g\). The lower solid is clear in both cases.
* At the floor \(0\le y<1\) and \(y'\ge-1/(R+r_s)>-1/S\); the true neck limit has \(y=1\). The same exact spherical-cap sine-slope comparison gives a ball lying below the whole floor. Raising \(f_0,y_0\) upwards and outwards keeps the ball outside the lower solid. The radius-\(S\) corridor ball exists since \(r_s+R>S\). At the wall the planar disk misses the whole upper projection. For a wall point with radial foot \(t\), use the unraised corridor ball at \(t'=\min(t,a)\). Its center has radius at most \(a\) and height at most \(f_0(t')\). The wall center is at radius at least \(S+m>a\) and height at least \(f(t)\ge f_0(t')\), so it clears the lower core.
* The ordinary lower normals use the [separate convex lower solid and reflected quarter comparison](R940-all-lower-core-normal-balls-clear-the-whole-core-and-the-complete-initial-parallel-body-keeps-the-strict-diameter-budget.md). All parameter signs used there hold here: \(r_s>R>r,\ g\ge r_s,\ \ell>a,\ a-S>p_0\). The upper outer roll against the whole inward bulge has nondecreasing squared separation in each true quarter parameter; the derivative bounds require only \(r_s-R>0,\ r_s-r>0\). The side and bottom support planes clear the inward bulge since the actual lower outer side is outside \(\ell\) and \(g>R\). For upper targets the lower centers are at radius at least \(a\) and height at most \(r\), or are in the bottom flat piece; outward/downward translation of the \((a,r)\) corridor ball keeps them below the original nondecreasing floor. The complete lower inner-quarter source balls are already inside the convex meridian corridor and below the raised upper graph.

These lower-core comparisons require only \(\ell\) as the minimum planar support, the stated heights, and the upper radii. They apply at every relative phase despite the static eccentricity. For the remaining upper/upper edge pairs the entire upper core rotates together, so their exact problem is static.

GitHub Actions run **47644973372**, job **146067697440**. The [parameters](../computations/r940-smaller-saddle-planar-circles-and-fans-against-the-lower-core-20261206.json) produced artifact **15986011076**, 18840 bytes, SHA-256 `181e8cc1c5984c2ca78f3e90d3f5679889cb02d8122b0f7653f898dac2608a68`.

## The remaining four edge domains now all close

On this same diameter-4.649646387697294 construction, every edge source and every intermediate normal now has the required empty radius-\(S\) ball against the whole upper solid, in addition to the already proved lower-solid results. The actual rotating upper object and the stationary lower object determine a complete closed parallel sphere with a uniform all-time reach of at least **.4699**.

The [four-curve reduction](R940-four-ordered-pairs-of-edge-curves-test-all-remaining-outward-fan-balls-of-the-raised-upper-core.md) applies with these new source parameters. The top, floor and wall are regular up to each edge; the two genuine incident normals are independent. Every endpoint face normal has its full exterior ball by the smooth proofs above. The curvature of the true edge curve along every outward cone direction is strictly below \(1/S\), since the actual two angular certificates give \(k<1.060<1/S\). Thus it remains to check for every ordered pair of edge labels
\[
 |\Delta C|^2-2S\max_{n\in\mathcal N(C)} n\cdot\Delta C\ge0 .
\]
The [new source](../scripts/r940_check_all_four_edge_pairs_for_the_smaller_raised_saddle_with_the_actual_width_and_reflected_neck.py) uses the true \(q=.8352\) upper/lower edges and the \(.55,.50,.16\) raised-floor integral. The positive-slope primitive is enclosed by an interval sum on 2,048 cells and a certified residual integral. No earlier geometry's edge partition is inherited.

For the shorter same-edge comparison the implemented restrictions on the full annulus are valid directly:
\[
 q-2Rq/(1+q^2)-q^3/3>.1547,\quad
 q+2Rq/(1+q^2)+q^3/3<1.58,\quad
 0\le y<.9 .
\]
On the clipped raise one uses \((a-.55)/(R+r_s)+.16<.9\); before the raise \((a-.14)/(R+r_s)<.9\). These imply the metric denominators, cosine enclosures, and normal-arc charts used in the inherited directed kernels. For a short curve \(|C'|\le(q+2Rq/(1+q^2)+q^3)/\sqrt{.19}<5S\); an arc with material length at most \(\pi/10\) therefore has true length less than \(\pi S/2\). Whenever the acceleration projects into the interior of the actual normal cone, its full unsigned normal curvature is bounded by the proved maximum over that cone. Else the code uses an independent absolute normal-plane inequality or a common endpoint-support test over the whole subarc. These are the hypotheses of the prior short-curve comparison, with the actual new fields inserted.

In run **47645132034**, job **146068197693**, all four ordered domains were covered by 87,864 rectangle evaluations and 44,060 terminal leaves, normalized certified area exactly **4**, remaining area **0**. The methods used were 21,743 endpoint face balls, 1,115 divided differences, 20,183 direct nonlocal chords, 571 correlated chords, two integrated angular jets, 66 integrated endpoint tests, 365 short-curve comparisons, and 15 whole-arc endpoint tests. The full registered partition is artifact **15985653015**, 138688 bytes, SHA-256 `c851efcc60b3370f0c236736c6f9ad5393c081eadd087dad2cd675619df16631`. [Actual parameters](../computations/r940-smaller-raised-saddle-four-complete-edge-domains-20261206.json)

## A second complete smooth geometric family

For each phase let \(K_\tau\) be this new joined core. Every proximal outward unit normal now supports an empty open \(S\)-ball. Shrinking such a ball to any \(s<S\) gives strict nearest-point uniqueness off its tangency point; all points outside \(K_\tau\) at distance less than \(S\) therefore have a unique nearest point. The compact body is the two true vertical graph solids joined on their common disk. The actual physical surface \(\partial(K_\tau+\overline B_R)\) inserts one circular normal arc along each of the two edges and is a closed \(C^{1,1}\) sphere. The distance levels and their normal coordinates give its ordinary two-sided reach at least
\(\min(R,S-R)=.4699\) through every phase. The upper geometry rotates as one image; all lower-solid estimates use only the rotational meridian or the all-direction lower support. There is room for the material phase transition on the genuinely rotational open collar \(p_0<\rho<.17\). These give the same fixed-material parametrization and topology proof as in the [original full construction](R940-the-complete-raised-parallel-sphere-and-its-smooth-time-family-have-a-uniform-two-sided-tube-and-strict-marked-and-unmarked-motion.md), now with the changed quarter and new true bounds.

The unsmoothed family has \(D_0\le4.649646387697294,\ \delta_{\rm mat}\ge1.39511808,\ D_1>4.6727,\ \delta_E>.0115268\). The cap and both open lower neck charts ensure the four hard labels remain on the exposed surface; the complete exterior-core certificate ensures that every such physical offset is the intended boundary point. Apply the [uniform signed-distance convolution and smooth material marking](R940-one-positive-convolution-of-the-signed-distance-preserves-the-whole-time-two-sided-normal-tube-and-the-marked-endpoint-margins.md) at spatial scale \(10^{-6}\) and use a fixed material sphere. This produces a second genuinely \(C^2\)-continuous family of smooth embeddings, with
\[
 D_0\le4.649648387697294,\qquad
 \inf_\tau {\rm reach}\ge.469897,\qquad
 \delta_{\rm mat}\ge1.39511408>.3D_0,\qquad
 \delta_E>.0115248 .
\]
In particular \(1-D_0/(10\cdot.469897)>.01049\) for this smooth family. Both the local curvature and the whole normal tube of this second construction have more than one percent relative room. Its still missing requirement is a *single metric* with the full relative tolerance, together with fixed-metric refinement and qualified mesh output. The earlier \(c=.15\) smooth family has its independent, larger unmarked displacement guarantee.
