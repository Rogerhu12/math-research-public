# The full moving inward panel retains radius .943 on an arbitrary thick completion

Let the smooth closed carrier contain exactly the prescribed cylindrical open patch $G(s,y)=(\Gamma_x(s),y,\Gamma_z(s))$ for the complete material period and $|y|\le1.08$, as in the [single-carrier reduction](R940-a-single-rotational-metric-sphere-with-a-wide-moving-rigid-circular-seat-reduces-the-closed-isometry-problem-to-one-static-embedding.md). Assume its reach is at least $r_0=.955$. Replace the moving radius-$a=1.04$ disk by the specified inward panel of depth $.055$. For the whole $3.90$ or $4.00$ arclength sweep, **the complete decorated surface has reach at least $r=.943$**. The proof allows a nonconvex completed carrier and imposes no star-shapedness or symmetry condition on its soft region. It also works with any reference radius between $.943$ and $.955$ by using that radius in the estimates below. If $D_0\le9.42$ on the undecorated reference, the full original panel can therefore be used without reducing its depth. The inward replacement stays in the original solid; the closed convex hull and diameter are unchanged because each removed cylinder point remains between two retained points on its generator.

Use an outward cylindrical normal $n$ and arclength tangent $T$ on the actual radius-$R=300$ circle. In local material coordinates $\ell,y$ centered on the panel, put
$$
h=-.055(1-(\ell^2+y^2)/a^2)_+^4,\qquad b_1=1+h/R,\qquad
L=\sqrt{1+(h_\ell/b_1)^2+h_y^2}.
$$
The replacement is $G+hn$, with unit outward normal $(n-h_\ell T/b_1-h_y e_y)/L$. At every point $|\nabla h|<.102$ and $|\nabla h|^2\le .483\,|h|$, since $\max_{0\le u\le1}u(1-u)^2=4/27$. Also for either coordinate $z=\ell,y$,
$$
|h_z|\le .483(a-|z|).
$$
For example, divide $8(.055)|z|(1-z^2/a^2)^3/a^2$ by $a-|z|$ and use $t(1-t)^2(1+t)^3\le8(4/27)$ with $t=|z|/a$.

## The protected old slab and its two ends

For either sign $\sigma$, write $C=G+hn+\sigma rN_h$ for the outward or inward center of the new radius-$r$ ball. The planar components of $C$ have a genuine nearest foot on the same original circular arc. Its arclength differs from the current station by at most $Rr|h_\ell|/[(R-r-.055)\min b_1]$, which is less than $.46(a-|\ell|)$. Thus even the limiting stations retain the open circular margin. Its signed planar distance $d$ from $\Gamma$ is determined exactly by
$$
R+d=\sqrt{(R+h+\sigma r/L)^2+(r h_\ell/(Lb_1))^2}.
$$
The correction from the second summand is nonnegative and at most $r^2(h_\ell/b_1)^2/[2(R-r-.055)]$. Since $1-1/L\le|\nabla h|^2/(2\min b_1^2)$, this gives $|d-\sigma r|<1.24|h|$ whenever $h\ne0$, and $d=\sigma r$ otherwise. For the positive sign $d\le r$, using $h\le0$ and that the nonnegative square-root correction is less than $.001|h|$. For the negative sign the inward distance is smaller than $1$, since the square-root correction points outward and $r+.055=.998$. The inner nearest-foot calculation is valid because the planar convex curve has reach at least $1$.

At every physical height $|y'|\le1.08$, the entire planar interior of $\Gamma$ lies in the old hard-surface inward balls or on the hard surface itself. Indeed the distance of any interior point to the boundary is at most $b<1.04$, using the bounding horizontal strip $|z|\le b$. A nearest boundary point supplies the normal radius segment, and any depth strictly between $0$ and $2r_0$ lies in its open inward ball. The exterior planar points with distance strictly between $0$ and $2r_0$ are covered by the corresponding outward balls. No other point of the original closed surface can be in either union. Each new normal ball has planar signed distances above bounded by $d+r\le2r$, by the one-Lipschitz signed distance to the convex curve. Thus within these heights the only original surface it could meet is the known cylinder. The remaining interaction with that explicit patched cylinder is addressed below.

To exclude an unknown portion returning through $|y'|>1.08$, let $E=1.08-|C_y|$. The preceding derivative bound gives
$$
E\ge .04+.544(a-|y|),\qquad
E^2\ge 2r(1.24)|h|.
$$
For the second inequality use $(1-u^2)^2/(1-u)=(1-u)(1+u)^2\le32/27$, $u=|y|/a$. If $E\ge r$ the ball stays in the protected slab. Otherwise take an original center of sign $\sigma$ at the planar foot of $C$ and at the nearer slab edge $y'=\pm1.08$. Its horizontal distance from $C$ is $|d-\sigma r_0|\le r_0-r+1.24|h|$. At that boundary height the proposed normal ball meets only its concentric horizontal disk of radius $\sqrt{r^2-E^2}\le r-1.24|h|$. Consequently that entire disk lies in the original radius-$r_0$ ball. At a further axial distance $q\ge0$, the largest squared distance from the old center is
$$
\big[|d-\sigma r_0|+\sqrt{r^2-(E+q)^2}\big]^2+q^2 .
$$
This is nonincreasing while the cross section exists. The far edge has at least the same clearance. All open-ball intersections beyond either slab edge therefore lie inside a genuine original hard normal ball and contain no unprescribed part of the old closed surface.

## Interactions inside the known cylinder

An infinite cylinder over $\Gamma$ with this one compact replacement has a uniform two-sided normal tube of radius $.943$. Its undeformed part has maximum principal curvature $1$ and the replacement has principal magnitudes below $.42$ by the two-jet estimate in the linked source. Use the horizontal origin $(\Gamma_x(s_c),-.025)$, where $s_c$ is the current material center of the insert. For an offset to remain a regular graph over horizontal bearing and axial height, it suffices that $\langle X_h-O,N_h\rangle/|N_h|^2>r$, using horizontal projections in both factors. Off the panel the quotient exceeds $.974$, since $\Gamma$ is a unit outer parallel and $(\Gamma_x(s_c),0)$ belongs to its inner convex segment.

On the panel itself the original centered horizontal support is at least
$$
[b-R(1-\cos(2/R))+.025]\cos(3.10/R)>1.032 .
$$
Here $b>1.014$ follows directly from the first circular part, the minimum tangent height of the transition and the final radius-$300$ part:
$b\ge\sin(c/2)+.12\sin(3.10/R)+R(1-\cos(3.10/R))$. The centered tangential position differs from $\ell$ by less than $.0111$, using $(b+.025)\sin(3.10/R)+a^3/(6R^2)$. Also $|h|+\ell h_\ell\le .055\max_{0\le u\le1}(1-u)^3(1+7u)<.0693$. The post-replacement horizontal support quotient is therefore at least
$$
\frac{1.032-.0693/\min b_1-.0111(.102)/\min b_1}{\sqrt{1+(.102/\min b_1)^2}}>.954 .
$$
Each offset at $|t|<.943$ is immersed and its projection to bearing and height is a local diffeomorphism. The map is proper on the infinite periodic cylinder and has degree one on the unaffected high cylinder. Each offset is consequently globally one-sheeted and the layers are strictly nested: at each world height and bearing their horizontal radius has positive derivative in the outward offset parameter. This proves the asserted tube on the explicit cylinder, and hence excludes all other known hard surface points from the open balls based at the new panel.

## The whole normal bundle

The preceding tests exclude every other point of the complete corrected surface from the open radius-$r$ ball in either direction based at a new point. Balls based at unchanged points need not be ordered separately. For any $|t|<r$, two unchanged points have distinct offset centers by the original reach. If two offset centers at that same $t$ coincide with at least one foot new, the other foot lies strictly inside the sign-$t$ radius-$r$ ball based at the new foot, by the triangle inequality. Equality would force the two unit normals equal and then the two feet equal. The zero-offset surface is embedded by the same cylinder inclusion and shallow inward normal-graph construction. The absolute curvature bound and the old reach imply each complete offset is also an immersion. Smooth compact oriented embedded offset layers are strictly nested throughout this interval, because their velocity in the outward normal is one. For example, local nesting compared to any one layer follows in its ordinary tubular neighborhood, and compact parameter subintervals transmit the nesting by subdivision. Hence the full normal map has no intersection between different parameter values either. Every point less than $r$ from the compact surface has a minimizing normal foot, and normal injectivity makes it unique. This proves the claimed reach on any completed carrier satisfying the stated original hard data and radius.
