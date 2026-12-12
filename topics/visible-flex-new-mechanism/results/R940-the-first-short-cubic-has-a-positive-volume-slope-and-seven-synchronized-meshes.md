# The first short cubic has a positive volume quotient and seven synchronized meshes

**Proved.** For the [short cubic construction](./R940-thirty-two-of-the-new-short-cubics-certified-at-161-ppm-on-the-seventeen-pose-metric.md) use file zero, subinterval $w=0$, exactly the original two short fields $U_0,V_0$. For $s\in[0,1]$ the physical time is $s/72$ and the exchanged time is $1-s/72$. Let $V(s)$ denote the algebraic volume computed from this cubic. On $0<s\le .032887$,
$$
             (V(s)-V(0))/s>.07877518,\qquad
             \delta_{\rm mat}(1-s/72)>.3000000059D_0 .             \tag{1}
$$
Here and in the displacement bounds the other pose is always time zero. At each of these parameters at which the cubic gives an embedded sphere, the simultaneous unmarked bound is
$$
               \delta_{\rm E}(1-s/72)>.00335s>.0011217sD_0.       \tag{2}
$$
In particular this holds throughout a nonempty sufficiently short punctured interval by openness at the actual initial embedding. This statement separates the volume and material tests from the certification of the whole first file. It uses no choice of the controls on $w=1,2,3$.

For the embeddings at times $1/4,1/2$ the unmarked discrepancies exceed $.0101659044D_0,.0149872958D_0$ respectively. The following table sharpens the two specific late-time tests when the corresponding maps are embeddings. The marked inequalities hold in either alignment sign.

|$s$|material length lower bound|material fraction lower bound|unmarked length lower bound|unmarked fraction lower bound|
|---:|---:|---:|---:|---:|
|$.032887$|$.89593746033869$|$.30000102474$|$.00011031120180$|$.0000369372585$|
|$.029598$|$.89599759686948$|$.30002116121$|$.00009931378436$|$.0000332548178$|

## Actual cubic and integration

Use [the polynomial and mesh computation](https://github.com/Rogerhu12/math-research-public/blob/f4a69e096c7db45f3d0d84d89b3a06831cff20d2/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f4a69e096c7db45f3d0d84d89b3a06831cff20d2/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49005109414, archive 16635998788 SHA-256 8958b3cfdb6a6796a4e84cd108a7250518eff380b09bc14c47dbe3a64812f7a8. The initial diameter is below $2.986448$ by the [third field result](./R940-seventeen-closed-poses-strictly-improved-on-the-same-center-to-127-ppm.md). Use the original $0,2$ positions there, the old long bridge evaluated at $1/4$, the first quarter offset and the first short fields in that order. The first positive initial horizontal intercept is $1.335183657654122511$ within $10^{-18}$. The first positive intercept after exchange, as a function of $s$, has power coefficients in ascending order
$$
       .438643551897313049,\quad .018370379751763092,\quad
       -.001406502806207916,\quad .000560853058191525
$$
within $10^{-18}$ each. The initial one minus the constant term and the sum of absolute nonconstant terms at $.032887$ exceeds $.89593441791906$. Apply the reverse triangle inequality to the two opposite marked labels, canceling translation. This proves the second part of (1) and direct substitution gives the marked column.

The determinant integral is a polynomial of degree at most nine because the positions and both spatial derivatives are cubic in $s$. Use the [integral computation](./R940-six-synchronized-meshes-and-two-simultaneous-witnesses-on-the-degree-eighteen-sphere-motion.md) on the 70 radial spans, with 240 angular panels per quadrant at Taylor degree 17. Radial Bernstein products are integrated exactly up to coefficient enclosures, with the angular remainder bounded on both half-panels independently. Interpolate the ten ball-valued integrals at $i/9$ using the inverse power matrix in ball arithmetic. For power coefficients $v_j$ this gives
$$
 \begin{split}
       V(0)&=7.82473675252131877146\ \text{within }10^{-19},\\
       v_1&=.079030452241817142\ \text{within }10^{-17},\\
       v_1-\sum_{j=2}^9|v_j|(.032887)^{j-1}&>.07877518.
 \end{split}
$$
The enclosed volumes of the actual middle and quarter exceed $9.03346837621570$ and $8.61011704493890$. The two late gains in table order exceed $.00259088074716$ and $.00233249838469$. Rigid exchange preserves the enclosed volume. Even if only embedding at an individual tested parameter is known, its algebraic volume is positive by (1), so it equals the enclosed volume.

The cellwise derivative Cauchy-Schwarz bound gives $A_0<23.470783031$. Use $R=.298648$ for the initial sphere and the [exterior tube inequality](./R940-the-full-cubic-volume-and-three-synchronized-meshes-for-the-118-interval-motion.md#from-the-full-shapes-to-both-displacements). For aligned Hausdorff distance $h<R$ the volume gain is at most
$$
              A_0 h(1+h/R)+4\pi h^3/3 .
$$
The bound with $A_0$ replaced by $23.48$ and $h=.00335s$ is less than $.078688s$ in the stated range. This proves (2). Bisection of the same upper polynomial with the computed initial area bound inflated by $(1+.000161)/(1-.000161)$ gives the unmarked entries and the two other times. The inflation only weakens this estimate. None of these volume conclusions use mesh-based volume approximations.

## Mesh files

The script emits seven little-endian PLY files of 4,592,229 bytes each, with a shared numbering of 91,842 vertices and 183,680 triangles, 320 longitudes and 144 latitude intervals on either side. Exchanged times use the quarter shift of the material longitude and the inverse physical rotation. Opposite pairing of oriented edges, Euler characteristic two, positive volume and strictly positive triangle areas are checked. The regeneration inputs and output hashes specify the files without depositing regenerable binary data.

|file|time|SHA-256|
|---|---:|---|
|first.ply|$0$|b12aa110381fb739838d4b7297d0fe4284c05da9781c13b811b76144b09a4d0a|
|knot.ply|$1/72$|22f2180276cb90385da1585a1ad4d52fa368efb96bce5a0298ddae2bcaf60087|
|quarter.ply|$1/4$|f7a625b386d784bc1887831e4c03da69f576c2d78105e9a2ac7600a6be33e7ee|
|earlier.ply|$1-.032887/72$|b83deb4d7fc6c744fef3a20ab35b9f59e64f46b225b501769440dc718b4ace45|
|middle.ply|$1/2$|34d824056ad3b002d770fa210033d54bfc392d90dbb6fc05d60dd1827d435a9c|
|witness.ply|$1-.029598/72$|1aa4adf32aa19cfaffe69317771159880b11f5cbb335ea9c231a173d53c468e6|
|last.ply|$1$|b899a81ac8246a304ccbde45c2c5f0fb5446602c4d503d596b7d8818d49562cd|