# Both normal-ball orders throughout a half turn from one spatial surface

Consider the concrete family whose moving material has the position law $F_\beta(y,p)=Q_{-\beta}F_0(y,p+\beta)$ for $0\le\beta\le\pi$. Here $Q$ rotates about the vertical axis. Its registered circular boundary joins the two fixed marked caps. Let $A$ be the moving image at phase zero and $C$ the union of the fixed caps, including their boundaries. The full image is $Q_{-\beta}A\cup C$ since each true angular variable traverses a full period. Reflection in the waist plane commutes with $Q$. The reference diameter $D_0$ is measured on the entire initial closed surface; the required radius is $\tau=D_0/10$ at every phase. The reasoning also applies to a different prescribed radius.

## 1. Exact elimination of the phase

Let $a,b\in\mathbb R^3$ and abbreviate $u=a_{xy}\cdot b_{xy}$, $w=a_xb_y-a_yb_x$. Direct expansion gives
$$
\min_{0\le\beta\le\pi}|Q_{-\beta}a-b|^2
=(a_z-b_z)^2+|a_{xy}|^2+|b_{xy}|^2-
2\sqrt{u^2+\min(w,0)^2}.
$$
Indeed the only varying dot product is $u\cos\beta-w\sin\beta$. Maximizing it on the upper unit semicircle gives $\sqrt{u^2+w^2}$ if $w\le0$ and $|u|$ otherwise. In the first branch the horizontal projections can align and the answer is $(a_z-b_z)^2+(|a_{xy}|-|b_{xy}|)^2$. In the second branch take the smaller of the two endpoint squared distances. The formula remains valid when either projection lies on the axis or an optimal phase is an endpoint. These alternative expressions also avoid the subtraction of nearby squares in numerical bounds.

For either sign $\sigma\in\{-1,1\}$, use $a=X+\sigma\tau n_X,\ b=Y$ for an active source and static target, and use $a=X,\ b=Y+\sigma\tau n_Y$ for the reverse order. Subtract $\tau^2$ in each case. This gives the exact minimum signed squared clearance over the continuum of times for this material pair. The ordinary tested centers and target points on the same moving component undergo a common rigid rotation, including pairs from opposite reflected halves. Pairs with both points on the static caps remain fixed. Thus every normal-ball inequality for the complete family is accounted for by single-phase inequalities within $A$ and within $C$ and the displayed cross-component minima. This assertion concerns components of the decomposition into moving and stationary images, without any assumption of convexity. Neither the diameter of a later phase nor a component diameter replaces $D_0$.

For a compact embedded $C^2$ surface, positive and negative tangent balls of radius $\tau$ at every point suffice for reach at least $\tau$. In fact if two distinct surface points $X,Y$ minimize the distance to $P$ at $d<\tau$, then $P-X$ is normal and
$$
|Y-X|^2=2(P-X)\cdot(Y-X)\le 2d\,|n_X\cdot(Y-X)|.
$$
Both tangent-ball inequalities imply $|Y-X|^2\ge 2\tau\,|n_X\cdot(Y-X)|$, a contradiction since $Y\ne X$. The seam must already define a regular common $C^2$ immersion, and distinct material points with the same position remain an independent obstruction to embeddedness. The distance formula with $a=X,b=Y$ applies to the cross-component injectivity check too. The shared registered seam represents the same material points and must be treated accordingly.

## 2. All finite material pairs and their physical directions

A direct all-pairs table is unnecessary. For each rotating query $a$ denote its horizontal angle by $\alpha$ and radius by $r$. For a fixed target with angle in $[\alpha-\pi,\alpha]$ modulo $2\pi$, the minimum above is the ordinary squared distance between the two points in the $(r,z)$ plane. For the complementary targets the minimum occurs at $0$ or $\pi$. The least distance to the union of all fixed targets is therefore the minimum of the two endpoint three-dimensional nearest-neighbor distances and the two-dimensional nearest-neighbor distance restricted to the stated angular interval. The endpoints may include all targets since they are admissible even in the alignment branch. Splitting a wrapped interval into two pieces and covering their sorted target indices by disjoint binary tree nodes implements precisely this comparison. For every winning query the program re-evaluates the rotated three-dimensional difference with its actual winning target and phase. All four signs and source orders are retained. A listed moving point at phase zero is a physical orbit representative: at the reported angle $\beta$ its material angular label is $p_0-\beta$ modulo $2\pi$. Following the actual moving point with the same old label $p_0$ gives a different orbit. Since every material angle is included, this change of variables preserves the continuous all-pairs criterion. The closest cross-position report identifies the two spatial samples and leaves their material equivalence on the seam to the gluing check. Coincident polar angles and points on the axis do not require a direction convention for the final distance, because both endpoint comparisons always participate.

For a selected phase, signed center order and two material labels write $d=Q_{-\beta}a-b$. The normalized squared deficit is $1-|d|^2/\tau^2$. Its derivative on this fixed branch is
$$
-2d\cdot(Q_{-\beta}\delta a-\delta b)/\tau^2
 +2|d|^2\,\delta\tau/\tau^3.
$$
At an interior maximizing phase its phase derivative vanishes. At a tie the individual frozen choices remain physically evaluable directions; the maximum need not be differentiable. A moving center varies as $\delta X+\sigma(\tau\,\delta n_X+n_X\,\delta\tau)$; a stationary cap center can still vary by $\sigma n_Y\delta\tau$ when the initial diameter changes. These terms are included in the shape rows. A new finite step needs the extremal search on its own updated geometry, normal fields and reference diameter.

The angle-tree implementation uses floating-point coordinates from the actual spatial six traces. It eliminates sampling in time for the specified finite material pairs, subject to the stated floating-point error. A continuous reach certificate still requires directed spatial enclosures on both material domains, regular and injective gluing, and the corresponding same-component tests. The first formula can be evaluated directly on such boxes by outward arithmetic, with each ambiguous determinant sign enclosed by both applicable branches. All of these operations preserve the same fixed material.
