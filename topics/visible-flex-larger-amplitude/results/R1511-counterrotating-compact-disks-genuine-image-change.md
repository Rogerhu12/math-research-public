# R1511 — Counterrotating compact disks give genuine image change without a side decoration

**Status: proved for a sufficiently small nonlinear branch; the finite twenty-percent amplitude and the task's numerical deliverables remain open.** This conclusion uses the already established compact all-angular existence theorem in the neighboring topic. It does not repeat that theorem, estimate its implicit-function neighborhood, or turn a first variation into a finite-amplitude certificate.

## 1. Exact input and the new assertion

Use the different compact reference and the two outward disks in the complete original package `dd2cb3042ec90a6be5776948cfae694ba56d7c2a`, preserved verbatim in `scripts/r1511/compact-double-original.json`. Its inner flat radius is $a=.24$, its outer radius is $R=1.425$, and its stationary receiver is the .36-parallel of a rotationally and equatorially symmetric convex core of total height .01. The planar seats have heights $\pm .365$. This is not the earlier reference with inner radius .415.

The compact existence input is [the all-angular inverse and closed bending theorem](../../visible-flex-new-mechanism/results/R940-a-compact-thick-two-frequency-annulus-admits-an-all-angular-inverse-and-a-closed-isometric-bending.md), original blob `c1968c147fcf6ee846b56954e81bb997b2f95fdf`. The physical reference construction is [the complete thick reference with two flat ports](../../visible-flex-new-mechanism/results/R940-a-complete-thick-reference-with-two-flat-ports-can-preserve-the-tight-two-mode-core-and-have-positive-meridian-excess.md), original blob `77366b8278ac3dd2dcbf1b19b6ac6cd34c5d5d8f`. The original package explains the changes to the radial core, weak transfer regions, and outer lobe, including why the established inverse construction applies to this new reference.

Write its genuine nonlinear upper disk as $F_\epsilon(r,q)$, with image $D_\epsilon$, on its own rotationally invariant metric $g_\epsilon$. It agrees with the planar material coordinates on an entire outside collar. The parameter $\epsilon$ is the height normalization specified below, not an effective lower bound on the nonlinear branch radius. For every sufficiently small fixed nonzero $\epsilon$, place a reflected copy on the lower seat and use the unchanged receiver side. This produces one connected closed embedded sphere.

Let $R_h$ be ambient rotation about the vertical axis and $J(x,y,z)=(x,y,-z)$. Give the two disks opposite compensated phases:

$
 F^+_{\epsilon,h}(r,q)=R_{-h}F_\epsilon(r,q+h),\qquad
 F^-_{\epsilon,h}(r,q)=J R_hF_\epsilon(r,q-h).
$

The side is stationary. The radial metric makes both disk maps isometric to the same fixed material metric as at $h=0$. On the outside open collars the compensations cancel exactly, so all spatial jets match the stationary side for every phase. Thus this is one strong spatial-$C^2$ continuous, in fact smooth, movie on one fixed metric. Independent top and bottom phases introduce no new seam.

For all sufficiently small $|\epsilon|>0$, uniformly in $h$, the actual closed movie satisfies

$
 \operatorname{diam}F_{\epsilon,h}<3.574,
 \qquad \operatorname{reach}F_{\epsilon,h}>.358.
$

Consequently its reach is strictly greater than one tenth of its actual initial diameter. At the fixed phase $h_*=\arccos(3/10)$, negative sufficiently small $\epsilon$ gives a full-$E(3)$ material displacement with

$
 \liminf_{\epsilon\to0^-}
 \frac{\delta_{\rm mat}(F_{\epsilon,0},F_{\epsilon,h_*})}
 {\operatorname{diam}(F_{\epsilon,0})|\epsilon|}>1.99525.
$

The two image sets at these times are not congruent. Their optimized Hausdorff distance over the full Euclidean group is therefore strictly positive. The same actual disks supply both witnesses; the side needs no asymmetric decoration.

## 2. The physical estimates used here

The reference package keeps the normalized two-frequency core on (X\in[-23/20,23/20]), scales its physical radial coordinate by .6 and its physical slope by .48, and installs a different outer lobe on ([.615,1.403]). Its normal slope is within .001 of

$
 \min\{.96,\ 2.68(r-.615),\ 2.68(1.403-r)\},
 \qquad |\nu'|<2.74.
$

The original corrected 100-bit enclosures give meridian excess (>.42263847), total outward height (<.805311), and outward height above (r=1.1) less than .156154. These imply that each entire reference disk lies in a centered ball with radius squared (<2.579628). Its meridian curvature is strictly below (1/.36); the parallel curvature is bounded separately on the core, lobe, and weak intervals. The top and bottom signed normal parallels are globally ordered over their horizontal projections, while the receiver parallels are boundaries of nested convex parallel bodies. This proves the .36 normal tube for the whole reference, not just separate curvature bounds on components.

For the nonlinear branch, compact $C^2$ stability and the rotational symmetry of the reference give the asserted uniform diameter and reach bounds. Shrink the branch neighborhood once more, if necessary, so that each whole disk lies in the ball of radius 1.63. The unchanged side lies in the ball of radius 1.787, contains two points separated by at least 3.57, and has vertical thickness less than .74. All these are bounds on the actual placed components. They are not estimates on a different numerical graph or on an unattached donor cap.

The original package also proves a separate upper bound (<.532270) on the displacement of the earlier compact reference retaining its filled flat inner disk, compared with its receiver diameter at least 3.57. That bound excludes the twenty-percent goal for that earlier nearby branch. Its input is different from the present outer-lobe construction; neither its exclusion nor the new asymptotic slope transfers between inputs without the stated construction.

## 3. A material witness that survives every Euclidean registration

Fix the two actual mirror material labels at (X=1,q=0), and write (z_\epsilon(q)) for the upper height at this radius. Their initial chord is vertical with length (2z_\epsilon(0)). At time (h_*), its vertical projection is

$
 z_\epsilon(h_*)+z_\epsilon(-h_*).
$

If a Euclidean registration moves every labeled point by at most (e), the corresponding chord lengths differ by at most (2e). The final chord is at least its vertical projection, hence

$
 \delta_{\rm mat}\ge
 \frac{z_\epsilon(h_*)+z_\epsilon(-h_*)}{2}-z_\epsilon(0)
$

whenever the right side is positive. This argument includes improper orthogonal maps and all translations; it does not choose an axis-constrained registration.

The exact core first variation, in the height normalization of the existence input, is

$
 \left.\partial_\epsilon z_\epsilon(q)\right|_0
 =c(r)+f_2\cos(2q)+f_3\cos(3q),
 \quad
 f_2=e^{\sqrt{18/5}-1},\quad
 f_3=e^{\sqrt{18/5}-3/2}.
$

The possible radial term cancels in the displayed difference. The rigid adjustment fixing the inner flat pose has no additional first-order contribution in this normalization. Since

$
 \cos(2h_*)=-.82,\qquad \cos(3h_*)=-.792,
$

the right side equals

$
 -\epsilon\bigl(1.82f_2+1.792f_3\bigr)+o(|\epsilon|),
 \qquad 1.82f_2+1.792f_3>7.13102390.
$

Choose the negative branch and divide by the actual initial diameter, bounded above by 3.574, to obtain the claimed strict lower asymptotic slope. No estimate here controls the $o(|\epsilon|)$ term at a nominated finite value such as $|\epsilon|=.1$. In particular this calculation does not pay the twenty-percent requirement.

## 4. The unchanged side constrains every possible image congruence

Any disk--disk distance is less than (2(1.63)=3.26). Any disk--side distance is less than (1.63+1.787=3.417). Since the side contains a chord of length at least 3.57, every maximizing diameter pair of the whole surface lies entirely on that unchanged side, at every phase. Thus the set (P) of all endpoints of maximizing diameter pairs is nonempty, compact, and independent of phase.

The set (P) is invariant under axial (SO(2)) and (J). Its unique minimum enclosing ball has center zero: its center is fixed by those two symmetries, and zero is their only common fixed point. Any Euclidean congruence between two phases preserves (P), so its translation part is zero.

Let (V\subset S^2) be the compact set of directions of maximizing diameter chords, including both orientations. It has the same symmetries and lies in

$
 |v_z|\le .74/3.57<.21.
$

It has only one connected rotational symmetry axis. Indeed, invariance under rotations about two different axes through zero implies invariance under the closed subgroup generated by those rotations. The rotation Lie algebra makes that subgroup (SO(3)), which would force the nonempty set (V) to equal the entire sphere, contrary to its displayed proper band. Hence an orthogonal congruence between two phases preserves the vertical axis as an unoriented line, and consequently preserves the horizontal plane. Every such orthogonal map commutes with (J).

At phase zero the whole surface is (J)-symmetric. If the surface at (h_*) were congruent to it, it too would be (J)-symmetric. Its upper disk has image (R_{-h_*}D_\epsilon), while its lower disk has image (JR_{h_*}D_\epsilon). For sufficiently small epsilon the upper and lower disks stay in opposite open half-spaces. Remove the unchanged, J-invariant side from the two whole image sets. Reflection must then exchange the two remaining disk components, and hence forces

$
 R_{2h_*}D_\epsilon=D_\epsilon.
$

## 5. That disk symmetry is impossible on the small nonlinear branch

Suppose the last equality held. Because (F_\epsilon) is an embedding, the ambient rotation induces the intrinsic self-isometry

$
 \Psi=F_\epsilon^{-1}R_{2h_*}F_\epsilon
$

of the connected disk with metric $g_\epsilon$. Let (\rho_a(r,q)=(r,q+a)), also an intrinsic isometry because the metric is radial. On the outside open planar collar, (Psi=\rho_{2h_*}). The **compensated** isometry (\Psi\circ\rho_{-2h_*}) therefore fixes that open collar pointwise. An isometry of a connected Riemannian manifold fixing a nonempty open set is the identity, by determination from a point and its derivative followed along geodesic neighborhoods. Consequently (\Psi=\rho_{2h_*}) everywhere, and

$
 z_\epsilon(2h_*)=z_\epsilon(0).
$

The first derivative at (epsilon=0) of this difference is

$
 f_2(\cos4h_*-1)+f_3(\cos6h_*-1)
 =-.6552f_2-.745472f_3<0.
$

Thus the equality is impossible for every sufficiently small nonzero (epsilon). This proves noncongruence, including all orientation-reversing registrations. Notice that the raw map (Psi) does not fix the collar; the compensation in the argument is essential.

Finally, if the optimized Hausdorff distance of these two noncongruent compact sets were zero, a minimizing sequence of Euclidean maps would have bounded translations. A subsequence of those translations and of their orthogonal parts would converge, producing an exact congruence. This contradiction proves a strictly positive image quotient. No quantitative image-distance lower bound is claimed here.

## 6. Original executions and the remaining task

The original 42,897-byte package retains the four literal producers, all three first 100-bit returns, all three corrected returns, six original finite physical fits, and three four-amplitude continuations. The first enclosure version used an excessively wide interval for both endpoints in a lower sum. Only the corrected version, with distinct exact bounds for the true width (788/1000), supports the new excess lower bound. All originals remain available; no earlier execution was rerun or silently replaced.

The 5,907-byte counterphase package retains the new image argument and all twelve printed equal-speed-meridian returns. These finite trials use a separate hard-port geometry, including donor radius .87 and outer radius 1.53, and do not evaluate the exact compact branch above. The 4,811-byte package d1200c44500f81df6961ded0de4344413eba49d7 is a **cold reconstruction** from the earlier tool transcript, with naming and arithmetic refactoring; it is not a bitwise recovery of the original producer. The exact old producer bytes and some unprinted in-memory fields are not restored. The twelve original printed returns are preserved as printed and were never rerun to replace their original completion.

The complete 7,536-byte parent package 091a9b9a6f00536510f91e5fd332a06d333b8553 is retained as well, including the geometry module consumed by the cold reconstruction, its separate hard-port exclusion, and the search provenance. The old g19:802 search tail remains UNKNOWN. The independently executed g2:7 cold search returned all 960 words with 526 positive preliminary necessary tests; its best diameter prices do not validate use of the old .40 side when the initial diameter exceeds 4. These are distinct source and execution identities. The old informal collar-isometry sentence in the counterphase package is corrected by the compensated map in Section 5.

These finite searches do not establish a qualifying nonlinear branch at twenty-percent displacement. Their large-amplitude graphs miss the metric and curvature conditions, and their sampled diameter proxies are not continuum certificates. The result above establishes a genuine whole-body image witness on the exact small branch, while preserving all original failures. The active goal remains one finite-amplitude closed movie meeting every README condition, followed by refinement of that same input, metric, and time family to the required numerical accuracy.
