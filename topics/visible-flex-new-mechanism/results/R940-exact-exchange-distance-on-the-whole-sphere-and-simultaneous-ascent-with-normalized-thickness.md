# Exact exchange distance on the whole sphere and simultaneous ascent with normalized thickness

**Proved.** Let $X$ be a sphere with the three material mirror symmetries represented by the three Cartesian coordinate reflections, the waist the horizontal mirror and the two other mirrors the meridians $0,\pi/2$. Use a material coordinate $s$ for latitude and $\theta$ for longitude. Put
$$
  \sigma(s,\theta)=(s,\pi/2-\theta),\qquad
  S(x,y,z)=(y,x,z),\qquad
  d(p)=|X(p)-S X(\sigma p)|.
$$
Take the positive octant to be the image octant of the northern fundamental quadrant, with signs chosen accordingly. For any such embedded sphere the optimized marked change from $X$ to its material quarter shift is **exactly**
$$
       L(X)=\max_{\text{northern fundamental quadrant}} d(p).            \tag{1}
$$
In particular a single off-axis point and its companion can use all three displacement coordinates. This identity is static and requires no rotational intrinsic metric. For a rotational-metric sphere satisfying the [automatic transfer assumptions](./R940-automatic-transfer-to-changing-images-for-one-negative-belt-and-a-planar-waist.md), strict thresholds on $L(X)/D$ and reach$/D$ give the same strict thresholds in a true common-metric motion with changing images.

For a further statement take the [simultaneous ascent hypotheses](./R940-simultaneous-ascent-of-marked-ratio-and-normalized-reach-at-a-planar-static-sphere.md) for a smooth rotational-metric sphere with one negative belt and a planar waist. In particular the farthest set is finite, the active curvature and distance-endpoint sets in the open positive caps are finite, and no farthest point belongs to an active distance pair. Assume $L(X)>0$. Select **one** maximizer $p$ of (1). In the special case that one of $p,\sigma p$ is farthest while the other is an endpoint of an active distance pair, require $X(p),S X(\sigma p)$ noncollinear. There is no additional condition in the other cases.

Then on actual nearby static spheres with the same waist length and optical length, all three of
$$
       L(X)/D,\qquad \operatorname{reach}(X)/D,\qquad a-b
$$
increase at least linearly in the positive parameter, with $D$ itself decreasing at least linearly. Here $a\ge b$ are the waist intercepts. For a maximizer in an open cap, if neither label belongs to an active distance pair one can also increase $L(X)$ itself at least linearly.

## Optimal alignment

Compose the material quarter shift with the corresponding inverse Euclidean quarter rotation. Its aligned position is precisely $Y=S X\circ\sigma$ by the meridian mirror. Both $X,Y$ have the same equivariance under all eight sign changes. Corresponding components have nonnegative products because a coordinate plane meets the embedded sphere only on the material fixed locus of that reflection, by injectivity. For a material sign orbit let $x=X(p)$, $y=Y(p)$. For every orthogonal $O$ and translation $h$, averaging squared errors over the sign matrices $B$ gives
$$
  \tfrac18\sum_B |By-O Bx-h|^2
   =|x|^2+|y|^2+|h|^2-2\sum_i O_{ii}x_i y_i
   \ \ge\ |x-y|^2.
$$
This also covers smaller orbits by repetition. The identity attains all the pointwise bounds at once, proving (1). Stability under the transfer follows because uniform perturbations of the two maps by at most $\epsilon$ change the optimized distance by at most $2\epsilon$.

## First-order prescription

Retain the small fixed belt direction with opposite waist derivatives from the simultaneous ascent proof, and its prescription of zero velocity at active cap distance endpoints. Every farthest point is in an open cap. We can prescribe constant translations on small disks about finitely many nonpolar cap points, equivariantly and to arbitrary accuracy in $C^2$, with the polar heights prescribed separately, by the [joint control result](./R940-independent-control-of-the-waist-positive-cap-positions-and-polar-height-on-the-same-sphere.md) used there. Keep inward translations at all farthest points, with the modification below. A radial translation $-X(q)$ at a farthest point $q$ is admissible even with a stabilizer, and its radial scalar product is $-D^2/4$. At the poles use the corresponding axial height prescription.

If the selected pair is in the belt, take the scale of the nonzero waist direction so small that the possible first-order loss in $d(p)$ is strictly dominated by the gain from decreasing $D$ at this fixed rate. The companion is in the belt as well. For a pair in an open cap use the following prescription at its two labels, after reducing both by $S$ to the coordinates of $x,y$ above. Neither can be a pole since $d(p)>0$.

* Initially prescribe $-x$ or $-y$ at farthest labels and zero otherwise. At a label which is neither farthest nor an active distance endpoint and whose orbit is independent of the other, any translation respecting the stabilizer is allowed. At the $x$ label a large positive multiple of $x-y$ makes $d(p)$ strictly increase. At the $y$ label use $y-x$. The zero-coordinate sets agree so these are allowed by every mirror fixing the label.
* At a farthest label with independent orbit, one can add arbitrary multiples of the projection of its difference vector onto its radial perpendicular plane. This leaves the radial scalar product unchanged. When the vectors are noncollinear this projection is nonzero and contributes strictly positively to the derivative of $d(p)$ for a positive multiple. Two distinct equal-length vectors in the same closed octant cannot be collinear. These options thus include every allowed mixed case with a farthest label. When both labels are active distance endpoints the prescribed velocity is zero, and just the decrease of diameter suffices.
* If the two labels are on the same sign orbit, their fundamental-quadrant representatives coincide, so $\theta=\pi/4$ and $y=Sx$. The derivative of $|x-Sx|$ from changing $x$ by $v$ is $2(x-y)\cdot v/|x-y|$. Use a large multiple of $x-y$ or its tangential projection as above when free or farthest, respectively. With an active distance endpoint use zero.

All prescriptions are now fixed with strict slack in the required directional inequalities. Constant translations have zero first curvature change. The approximate control on the disks and belt, followed by polar flattening if needed, leaves the upward change of peak absolute curvature arbitrarily small on its entire active set, and velocities arbitrarily small at the distance endpoints. These are exactly the hypotheses of the two-point reach estimate of the simultaneous ascent proof. With sufficiently small errors that estimate gives the claimed increase in normalized reach and the farthest estimates give the diameter decrease. The chosen single orbit supplies the lower bound for the new maximum even if the maximizing labels change. Keeping the two waist velocities exact in the joint control yields the simultaneous increase of $a-b$.
