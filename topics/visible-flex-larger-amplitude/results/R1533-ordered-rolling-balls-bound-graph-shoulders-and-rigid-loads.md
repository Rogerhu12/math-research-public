# R1533 — Ordered rolling balls exclude specified graph shoulders and long high loads

**已证明，限于真实水平图肩。** Let an upper shoulder, with its actual inclined inner planar germ (or its virtual planar filling), be a $C^2$ graph over a horizontal disk. Its outer open collar is horizontal. An intrinsic/material reparametrization cannot repair any of the geometric exclusions below. Shoulders with overhangs are not excluded.

The first test excludes four of the eight actual tilted-disk words from run48428714867. A second, coordinate-free aperture theorem explains why a high graph shoulder cannot carry the proposed long axisymmetric shaft while meeting the task's own whole-body reach. These are necessary geometric conditions, not obstructions to all upper shapes or to the full research goal.

## 1. The two balls must have the correct vertical order

For a graph on a horizontal closed disk with horizontal exterior germ, extend by its constant height outside. If its curvature is strictly below 1/t, R25 gives an injective signed tube of radius at least t. Equivalently a completed embedded graph with reach>t has open interior and exterior tangent balls of radius t. On every horizontal point in the intersection of the ball projections and the disk, the whole vertical interval of the interior ball lies below the graph and the interval of the exterior ball above it. Indeed each projected footprint intersected with the base disk is convex, and the height ordering holds at the original tangency and cannot reverse without a crossing. The same holds by continuing the graph as its outer constant. Thus whenever horizontal centers are separated by dxy<2t and their midpoint is inside the graph domain, their vertical separation (exterior center less interior center subtracted) is at least sqrt(4t²−dxy²). Equality is allowed in this bound. Disjointness of balls in three space by itself permits the opposite ordering.

In the registered hardware with cap plane obtained by inclination beta around the y axis and center (d,0,H), the point p=(d,ri,H) belongs to the true inner plate, with upward normal (sin beta,0,cos beta). The ordinary horizontal cuff has radius rc, height zr=b(1+.05π/2). The initial waist has radius w=rc+b(1+.05π/2), hence D0>=2w. Take t=floor(1000(rc+b)/5)/1000, so a putative D0/10 tube is strictly larger than t. The projected interior ball center is (d−t sin beta,ri), at radial distance at least ri; its squared radius is bounded above by (|d|+t)^2+ri². If this upper bound is <rc² and rc−ri<2t, the nearest exterior cuff normal has horizontal center within 2t. For the interior center height H−t cos beta and the exterior center height zr+t, the inequality H>2t+1.08b forces the reverse height order, a contradiction. This test only needs pi<3.2. It can exclude all graph shoulders with those hard pieces at the initial time without considering a particular fitted height or material motion. A shoulder with overhangs does not have the asserted graph order. A word failing this *test for exclusion* remains unclassified.

The binary64 hard variables are read as exact dyadic rationals, without using any fitted data. The ordered margin vector in the receipt is 10^6 times ((rc+b)/5−t, 2t−(rc−ri), H−2t−1.08b, rc²−(|d|+t)²−ri²), rounded down to integers. The four original words numbered 2,4,6,7 have all four margins strictly positive. The other four get no exclusion. The hard receipt is blob 926a45bb1beb7eb8cf04aa878025c43684cdfd93, with each genuine orientation and dimensions given by result.best[i].o.

For the four excluded original word indices, the exact lower bounds for the four strict margins, multiplied by $10^6$ and rounded down, are:

| Word index | $(r_c+b)/5-t$ | $2t-(r_c-r_i)$ | $H-2t-1.08b$ | $r_c^2-(|d|+t)^2-r_i^2$ |
|---|---:|---:|---:|---:|
| 2 | 498 | 29604 | 724344 | 951529 |
| 4 | 741 | 61408 | 573899 | 955007 |
| 6 | 577 | 57198 | 668324 | 1329628 |
| 7 | 987 | 144546 | 926695 | 765149 |

All entries are positive exact integers, so no floating comparison to zero or unvalidated trigonometric evaluation is used. The other four original words fail this sufficient exclusion test and remain unclassified by it.

## 2. A general aperture and rigid-load height bound

Let the free shoulder together with its inner planar germ and virtual inclined planar disk be a C² graph over the closed horizontal disk of radius R. Assume its open outside collar is horizontal at height z0. Virtual filling is allowed when the physical inner load has been replaced: the filling disk is exactly the same plane as the open physical germ, its horizontal projection fills the corresponding inner ellipse, and its curvature is zero. Assume |II|op ≤ 1/τ throughout this filled graph, as required of the physical shoulder by whole reach ≥τ. The physical inner cuff bounds a disk of radius a in that inclined plane, with center at height H. The closed body has two ordinary outer cuff points ±R e along any horizontal diameter with the same upward vertical unit normal. Suppose H−z0>2τ.

Choose a horizontal in-plane diameter of the inner circle, perpendicular to the horizontal part of the inner upward normal n. Among its two endpoints choose p such that the horizontal length of the normal-center projection c=p_xy−t n_xy is at least a. This is always possible: c contains ±a in one unit direction plus the same translation vector for both endpoints, so the mean squared norm of the two choices is at least a². The two endpoints have identical height H. For every 0<t<τ the top and bottom parallel disks of the filled graph are single graphs over exactly the original base disk, by R25 after extending constantly outside its horizontal collar. In particular c is in the open base disk for the chosen inner point p, without any a priori restriction on its horizontal offset. This also follows from the degree-one positive Jacobian of the projected signed parallel, which fixes the entire outer boundary pointwise. Consequently d=R−|c| is nonnegative. Choose the nearest outer boundary point q to c, with arbitrary azimuth if c=0. Its exterior normal ball center projects to q. If d<2t, the horizontal midpoint of c,q belongs to the planar disk and to the interior of both projected balls of radius t. At that midpoint the upper portion of the first (interior) ball must lie below the graph and the lower portion of the second (exterior) ball above it. This is impossible: even their center heights are in reverse order since H−t n_z≥H−t>z0+t. Thus d≥2t and a≤R−2t. Letting t increase to τ gives

    a ≤ R−2τ.

This also handles the apparent branch in which the extrapolated horizontal center lies outside the base: for t<τ that branch contradicts R25 directly, and for t=τ the limit of the count applies. The argument is specific to the horizontal graph shoulder and high center. It does not use, or imply, common metric on the shoulder.

If D is the actual initial diameter and τ=D/10 is available, two interior radius-t balls tangent at the opposite ordinary outer points have centers separated by 2R. They fit in the closed bounded inside of the initial embedded sphere; the diameter of that inside equals the boundary diameter (a diameter endpoint cannot be interior, since it could be displaced a little farther). Their combined diameter is 2R+2t. Taking t↑τ gives R≤D/2−τ=4τ. In particular a≤2τ.

Now take a surface of revolution used as the rigid load on the inclined plane, with axis perpendicular to that plane through the center, generated from the outside circle toward the pole. Assume a nonzero planar collar, and let θ be the signed meridian tangent angle relative to the inward horizontal direction. Before a first vertical tangent its radius decreases strictly since dr/ds=−cos θ<0. The azimuthal and meridian principal curvatures have magnitudes |sin θ|/r and |dθ/ds|. In particular d(sin θ)/dr=−dθ/ds, so sin θ is 1/τ-Lipschitz in r as long as there is no vertical tangent. If the first vertical tangent occurred at radius v>0, it would have |sin θ|=1, hence v≥τ from the azimuthal curvature. Let a0<a be any interior radius in the open outer flat collar. Since θ=0 at that radius, the meridian curvature gives a0−v≥τ. Thus a>a0≥2τ. This contradicts the bound a≤2τ. A vertical tangent on a regular rotational pole is also excluded by the pole's horizontal tangent plane. Negative meridian excursions and either sign of the first vertical tangent are both covered.

For a smooth complete rotational pole in the resulting nonvertical cap, sin θ=0 at r=0 and at r=a0. Hence for 0≤r≤a0, |sin θ(r)|≤min(r,a0−r)/τ<1. The total axial height gain along the graph satisfies

    |z(0)−z(a)| ≤ 2τ [1−sqrt(1−(a0/(2τ))²)] ≤ 2τ.

Indeed |dz/dr|=|sin θ|/sqrt(1−sin²θ) and the displayed bound is the integral of this increasing function of min(r,a0−r)/τ. It remains valid if the meridian rises and falls along the way. This bounds the axial height of this load, and excludes a long vertical shaft under the stated high-graph assumptions. It does not bound the full material minimax, other upper shapes or a non-graph shoulder.


## 3. Five actual rigid-crown inputs also require a non-graph shoulder

The five surviving physical crown placements from run48436580429 are different inputs from the eight tilted-disk words above. Their true intermediate planar cuffs admit the virtual planar filling of Section2, regardless of the upper crown's own overhang. Let the selected minimal physical fields be $(a,R,H,b,d)$. Their exact binary64 values and original vector indices are retained in [the parameter file](../scripts/r1533/r1533-signed-cap-hardware-parameters.json). No optimized shoulder is used in the test.

For these five words the original integer kernel used a different, deliberately outward rounding:
$
t_{\rm milli}=\left\lfloor
\frac{\lfloor1000R\rfloor+\lfloor1000b\rfloor}{5}
\right\rfloor,\qquad t=t_{\rm milli}/1000.
$
The actual waist gives $D_0/10\ge w/5>(R+b)/5\ge t$. Its three integer lower margins were:

| Crown index | $1000t$ | $1000[2t-(R-a)]$ | $25000[H-2t-1.08b]$ | $10^6[R^2-(|d|+t)^2-a^2]$ |
|---|---:|---:|---:|---:|
| 0 | 968 | 75 | 42408 | 8246897 |
| 1 | 969 | 49 | 23090 | 9723251 |
| 2 | 969 | 49 | 21865 | 9723251 |
| 3 | 953 | 244 | 32001 | 7873044 |
| 4 | 968 | 75 | 32783 | 8246897 |

The displayed entries are conservative lower bounds, formed from separate inward/outward thousandth bounds before subtraction and squaring. All are positive. Section1's ordered-ball contradiction therefore excludes every graph shoulder on all five frozen hard inputs. Their already constructed spatial overhanging shoulders are outside this exclusion. A finite hard-hardware screen did not by itself qualify a graph or an isometric shoulder.

The literal original producer is crown_ordered_ball_check.js in package9cf8edd480afa25c418215bbfc74a73c03dce422,1977bytes; its arithmetic used DataView and BigInt in the original V8 execution, not an Actions job. It reads the exact binary64 words, preserves the indicated floor conventions and uses no trigonometric approximation. The main parameter reader preserves both original recipes separately; it is an administrative adapter, not a new scientific budget.

The original crown-hardware run was48436580429/job148776873967, with source727445130542e730f00fb09bac33029ec339e772,5776bytes, and complete return6e0f80276f24557ed1df70e0c355eaacfc3cfcc1,5084bytes. Its actual rule read was2026-12-10T00:05:56.598053725Z on dfc376b1a0e1978cb2cc74c8bc3baa159f96a312; all three README differences were empty. The two initial inputs with different heights remain distinct physical words.

## 4. Exact input and original execution scope


The original hard words are the actual physical parameter vectors at result.best[i].o in source receipt926a45bb1beb7eb8cf04aa878025c43684cdfd93 (7369bytes), from run48428714867/job148749186264. Its actual rule read was2026-12-09T23:15:48.368437362Z on2f1c7d06f8c41e6747ee03036b7ddd9f7287d143, with three README differences empty. The body being excluded is every possible graph shoulder with these exact binary64 physical parameters and the displayed outer hardware, not a particular optimizer's output surface.

Original proof and rational test package6b020b86282dc7c1f6d409fa419ba5f3936e0efa is4507UTF8bytes. Its Python fractions.Fraction test ran in a temporarily recovered local terminal; there is no invented Actions run for that rational computation. It interprets every stored binary64 physical input as its exact dyadic rational. The theorem's four comparisons and printed integer lower margins can also be verified by rational multiplication directly. The aperture and axisymmetric-height appendix4f09dc9c9fecf84920322286dbb7d24fea5702f1 is5039UTF8bytes and is purely analytic. Neither is rerun for publication.

The graph parallel-map argument is the already registered R25/R27 argument; R1525 applies it to a specific fixed receiver. Older R1031/R1062/R1064/R1066/R1523 tests inspect genuine three-dimensional tangent-ball distances. Here horizontal projection plus global graph order excludes balls that may be separated in three-space but lie in the impossible vertical order. The full physical scope and strict-versus-limiting offsets in the aperture proof are essential.

The two original producers, final recipe-preserving parameter adapter (2025bytes,ad88069481cb250ea947cf1a6eaa763e4078707f) and nine-word minimal physical parameter closure (2573bytes,64c86635ec120b6b0229a75202261b7a3f4c155c) are retained in scripts/r1533. Only the necessary parameters and mathematical lower margins are stored; complete generated returns remain in their original records/Actions. Publication does not execute these already completed rational calculations.
