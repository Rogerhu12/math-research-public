# The true screw strip gives an embedded closed torus with an arbitrarily accurate common metric

For every positive metric tolerance there is a smooth family of closed embedded tori whose complete metrics meet that tolerance relative to one static smooth metric. Both material displacement signs exceed \(0.30D_0\), and the endpoint images have a strictly positive Hausdorff separation modulo rigid motion. The tori contain the previously certified material screw strip, including all ten weighted feet. Their two closely spaced parallel regions bound their reach from above. The required radius \(D_0/10\) remains open for a thick completion.

[Actual screw strip, endpoint arrays and two signed witnesses](./R940-an-exactly-isometric-screw-annulus-with-a-closed-figure-eight-quotient-attains-both-macroscopic-signs.md)

## All pitches of the actual strip are embedded

Write \(w\) modulo \(4\pi\), \(|s|\le 7/20\), and \(0\le h\le5/4\). The immersion is
\[
X_h(s,w)=\big(r_h(w)e^{i\omega_h(s+U_h(w))},\ \zeta_h(w)+h(s+U_h(w))\big).
\]
Its metric is \(g=E(ds+l\,dw)^2+K\,dw^2\) with the same \(E,K,l\) as the linked construction. Real analyticity in space, smooth dependence on the parameter, and the signed smooth root at the unique nondegenerate maximum all follow from that construction. A genuine spatial half turn acts by \((s,w)\mapsto(-s,w+2\pi)\). Its axis is the horizontal radial line of azimuth \(\omega_h U_h(2\pi)/2\) at height \((\zeta_h(2\pi)+h U_h(2\pi))/2\).

Equal images require equal radii. Since \(r_h\) is strictly increasing in \(12/5+\sin w\), the second station modulo \(4\pi\) can only be \(w,w+2\pi,\pi-w,3\pi-w\). For the angular coordinate the directed bound over every entire strip is less than \(0.871682\) of one turn. Coincidence must therefore satisfy
\[
\Delta\zeta=0,\qquad |\Delta U|\le 7/10 .
\]
The identical-station case gives the same \(s\). Each other pair in a common strictly monotone arc of \(\zeta\) is separated unless the two material stations coincide. For reflected stations within \(\pi/8\), the intervening shorter arc lies near a fixed point \(\pi/2+j\pi\). The two zeros of \(\zeta'\) lie at \(w_*+2j\pi\), with \(|w_*|<4/5\); hence that intervening arc is strictly monotone as well.

The checker partitions pitch into 48 intervals and the transverse circle into 1,024 cells. It evaluates the three possible partners for all cells and all pitches. For a reflected interval it includes the entire reflected cell, with both endpoints. The monotone tests handle 48,840 ordered cell pairs. In each of the remaining 98,616 pairs the directed lower bound for
\[
\max\{|\Delta\zeta|,\ |\Delta U|-7/10\}
\]
exceeds \(0.64213\). The count of unresolved cells is zero. The code uses the proven rational maximizer family for \(x=-\tan(w_*/2)\). Its maximizer increases with \(h\) because \(\partial_{h^2}\log F=1/(E-h^2)\) increases with \(x\) on the established rectangle \(0\le x\le2/5\). Its maximum value increases with \(h\) by pointwise monotonicity. Exact integer bisection fixes both end maximizers. Taylor bounds and outward arithmetic enclose every primitive cell; the second half uses exact sign reversal. These calculations prove injectivity for every actual value of \(h\).

## The two boundaries and their linking number

At \(h=0\) the cylindrical chart has \(|\phi|\le1.05\). In the oriented local coordinates \((r,z,\phi)\) the projection of the middle loop is
\[
 (12/5+\sin w,\ (16/5)(1-\cos(w/2))).
\]
It is regular. Equality of its heights at two different stations forces \(w_2\equiv-w_1\bmod4\pi\). Equal radii then force the pair \(\pi,3\pi\); both branches are transverse there. Their heights in the projection direction \(\phi\) differ by \(1.4\). The two boundaries are push-offs in the chart's third direction. The width can shrink to an arbitrarily small positive value because that crossing gap exceeds \(0.7\). The projected blackboard framing and the transverse component of the vertical framing differ by a fixed quarter-turn in the normal plane. The linking number of the boundaries is therefore the diagram writhe, which has absolute value one. Equivalently, a small generic parallel diagram gives precisely two mixed crossings of identical sign at this double point. No embedded sphere contains this entire strip. The obstruction already occurs in the initial member.

## Smooth complementary annulus and the complete tensor

For the compact smooth family just certified, the normal map \((s,w,z)\mapsto X_h(s,w)+zN_h(s,w)\) is injective on one uniform box \(|s|\le L+c,\ |z|\le c\) for sufficiently small \(c>0\). The formula for \(X_h\) extends past both \(s\)-boundaries. To see uniformity, its normal-coordinate differential at \(z=0\) has full rank with a compact uniform lower bound. Pairs whose material separation stays bounded below can only collide in the limit if distinct feet of an already certified strip coincide. This gives the assertion including corners and all \(h\).

Take a fixed smooth stadium contour in the \((s,z)\) plane. It contains the straight top segment \([-L,L]\times\{0\}\) and straight bottom segment \([-L,L]\times\{-d\}\), joined at both ends by smooth turns with horizontal tangent and flat curvature jets, contained in \(|s|\le L+2d\), \(-d\le z\le0\). For example, choose a smooth angular speed from angle zero to \(\pi\), symmetric about the midpoint, flat at both ends and close to constant on the interior. Normalize the integral of the vertical velocity to \(d\) and reflect the end turn at the opposite end. The product with the closed \(w\) coordinate is a fixed smooth torus \(S_d\). Give it the restriction of the static metric \(g+dz^2\) on the material box.

On that whole three-dimensional box the map has exactly the quadratic form
\[
(g-2z\,II_h+z^2III_h)+dz^2
\]
with the Weingarten convention \(dN=-dX\,S\). If \(B=\sup\|S_h\|\) on a fixed extended strip, its bounds are \((1-dB)^2\) and \((1+dB)^2\) relative to \(g+dz^2\), for \(dB<1\). Restriction gives the same two-sided relative bound on all tangents of the single fixed torus. Choosing \(d\) sufficiently small gives any prescribed positive error, including \(10^{-6}\), on the entire closed torus and throughout the motion.

The two weighted witnesses are unchanged because their feet all lie on the retained top strip. With the earlier rigorous numbers they exceed \(2.38717896\) and \(2.14281069\). Every extra shell point lies within \((1+2\sqrt{\max E})d\le7.8d\) of the corresponding original strip. Consequently \(D_{0,\mathrm{closed}}<6.95968567+15.6d\), and the final diameter is \(<6.70169387+15.6d\). The initial diameter lower bound \(>6.95900793\) persists. For sufficiently small \(d\), both signed discrepancies exceed \(0.30D_{0,\mathrm{closed}}\) and the unmarked Hausdorff difference is at least \((6.95900793-6.70169387-15.6d)/2>0\).

Every fixed small \(d>0\) gives positive reach uniformly over the compact smooth embedded family. For two material copies of the middle station on the flat top and bottom, the separation vector is exactly \(-dN\), normal at the top. The two-foot upper bound gives \(\operatorname{reach}\le d/2\). An independent return annulus with different principal directions would need its own all-pairs geometry and common-metric verification.

[Directed all-pitch checker](../scripts/r940_enclose_all_coincidences_of_the_transverse_screw_ring_and_close_its_actual_two_boundaries.js) · [Recorded covering counts](../computations/20261212-all-pitches-of-the-embedded-screw-annulus-and-its-closed-thin-torus.json)
