# The complete first 43 links pass at 108 ppm after changing just two interior positions

**Proved.** On the first gap $0\le36t\le2$ there is now a continuous $C^2$-in-space movie of closed embedded spheres with
$$
    (1-.000108)g < F_t^*e < (1+.000108)g,\qquad
    \operatorname{reach}(F_t)\ge .2988,\qquad D_0<2.98768 .
$$
Here $g$ is the physical middle metric in the data below. The initial signed half-chord difference is greater than $.89648556>.3D_0$. All 43 pieces are linear in positions with the same endpoints of the whole gap as in the [initial 43-link test](../notes/R940-physical-middle-corrections-and-cubic-paths-on-the-refined-disks.md#eight-surviving-focal-boxes-on-the-43-chord-first-interval). In particular the exchanged copy is also available. This result does not claim the remaining time intervals at 108 ppm or the two simultaneous whole-movie displacement bounds.

## Previous cover and the two necessary changes

Use [the full 43-link check](https://github.com/Rogerhu12/math-research-public/blob/9f9719d3898f56d4c37b9b38c5575c4ab24d11ad/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/9f9719d3898f56d4c37b9b38c5575c4ab24d11ad/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49033511807, archive 16652446827 SHA-256 815ccbd7887a339baf1d14709acb8bbaa9adc328442107e86c8792d81493ced9, disks.json SHA-256 81b6693004a3a11192058b1c3fc164926175d73a142c999e237b30d04ce2d380. Keep its vertex positions except for vertices 32 and 41, numbering the initial one zero. The [failure at the actual knots](./R940-two-actual-interior-vertices-of-the-43-chord-gap-exceed-the-reduced-curvature-limit.md) showed that both of these positions had to change even for a smaller focal radius.

The positions are specified by the three physical corrections at 24,40,80 angular intervals on the pivot, and the two port fields and three quarter corrections from the given first gap. Specifically let $X,Y$ be the two base ends, $P,Q$ the port pair and $D_j$ the quarters including zero corrections at the extremes. At $u=j/4$ use
$$
           Z_j=(1-u)X+uY+4u(1-u)(P+(2u-1)Q)+D_j .
$$
On quarter $j$ take the dyadic clocks $\tau$ stored in link-$j$.npz and positions $(1-\tau)Z_j+\tau Z_{j+1}+$ the corresponding 120-interval physical correction from that file. Adjacent files have identical data at the common junction, checked exactly. The initial extra correction is the initial-pose block of level 3 of local-0.npz, and the last extra correction is zero. These prescriptions and all input hashes are in the linked parameters and workflow. The exchange-invariant reference at label 18 uses zero central correction at levels 2 and 3, with numbering starting at zero.

The full check uses 240 angular panels, 102 radial spans, and all 43 closed time intervals. It passes all initial ball tests in 24480 spatial cells. At the initial waist the two radii are in $(1.33517609,1.33517610)$ and $(.43869053,.43869054)$, with difference in $(.8964855613,.8964855614)$. The full test recorded 8923859662 accepted leaves and **only** the following eight unresolved cells in zero-based angular, radial and link indices:
$$
       \{3\}\times\{14,15\}\times\{31,32\},
       \qquad\{11\}\times\{14,15\}\times\{40,41\}.
$$
An unresolved cell is replaced in its entirety below.

## A compact spline at each vertex

Use [the simultaneous support checks](https://github.com/Rogerhu12/math-research-public/blob/8055459cd64d985241a0cf13f9d4e219363dac94/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8055459cd64d985241a0cf13f9d4e219363dac94/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49067654403, archive 16659498691 SHA-256 8805e966ab1fc59d0fb609c7c2927e3425a80d210fce011bb6a7ab438df7c63a, disks.json SHA-256 d7afe100e24a6a0a3c25ba5395dee6a8d6eab15674477d0a1e6954d0cf4ea4ad. Take **choice 0** at both vertices. In coordinates before the common scale from the pivot, add
$$
    \eta\,B(v)\,C(480\phi/\pi-m)\,d,\qquad
    C(s)=\big((2-|s|)_+^3-4(1-|s|)_+^3\big)/6 .
$$
Here $B$ is the ordinary cubic B-spline on the five radial knots at indices 13 through 17 of the united mesh, without integral normalization. The parameters are

|Vertex|$m$|$\eta$|$d$|
|---:|---:|---:|---|
|32|4|$2.65\cdot10^{-8}$|$(.99959,.02311,-.01671)$|
|41|12|$4.72\cdot10^{-8}$|$(.99956,.02741,-.01157)$|

Reflect by the usual spatial and material symmetries. The corrections vanish with their first two jets on the support boundary, stay away from the waist, mirrors and pole, and use the same linear interpolation in time. The code uses exact decimal amplitudes and directions, evaluates the radial basis by the Cox–de Boor recursion and elevates its cubic pieces to the degree-five Bernstein representation by six interior values. It applies the same linear jet construction as for the other positional fields. Thus no deformation of a metric tensor is being substituted for the displacement.

For vertex 32 the only cells affected are the four angular panels 2 through 5, radial spans 13 through 16, links 31 and 32. For vertex 41 use angular panels 10 through 13 and links 40 and 41 with the same radial range. The new check covers $4\cdot4\cdot2=32$ full cells per vertex. The counts checked_0_32 and checked_0_41 are both 32 and there are no failed cells. It also checks choices 1 and 2 on their respective larger supports, with 48 and 64 cells per vertex and zero failures. Those alternatives are separate, never superimposed. All three choices taken together gave 40725 accepted leaves in this second calculation.

## Whole-parameter implication

Both checks use the same spatial Taylor and radial Bernstein evaluation and the [cylindrical normal tube criterion](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) as for the [complete cubic path](./R940-one-complete-motion-at-161-ppm-after-joint-in-time-focal-repair-on-the-short-cubics.md). For clarity, for affine-time endpoints $A,B$ the three exact time Bernstein coefficients of the Gram difference are
$$
 G(A)-g,\qquad \{G(A)+G(B)-2g-G(B-A)\}/2,\qquad G(B)-g,
$$
with $G$ the Gram map on position fields. The tests include both relative matrix inequalities, regularity, height and inner cylindrical margins, and both signs of the focal test, on the full product of intervals. The new code increases only the allowable subdivision depths in this enclosure kernel. The polar regularization is unchanged. Together the original cover off the two supports and the complete new checks on them prove the inequalities also at all shared boundaries, and give closed embeddings with the stated reach. Positional continuity at each junction holds for every spatial derivative through order two by the common vertex prescription.
