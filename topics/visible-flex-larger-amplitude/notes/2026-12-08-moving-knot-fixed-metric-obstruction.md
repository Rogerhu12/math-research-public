# A moving angular spline break in the fixed 24-step shoulder experiment

Consider the 24-attempt shoulder in R1437 with its full coefficient identity checked by R1439. Carry this fixed original correction with the material translation, and allow trial corrections having only fixed material angular spline breaks. The phase at issue is $h=1/40$ radians. The comparison initial metric may also come from a redesigned shoulder with fixed finite knots, provided it remains smooth at the displaced break. The transported original 624 coefficients are fixed in this statement: redesigning that transported field itself is a different hypothesis.

Write $t=s-.025$, $d=\pi/24$, $H=.62/19$. The original shape uses the centered cardinal cubic on the angular grid $jd$ and radial centers $2H,3H,\dots$. In the open collar $0<t<H$ the only nonzero radial shape basis is $B(t)=(t/H)^3/6$. The original shoulder correction there is $B(t)$ times an angular cubic field measured in the local rotating cylindrical frame. The third angular derivative of the centered cardinal cubic has jumps $1,-4,6,-4,1$ at its five consecutive integer breaks. Thus the jump of the vertical component at the original $q_0=2d$ is $B(t)d^{-3}\sum_{j=0}^4(-1)^j\binom4j c_{j,z}$. Neither rotation of the cylindrical angular basis nor an ambient vertical-axis rotation changes that vertical component. Direct arithmetic on the actual five IEEE doubles in the first radial row gives the exact sum $11371518267952457\,2^{-63}$. The attached kernel checks the complete shape SHA256 before this dyadic computation.

At the translated point $q_*=2d-1/40$ the moving cubic therefore has a third derivative jump $B(t)d^{-3}J$ with $J_z=11371518267952457\,2^{-63}$. The vector $J$ is finite and independent of $t$. The angle $q_*$ is in the first quadrant and, by irrationality of $\pi$, is not a rational multiple of $\pi$. Initial and correcting fixed finite uniform angular grids are smooth there. The uncorrected position interpolated between the exact two end patches has continuous angular third derivatives: the planar waist uses a positive $C^2$ radius of curvature, so its arc-length position is $C^4$, and the R1421 positive cap is smooth on the closed input disk. The Hermite interpolant is linear in the waist position and in the cap's ordinary radial jets, and the cylindrical basis is smooth. The other third derivatives $F_{sqq}$ on the two sides of the displaced break agree. Lower derivatives through order two also agree.

For the actual immersion $F_h$, its mixed first fundamental form coefficient is $I_{sq}=F_s\cdot F_q$. Differentiating twice in $q$ from each side yields
$$
 [\partial_q^2 I_{sq}]=F_s\cdot[F_{qqq}],
$$
since $F_{sqq}\cdot F_q$ and $2F_{sq}\cdot F_{qq}$ agree across the break. At $q_*$, $F_s$ tends to the unit vertical vector as $t\downarrow0$. Both end welding and all allowed compact shoulder corrections retain this waist jet. Consequently the right side divided by $B(t)d^{-3}$ tends to the certified nonzero $J_z$. It is nonzero on a positive open interval of $t$. The initial induced coefficient has a continuous second angular derivative at $q_*$. Hence these two finite physical first fundamental forms cannot coincide. This proof uses the specified finite phase $h=1/40$. It provides no uniform relative Gram lower bound for approximate maps. It leaves open convergence of refining families, other material-knot choices and the broader $C^2$ problem.

## Independent verification and exact scope

The root's already completed original 24-attempt cold reconstruction has all624 coefficients with SHA256 `eb659704c8a442c240f86c7b9e2122f2b61396028794cd35584ddf5a4df0c4e2`. Root recomputed that whole SHA and independently executed the dyadic kernel on the same physical word; it returned angularIndex2, vertical numerator11371518267952457 and exponent−63 exactly. This is an exact finite-basis compatibility obstruction, not an interval lower bound on the uniform Gram error and not a rigidity theorem for the full surface class. It neither changes nor retires the original complete continuation budgets.

For the argument, the moving correction is the fixed old angular cubic evaluated at q+h. At its displaced break the fixed trial corrections have no jump in the third angular derivative. The leading mixed-metric jump is therefore forced by the old coefficient and the preserved vertical waist jet. A trial basis with a matching moving break, or one that changes the transported old coefficient, is outside this assertion. Refining smooth or different-knot fields may approximate the metric without contradicting this nonzero finite derivative jump.

Cold command, from `computations/reverse_6b811939/circle_front`:

```sh
node weak_moving_knot_gate.js
```

This executes the original24-attempt reconstruction, checks its whole shape SHA256, then applies exact BigInt arithmetic to the five binary64 values. No runtime coefficient array is committed. The fixed physical source and its original whole-surface geometry certificates remain [R1437](../results/R1437-a-closed-material-map-with-certified-diameter-and-cylindrical-marks.md) and [R1439](../results/R1439-certified-embedded-thick-sphere-and-phase-defect.md). The new proof does not extend their tube certificate to a changed candidate.
