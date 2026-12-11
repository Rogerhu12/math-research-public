# The entire four-turn belt, including its rim normal cones, has reach at least one

**Status.** Proved for every phase of the actual four-turn annulus and its two material boundary circles taken as one closed subset. On the $6.05$ placement the union of this belt and the two complete saddle disks also has reach at least one. All cross-time short-chord comparisons on the entire hard union are therefore satisfied. The result controls the hard pieces and leaves the reach and metric in the two free shoulders to be established. The signed smooth normal product proved in [R1777](R1777-four-alternating-cylindrical-turns-give-an-exact-closed-flat-belt-with-a-large-change-of-radius.md) did not in itself include all outward rim conormals.

## The metric-distortion criterion

For any closed Euclidean subset $A$, the reach is the supremum of radii $r$ for which every pair $P,Q$ with $d=|P-Q|<2r$ satisfies
$$
 d_A(P,Q)\le 2r\arcsin(d/(2r)).
 \tag{1}
$$
Here $d_A$ is the intrinsic length distance within that very subset. We use both directions of Theorem 1 of J.-D. Boissonnat, A. Lieutier and M. Wintraecken, *The reach, metric distortion, geodesic convexity and the variation of tangent spaces*, Journal of Applied and Computational Topology 3 (2019), 29--58, [doi:10.1007/s41468-019-00029-8](https://doi.org/10.1007/s41468-019-00029-8).

A unit-speed space arc of length $l$ with curvature at most one and total curvature $\alpha\le\pi$ has chord at least
$$
 2\sin(\alpha/2)+(l-\alpha)\cos(\alpha/2).
 \tag{2}
$$
Choose the tangent at a point bisecting its total curvature. The scalar projection of every tangent thereon is bounded below by the cosine of the intervening unsigned tangent variation. On each side integrate against $|\kappa|\,ds$, then against the remaining positive measure $(1-|\kappa|)ds$. This gives (2), also when the arc has straight pieces. The right hand side decreases on $0\le\alpha\le\min(l,\pi)$, with derivative $-(l-\alpha)\sin(\alpha/2)/2$. Consequently a chord shorter than two on such an arc forces $l<\pi$ and $l\le2\arcsin(d/2)$. We need only produce one material arc with this property for every short pair.

## Points in neighboring turns

Use the notation of R1777. Write $k$ with its actual sign on the shared plate and put $h=\sqrt{1-k^2}$, $c=(1+k^2)^{-1/2}$, $s=kc$, $B=\arccos(h/\sqrt2)$, $S=B+\epsilon/2$, $\epsilon=.0002$, $d_0=6.54$, $b=d_0/2-S/c$, and $w_*=1.043$. Two neighboring curved turns attach to the opposite ends of a single central flat panel. Its spatial longitudinal unit tangent is a fixed vector $e$. Its center section at that phase lies in the plane with fixed $e$ coordinate, and the two turns have opposite signed longitudinal displacements from that plane. This follows directly from the reflected copies of the flat panel formula in R1777, or by using $e$ and $-e$ as the outward-going tangent on the two sides.

For a point $P_i$ in one turn, follow the material line at its own constant $Y_i$ from the center section toward the appropriate turn. It first traverses a plate length $a_i=b+kY_i\ge b-|k|w_*$. Let $u_i\in[0,2S]$ be transverse distance into the cylinder from this end, and $\phi_i\in[0,2B]$ the unsigned rotation of its cross-section tangent from the end tangent. Along this traversal $du_i=c\,dX_{\rm out}$ and $0\le d\phi/du\le1$. The projection of the material longitudinal tangent on the outward-going plate tangent is
$$
 s^2+c^2\cos\phi.
$$
Indeed its ruling component is the constant signed $s$ and its remaining component of magnitude $c$ rotates by $\phi$ in the perpendicular profile plane. Thus the signed axial distance from the center plane is at least
$$
 a_i+(s^2/c)u_i+c\int_0^{u_i}\cos\phi(v)\,dv
 \ \ge\ a_i+(s^2/c)\phi_i-c\epsilon .
 \tag{3}
$$
The mass of $du-d\phi$ across the whole true turn is $2S-2B=\epsilon$. The integral against $d\phi$ equals $\sin\phi_i\ge0$, so (3) also covers the smoothed far end where $\cos\phi$ is negative. Moreover $s^2+c^2\cos\phi\ge s^2+c^2\cos(2B)=0$, giving the stated outward orientation throughout.

If $\phi_1+\phi_2\ge\pi$, adding the two axial distances shows that their Euclidean separation exceeds two. In fact R1777 (4) gives $2(b-|k|w_*)>2h+.010$. Consequently (3) gives the lower bound
$$
 2h+.010-2\epsilon+
 {\pi(1-h^2)\over\sqrt{2-h^2}}
 \ \ge\ 2h+{\pi\over\sqrt2}(1-h^2)+.0096>2 .
$$
The concave quadratic in $h\in[0,1]$ before the last positive constant has endpoint values $\pi/\sqrt2$ and $2$.

Otherwise join the labels by their straight segment in the flat development through this shared plate. The material width interval is convex. The two turns and shared plate up to their far edges form the region between two affine straight rulings in that development, intersected with the material width interval; hence the segment remains in their union. The turns do not overlap at any $Y$ by R1777 (4). On each turn the transverse coordinate $u$ is affine along the unit-speed material segment. Its space curvature equals $\phi'(u)(du/dl)^2$. Integration over the traversed portion is $|du/dl|\,\phi_i\le\phi_i$. The shared plate contributes zero. The whole arc has space curvature at most one and total curvature at most $\phi_1+\phi_2<\pi$. Formula (2) proves (1) for this pair if its physical chord is below two. No assumption that the rulings of the two cylinders are parallel enters the comparison.

## Remaining positions

Two points in one straight--turn--straight assembly admit the same straight-segment test with at most one actual turn and total curvature at most $2B\le\pi$. The whole region of such an assembly is the strip between its outer adjoining rulings, intersected with $|Y|\le w_*$. This includes neighboring panels, a panel with either of its incident turns, and same-turn pairs. Material periodicity just selects the corresponding lift.

Opposite turns are separated by the signed $p$ coordinate in R1777. On one it is $P_0+a(u)$ with $P_0=(b+A)/\sqrt2$, $a(u)\ge0$; on the opposite turn the same projection has the opposite sign. Here
$$
 A=d_0/2-ch^2S+\sqrt2 Mch\ge d_0/2 .
$$
Indeed $M\ge\sin B=1/(\sqrt2 c)$ and $chS=B\cot B+ch\epsilon/2\le\pi/4+\epsilon/2<1$, since $B\in[\pi/4,\pi/2]$. As $b>0$, opposite turns are farther than two. On a flat panel its coordinate transverse to the spatial longitudinal axis has magnitude at least $A-|k|w_*\ge3.27-1.043>2$. Opposite panels lie on opposite sides. A nonincident turn lies in a quadrant having the opposite sign of that panel coordinate, by the strict quadrant estimates of R1777. These pairs are likewise farther than two.

The foregoing cases exhaust the four plate and four turn positions, including their shared endpoints. Every pair with chord below two has an intrinsic belt path satisfying (1). This proves reach at least one for the complete closed band $|Y|\le1.04$; the same argument works up to $w_*$. In particular the conclusion includes points whose nearest belt label is on a material rim, with any allowable proximal direction.

The actual saddle disks of R1799 each already have closed-subset reach greater than one, including their edges. On [R1879](R1879-a-raised-saddle-sphere-with-two-genuine-isometric-strips-and-all-hard-rolling-balls.md) every belt-to-disk distance exceeds $2.1498$ and the two opposite disks are still farther apart. The three component tubes of radius strictly less than one are disjoint, so their union has reach at least one. If a pair of hard labels ever has physical chord less than two, it lies in a single component. That component's common intrinsic metric and (1) show that its chord at *every other time* obeys the corresponding upper bound. This closes the entire hard-label version of the obstruction that rules out the low placement in [R1871](R1871-a-cross-time-short-chord-excludes-the-low-aligned-saddle-placement.md). A completed free shoulder can introduce new nearest-point pairs and new metric constraints.

## Independent same-label sweep

Native run 48742530358 retained four fixed sampling words. Each formed the smallest and largest physical separation of each *same material pair* over the selected times, tested $r=.9,.94,.97,.997$, and retained all original local six-variable refinements. Counts below split out the class with its shortest flat material length at least $\pi r$. At $r=.997$, the smallest sampled chords in this class were:

| Sampling word | Longitudinal by transverse labels | Minimum over the sampled long class | Short pairs in that class |
| --- | ---: | ---: | ---: |
| whole | $240\times9$ | 2.01260 | 0 |
| early | $280\times9$ | 2.01518 | 0 |
| late | $320\times11$ | 2.01103 | 0 |
| edges | $384\times9$ | 2.01199 | 0 |

At all four test radii there were zero strict grid violations for every word. An unconstrained local refinement in the late word at $r=.9$ produced a margin of $7.1\cdot10^{-17}$ or less, within floating-point roundoff. The analytic result above covers every point and every intermediate time independently of the grids and the polishing procedure. The [full original reproduction record](../notes/2026-12-11-r1891-four-turn-cross-time-hard-chords.json) gives each job, original literal program, parameter and digest.
