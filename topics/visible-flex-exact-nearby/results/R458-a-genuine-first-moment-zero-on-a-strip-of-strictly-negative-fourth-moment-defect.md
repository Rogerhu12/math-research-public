# R458. A true first-moment zero inside the negative fourth-moment strip

For the genuine regular R422 metrics and frozen R407 pair $(Q_*,C_*)$, use the normalized material average $\langle f\rangle=\pi^{-1}\int_0^\pi f(\theta)\,d\theta$ and put $d_j(t,s)=\langle (C_{g_{t,s}}[Q_*]-C_*)\cos(2j\theta)\rangle$. On the entire high strip,
$$
 d_2(1,s)<-3.1445036\,10^{-6}, \qquad -1/16\le s\le0.
$$
The endpoints of this strip satisfy
$$
  .00001231578687<d_1(1,-1/16)<.00002422041189,\qquad
  d_1(1,0)<-.00000558008 .
$$
Consequently there is an actual $s_h\in(-1/16,0)$ with $d_1(1,s_h)=0$ and $d_2(1,s_h)<-3.1445036\,10^{-6}$. Every first-moment zero on the same closed strip satisfies this fourth-moment inequality. These disks share the R422 meridian budget $1.658139$ and full shape budget $7.27$.

## The entire fourth-moment strip

Use the [true shooting and polar comparison](../notes/2026-12-06-e68bc6c3-matching-high-strip/polar.md) with translated annular coordinate $z=y-.005s$. For the corrected R427 finite primitive, form the two root pressure pairs $P\pm(.00012-.0011y)$ and $P\pm(.0000746-.00070y)$ using their own signed characteristic fields and common selected pressure. The wide and narrow root fields satisfy their R405 elliptic inequalities through the second circle $y_2=.08006859925326625$ over the whole parameter interval. The root radial corrections vanish on a neighborhood of the fixed rim. The [wide](../notes/2026-12-06-e68bc6c3-matching-high-strip/wide-overlap.md) and [narrow](../notes/2026-12-06-e68bc6c3-matching-high-strip/narrow-overlap.md) overlap enclosures include both physical circles, the angular functions, the scalar gains, the radial corrections, and the original annular weight.

The [paid inward annular comparison](../notes/2026-12-06-e68bc6c3-matching-high-strip/annulus-paid.md) verifies both signs on all 12338 radial leaves, all angles and the closed parameter interval. Its actual additional physical area is below $4.99625559\,10^{-8}$. The two signs have minimum net surpluses exceeding $4.5626301\,10^{-7}$ for wide roots and $2.3651182\,10^{-7}$ for narrow roots. Both pairs therefore permit the scalar shifts and R405 minimum/maximum joins on the inner overlap and the polar overlap. The strict-cut comparison preserves the prescribed pressure at the actual rim.

For the narrow pair this gives the sign-free pointwise pressure cost $2(.0000746)/(\pi a_*)<.000041304002538$ for the normalized fourth cosine. The [rim receipt](../notes/2026-12-06-e68bc6c3-matching-high-strip/narrow-root-receipt.json) encloses the complete quadratic material pressure moment, divided by $a_*$, between $.003024875577848$ and $.003024894580439$. The uniform R427 true-input price is $.00001059279673$ and the frozen donor moment is at least $.0030799358833203273$. Using the unrounded fixed-point quantities gives $d_2<-3.1445036145319\,10^{-6}$.

## First moment at the left high endpoint

The wide global barriers give a narrower centered comparison for a weak projection at $s=-1/16$. Put $y_1=.04000786875623167$. The wide overlap calculation bounds the difference of the exact root fields on the symmetry axis by $.819378\,10^{-6}$ through $y_1$, the earlier angular scalar oscillation for either sign by $.004635\,10^{-6}$, the first-circle oscillation of each root trial relative to the actual annular trial by $.249842\,10^{-6}$, and the root radial correction before this circle by $.230012\,10^{-6}$. Apply the symmetry-axis and angular comparison of [R457](R457-a-genuine-first-moment-zero-on-a-strip-of-strictly-positive-fourth-moment-defect.md) to these same wide fields. Centering the true R427 primitive oscillation $\Delta\le.10920409\,10^{-6}$ gives
$$
 \epsilon_1\le
 [(.819378+2(.004635+.249842))/2+.230012+.10920409/2]\,10^{-6}<.949\,10^{-6}.
$$
For the earlier root projection the bound is $[.819378+2(.004635+.249842)+2(.230012)+.004635+.10920409]10^{-6}/\pi<.61\,10^{-6}$. The global exterior barriers with a constant shift at $y_1$ then enclose the true potential with width $\epsilon_1+\int_{y_1}^y a(w_0+\rho p)$. These estimates incorporate the complete frozen primitive.

Use the weak identity and determinant energy from [R455](R455-two-negative-true-cosine-moments-on-the-same-high-double-pulse-disk.md), with its sine-squared averaging weight on the physical band $[.08,.5]$. The [endpoint integral](../notes/2026-12-06-e68bc6c3-matching-high-strip/weak-left.mjs) covers 2183 closed radial leaves from $y_1$ through $.5$, splitting at every trial or original-weight knot. The additional $p$ is bounded on each group by the most recent left value in the decreasing [annular trace](../notes/2026-12-06-e68bc6c3-matching-high-strip/annulus-paid-receipt.json). The [root projection](../notes/2026-12-06-e68bc6c3-matching-high-strip/weak-left-root.mjs) uses 32 interval subpanels on each of 396 root leaves. The annular quadrature uses 1024 angles, the fourth-derivative trapezoidal error, and 24 radial subpanels per leaf.

| Normalized observer or cost | Outward enclosure |
|---|---:|
| Signed root, rim and annular reference combined | $[-.04724770467429,-.04724756917967]$ |
| Linear interior cost | $<4.761481\,10^{-6}$ |
| Determinant-energy cost | $<.468136\,10^{-6}$ |
| True-root cost | $<.065329\,10^{-6}$ |
| True-rim cost | $<.014912\,10^{-6}$ |

The [final aggregation](../notes/2026-12-06-e68bc6c3-matching-high-strip/weak-left-sum.mjs) uses the unrounded enclosures, its final pads, and the frozen donor interval $[-.04726647973123653,-.04726533032148238]$. It gives the positive endpoint stated above. A second physical band $[.045,.56]$ gives $d_1>.00000795838$ independently with the same paid weights. The [two receipts](../notes/2026-12-06-e68bc6c3-matching-high-strip/weak-left-paid-receipt.json) record both actual observers in [run 47589086785](https://github.com/Rogerhu12/math-research-public/actions/runs/47589086785). At $s=0$ the negative endpoint is the same frozen high center already proved in R455. R412 continuity supplies the interior zero.

R457 and this result give opposite fourth-moment signs on two genuine first-moment zeros belonging to different parameter slices. Establishing a common zero of both moments requires controlling their intervening zero set or the boundary degree of a two-parameter region. The higher circular rows and the full-function equality remain open.

## Reproduction

The published high-annulus workflow rebuilds each of its 24 short transfer summaries from the pinned Node 24.22.3 trial and joins them with `annulus-join.mjs`. Its final JSON line equals the annular receipt. Regenerate the endpoint inputs and observer pieces with the high-left-weak workflow, preserving its distinct pinned Node versions for the pressure and annular selections. In the high-strip notes directory the last step for the principal band is

~~~sh
node weak-left-sum.mjs annulus-paid-receipt.json "$WORK/root.json" \
  "$WORK/outer-0.json" "$WORK/outer-1.json" "$WORK/outer-2.json" "$WORK/outer-3.json"
~~~

Here each outer file is the JSON line returned by `weak-left.mjs TRIAL GEOMETRY outer PART 4` for the corresponding part, and the root file is the JSON line from `weak-left-root.mjs RESAMPLED GEOMETRY`. Substituting the four broad-band lines reproduces the second observer.
