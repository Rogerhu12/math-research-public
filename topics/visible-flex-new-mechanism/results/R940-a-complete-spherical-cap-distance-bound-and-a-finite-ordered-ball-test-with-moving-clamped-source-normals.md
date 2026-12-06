# A distance bound for the complete moving polar disk and a finite test for moving ordered-ball endpoints

## The true four-corner cap cells

Let the retained spherical material disk have metric $S^2(d\theta^2+\sin^2\theta\,du^2)$ on $0\le\theta\le a$. The actual spatial immersion $X$ may be a spindle deformed from the round embedding. Suppose the two principal curvatures have absolute value at most $B$. In its material polar coordinates the Gauss formula gives
$$
 |X_{\theta\theta}|\le BS^2,\qquad
 |X_{uu}|\le S|\sin\theta\cos\theta|+BS^2\sin^2\theta .
$$
Indeed the intrinsic acceleration of a meridian is zero and that of a constant-latitude curve is $-\sin\theta\cos\theta\,\partial_\theta$. At the pole the angular derivative vanishes and the inequalities pass to the one-sided limit.

On a rectangular cell of widths $b,c$, let $Q$ be the convex hull of its four actual corner positions. One-dimensional linear interpolation has vector-valued error bounded by $b^2\sup|X''|/8$, by the scalar Green-kernel formula applied to the vector and the triangle inequality. Interpolate first in one direction and then in the other. The weights are nonnegative and sum to one in each interpolation. Consequently every true point lies within
$$
 d=\frac18\left[ BS^2 b^2+
 (S/2+BS^2\sin^2a)c^2\right]
$$
of its bilinear interpolant in $Q$, for $a\le\pi/2$. The mixed derivative is unnecessary. This covers the first ring ending at the pole as well.

For a candidate spatial center $C$, any vector $v$ of norm at most one gives
$$
 \operatorname{dist}(C,Q)\ge\max(0,\min_i v\cdot(C-X_i)).
$$
The right-hand side can be maximized over a finite collection of directions, and combined with the distance to an axis-aligned box containing $Q$. Subtract $d$ and take the minimum over the cells to obtain a lower bound for the distance to the whole disk. If the corner positions have verified errors $e_i$, subtract their maximum too. For computational pruning a four-corner hull lies inside the ball about their mean with radius the largest corner-to-mean distance. Truncating the final lower bound at a fixed upper limit therefore allows omission of demonstrably more distant cells. Continuous choices of the trial directions, such as $v=(C-Y)/\sqrt{|C-Y|^2+\delta^2}$ with a fixed positive $\delta$ and a fixed barycentric point $Y$, preserve time continuity. The original full-disk node covering is a second independent lower bound.

For the particular retained hard disk, $S=1.49,a=.723$. The actual $h$ varies between the two stored values near .86 and .944. Write $D=\sqrt{1-h^2\sin^2\eta}$. In the original axial latitude of this horizontal-axis spindle, $ |\eta|\le\theta$, and the absolute principal curvatures before its world rigid motion are $h\cos\eta/(SD)$ and $D/(Sh\cos\eta)$. Since $D\ge\cos\eta>1-.724^2/2>.737$, both are below 1.1. Thus $B=2$ is valid for the complete donor at every time. Its 29 by 192 physical cells admit the displayed second-order bound. The numerical search uses an outward allowance and retains the actual hard nodes. An interval claim about the coordinates would require verified node enclosures.

## Moving endpoints with a fixed source tangent plane

Let an oriented immersed sheet have unit normal $N_i$ and tangent plane $E_i$ at $X_i$. Consider one finite ambient change $Y(X)=X+V(X)$, where $V=\sum c_l f_l(X)e_l$ and $\|DV\|_\infty<1$. At any selected source impose the two linear equations
$$
 N_i\cdot DV(X_i)T_{ia}=0,\qquad a=1,2 ,
$$
for any basis of $E_i$. The full deformed tangent plane is then exactly $E_i$. Along $X+tV(X)$, the tangent restriction stays invertible with positive two-dimensional determinant in that plane, so its oriented normal stays $N_i$ throughout. This holds when several fields overlap at the source. A plateau of constant translations gives the same conclusion automatically.

For a target $X_j$ and nonzero witness direction $v$, a sufficient finite condition for the ordered ball of either sign is
$$
 v\cdot[Y(X_i)+\sigma rN_i-Y(X_j)]\ge r|v| .
$$
This is linear in all control coefficients. The target moves freely, and its normal is not needed for this order. Mirrored points are handled by reflecting the spatial location and displacement of the appropriate endpoint. The opposite ordering is checked with its own source. At all other points a finite nonlinear test still uses the true inverse-transpose normal. Small numerical stationarity of the normal equations is recorded separately from exact analytic preservation.

A numerical tolerance on the normal equations can also be accounted for in an enclosure. For an orthonormal tangent frame $P$, put $a=|P^TDV(X_i)^TN_i|$ and $m=1-\|DV\|_\infty>0$. The tangential projection of the old normal onto the new tangent plane has norm at most $a/m$, because the least stretching of the two transformed unit tangent vectors is at least $m$. If $a/m<1$, continuity along the straight homotopy selects the positive cosine. Thus the unit-normal displacement is at most $\sqrt2 a/m$. Adding $r|v|\sqrt2 a/m$ to the right side of the frozen-normal row covers this error. The numerical physical trials also evaluate both sides directly with the new normal.

## A finite quadratic bound when the source normal moves

Let $P$ be an orthonormal tangent frame at the old source. Set $A=I+P^TDVP$ and $b=P^TDV^TN$. The two deformed tangent columns are $PA+Nb^T$. If $\|DV\|\le L<1$, the determinant of $A$ stays positive along the straight homotopy and its minimum singular value is at least $m=1-L$. Writing $w=A^{-T}b$ gives the oriented unit normal
$
 N'=(N-Pw)/\sqrt{1+|w|^2}.
$
The difference between $N'$ and $N-Pb$ is the sum of $P(b-w)$ and $(1/\sqrt{1+|w|^2}-1)(N-Pw)$. The second vector has norm $\sqrt{1+|w|^2}-1\le |w|^2/2$. Also $b-w=A^{-T}(A^T-I)b$ and $|w|\le |b|/m$. Consequently for any witness direction $v$,
$
 |v\cdot(N'-N+Pb)|
 \le \frac{|P^Tv|}{m}\|A-I\|\,|b|
       +\frac{|v|}{2m^2}|b|^2 .
$
This retains the true first variation. It holds for a sum of arbitrary ambient-vector fields, including fields with overlapping supports. For a convex sufficient control inequality, replace $\|A-I\|\,|b|$ by $(\tau\|A-I\|_F^2+|b|^2/\tau)/2$ at any fixed $\tau>0$. Subtract $r$ times the resulting remainder from the affine ordered support evaluated with $N-Pb$. If this lower bound exceeds $r|v|$, the finite ordered ball passes at that source and target. When $b=0$ the linear row from the preceding section is exact in the retained direction and requires no quadratic penalty.

There is a simpler evaluation along one candidate control vector $c$. At amplitude $\alpha$, $A-I$ and $b$ are both $\alpha$ times their value at unit amplitude. A verified bound on $\alpha\|DV_c\|$ supplies one common $m$ for an interval of amplitudes. Each selected ordered support then has a scalar quadratic lower bound with explicit coefficients. Their simultaneous superlevel set on this interval is convex. This can be used to truncate a real candidate direction before evaluating its new six-jets on every retained representation. The implemented search uses floating point for this scalar intersection and reports the final actual signed ordered distances separately.

The full polar-cell source is scripts/r939_bound_the_distance_to_an_entire_true_moving_spindle_cap_by_its_material_quadrilaterals_and_normal_curvature.py. The selected-contact calculation retains physical endpoint positions, both normals, the exclusion length, oriented rays, and the two new endpoint norms. Neither a handful of protected nodes nor a finite list of chords establishes global reach.
