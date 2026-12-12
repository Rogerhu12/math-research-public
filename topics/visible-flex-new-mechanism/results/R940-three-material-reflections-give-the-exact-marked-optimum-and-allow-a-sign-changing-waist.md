# Three material reflections give the exact marked optimum and permit a sign-changing waist

**Proved.** The physical disks with a free common waist curvature in [the five-position calculation](../notes/R940-nonlinear-waist-reconstruction-and-the-original-comparison-on-enlarged-physical-families.md#a-smooth-activation-on-the-five-shared-disks) need a motion test which allows positive as well as negative Gaussian curvature along the symmetry curve. The [saddle sign test](./R940-the-saddle-sign-recovers-the-moving-oval-from-any-closed-mirrored-image-without-a-common-metric.md) uses fewer spatial symmetries and gives a stronger uniqueness conclusion in its own setting. The following uses all three coordinate reflections instead. It requires no curvature condition on the waist.

## Eliminating alignment

Let $F_t$ be a continuous family of embeddings of a compact material surface, equivariant for a fixed material action of the eight coordinate signs $D$ and the usual spatial action. For every $u,t$,
$$
 \inf_{Q\in O(3),\,a\in\mathbb R^3}
   \|F_t-QF_u-a\|_\infty
 =\|F_t-F_u\|_\infty .
 \tag{1}
$$
The same holds with $SO(3)$, so the right side is also a lower bound for the reflected alignment problem taken separately. For each label and each coordinate, vanishing is equivalent to being fixed by the corresponding material reflection, by equivariance and injectivity. Hence corresponding coordinates have identical signs along the path. For a single label with positions $X,Y$, average the squared error over its sign orbit, counting multiplicities. The average is
$$
 |X|^2+|Y|^2+|a|^2-2\sum_i Q_{ii}X_iY_i\ \ge\ |X-Y|^2 .
$$
Take the supremum over labels and then use $Q=I$, $a=0$. In particular a single off-axis point can replace a prescribed pair of landmarks. Also $D_0=2\max|F_0|$ by central symmetry. For finite maps without an established path, the lower bound from any single selected sign orbit still holds if its three coordinate products are nonnegative.

## Finitely many placements within an unmarked congruence class

If a nonempty compact set $S$ is invariant under $D$, the sets congruent to $S$ which are also invariant under $D$ form a finite list. Translations disappear because the center of inversion is unique for a compact set.

If there were infinitely many different such placements, take a convergent subsequence of their placing matrices and use the limiting image in place of $S$. The limit still has the sign symmetries. We have now obtained distinct images $U_jS$ with $U_j\to I$. Write $K$ for the closed subgroup of $O(3)$ preserving this new $S$. In each right coset $U_j K$ take a representative $V_j$ closest to $I$ in Frobenius norm. Discard an identity placement if present. Write $\eta_j=\|V_j-I\|\to0$ and take a further subsequence with $(V_j-I)/\eta_j\to B$, a unit skew matrix. For each $d\in D$,
$$
 C_j(d)=V_j^T d V_j d^{-1}\in K,\qquad
 C_j(d)=I+\eta_j(dBd^{-1}-B)+o(\eta_j).
$$
The product $P_j$ of these eight matrices in fixed order belongs to $K$ and satisfies
$$
 P_j=I-8\eta_j B+o(\eta_j)
$$
because the sign average of a skew matrix vanishes. For each fixed $s>0$, $P_j^{\lfloor s/(8\eta_j)\rfloor}\to\exp(-sB)$, by the matrix exponential limit or the local logarithm series. Closure gives $\exp(-sB)\in K$ for every $s>0$. Now $V_j\exp(-\eta_j B)=I+o(\eta_j)$ contradicts minimality. This proves finiteness without assuming the symmetry group itself finite.

## Obtaining a common time

Consider the marked sphere with the standard material reflection action in the three coordinates, as in the two reflected disks. Its waist is the fixed circle of the third reflection, and the marked ends of the first axis are fixed by both other-coordinate sign reversals. A continuous path of congruent images on an interval is constant there by the finite list. The waist image equals the intersection with the horizontal plane by injectivity. Thus the following two criteria apply.

* For an **approximate** motion with a strict marked inequality on an open time interval, it suffices that the waist image vary on that interval. This guarantees a common time in the interval with strict marked inequality and positive unmarked distance from the initial image. If every unmarked distance were zero the congruent images would be constant. For an arclength waist $C(-\sin\alpha,\cos\alpha)$ as velocity, starting on the positive first axis with positive second-axis tangent, a nonconstant coefficient of $\alpha=\phi+\sum w_j\sin(2j\phi)/(2j)$ suffices. Indeed a fixed image gives a fixed starting point (the axis intersections are precisely the two marked points), and the arclength parametrization with fixed orientation is then unique. The continuous angle lift and all coefficients are fixed.
* For an **exact** isometric motion of these $C^2$ spheres with strict marked inequality somewhere, no extra waist test is needed. If every time of strict inequality had image congruent to the initial one, take any connected component of the relatively open set of strict inequality. Its image would be constant. The isometries from a fixed time of that component to the other times would act on this one surface by orientation-preserving intrinsic isometries, starting at the identity. They would fix the waist pointwise by its arclength and the two fixed axis points. An orientation-preserving isometry of a connected surface fixing an arc is the identity. Indeed it is holomorphic in oriented isothermal coordinates and the identity theorem applies. This works with the $C^1$ metric of a $C^2$ surface as in the [finite-fiber argument](./R940-a-finite-complex-fiber-for-any-closed-immersion-in-fixed-material-coordinates.md). Thus the marked displacement would be constant on the component, contradicting continuity at its left boundary since it starts below threshold at time zero.

Here we use that zero Hausdorff distance modulo rigid motions implies congruence for compact images, by taking a convergent subsequence of orthogonal parts and bounded translations. Strictness matters for the argument using open intervals.

## A new active direction inside the disk

For the arclength disk prescription with a common quarter-periodic $K_0(\phi)$, let $Y$ be the initial upper disk, and prescribe the terminal map by the quarter shift and compensating rotation. Put
$$
 d(v)=Y_x(v,0)-Y_y(v,\pi/2),\quad
 h(v)=Y_z(v,0)-Y_z(v,\pi/2).
$$
Equation (1) permits the witness $\sqrt{d(v)^2+h(v)^2}$ at **any** $v$. Even just $|d(v)|$ is a half-chord witness while the two axial radii are positive. With $\rho=C/\alpha'$ and meridian scale $L$, the actual Cartesian transverse two-jet gives
$$
 d'(0)=0,\qquad d''(0)=L^2K_0(0)\big(\rho(\pi/2)-\rho(0)\big).
$$
In particular if $d(0)>0$, $K_0(0)>0$ and $\alpha'(0)>\alpha'(\pi/2)>0$, every sufficiently small positive inward step strictly improves the marked lower bound. A design enforcing the entire marked threshold at the waist in that regime imposes an unnecessary restriction.

For the final saved stage of the five-position smooth activation these signs already hold for the actual defining coefficients. Use the file pivot-1.npz of [script](https://github.com/Rogerhu12/math-research-public/blob/e00865c870442c850c60ad517aefaffe3323ab84/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/e00865c870442c850c60ad517aefaffe3323ab84/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48903501550, SHA-256 735f6a3d2f238b3a062204ec4e6a5f5ac472de3418ef29ed5556bdb2817221ee in archive 16586360028 SHA-256 901d38a1916471c5334e2ed4c0c51e1440e27cf3ed04ba65f0d60a38cb251e65. The first six shared entries lie within $10^{-7}$ of
$$
 (.35729677,-.53089165,.41154962,.16664478,-.15170637,.02761971)
$$
and the initial angle coefficients within $10^{-7}$ of
$$
 (1.26994629,.50811519,.36775632,.35925824,.13673032,-.07326067,-.10871521,-.03967588).
$$
These are raw scalar entries in PIVOT_END, with no spatial differentiation. Summing gives $.28050<K_0(0)<.28053$, $3.42014<\alpha'(0)<3.42017$, $.08870<\alpha'(\pi/2)<.08874$ and $d''(0)>16.8$ for $C=1.0477$, $L=2.285732426255858$. To check $d(0)>0$ directly put $\beta=\phi+a\sin 2\phi$ where $a=w_1/2$. Then $|\alpha-\beta|<.264$. By reflection in the quarter-arc midpoint,
$$
 \int_0^{\pi/2}(\sin\beta-\cos\beta)\,d\phi
 =\int_0^{\pi/2}(\cos\phi+\sin\phi)\sin(a\sin2\phi)\,d\phi
 \ge \tfrac43\sin a > .78 .
$$
The inequality uses concavity of sine on $[0,a]$ and $\sin a\ge a-a^3/6$. Replacing $\beta$ by $\alpha$ costs at most $.264\sqrt2\,\pi/2<.59$, and the resulting integral times $C$ is $d(0)$. Both radii are positive since $\int_0^{\pi/2}|\alpha-\phi|\,d\phi\le\sum |w_j|/(2j)<.90$ and the separate sine and cosine integrals for $\phi$ are one. This proves the strict gain on a genuine interval for these coordinates independently of any completed motion. The size of the interval and the full-sphere and all-time conditions are separate questions.
