# A specified common witness time and matched meshes on the linked central disk path

**Proved independently of the even-order angular issue.** For the maps of [the linked disk motion](./R940-the-new-central-disk-gives-a-thick-full-time-sphere-at-2848-ppm.md), the signed volume integral changes by more than $.0117691382$ between $0$ and $431/432$. At the latter time the material displacement modulo all Euclidean motions exceeds $.8960395135$. We also give an explicit quantitative Hausdorff estimate conditional only on the specified embedding and tube bounds, and a generator for three material meshes. Neither this computation nor the meshes certify the entire motion's metric.

## Material conventions and rigorous integrals

Use [the integration and mesh code](https://github.com/Rogerhu12/math-research-public/blob/eb985b35f1b61cf5ec2187138c364eb9f5a2a900/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/eb985b35f1b61cf5ec2187138c364eb9f5a2a900/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48912070738, on annulus/half-1.npz SHA-256 a433bb77041ca313834fc5ceb8d53c0d099c0a3fa6a27c45c46683f60c797ebf, archive 16580679748 SHA-256 adb69c4367dbaa7eaa31469b1451b80722b5d97c7fbe331212299050db0937a7 of the linked construction. Use its exact binary controls with the center logarithm and symmetry imposed as in that construction. There are 36 equal time chords. At $431/432$ the map is the quarter-turn material shift and inverse spatial rotation of $(11Y_0+Y_1)/12$ in the upper chart, extended by reflection. The two opposite waist marks on the first coordinate axis have half-distances at the two times whose difference is in $(.89603951350035,.89603951350036)$. A rigid alignment preserves distance for this pair, hence the maximum of its two errors is at least this difference.

Apply the angular Taylor construction over 384 panels per quadrant at order **15**. If $X$ is the primitive difference from a panel center, the polynomial in the normalized coordinate has point coefficients up to order 14 and an interval coefficient $I$ at order 15. The order-15 term in $(X(1)-X(-1))/2$ belongs to $(I+I)/2\subseteq I$ as a statement about real intervals. Thus summing odd coefficients here is valid. Integrate the resulting physical field with the original radial quintics. In each upper quadrant put
$$
 T=Y_\phi\times Y_v,\qquad V=\frac83\int Y\cdot T,\qquad
 A\le 8\sum_B \sqrt{\left(\int_B |Y_v|^2\right)\left(\int_B |Y_\phi|^2\right)}.
$$
Here $B$ ranges over products of an angular interval and a radial knot span. Reflection and the orientation of the parameters give the factor eight. The area estimate is Cauchy–Schwarz on each cell. The integral of a degree-$d$ Bernstein polynomial uses the mean of its $d+1$ coefficients times the interval length. For the angle, bound each power separately on the two half-panels. Its enclosure at degree $i$ contributes $h(I_i+(-1)^i I_i)/(i+1)$ with independent interval occurrences and angular half-width $h$. This is valid also when the coefficients enclosing Taylor remainders in the products vary with the point. For derivatives use Taylor's theorem applied to each derivative, with the same highest derivative bound.

|time|signed volume integral, error below $10^{-12}$|area upper bound|
|---|---:|---:|
|0|8.7858133880515|24.625195|
|431/432|8.7975825262672|24.624598|
|1/2|10.0189675651153|24.624776|

## From signed volume to an unmarked displacement

Suppose the compared maps are embeddings and the initial reach is at least $R=.29866$. By the divergence theorem and positivity these are their enclosed volumes. After any Euclidean alignment, suppose the Hausdorff distance to the initial surface is at most $s<R$. Every exterior point of the initial body at distance greater than $s$ from it is connected to infinity through such points. Indeed take a path to a sufficiently distant point in the exterior, and push its parts in the outer tube out on their unique normals to distance $s'$ with $s<s'<R$, choosing $s'$ also smaller than the distance at the starting point. The path misses the other boundary, so that exterior point is outside the other body too. The increase in enclosed volume is therefore at most
$$
 A_0\int_0^s(1+u/R)^2\,du \ \le\ s A_0(1+s/R)^2
$$
by the normal Jacobian formula and the reach bound on both principal curvatures.

Substitution gives strict unmarked lower bounds $.0004764096$ at $431/432$ and $.03914378$ at $1/2$. With the additional $D_0<2.98624$ the late-time material displacement exceeds $.3D_0$, the unmarked displacement exceeds $.00015953D_0$ there, and the latter exceeds $.013108D_0$ at the middle. These implications require the indicated geometric hypotheses. The absolute integral enclosures above do not use them.

## Matched triangle files

archive 16590532044 SHA-256 e9d07006352025e9bc5cbe023c26f9279c037127c651c5153143d1e22846d421 contains the following binary little-endian PLY files. Each is 2,035,428 bytes with 40,706 vertices and 81,408 faces, 256 longitudes and 80 intervals per hemisphere. The numbering runs south pole, interior latitude rings in increasing signed material latitude with common longitude order, north pole. Each directed edge occurs exactly once and has its reverse. The Euler characteristic is two. The code tests nondegenerate faces and positive polyhedral volume. These polygonal samples are for visualization and point matching only.

|file|SHA-256|
|---|---|
|initial.ply|4409bf7bd5c8f2a1cbaa4cf89fe4bd57797799d3fcddfa50a35f24384e2bdfb8|
|late431of432.ply|334aad9ce00618bf3efac33da3f316f340a7c27e590278083f3b14fa2b6d818e|
|middle.ply|f27e3078f650730834002b6f2049cc172de14f787c936b69ba6ff56c20c189d4|
