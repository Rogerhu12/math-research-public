# A physical change of the middle turn with a full bridge under 0.128 ppm

**Proved by interval verification.** The same actual middle $X$ occurs in the [forty-interval physical motion](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md) and in the [74.9 ppm motion with radius $.299$](./R940-lower-material-errors-on-every-pair-of-the-142-link-motion-by-opening-the-exterior-regions.md#a-second-correction-covering-all-seventeen-pairs). Every subsequent vertex change in the latter has zero coefficient at the middle. Write $H_0=dX^TdX$. There is a symmetric $C^2$ field $P$ with the following properties.

* The whole bridge $X+\alpha P$, $0\le\alpha\le1$, consists of embeddings of reach at least $.299$. Its squared-length error relative to $H_0$ is strictly below $.127058$ ppm. The maximum position change is below $.000000595$.
* With $Y=X+P$, the **new** fixed induced metric $H_1=dY^TdY$ has strictly negative curvature on a meridian interval containing the former short positive patch. The [specific three-label displacement test](./R940-an-exact-two-chord-test-on-mirror-curves-at-one-fixed-induced-metric.md#a-positive-meridian-arc-of-the-physical-comparison-at-clock-71) which gave more than $.000292$ at clock 30 and $.000278$ at clock 35 for $H_0$ now gives zero for those observations using the same localized curvature information. This concerns the test, not sufficiency for a global realization.
* In the 74.9 ppm family the physical middle can be replaced continuously by $Y$ while keeping the full 74.9 ppm bound for one smooth comparison, reach at least $.299$, $D_0<2.98646054$, and the simultaneous $\delta_{\rm mat}>.30018D_0$, $\delta_{\rm E}>0$. Comparing this entire new motion specifically with $H_1$ gives less than $149.812$ ppm.
* Using the original forty-interval input instead gives another full motion through $Y$ with less than **120.127074 ppm against $H_1$**, reach at least $.298749$ and its original endpoint guarantees.

The short bridge and the full motions have different error bounds. No converging approximation of either full motion at fixed $H_1$ is asserted.

## Field and interval computation

In the upper octant with $x,y\ge0$, put $z=\phi-\pi/2$ near the $x=0$ meridian, using the original material angle $\phi$. Write
$$
 B(s)=(1-s^2)_+^4,\qquad
 D(z)=\left(.67\cdot .1916496287\,z,-.9795842459,.2010340898\right).
$$
Use
$$
 P=594\cdot10^{-9}B\!\left(\frac{v-.07319}{.00276}\right)
                       B\!\left(\frac{z}{\pi/480}\right) D(z).
$$
Add the exchanged copy under $\phi\mapsto\pi/2-\phi$ and interchange of the first two world coordinates. Extend by the three reflections. These copies agree through second derivatives across their mirrors by parity, vanish through second derivatives at their free boundaries and avoid the waist and poles. In particular the new middle preserves the exchange needed for reflection in time.

The initial [search](../scripts/r940_remove_the_positive_mirror_turn_by_changing_the_actual_middle_in_two_symmetric_strips.py) at 1ae1ec4adcbde9b7697f2fcb5d343c8c58dff291 used [run 49387501964, job 152002449757](https://github.com/Rogerhu12/math-research-public/actions/runs/49387501964/job/152002449757). The summary SHA-256 is 2246d9b2379c60583275936edbc67b302db2da12445d232ae7806d6d84ad6680. The proof uses the separate [verification program](https://github.com/Rogerhu12/math-research-public/blob/a31eb54a1e14b6b1bdffadbb5df401136ebb99d7/topics/visible-flex-new-mechanism/scripts/r940_retain_every_material_level_while_reversing_one_positive_meridian_arc_of_the_physical_middle.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/a31eb54a1e14b6b1bdffadbb5df401136ebb99d7/.github/workflows/angular-projection-at-seventeen-spheres.yml) at a31eb54a1e14b6b1bdffadbb5df401136ebb99d7, [run 49388214535, job 152004960981](https://github.com/Rogerhu12/math-research-public/actions/runs/49388214535/job/152004960981). Archive 16807463648 has SHA-256 cc802734c5c18c38410363a9213a7f2d3d7cc10b902badd623961163146a563e and mirror-solution.json has SHA-256 55edb011db177144685e4ba6802ecb343100734d2d71d0aa27ec641617f83db6. Use the line with angular multiplier 67.

Restore the complete 74.9 ppm input through the seven regions totaling 258 pairs. The three subsequent proposed changes are not applied. For the bridge use the actual coefficient at the last endpoint of the 28 cubic links. Panel 239 covers exactly $-\pi/480\le z\le0$. Evaluate its first and second jets from the power basis in angle and the original radial Bernstein quintic, changing to local radial powers before differentiation. Scale by the original physical multiplier. All differences in this proof use the actual material coordinates.

At the modified meridian itself use just the two components $(y,z_{\rm world})$. On $[.0686,.0778]$, interval evaluation in 2574 closed radial cells gives
$$
     \det(Y_v,Y_{vv})<-.006115,\qquad
     \det(Y_v,Y_{\phi\phi})>.339038 .
$$
Here the second angular derivative of the added field is the central meridian value multiplied by $-8/(\pi/480)^2$. The radial profile derivatives are computed directly and include zero when a cell crosses the boundary of its support. As the two directions are principal, this proves the strict sign of $K$ throughout the indicated arc.

For the full bridge, take the whole radial support and subdivide at the original radial knots and into a total of 484 closed radial cells, paired with 128 closed angular cells. In each of the resulting 61952 boxes take the whole interval $[0,1]$ for $\alpha$. Use
$$
 \frac{G_\alpha-H_0}{\alpha}
     =dX^TdP+dP^TdX+\alpha dP^TdP
$$
with continuous interpretation at zero. For each linear term first pair the derivative of $X$ with $D$ and $D'$, then multiply by the bounded scalar profile derivatives. If the reference entries are $E,F,G$ and the symmetric numerator entries are $a,b,c$, a relative norm bound is
$$
 \frac{\max(|a|/E,|c|/G)+|b|/\sqrt{EG}}{1-|F|/\sqrt{EG}} .
$$
This follows from the two row sums after diagonal scaling. The same formula with the *current* metric and current normal second form bounds both principal curvatures. Both denominators are checked positive throughout. The resulting bounds are $.127058$ ppm for the bridge relative to $H_0$, $.715$ for the absolute principal curvatures on the changed support and $.000000595$ for the displacement.

Outside this support the preceding full tube estimate at $X$ supplies the curvature bound $1/.299$. Every bridge member is within $.00014+.000000595$ of the same original middle base. Hence the [immersion and tube criterion](./R940-a-short-chord-growth-bound-and-a-425-millionths-position-window-through-the-whole-motion.md#a-larger-cone-from-a-monotone-vertical-field) gives embedding and the full asserted radius.

## What changes in the observed three-label test

Use $R=.298645$ in that test, and the same labels $.01712,.07326,.10979$ on the $x=0$ mirror. Denote the two new arclengths by $h_1,h_2$. The old length intervals in the cited test, multiplied by factors in $\sqrt{1\pm .127058\cdot10^{-6}}$, give
$$
          .107166<h_1<.107178,\qquad .107186<h_2<.107204 .
$$
On the tested short patch $J=[.07223,.07415]$ we may even impose the full exact-path signed necessary condition $-1/R\le k\le-R|K_{H_1}|$. Indeed the new meridian curvature is negative, and $|K_{H_1}|<.715^2$ there. Elsewhere in this local test keep the original relaxed bounds $[-1/R,1/R]$.

For either of the original observations at 30 and 35 let $\tau$ be the turn of its two chords. Their interval evaluations give $-.355631<\tau<-.355103$ and a length ratio strictly between $1.0001$ and $1.0003$. The ratio is in the allowed interval of (3) in the cited test, since $r_-<.996$ and $r_+>1.005$. The constant curvature $2\tau/(h_1+h_2)$ lies in $(-3.32,-3.31)$, satisfying all the indicated signed restrictions. Its chord turn is exactly $\tau$. Thus the tested angle and ratio have zero residual in (3). The two constraints have been relaxed separately. This does not claim a single arc matching both prescribed lengths and turn, nor does it test signs on other arcs.

## Replacement at the center of the full motion

Write $F_t$ for the 74.9 ppm motion in its original clock units, so $F_{71}=X$. Across the changed angular pair the preceding workflow checks the real 142 links with all previously retained position changes. The four meridional cells covering $[.0686,.0778]$ give the following simultaneous upper levels by the same interval comparison procedure.

| Angular pair | Meridian cell | ppm | Accepted boxes |
|---:|---:|---:|---:|
| 0 | 34 | 74.25 | 2 |
| 0 | 35 | 74 | 2 |
| 0 | 36 | 74 | 2 |
| 0 | 37 | 74.25 | 2 |

At every point of the closed support the same local comparison tensor works for the new bridge as well, to below $74.378$ ppm, since
$$
                (1+74.25\cdot10^{-6})(1+.127058\cdot10^{-6})-1
                   <74.378\cdot10^{-6}
$$
and the lower estimate is at least as strong. Outside the support nothing changes. As in the previous proof, the strict inequalities give open neighborhoods where one local smooth tensor works. Compactness over both the old time interval and the bridge is used here. Take a smooth partition of unity on the material surface, using convexity of the inequalities in the comparison tensor. This supplies a single smooth comparison with strict margin at 74.9 ppm.

For any sufficiently small $\delta>0$ take
$$
                     \widetilde F_t=F_t+B((t-71)/\delta)P .
$$
On the support of $P$, the entire two-parameter array $F_t+\alpha P$ remains within the strict comparison and immersion bounds and has principal curvatures of magnitude below $1/.299$ when $|t-71|\le\delta$, by continuity in $C^2$ and compactness at $t=71$. For the rest of the surface the previous estimates still hold. The additional displacement everywhere is at most $.000000595$, so the same tube criterion applies to the entire modified motion. Choose the time support away from the initial pose and the previous simultaneous marked and image witness near the final pose. Both are unchanged. This proves existence for every sufficiently small time width, without a numerical lower estimate on admissible widths.

Since the modified motion actually contains $Y$, comparing two members through their common 74.9 ppm tensor bounds the full error against $H_1$ by
$$
                    \frac{2(74.9\cdot10^{-6})}{1-74.9\cdot10^{-6}}
                         <149.812\cdot10^{-6}.
$$
For the other input use the [full 120 ppm estimate against $H_0$](./R940-the-full-physical-motion-has-separated-opposite-spectral-peaks-against-its-actual-middle-metric.md) and the same bridge. Relative to $H_1$, the original positions have error below
$$
                     \frac{(120+.127058)\cdot10^{-6}}{1-.127058\cdot10^{-6}}
                           <120.127074\cdot10^{-6}.
$$
The bridge itself passes this last test with strict room, by comparing its members through $H_0$. Repeat the continuity argument with $H_1$ fixed and the original radius $.298749$. This keeps the endpoints and marked witness of that motion. The metric $H_1$ in the two fixed comparisons is identical. Refinement of either full motion toward one ppm on that metric remains open.
