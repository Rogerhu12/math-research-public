# Recovering an open wide-waist cylinder after a limit without decreasing the reach

**状态：已证明的精确闭合工具。假设原整球已有规定的等距作用和几何余量；本结果不提供尚缺的完整帽。**

Consider a compact $C^2$ embedded material sphere invariant under the physical mirror $(x,y,z)\mapsto(x,y,-z)$. Its fixed equator is a single simple closed planar curve $\gamma(s)$, parametrized by arclength modulo $L$, with a continuous planar unit normal $n(s)$. Suppose $\gamma$ is at least $C^3$ (the actual wide waist is smooth). The mirror swaps the two material disks. Their interiors lie respectively in $z>0$ and $z<0$: a further spatial point in the plane would be a further mirror-fixed material point by embeddedness, and each open disk is connected. Assume the two-jet along the waist is cylindrical. Intrinsically for this statement the only missing extrinsic component, given the mirror and the actual waist, is
$$
II(e_z,e_z)=0\quad\text{on }\gamma .
$$
It follows either from a strong $C^2$ limit of compatible true cylinders of possibly vanishing widths, or from $K=0$ on the waist if its signed planar curvature is nowhere zero. Indeed the conormal is vertical, the normal horizontal, $II(e_z,\gamma')=0$ by the mirror, and $II(\gamma',\gamma')$ is the signed curvature up to the normal orientation.

Suppose the original induced metric admits a continuous effective circle of distance isometries preserving its two hemispheres and shifting the waist by the desired true arclength. In the three-mirror compact construction it suffices that the normalized limiting $\lambda$ is radial. We do not require the old isometries to preserve the physical height $z$ off the waist. For any $\epsilon>0$ translate the entire upper cap by $+\epsilon e_z$, translate the lower one by $-\epsilon e_z$, and join their boundaries by the actual product
$$
C_\epsilon(s,t)=\gamma(s)+t e_z,\qquad |t|\leq\epsilon.
$$
The result is a closed $C^2$ embedded sphere, has the same exact arclength circle action on one new fixed metric, and has the bounds
$$
D_\epsilon\le D_0+2\epsilon,\qquad
\operatorname{reach}(M_\epsilon)\ \ge\ \operatorname{reach}(M_0).
$$
The inequality for reach is absolute, for every insertion length. The smallness of $\epsilon$ preserves strict *normalized* budgets.

### Two derivatives and a common material identification

The horizontal mirror fixes the tangent to $\gamma$ and reverses the conormal; hence the latter is $e_z$ up to sign. In tubular coordinates around the regular plane curve, the actual surface has the local position
$$
X(s,z)=\gamma(s)+z e_z+a(s,z)n(s).
$$
This is a common $C^2$ chart by transversality of the horizontal nearest projection and the height at the waist. Its scalar $a$ is even in $z$, with $a(s,0)=a_z(s,0)=0$, and the cylindrical jet gives $a_{zz}(s,0)=0$. The first two pure tangential derivatives of $a(s,0)$, and the tangential derivative of $a_z(s,0)$, also vanish. Thus
$$
a_\epsilon(s,z)=a\!\left(s,\operatorname{sgn}(z)(|z|-\epsilon)_+\right)
$$
is $C^2$ across both seams and converges strongly in $C^2$ on smaller charts. The formula directly matches all six Cartesian two-jet entries. A common parametrization can be fixed by evaluating the new graph at $z+\epsilon\eta(z)$ with a smooth odd $\eta$ zero near the waist and equal to $\operatorname{sgn}(z)$ away from it in the chart. For small $\epsilon$ this change of height is increasing and is $C^2$-close to the identity; it agrees with the rigid translations on the remaining cap charts. At any $\epsilon$ the two hemispheres and the inserted open cylinder are disjoint by their height ranges. Their seam circles have matching embedded collars, giving embeddedness.

### All ordered normal-ball tests

Fix $\rho<\operatorname{reach}(M_0)$. For each upper-cap point $p=(p_h,z)$, both old tangent open balls of radius $\rho$ avoid the entire old surface. Write $\nu(p)=(\nu_h,\nu_z)$. At $z>0$ test the old ordered pair at $p$ with the distinct mirror point $(p_h,-z)$. The two-ball inequality gives $4z^2\ge4\rho z|\nu_z|$, hence
$$
z\ge \rho|\nu_z|.
$$
At the waist it holds by horizontality of the normal. Consequently both translated upper-cap tangent ball centers $c=p+\epsilon e_z\pm\rho\nu(p)$ have $c_z\ge\epsilon$.

1. Two points on the same translated cap retain the old exclusion by a rigid translation. If $q$ is on the upper cap and $\bar q$ its lower counterpart, its translated counterpart is the mirror of $q+\epsilon e_z$. Its squared distance to an upper ball center exceeds that for $q+\epsilon e_z$ by $4c_z(q_z+\epsilon)\ge0$. This also covers points from different caps.
2. For an upper-cap ball center and a cylinder point $(\gamma(s),t)$, the distance is at least its distance to $(\gamma(s),\epsilon)$, because $t\leq\epsilon\leq c_z$. This endpoint already belongs to the translated upper cap. Reflection covers lower-cap ball centers.
3. For a cylinder source the ball centers are $(\gamma(s)\pm\rho n(s),t)$; their horizontal components are the old waist ball centers. The absolute vertical displacement to any upper-cap target $q+\epsilon e_z$ is at least $q_z$, and reflection gives the lower-cap estimate. For another cylinder target the vertical squared displacement only adds a nonnegative term to the old waist-to-waist inequality.

These cases exhaust every ordered pair. By Federer's normal quotient criterion, reach is at least $\rho$, and letting $\rho$ increase proves the claimed bound. For the diameter, associate each cap point to its old point and each cylinder point to its old waist point. Every association has displacement at most $\epsilon$. This proves the stated diameter estimate. Herbert Federer, *Curvature Measures*, Transactions of the American Mathematical Society 93 (1959), 418–491, Theorem 4.18, [primary paper](https://doi.org/10.1090/S0002-9947-1959-0110078-1).

### Global isometry and the macroscopic witness

On each translated cap transport its old intrinsic action by that translation; on the product use the same arclength shift at fixed $t$. The maps agree on each seam circle. The induced length metric is the metric gluing of the two cap metrics and the product metric along their boundaries. For example its distances are infima of sums of within-piece distances along finite chains whose consecutive endpoints agree at seams: any piecewise smooth curve can be approximated by such chains, splitting crossings in the common $C^2$ collar (or perturbing a smooth approximation transversely to its two seam circles). Each map preserves all such sums and its inverse does likewise. We obtain global distance isometries, with the group law on all pieces. The glued action is continuous in the uniform topology by compactness of the pieces, and, as isometries of a $C^1$ Riemannian metric, is strongly $C^2$-continuous by the [low-regularity three-mirror argument](the-three-mirror-waist-criterion-and-strong-phase-continuity-for-a-C2-embedding.md). This step does not identify its old transverse trajectories with vertical spatial lines.

For the actual wide curve the full quarter phase on the new waist gives the old half-difference $A-B$ of its opposite chords. A sufficiently long constant-curvature arc now supplies an actual open disk moving rigidly through that full phase. Given original strict reach and chord margins relative to $D_0$, choose $\epsilon$ small using $D_\epsilon\le D_0+2\epsilon$, then use the [one-disk change](one-transported-material-disk-suffices-to-turn-macroscopic-isometric-motion-into-shape-change.md) with its own remaining strict margins.

In particular a sequence for the [global area-moment criterion](finite-global-area-moments-in-the-three-mirror-chart-are-physically-controllable-and-detect-all-latitudes.md) need not maintain a uniform positive width for an unused open flat buffer. Its widths may tend to zero, provided the exact prescribed waist and its cylindrical two-jet pass to a strongly $C^2$ embedded regular limit, the global normalized metric is radial there, and the strict whole-surface margins hold. One could then insert a fresh true cylinder at the **limiting** solution. Construction of such a sequence, or of a terminal closed cap with these properties, is still required.
