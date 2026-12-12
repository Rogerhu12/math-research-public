# An interval of simultaneous displacements and three matched meshes on the 66-chord motion

**Proved.** On the [entire 2095 ppm motion](./R940-the-full-thick-sphere-at-2095-ppm-on-sixty-six-physical-time-intervals.md) the two displacement tests hold at **every** time
$$
       1-\frac{.0975}{216}\ \le t<1 .
$$
At $t=107957/108000$ the marked distance exceeds $.3000666 D_0$ for either sign and the unmarked distance exceeds $.00006194 D_0$. At the supplied late mesh time $8639/8640$ the corresponding bounds are $.3004181 D_0$ and $.00003088 D_0$. At $t=1/2$ the unmarked distance exceeds $.01267688 D_0$. All geometric and full-domain estimates here refer to the original smooth-in-space pieces with their $C^2$ joins. The comparison error is still above the requested one ppm.

## Physical integrals

Use [the integration and mesh code](https://github.com/Rogerhu12/math-research-public/blob/ed3a9309f74efb5f9799c821313a77e3d32f3845/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/ed3a9309f74efb5f9799c821313a77e3d32f3845/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48939405503. Read annulus/half-0.npz SHA-256 cfaec9eb745fab83e8235c5968d469f4013e6a941ac4bf03dbea0b625c0bc89c from archive 16587564723 SHA-256 c4c2c45b0ce1954768a1cfad3ce4f6ac37fec9dbef9da679c8b2bd8142b0ee81 of the nineteen-control generator in the 66-chord proof. The exact time nodes and all physical data, including the enforced center logarithm, are identical there. Let $X$ be the initial position, $X+U$ the actual next knot at $t=10/2160$. Its value uses the full set of nineteen cardinal weights, including the reflected controls. Put $\lambda=216(1-t)$. On the final segment the surface at $t$ differs from $X+\lambda U$ by the prescribed material shift and spatial quarter action. In particular the late mesh uses $\lambda=1/40$.

Use the [signed-volume integral and area bound](./R940-a-specified-common-witness-time-and-three-material-meshes-on-the-linked-disk-path.md#material-conventions-and-rigorous-integrals) with 320 angular panels per quadrant and order 15. The half-turn primitive uses odd order. In each cell the radial Bernstein average integrates exactly, with angular remainders enclosed independently on both half-panels after interval multiplication. Bounds for the angular derivatives use the highest derivative over the panel, with the differentiated Taylor factors. Integrate $Y\cdot(Y_\phi\times Y_v)$ and the squares of the two derivatives, using Cauchy–Schwarz on each cell for the area. The previously proved embeddings make the positive integrals actual enclosed volumes.

|time|volume within $10^{-12}$|area below|
|---|---:|---:|
|0|8.7672406538151|24.845473|
|8639/8640|8.7695351792362|24.845379|
|1/2|9.9620384310847|24.845513|

The actual interval differences from time zero exceed $.0022945254210$ and $1.1947977772695$ respectively. At the late mesh the difference of the first axial half-chords exceeds $.89766131370968$.

## Bounding the entire last subinterval

Write $V(\lambda)$ for the signed volume of $X+\lambda U$, and $A_U$ for the integral of the absolute area element of $U$ itself. This difference map need not be immersed. The full relative metric estimate $\epsilon=.002095$ and the exact chord identity give
$$
 G_U=2G_X+2G_{X+U}-4G_{X+U/2}\ \le 8\epsilon g,
 \qquad A_U\le8\epsilon\,24.845473/(1-\epsilon)<.417285 .
$$
Write $V(\lambda)-V(0)=a_1\lambda+a_2\lambda^2+a_3\lambda^3$. Integration by parts on the closed surface makes the integrated triple product symmetric under polarizing the volume (equivalently use Stokes on $X\cdot(U\times dU)$). Consequently
$$
          |a_2|\le\sup |X| A_U <1.49402\cdot .417285<.624,
          \qquad |a_3|\le A_U^{3/2}/(6\sqrt\pi)<.026.
$$
For the second bound, approximate $U$ by continuous piecewise affine maps on shape-regular refinements in smooth triangulation charts. On each triangle the derivative error tends uniformly to zero, hence both area and signed volume converge. For a polyhedral oriented cycle its integer winding number is constant in each complementary cell. Its signed integral is the integral of this integer, by adding the oriented tetrahedra over the faces from a common vertex. Take the regions of positive and negative winding at each positive integer level. The sum of their boundary areas is at most the area counted with multiplicity, since each face contributes its absolute net jump. Apply the classical Euclidean isoperimetric inequality $36\pi V^2\le A^3$ to each bounded polyhedral region and sum, using $\sum A_i^{3/2}\le(\sum A_i)^{3/2}$. Coincident or degenerate faces can also be handled by arbitrarily small vertex perturbations before passing to the limit.

With $h=1/40$ eliminate $a_1$ using $V(h)$:
$$
 V(\lambda)-V(0)\ \ge\
 \lambda\big(.0022945254210/h-.624|\lambda-h|-.026|\lambda^2-h^2|\big).
$$
The parentheses stay positive up to $.0975$. At $.086$ the right side exceeds $.00460452$. For these same times the initial and final opposite material pair forces a discrepancy at least
$$
     .8980917324045-.0172167477959\lambda
$$
by the first and second equatorial intercepts in the original proof. Even at $.0975$ this exceeds $.89641309>.3(2.98804)$. At $.086$ it exceeds $.89661109$. This proves the marked statements.

For any rigid alignment with Hausdorff distance at most $s<.29887$, the initial outer tube covers the excess volume by the [normal tube argument](./R940-a-specified-common-witness-time-and-three-material-meshes-on-the-linked-disk-path.md#from-signed-volume-to-an-unmarked-displacement). Thus the increase is at most $24.845473s(1+s/.29887)^2$. Substitution gives distances above $.00018509$ for $.086$ and $.0000922948$ for $h$ and above $.03787904$ at the middle. Division by $D_0<2.98804$ gives the claimed ratios. The endpoint $t=1$ itself is congruent and has correctly been omitted.

## Common material mesh indexing

archive 16602303653 SHA-256 ee796e0716ed97801f0d76da2358e7bf17aefb17aecc3db453b40cd1c3704ba4 contains three binary little-endian PLY files of 2,035,428 bytes each. Each has 40,706 vertices and 81,408 faces. There are 256 material longitudes and 80 intervals per hemisphere. The first vertex is the south pole, followed by rings from south to north in common material order and then the north pole. The quarter action is applied when evaluating late positions, retaining all material indices. The generator checks opposite directed edges, Euler characteristic two, nondegenerate faces and positive polyhedral volume. The volume bounds above were integrated independently on the actual surfaces.

|file|SHA-256|
|---|---|
|initial.ply|fbf096a792c01b43cd859df68d1cb41819e28fe87175d31ad6ba7656d3873f62|
|late8639of8640.ply|dcd6fc43c71629f89c535b6903778a0555d917f8bf7254cdc037b940f530ebbf|
|middle.ply|7c69ead5f112d4bfdc66d339acfea08aea8e2c6b73ed786af8b136b6dda67a8d|