# Three genuine pieces going past the crossing height with an identical metric and radius .898 against the entire old surface

Use the [real three-phase data](./R940-any-exact-extension-of-the-twenty-one-unit-roll-needs-negative-curvature-within-point-zero-zero-two-two-five-of-each-rim.md) at offsets $.1075,.215,.43$. Set
$$
 m=5.071365,\qquad x=u-m,\quad y=v-.24 .
$$
Add material to the upper edge within $|x|\le.000005$, to height $.002230$ over $|x|\le.0000045$, tapering by the clamped quintic step to zero at the ends. Add its half-turn copy on the lower edge. These are additions to the original [continuously closed band](./R940-the-twenty-one-unit-rolling-annulus-closes-exactly-and-stays-embedded-throughout-the-motion.md), without any other new pieces. At these three phases all the following hold.

* The common metric extends exactly, with strict negative curvature where $y>0$. The new maps are $C^2$ embeddings. All pairs on the resulting surface with boundary satisfy both ordered ball tests at radius $.898$.
* The former flat intersection lies below the new top and at a label on the **full-height** part. This second assertion uses the unrounded endpoint enclosures as detailed below. The two old entry points do not belong to the short base of the addition. The construction does not supply an extension through these endpoints.

## Metric and actual labels

Use the metric $dx^2+(1+x^2y_+^4)dy^2$ and maps from the [analytic rectangle construction](./R940-one-analytic-negative-metric-continues-both-signed-cylindrical-data-and-a-straight-gap-over-a-finite-rectangle.md). By the three-phase table the first and last offsets have genuine constant nonzero cylindrical data on this base, well inside their plateaus. The distance in the longitudinal ruling coordinate to the nearest turn end exceeds $.05$, whereas the ramps have length $.00072$. Their actual $k$ for the local construction is the signed second form entry including the factor $L/(L-.00072)$, with $L$ the turn length. It satisfies the hypotheses by that table and the old curvature bound. At the middle offset this base is strictly inside the straight gap. Hence the three maps join the actual annulus and have the asserted common metric. The old straight material need only be used locally to match at the base.

To locate the limiting intersection more precisely use the unrounded intervals of the [center calculation](./R940-both-translated-sheets-of-the-exact-moving-annulus-are-separated-and-bound-the-initial-diameter.md). At $.215$ the end of turn one is in $[5.06995814,5.06995889]$, and $-q_1$ is in $[.6340104,.6340127]$. The formula there gives $.00222435<h_0<.00222442$. Consequently the intersection label lies in $[5.07136840,5.07136921]$, as claimed. Nearby pairs of interior rulings with sufficiently small positive distance into the tapers still have their formal intersection in this window.

## Separating remote old feet

The [script](../scripts/r940_separate_all_remote_feet_of_three_physical_neighborhoods_across_the_sweeping_gap.cjs) and [parameters](../computations/20261211-far-feet-of-the-three-real-negative-wings.json) for run 48693786738 reuse the center script and family.json of run 48682877983 with SHA-256 7a0ff8592946a376f90b923d4cfbe8eabe03910d568466e55a95d4033fef491a. Run Node with the parameter path followed by an output directory. The SHA-256 of remote.json is c7aaea0744dfc6d6decfe1711438f17e6602b656c2841ddd963350b615b4231e.

For each offset enclose all old base positions $P$ in the window. Exclude from remote testing just turn one, turn two and their separating gap. The following distances are lower bounds rounded down, with the last column comparing to the **other base**, including its whole range of labels.

|offset|other return patches|two plates|curved core|other base|
|---:|---:|---:|---:|---:|
|0.1075|0.5586|0.8968|3.2368|2.8644|
|0.215|0.5912|0.7821|3.1168|3.5997|
|0.43|0.4095|0.3936|2.7355|5.1911|

Here are the enclosure details. The old three-phase table identifies the base inside the three indicated patches. Use their upper edges at dyadic depth eight. All interior turn cuts are still within the true plateau since $L/256>.00072$. Reject a cell only by separation of the longitudinal material intervals at the two edge vertices from the input label range after subtracting $4.11/\cos t$, with an extra $10^{-8}$ buffer. Cover each remaining edge by a ball at its first vertex using the center distance of its two estimated vertices plus both positional errors, including the interpolation allowance on the cell. The three phases use respectively one, two and one ball. Cover the other return patches at dyadic depth five by coordinate boxes of their four vertices enlarged by vertex errors, allowing also the positional interpolation radius. Test box distances to the base balls. Use the original half-plane support test on the base balls and their half turns at zero shift, and the axial upper level $-2.35$ for the curved core. Test the half-turned base balls also directly. As in the cited calculation, square roots have squared residual below $10^{-11}$, with $10^{-5}$ reserved in lengths. The use of an upper length for the edge ball adds a further $.00003$ after the subtraction of $10^{-5}$. All these operations include the full transverse correction.

## Ordered balls for all pairs

Use $R=.898$ and $k=1.059$. A new point $P'$ at height $y$ on its vertical material line from $P$ has displacement $e=P'-P$ of norm at most $1.001y$. Denote their normals by $n',n$. The shape bound $1.06$ and the metric of the rectangle give
$$
 |n'-n|\le1.062y,\qquad
 |e\cdot n|,\ |e\cdot n'|\le .532y^2
$$
by integrating the normal change against the tangent. Old-old pairs already satisfy the [stronger comparison at $.92$](./R940-both-translated-sheets-of-the-exact-moving-annulus-are-separated-and-bound-the-initial-diameter.md). Adding the two squared opposite-center inequalities there gives $|n-n_Q|\le |P-Q|/.92$ for old $Q$.

For $d=|P-Q|\ge.39$, passing to $P'$ in either ordered inequality costs at most
$$
 2(1.001)dy+2R(.532y^2+1.09dy)<.023d^2<(1-R/.92)d^2 .
$$
Indeed at the fixed foot use $|e\cdot n_Q|\le .532y^2+1.001yd/.92$. At the moving foot use the change in its normal. The original ordered tests thus give the conclusion and the new chord is nonzero. This covers all the remote old feet. Points on opposite additions are separated by more than $2R$ by the last column of the table. Two points on the same addition are already covered by the local rectangle theorem.

Consider old $Q$ among the two turns and their gap with $d<.39$. In their developed coordinates the material length from $P$ to $Q$ is less than $.4$. To see this, the union is a convex trapezoid between the outer ruling lines clipped by $|v|\le.24$. The table and the slope bounds show that the length is less than $2$ even before using the chord constraint. A straight segment of length $l$ maps to a unit-speed curve of curvature at most $k$, so its chord is at least $2\sin(kl/2)/k$ by midpoint tangent projection. This proves the sharper claim. We will also use that on such segments of length $l<.5$ either endpoint normal has chord component bounded by $(1-\cos kl)/k$. This follows by integrating the tangent's normal component bounded by $\sin(ks)$ at distance $s$ from the endpoint. Together these estimates give both ordered tests at radius $1/k$.

**Cylindrical phases.** First consider the reference point $A$ from the unchanged plateau cylinder at the new label. There exists a straight developed segment from that label to $Q$ with the old two-turn map continued along the segment. To check this, keep the linear inequalities of the two outside rulings. Both endpoints still obey them, and the only possible conflict is between the inside rulings. At $.1075$ their gap $.00231$ or more at the seam decreases at rate at most $.605$, so it stays positive. At $.43$ it is positive up to height $.00180$. Above this height the segment has traversed less than $.20$ of the way to $Q$, so its label is below $5.072+.20(.4)<5.153$. Both inside lines there are to its right, beyond $5.22$. Thus in the region of possible overlap one uses only the first cylinder, agreeing with the ordinary two-turn definition lower down. The three pieces join with their full second jets. The continued segment has length less than $.403$ and curvature at most $k$. In particular $l_0=|A-Q|\ge.98y$ and both orders hold with $1/k$.

Write $a$ for the reference normal. The actual rectangle has shape matrix within $10^{-6}$ of the reference in its orthonormal frame, by the majorant calculation. Along each vertical line the frame connection coefficient in coordinate speed has magnitude $|H_x|$, where $H=(1+x^2y^4)^{1/2}$. Using $|H-1|<10^{-18}$ and $|H_x|<10^{-14}$ gives a difference below $4\cdot10^{-6}$ in the skew frame generators. Integrating the relative frame rotation, then integrating the position, gives
$$
 |n'-a|\le 5\cdot10^{-6}y,\qquad |P'-A|\le 5\cdot10^{-6}y^2.
$$
Consequently either test loses less than $.00003l_0^2$, by expanding the squared chord and the two scalar products, less than the margin $(1-Rk)l_0^2$.

**Middle phase.** Use the reference affine extension of the plane of the gap. Against a point $Q$ of the gap use the reference point unchanged. Against a point of either adjacent cylinder use the plane of the gap as the straight continuation of that cylinder. To be on the planar side of its end ruling, shift the reference label only if needed, horizontally to the nearest point with the same $y$ on that ruling. The shift has size at most $.000015$, since
$$
 5.06996+.63402(.002230)-5.071360<.000015,\quad
 5.071370+.35257(.002230)-5.07215<.000015 .
$$
Any nonzero shift requires $y>.00218$. Only the selected turn and its adjacent plane are used in this comparison. Call the resulting point $A$ and its normal $a$. The segment argument again gives both tests at $1/k$, $l_0=|A-Q|\ge.98y$ and $|a-n_Q|\le 1.09l_0$.

For the explicit rotating-plane solution the normal change from $a$ is bounded by $y^3/3+|x|y^2<.000003y$, and the position change from the unshifted plane by $|x|y^3/3$. With $f=P'-A$ this yields
$$
 |f|<.0071 l_0,\qquad |a\cdot f|<10^{-7}l_0^2,\qquad
 |n_Q\cdot f|\le |a\cdot f|+1.09 l_0 |f|.
$$
The middle bound uses that the horizontal shift is tangent to the gap. The loss at the fixed foot is at most $2l_0|f|+2R|n_Q\cdot f|<.029 l_0^2$. At the moving foot replace the normal component in this bound by $|a\cdot f|+|n'-a|(l_0+|f|)$, also sufficient. Both losses are below $(1-Rk)l_0^2$. Each comparison also keeps the new chord nonzero. This proves embedding and both ordered inequalities on the entire enlarged annulus at the three phases.

This is a strip of positive width past the first forced negative-curvature scale, with global control against both sides of the old surface. The strip covers only part of the crossing triangle and leaves gaps between the three time neighborhoods. In particular, at intermediate phases an end of a taper passes across this very window.

## Open time neighborhoods with the same domains

One can use the very same new metric and fixed height on three **positive-length** closed phase intervals about the selected offsets (one-sided at the endpoint), simultaneously with radius $.8979$. Indeed the strict plateau and gap inclusions persist by continuity with positive distance from any knot. The local series for either cylinder depend continuously on the input positions, frames, slopes and nonzero curvatures in spatial $C^2$, by the common majorant on a larger rectangle and continuous dependence of the compatible frame equations. The straight formula has the same continuity on the gap. The strict intersection location in the middle window persists on a possibly shorter interval.

For uniform ball control suppose new violations exist arbitrarily close to one of the three phases. A limiting pair of different labels is impossible by the $.898$ result, since reducing the test radius yields strict slack, and the limiting immersion is injective. For merging labels use the local $C^2$ extensions of the surface at the limiting pair. Where the additions join the top edge at zero height these extensions exist on a fixed neighborhood using the corresponding local cylinder or plane below and the rectangle solution above. The limiting quotient is bounded by the absolute curvature bound $1.06<1/.8979$ by Taylor expansion, and uniform local immersion excludes coincident points. At unrelated outer edges the originally varied annulus already has the asserted control. Compactness proves the claim. The intervals here are existential, without a numerical lower bound on their lengths.
