# The two hard rims of the broad-shoulder material satisfy the chord test for paths through either cap

Use the material, hard world positions and constants of the complete R935 broad-shoulder input. Write $r=.80$, and let $L>1.77$ be the intrinsic radial length of its upper open core, including the entire free part of the returning disk. The tensor is $ds^2+D(s)^2dp^2$ with $D\ge r$ on this core. Its two complementary pieces in the closed material each admit a 1-Lipschitz map to the Euclidean disk of radius $r$ taking the corresponding rim to $r(\cos p,\sin p)$. On the additional circular annuli and the part of the lower warped core with $D\ge r$, use this radius-$r$ circle map. On the flat R937 folded plate, use its Euclidean material development and clip the radius to $r$. On the central marked graph use its actual horizontal projection. The fixed raised graph and the micro-marks have first form $I+dh\otimes dh$ in their common planar chart. These maps agree at the seams, giving the asserted global Lipschitz property on each complement for its own length distance. This construction uses intrinsic coordinates on the lower reflected copy and keeps its original angular labels.

The actual waist source `r932_common_closed_phase_flow_and_visible_stationary_caps.py`, function `wings`, has the same planar equal-arclength curve at every height $0\le z\le .26$. Its angle is independent of $z$, and its metric is $dz^2+(33/40)^2dp^2$. The true R937 lower hard collar keeps this identity. Thus the circle map on that whole waist has angular operator norm $(4/5)/(33/40)<1$ and no radial shear; its reflected copy uses the same angular label. The piecewise circle and planar maps above therefore agree on the actual seams.

For any rectifiable curve between the two core rims, let $\delta\in[0,\pi]$ be the principal angle between the two prescribed material endpoints, and let $d\ge0$ be the total angular variation while in the core. The total radial variation on the core is at least $L$: clip $s$ to 0 on the lower complementary component and to $L$ on the upper one. Minkowski's inequality gives at least $\sqrt{L^2+r^2d^2}$ from the parts in the core. Each excursion in its complement costs at least the straight chord on the radius-$r$ circle between that excursion's boundary endpoints. Rotate these chords to concatenate their signed angular displacements. The triangle inequality bounds their sum below by the single chord for their aggregate displacement modulo $2\pi$. If $d\le\delta$, that displacement has principal magnitude at least $\delta-d$, by the circle triangle inequality. The reasoning extends to countably many excursions: principal angular distance is at most $\pi/(2r)$ times each chord, so the signed displacements have absolutely convergent sum for a finite-length curve.

When $d\ge\delta$ the core contribution already gives the desired lower bound. When $d\le\delta$ the total is at least
$$
 B(d)=\sqrt{L^2+r^2d^2}+2r\sin((\delta-d)/2).
$$
On $0<d\le\delta\le\pi$, $L/r\ge2\ge d\cot(d/2)$, hence
$$
 \frac{rd}{\sqrt{L^2+r^2d^2}}\le\sin(d/2)\le\cos((\delta-d)/2).
$$
Consequently $B'(d)\le0$, and its minimum is $B(\delta)$. The complete closed material therefore satisfies
$$
 d_{\rm material}\big((0,p),(L,q)\big)
       \ge\sqrt{L^2+.80^2\delta^2}
$$
even when a shortest path leaves the annulus. The true hard poses in the broad-shoulder input have squared chord bounded by $.88^2+[.66+1.65\sin(\delta/2)]^2$; the rational angular comparison in its public solver tests this against $1.77^2+.80^2\delta^2$. The additional complement argument uses that same comparison and adds no new numerical integration. It concerns a necessary endpoint condition. The full bridge equations and the global reach of individual physical candidates still require their own evaluation.
