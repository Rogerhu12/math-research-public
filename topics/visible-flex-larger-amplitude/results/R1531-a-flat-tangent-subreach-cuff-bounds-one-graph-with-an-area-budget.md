# R1531. A subreach planar cuff with a flat tangent plane bounds a single graph with an intrinsic area budget

**Proved.** Let $S\subset\mathbb R^3$ be a connected closed embedded $C^2$ surface with reach at least $r>0$. Let a simple closed $C^2$ curve on $S$ bound an ordinary bounded planar Jordan domain $U$ in a plane $P$. Suppose the inradius of $U$ is strictly below $r$ and the tangent plane of $S$ along the entire curve is $P$. One component of the cut surface, with its boundary, is a graph $z=u(x)$ over $\overline U$ in coordinates normal to $P$. For $d(x)=\operatorname{dist}_P(x,\partial U)$ it satisfies
$$
 |u(x)|\le r-\sqrt{r^2-d(x)^2},\qquad
 |\nabla u(x)|\le\frac{d(x)}{\sqrt{r^2-d(x)^2}},\qquad
 \operatorname{area}(\text{component})\le
 \int_U\frac{dx}{\sqrt{1-d(x)^2/r^2}}.                         \tag{1}
$$
No radial symmetry of the graph or of its material metric is assumed. The circular confinement result on a sphere and its arbitrary planar-domain extension are already in the [earlier R940 flat-port theorem](../../visible-flex-new-mechanism/results/R940-a-flat-port-with-radius-below-the-reach-traps-one-entire-side-of-a-closed-sphere-in-its-own-radius-ball.md), blob 8b6fc506949ba08d53ccbf539593bae35e4ac199. Here the flat tangent trace gives the global graph, pointwise slope, and area estimates, in any genus.

## Locating the side and its normals

Every $y\in\overline U$ has distance at most $d(y)<r$ to $S$, so its unique nearest-point projection $\pi(y)$ is continuous on the closed domain and fixes the boundary curve. In particular this simple curve is nullhomotopic in $S$ and separates it, by the classification of closed orientable surfaces. At least one entire side is contained in $\pi(\overline U)$. Indeed if points $p_+,p_-$ from opposite sides both lay outside that image, $\pi$ would extend the curve to a disk in $S\setminus\{p_+,p_-\}$. A path ending at these two punctures, crossing the curve just once, has mod-two intersection number one with the curve. Every nullhomotopic loop in this punctured surface has zero such intersection number, a contradiction. The original curve lies in the projected disk as well.

Each $\pi(y)$ is in $\overline B(y,d(y))$. Its horizontal projection lies in $\overline U$ since the planar open disk of radius $d(y)$ about $y$ lies in $U$. Its absolute height is at most the inradius. For a circle of radius $a$ and center $c$ the stronger inclusion $|\pi(y)-c|\le d(y)+|y-c|=a$ recovers the earlier radius-ball result. Let $S_*$ be a side supplied by the argument.

Choose a continuous unit normal $n$ to $S$ equal to the same unit normal to $P$ all along the rim. For any $p,q\in S$, the two open radius-$r$ tangent balls on opposite global sides, one based at $p$ and one at $q$, are disjoint. Indeed for radius less than $r$ they are disjoint from $S$ by the reach condition and lie in opposite complementary components; the center-distance inequalities pass to radius $r$. Using both side choices gives
$$
 |p-q+r(n_p+n_q)|\ge 2r,\qquad |p-q-r(n_p+n_q)|\ge 2r.
$$
Adding their squares shows $|n_p-n_q|^2\le |p-q|^2/r^2$.

For $q=(x,z)\in S_*$ choose a nearest planar rim point $p$ to $x$ and put $d=d(x)$. The two tangent balls at $p$ yield $d^2+z^2\ge2r|z|$. Since $|z|<r$, the smaller quadratic branch gives the first estimate of (1). Consequently
$$
 |q-p|^2=d^2+z^2\le 2r(r-\sqrt{r^2-d^2}),\qquad
 n_q\cdot n_p=1-\tfrac12|n_q-n_p|^2\ge\sqrt{1-d^2/r^2}>0.      \tag{2}
$$
Projection onto $P$ is therefore locally orientation preserving and nonsingular everywhere on $S_*$. Its boundary maps identically to $\partial U$. Every interior point of $S_*$ projects inside $U$ since projection is open there and its image lies in $\overline U$. The projection degree at any point in $U$ is the boundary winding number, of absolute value one. Preimages are finite, interior and have the same local sign, so there is exactly one. On the boundary the projection is the identity with nonsingular differential. The inverse function theorem now gives a single $C^2$ graph on the closed disk. Its normal vertical component is $(1+|\nabla u|^2)^{-1/2}$. The second part of (2) gives the slope bound and integration gives (1).

## A circular cuff and the actual compact two-disk input

For $U$ a disk of radius $a<r$, radial integration of (1) gives
$$
 \operatorname{area}(S_*)\le
 2\pi r\big[a\arcsin(a/r)-r+\sqrt{r^2-a^2}\big].                \tag{3}
$$
The [R1511 compact input](R1511-counterrotating-compact-disks-genuine-image-change.md), blob 57c953df77dc10e60467b2303bbc6172a14ac736, and its original package dd2cb3042ec90a6be5776948cfae694ba56d7c2a specify $a=.24$ and an unchanged side containing a chord of length at least $3.57$. Here $a$ is the radius of a true spatial circle. The radial flat extension carries its Euclidean material metric on the inner disk, the nonlinear flat development there is a rigid planar placement, and the compact construction carries that disk in its actual pose. The compensated material phase and the upper/lower placements preserve the circle and its flat tangent plane. See the [nonlinear rigid inner-plate development](../../visible-flex-new-mechanism/results/R940-a-two-frequency-annular-height-branch-has-a-truly-tilted-and-displaced-inner-rigid-plate.md), blob e708ac84a9b79243686535fdec5bedf2b617d797, and the [compact nonlinear disk](../../visible-flex-new-mechanism/results/R940-a-compact-thick-two-frequency-annulus-admits-an-all-angular-inverse-and-a-closed-isometric-bending.md), blob c1968c147fcf6ee846b56954e81bb997b2f95fdf.

The actual sufficiently small R1511 movie has all-time reach $>.358$. More generally, consider any replacement of the inner cap retaining its actual flat tangent rim and that exterior side at every phase. Its initial diameter is at least $3.57$. If the replacement meets the task's own all-time reach condition, one may use $r=.357$ in (1). This uses the new body's required reach itself. The preserved exterior cannot be the confined side, since its diameter is greater than $2a=.48$. At every phase the entire replacement is therefore one graph over its current planar disk, with maximum height $<.093$, maximum slope $<.909$ and area $<1.045\pi a^2$.

For the first two decimals substitute $a=.24,r=.357$ in (1) and square the positive rational comparisons. For the area bound put $k=a/r=80/119$ and $c_j=4^{-j}\binom{2j}{j}$. Dividing (3) by $\pi a^2$ gives $2\int_0^1(1-y)(1-k^2y^2)^{-1/2}\,dy=\sum_{j\ge0}2c_jk^{2j}/[(2j+1)(2j+2)]$. Its terms through $j=4$, plus the rational tail bound $2k^{10}/[11\cdot12(1-k^2)]$ from $c_j\le1$, sum to less than $1.045$ by rational multiplication.

This gives height, slope and area constraints for a changed physical cap. The earlier small-circle theorem already rules out attaching an arbitrarily long rigid lever through this cuff. The new estimates do not bound the finite reachability of the R1511 nonlinear branch or exclude changes elsewhere in a candidate.

## Provenance and limits

This is a pure geometric argument. Original complete manuscript898443504a7fd821a4d96179e35e393f3d53a949 has6971UTF8bytes and SHA-2568544ccc1eb0b2a6e8d9663c86ca19a330396ace813381301ddcb281ef8fc1823. The numerical application uses exact rational comparisons and the displayed convergent series bound, not a new numerical run. Publication executes no scientific computation. The previous sphere/planar-domain ball-trapping theorem is explicitly credited above; the present additions are the any-genus graph, slope and intrinsic area budget.
