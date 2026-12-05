# Three compact spatial points and two true hard circles exclude the expanded axial pole motion with any common metric

**已证明。** Consider the smooth wide waist and the displaced spindle disks with $S=1.02$, cut $.71$, compact pole height $1.30$ and expanded pole height $1.87$. Take the upper waist edge before its negative shoulder and the upper spindle rim before its taper. A compact completion that comes within $.030$ of each of the following three world points cannot admit this motion with reach at least $D_0/10$ and common-metric relative error below $.02470177$. The registration may vary arbitrarily inside each of the two material circles, provided both circles remain the same two material subsets at the two times. The common metric may be a general two-dimensional metric. [Moving hard pieces](R939-the-two-continuously-moving-polar-disks-carry-one-exact-metric-through-a-positive-taper-and-a-finite-ruled-belt-with-whole-hard-piece-tubes.md) · [Precise endpoint motion](R939-the-true-quarter-shift-of-the-wide-waist-and-a-shorter-polar-translation-pay-the-two-motion-bounds-at-the-same-endpoints.md)

| Compact center $10^8 X$ | $x$ | $y$ | $z$ |
|---|---:|---:|---:|
| 1 | 78008973 | 44543407 | 28076235 |
| 2 | 80544868 | 53039253 | 53475806 |
| 3 | 72668541 | 48290364 | 84372157 |

## The separation of the two complete circles

At the expanded pole each disk meridian starts horizontally. It is a unit-speed geodesic, with acceleration at most $1.40$ by the whole hard-piece curvature bound. Its length to the spherical rim is $1.02\cdot .71$. Twice integrating the vertical bound gives $z\ge1.87-1.40(1.02\cdot .71)^2/2$. The waist edge has $z=.01$. Thus every completed surface has intrinsic distance between these two entire circles at least $L=1.492874052$ in the expanded frame.

Write $\theta_0,\theta$ for the tangent angles of the original two-arc and smoothed waists on their first quadrant. The previous convolution calculation gives $\theta_0-\theta\ge0$ and $\int(\theta_0-\theta)\le e=(1/.31-.21)(.15)^2(73/449)/2<.0056$. At each arclength $u$ the $x$ coordinate is the integral of $\sin\theta$ from $u$ to the quadrant end, while $y$ is the integral of $\cos\theta$ from zero to $u$. The two coordinate errors therefore have sum of absolute values at most $e$. Reflections extend this bound to the whole circle. The unsmoothed long semiaxis is $A_0=.31+(1/.21-.31)\sin\alpha$, with $\alpha=1449\pi/18698$. Hence $D_0\ge2(A_0-e)>2.75531628$ and $r=.274$ is strictly below the required reach. [Mollified true waist and its two-arc comparison](R938-a-wider-smooth-waist-keeps-the-macroscopic-axis-gap-and-controls-its-high-angular-modes.md)

Connect the true compact waist point $u=2\pi(16/128)$, one surface point in each of the three balls and the true compact polar point $u=2\pi(12/128)$, in that order. For each consecutive pair, enclose its straight distance by the center distance plus its two endpoint radii, using $e$ at the waist and zero at the polar end. The largest of the resulting bounds is below $.382363<2r$. The reach chord–arc inequality bounds each intrinsic length by $2r\arcsin(d/(2r))$. Their sum is $U<1.45644183$. This proof permits the joining path to run anywhere on the closed surface, including across another hard piece. Only existence of a near point is required in each ball.

If both induced metrics are within $1\pm\epsilon$ of one material metric, the ratio of distances between the same two material subsets is at most $\sqrt{(1+\epsilon)/(1-\epsilon)}$. Therefore $\epsilon\ge (L^2-U^2)/(L^2+U^2)>.02470177$. The full-precision inequalities, checked with 160-bit Arb, include several distinct chains.

| Allowed distance to each compact center | Upper distance on compact surface | Necessary relative error |
|---:|---:|---:|
| $0$ (eight intermediate centers) | $<1.19596319$ | $>.21818660$ |
| $.003$ | $<1.23684110$ | $>.18595358$ |
| $.010$ | $<1.30332434$ | $>.13495657$ |
| $.020$ | $<1.38017230$ | $>.07833399$ |
| $.030$ (the three centers printed above) | $<1.45644183$ | $>.02470177$ |

The archived finite Schur field supplies these center proposals, rounded to $10^{-8}$. In particular its three source samples are each within $10^{-8}$ of the listed centers. The proof itself uses the rational centers, the original analytic cap and the integral bound for the original smooth waist. It applies also to a replacement free join, and to either the analytic or the practical taper, under its stated near-point and hard-piece hypotheses. The $.035$ chain gave an upper bound $1.49554$ and did not separate the frames. Two independent upward mirror-curve relaxations in the compact frame yielded finite trial arcs of length $1.62$ with endpoint errors below $3\cdot10^{-16}$. Their continuous relaxations gave no finite upper bound, and neither mirror arc alone provides a physical joined surface.

GitHub Actions run [47491741502, job 145585840029](https://github.com/Rogerhu12/math-research-public/actions/runs/47491741502/job/145585840029) completed the new directed computation in $.94018$ seconds. The summary SHA-256 is `df20ee8f2712a319074a478a7f06e54db5b63eeb1dcfb35920eff7cee703ee9a`. Artifact 15920444123 has 5933 bytes, SHA-256 `a16b8e4fa5e398be860e9fcf287ab31909231334536e9112733a4ddf206a5681`. [Directed computation](../scripts/r939_enclose_the_unchanged_true_waist_to_complete_polar_disk_distance_gap_of_the_five_frame_schur_world_and_both_compact_mirror_bending_ranges.py) · [Configuration](../computations/enclose-the-two-whole-hard-circles-of-the-real-wide-motion-and-their-compact-witness-neighborhood-20261205.json)
