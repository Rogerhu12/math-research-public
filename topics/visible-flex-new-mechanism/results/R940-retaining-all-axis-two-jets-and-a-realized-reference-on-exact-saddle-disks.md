# Retaining every position two-jet at a mirror saddle and a realized comparison

**Proved.** At an orthogonal mirror crossing of negative Gauss curvature, equality of the metric and Gauss curvature **at the crossing** suffices to impose the actual reference metric on a positive-width disk, with arbitrarily small changes in the spatial $C^2$ norm. This statement uses local regularity in one coordinate as specified below. The full position two-jet of each pose at the crossing, including its separate principal curvatures, is retained. A pose already realizing the prescribed metric locally may be held fixed.

## Data and precise scope

Use two material coordinates $u,v$ odd under their separate mirror reflections. In a common neighborhood of the origin let $Y$ and a compact family $X_t$ be $C^{2,1}$ immersions with the indicated reflections acting in perpendicular spatial planes. Require uniform spatial $C^{2,1}$ bounds and continuity into $C^2$. The first and second derivatives below are in these same material coordinates. The family may be finite. Set
$$
 H=(dY)^T dY,\qquad D=K_H\det H.
$$
Suppose $D(0)<0$ and on the closed side $v\ge0$ the one-sided derivative $D_v$ exists and is Lipschitz. In particular this holds for a position smooth up to each closed quadrant from inside, with $C^2$ mirror continuation, provided the radial derivatives through order three have the needed $u$ regularity. More explicitly it suffices for $\partial_v^jY$, $0\le j\le3$, to have Lipschitz derivatives through order two in $u$ on this side. All Christoffel symbols are Lipschitz. Gauss and compatibility for this reference hold almost everywhere by differentiating its Lipschitz first-order frame equations.

Assume exactly
$$
          (dX_t(0))^T dX_t(0)=H(0),\qquad K_{X_t}(0)=K_H(0).
          \tag{1}
$$
For every $\epsilon>0$ the new family agrees with the old off a fixed disk of radius $2r$, preserves the two mirrors, and induces $H$ on the concentric disk of radius $r$, for a single $r>0$ independent of $t$. The full $C^2$ change is smaller than $\epsilon$. The radius may be arbitrarily small. The new positions agree with the old through second order at the origin and still vary continuously into $C^2$. In a path with a designated anchor $X_{t_*}=Y$, the anchor can be preserved exactly. The same holds for any anchor given by an ambient isometry of $Y$. Conditions (1) are also necessary to retain all these two-jets.

## Construction

At the corner both tangent vectors are perpendicular and lie along the separate reflection directions. The mixed second derivative vanishes, since a vector odd under both spatial reflections vanishes. Both pure second derivatives lie on the line of intersection of the two planes and are normal. Choose each normal there so that the $uu$ normal coefficient is positive. This is a continuous choice, since the Gauss determinant is negative. Denote the corresponding normal curvatures in the $u$ direction by $k_t>0$ and $k_*>0$ at the origin. The other two normal curvatures are forced to be $K_H(0)/k_t$ and $K_H(0)/k_*$. In particular the two pure second derivatives of $X_t$ are prescribed once its tangent frame, normal and $k_t$ have been specified.

On the reference mirror $v=0$, extend its chosen normal continuously. Write $k_*(u)$ for its even Lipschitz curvature in the $u$ direction, so $k_*(0)=k_*$. Use the new even curvature
$$
             k_t(u)= k_t + k_*(u)-k_* .
$$
This is positive uniformly on a common short segment. Integrate the planar unit tangent by the signed turning angle $\int_0^u k_t(x)\sqrt{H_{uu}(x,0)}\,dx$, starting at the true tangent and turning toward the chosen normal. Integrate the resulting tangent against $\sqrt{H_{uu}}\,du$ from $X_t(0)$. Supply the transverse derivative $\sqrt{H_{vv}(u,0)}$ times the constant unit vector in the old $v$ tangent direction at the crossing. The mirror is intrinsically geodesic, $H_{uv}=0$ on it, and the signed second form there is
$$
     (a,b,c)=(H_{uu}k_t(u),0,D/(H_{uu}k_t(u))).
$$
Indeed, differentiating the transverse vector tangentially gives no normal component. These initial data satisfy the frame equations along the mirror. At zero they reproduce the full two-jet by (1) and the parity facts above.

Use the [Lipschitz hyperbolic evolution](./R940-a-closed-thick-motion-preserving-the-actual-repaired-metric-on-a-whole-negative-waist.md#extending-the-turns-into-the-unchanged-intrinsic-metric) with the Christoffel symbols of $H$. Its unknowns are $(b,c)$, with $a=(D+b^2)/c$. The characteristic speeds $(b\pm\sqrt{-D})/a$ are uniformly separated and bounded near the data. The argument of equation (3) there needs only the Lipschitz bounds of $D,D_v,\Gamma$ and the uniform Lipschitz bound of the initial data. For a segment, work in a trapezoid whose sides recede faster than the maximum absolute characteristic speed. Equivalently, extend the coefficients and starting data by constant continuation at both ends, use the transport iteration, and restrict to the trapezoid before integrating the position frame. Every backward characteristic in that trapezoid stays over the original data. The Gauss equation and frame compatibility are used only there. This produces $C^{2,1}$ positions $P_t$ with uniform bounds on a fixed smaller rectangle, continuous in $C^2$. Their induced metric is exactly $H$.

Reflection in $u$ follows by uniqueness of the initial value problem and reflection in $v$ supplies the other side. The pure second derivatives on $v=0$ lie in its spatial plane by the frame equations and the mixed derivative is perpendicular to it. Thus this continuation is $C^{2,1}$. At the anchor the reference second form solves the same system and the frame and position have the same starting data, giving $P_{t_*}=Y$.

For a smooth radial cutoff equal to one inside radius $r$ and zero outside $2r$, put $X_t^{\rm new}=X_t+\chi_r(P_t-X_t)$. The matched position two-jets give for $j=0,1,2$
$$
 \sup_{|p|\le 2r}|D^j(P_t-X_t)(p)|\le C r^{3-j}.
$$
After differentiating the cutoff the same powers remain. In particular the second derivatives change by $O(r)$ and the Gram by $O(r^2)$ uniformly in $t$. The anchor does not change. If $H$ is a metric fixed on a closed material surface, then an existing strict uniform spectral inequality against $H$ persists by compactness and positive definiteness. The same argument applies to finitely many disjoint disks, using transported data on symmetry partners.

## Geometrical and numerical implications

A compact family of closed embeddings with reach uniformly greater than $R>0$ keeps reach at least $R$ under these sufficiently small changes. Indeed the old normal maps on the closed interval $[-R,R]$ are $C^1$ embeddings with invertible derivative, uniformly over the compact family. The new maps are uniformly close in $C^1$. Local injectivity follows uniformly in small coordinate balls by comparison with the fixed central derivative. For pairs outside those balls there is a compact positive separation. Any nearest-point pair at distance less than $R$ would then contradict normal injectivity. Strict diameter and displacement tests persist as well. For image separation at a witnessing time one may use the sum of the uniform errors of the two positions as a bound on the change of the infimum of rigidly aligned Hausdorff distances.

This gives a use for nonzero negative axial curvature shared exactly by different realized poses. It permits different curvatures along the mirror, even far apart, so long as their products and tangent Grams satisfy (1). It preserves a chosen comparison sphere and imposes its metric on open disks without modifying the matched jets. Neither (1) at finitely many feet nor this construction verifies a global thickness or metric estimate for an input known only at sample points. In a refinement the disk radii are allowed to shrink.
