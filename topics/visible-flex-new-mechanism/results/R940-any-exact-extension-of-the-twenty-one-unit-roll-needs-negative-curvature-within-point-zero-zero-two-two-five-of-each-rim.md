# Negative curvature within .00225 of both seams in any exact common extension

The first two return turns at three times already force a region of negative curvature in **any exact extension of the given motion**, irrespective of the genus. This also rules out continuing the [closed thick midpoint construction](./R940-a-complete-thick-midpoint-sphere-on-the-exact-annulus-by-lifting-a-planar-profile.md) with its own fixed metric. It does not rule out changing the unknown disk or the return and does not quantify a nonzero Gram tolerance.

Use the endpoint data of the [continuous family](./R940-the-twenty-one-unit-rolling-annulus-closes-exactly-and-stays-embedded-throughout-the-motion.md) at indices $172032,344064,688128$ of denominator $688128$. In the computation below marker takes the same node for both ends of each predictor, retaining the entire transverse correction. The last two columns give the actual **material** endpoints at $v=.24$ of the two turn intervals. Each is computed by the interval operation $4.11/\cos t+s-.24q$ with $s$ the indicated relative midline label. The signs of mean $k$ give those of the $uu$ form up to the same overall choice of normal. The open turns have nonzero curvature even in the interiors of their ramps.

|offset|turn|mean coefficient|slope|start on seam|end on seam|
|---|---:|---|---|---|---|
|0.1075|1|[-0.48996, -0.48995]|[-0.57289, -0.57288]|[4.38535, 4.38537]|[5.00959, 5.0096]|
|0.1075|2|[0.04825, 0.04827]|[0.03194, 0.03195]|[5.01191, 5.01192]|[5.63614, 5.63615]|
|0.215|1|[-0.74475, -0.74473]|[-0.63402, -0.63401]|[4.46123, 4.46124]|[5.06995, 5.06996]|
|0.215|2|[0.24591, 0.24593]|[0.35256, 0.35257]|[5.07215, 5.07216]|[5.68087, 5.68088]|
|0.43|1|[-0.83357, -0.83356]|[-0.49765, -0.49764]|[4.65646, 4.65647]|[5.22298, 5.22299]|
|0.43|2|[0.70245, 0.70247]|[0.69318, 0.69319]|[5.22514, 5.22516]|[5.79166, 5.79168]|

In the top rim coordinates $u,\eta=v-.24$, the entire seam segment $5.05\le u\le5.20$ belongs to the second positive turn at $.1075$ and the first negative turn at $.43$. The two phases have opposite nonzero signs on one-sided neighborhoods of this interval, with constant ruling slopes of absolute value less than $.75$. The half-width here is exactly $.24$.

At $.215$ use the two consecutive turns. Write $\Delta=q_2-q_1>0$ and take interior labels at the same positive midline distance $d$ from the two ends of the gap. The intersection coordinates are
$$
 h_d=.24(\sqrt{1+.0016/\Delta^2}-1)+(.002+2d)/\Delta,\qquad
 u_d=u_{\rm end,1}-d-q_1 h_d
$$
in the sense that the intersection is $(u_d,h_d)$. By the table $h_0$ lies strictly between $.00220$ and $.00225$ and $5.070<u_0<5.073$. For instance one can rationalize the first term as $.000384/(\Delta(\sqrt{\Delta^2+.0016}+\Delta))$. These strict bounds hold for all sufficiently small $d>0$, with the two entry labels in the given interval.

Apply the [three-phase theorem](./R940-two-bending-signs-and-a-third-phase-intersection-force-intrinsic-negative-curvature-at-controlled-distance.md) with $b=.75$ and $H=.00225$, translating the center of the base to $u_d$. A negative curvature point must lie within intrinsic distance $.00225$ of this seam segment. Equivalently its distance to the limiting point $(u_0,.24)$ is bounded in infimum by $h_0$, by passage to $d\downarrow0$. If the material surface retains the whole annulus this point must be outside that annulus, because the latter is flat. The same argument applies on the opposite rim by the fixed half turn. In the thick midpoint sphere the flat cylinder reaches $|v|=2.25$. The required negative curvature is impossible there; even [ruling propagation alone](./R940-a-flat-physical-continuation-stops-before-two-prescribed-ruling-families-can-intersect.md) rules that metric out.

The table uses the [translated-center calculation](./R940-both-translated-sheets-of-the-exact-moving-annulus-are-separated-and-bound-the-initial-diameter.md) with the same input, output and hashes.

## Excluding matched analytic collars

On the whole closed parameter interval $[.1075,.43]$ the recorded upper bound on the first mean coefficient is $-0.48995$ rounded up. This uses the first turn in the original predictor boxes before any additional subdivision, taking center plus radius in every box from index 172032 onward. Thus the first turn always has a genuine open taper at its right end. It is always followed by an open straight piece since its material gap has length at least $.002$ after the slope correction at the rim. The table puts the right endpoint below $5.05$ at one time and above $5.20$ at the other. By continuity it sweeps every intervening label.

Apply the [sweeping-end theorem](./R940-an-end-of-a-turn-sweeping-a-seam-kills-the-curvature-series-in-a-class-of-radial-extensions.md) on that open interval. An analytic common metric in a free geodesic chart, with all the directional trace conditions of that theorem, cannot extend over the rectangle $5.05<u<5.20$, $0\le h<.00225$. Indeed analyticity from the free side would make the whole rectangle flat, with the original Euclidean coordinates because the initial data give $J=1,J_h=0$. The two actual third-phase rulings already intersect strictly within it. This conclusion needs the trace hypotheses and makes no analyticity assumption on the original tapers across their knots.
