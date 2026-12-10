# Two exact finite polar caps on one thick matched sphere

**Proved.** On the exact fixed sphere of [R1594](R1594-one-thick-matched-sphere-and-the-waist-antipode-obstruction.md), the two complete material disks of radius coordinate $r\le .75$ admit independent finite nonrigid isometric motions. At all times their signed normal neighborhoods through $|u|\le1.174$ are embedded and mutually disjoint. Increasing the distance of their two poles by $4.71$ pays more than $.2D_0$ in the full Euclidean registration quotient. The lower disk's terminal pole also excludes congruence of any completed terminal image with the initial sphere. These conclusions fix the actual target metric, both cap boundaries, a macroscopic displacement and both adjacent normal fields. A full-width annulus joining the two caps with the same metric and reach remains open. The opposite strategy of decreasing the distance of these two poles cannot give the required two-point certificate on this metric.

## Initial diameter and the pole distance

Use exactly the fixed R1594 root, the original centrally symmetric meridian, and its reported notation. Keep $\gamma=.6$, the turn length $2.308<b<2.309$, its entrance radius $4.364<r_T<4.367$, $\theta_0\in(.16,.169)$ and $5.693<r_W<5.754$. The true initial diameter is twice the supremum of the distance to the center. The height gained in the turn is
$$
 H_T=b\int_0^1\sin\theta(v)\,dv<
 2.309\left(.18+\frac{.91}{\pi/2-.169}\right)<1.917.
$$
Indeed on the central interval the angle is affine and the difference of the two cosines is at most one. On the first half of the turn the radius is at most $4.367+2.309/2$ and the height magnitude is at most $1.917$. On the second half the radius is at most $5.754$ and the height magnitude at most $2.309/2$. Twice either resulting norm is below $11.74$. For $r\le1.25$ the earlier height bound $4.2$ suffices. On $1.25\le r\le r_T$ use the convex squared norm bound $r^2+[.30(4.367-r)+1.917]^2$ at the two endpoints. Consequently
$$
 11.386<2r_W\le D_0<11.74,\qquad \operatorname{reach}(F_0)\ge1.36 .
$$
The last bound is the existing signed tube of the entire initial body.

Write $d_0$ for the initial pole chord. The first parabolic disk contributes vertical height $.16875$ per half. The following two drops have heights at most $.75(.50)$ and $.30(.50)$. The first and second cones gain less than $.30(2.9561-1.25)$ and $.169(4.367-3.4561)$. Adding $H_T$ gives $d_0<6.56<.6D_0$. For a lower bound use the same parabolic rise, the first cone slope $>.297$, and the existing lower bound $H_T>1.45$ from [R1588](R1588-two-slope-drops-match-physical-modes-two-and-three-on-a-mirrored-sphere.md). Thus
$$
                 d_0>2(.16875+.297(2.9561-1.25)+1.45)>4.24 .
$$

In any isometric realization with reach at least $\tau=.1D_0$, the chord between the same two material poles is at least $2\tau$. Indeed their intrinsic distance is the full meridian length $2S\ge2r_W>\pi\tau$. For a submanifold of reach at least $\tau$ a chord $d<2\tau$ has intrinsic distance at most $2\tau\arcsin(d/(2\tau))$. This gives the asserted lower bound on their chord. Consequently half of any *decrease* of this chord is at most $(d_0-.2D_0)/2<.2D_0$. This restricts the certificate from these two points only.

## Exact moving disks on the fixed material metric

In material Cartesian coordinates at either pole the full disk $x^2+y^2\le(3/4)^2$ carries
$$
 g=dx^2+dy^2+\gamma^2(x\,dx+y\,dy)^2 .
$$
For $1/1.20\le\lambda\le1.20$ define
$$
 A(x)=\sqrt{1+(1-\lambda^2)\gamma^2 x^2},\quad
 B(y)=\sqrt{1+(1-\lambda^{-2})\gamma^2 y^2},\qquad
 F_\lambda(x,y)=\left(\int_0^x A(v)\,dv,\int_0^y B(v)\,dv,
              \tfrac{\gamma}{2}(\lambda x^2+\lambda^{-1}y^2)\right).
$$
The two horizontal derivatives are orthogonal, and their squared norms are $A^2,B^2$. Adding the vertical terms gives $I_{xx}=1+\gamma^2x^2$, $I_{yy}=1+\gamma^2y^2$, $I_{xy}=\gamma^2xy$. Positivity of both radicands gives a smooth embedded closed disk, including its pole. At $\lambda=1$ it is the actual reference paraboloid. Rotating the material coordinates alone preserves $g$. Composing with the matching inverse space rotation makes the resulting initial placement identical to the prescribed reference. Reflection supplies the upper orientation.

Take $t\in[0,1]$. Use $\lambda=1.20^t$ and phase zero on the lower disk and $\lambda=1.17^{-t}$ and material phase $\pi/5$ on the upper disk. Keep the lower pole fixed, move the upper pole out along the original oriented axis by $4.71t$, and allow any continuous upper rigid rotation about that pole starting at the identity. All maps and spatial derivatives up to order two depend continuously on time. At $t=1$, the two-point registration error against any rotation, reflection and translation is at least half the increase of the pole distance, namely $2.355>.2D_0$. The reverse triangle inequality proves this without a preferred spatial frame.

## Signed normal coordinates of both disks

Put $u=\int A$ and $v=\int B$. The horizontal image of the disk is the sublevel set of $x(u)^2+y(v)^2$, which is convex because the second derivatives of its two terms are $2/A^4$ and $2/B^4$. The graph height has diagonal Hessian $\gamma\lambda/A^4,\gamma\lambda^{-1}/B^4$ in these coordinates. Indeed its $u$ derivative is $\gamma\lambda x/A$ and $(x/A)_x=1/A^3$. The curvature estimate retains the unit-normal denominator. Both principal curvatures are positive and at most the largest eigenvalue of the horizontal Hessian divided by $\sqrt{1+|\nabla f|^2}$. For the potentially largest diagonal entry,
$$
 \frac{\gamma\lambda/A^4}{\sqrt{1+|\nabla f|^2}}
 \le\frac{\gamma\lambda}{A^3\sqrt{1+\gamma^2 x^2}} .
$$
The analogous inequality holds for the $y$ entry. Hence the true principal curvatures are bounded by $C=.72/[1-.44\cdot.2025]^{3/2}<.83$, strictly below $1/1.174$ on the *whole* disk.

To prove the global signed tube, use the whole supporting plane at each cap point. In horizontal slope coordinates $p=\nabla f(u,v)$ the map to the offset at normal parameter $a$ has horizontal part
$$
 (u,v)-a\,p/\sqrt{1+|p|^2}.
$$
The rectangular extension of the separable formula to $|x|,|y|\le .75$ satisfies the same curvature estimate. The slope image of that rectangle is a rectangle since each component is strictly increasing and depends only on its own coordinate. On it the horizontal offset equals the gradient of $f^*(p)-a\sqrt{1+|p|^2}$, where $\nabla f^*=(u,v)$. This function has positive definite Hessian whenever $|a|\le1.174$, by the preceding strict principal-curvature inequality (or conjugation by $(\nabla^2 f)^{1/2}$). The next direct two-point argument also excludes coincidences between *different* offsets. For any two slopes $p,p'$ on this convex rectangle write $s(p)=\sqrt{1+|p|^2}$. The same Hessian inequality gives
$$
 f^*(p')-f^*(p)-\nabla f^*(p)\cdot(p'-p)
 \ge C^{-1}\big[s(p')-s(p)-\nabla s(p)\cdot(p'-p)\big].
$$
The tangent halfspaces supporting the graph's epigraph at all its points therefore contain the radius-$C^{-1}$ ball on its inward normal at the point with slope $p$. Indeed the left side divided by $s(p')$ is the signed tangent-plane distance of the point at $p$ from the plane at $p'$, and the bracket divided by $s(p')$ is $1-N(p)\cdot N(p')$. The ball on the opposite side is exterior by convexity. Every open tangent ball of radius $C^{-1}$ is thus disjoint from every other graph point. Shrinking to $|a|\le1.174<C^{-1}$ gives strict nearest-point inequalities and excludes any shared offset center by exchanging its two alleged footpoints. Restricting the full rectangle back to the material disk preserves these inequalities, including at its boundary.

Every cap point is within the true radial arclength $.776$ of its pole. Its entire signed tube through $1.174$ therefore lies within distance $1.950$ of the pole. The moving pole distance is at least $d_0>4.24>2(1.950)$. This proves mutual disjointness for every allowed upper pose. It leaves the interaction of the connecting annulus with the caps to a whole-surface construction.

## Image change forced by one finite cap

On $F_0$, the pole curvature $K=\gamma^2=.36$ occurs only at the two poles and both are umbilic. On their open parabolic disks $K=.36/(1+.36r^2)^2$. On the first drop $\nu_r\le .6$ and $\nu/r<.6$, because $\nu$ interpolates the parabolic value and a smaller constant there. Here $\nu=w/\sqrt{1+w^2}$ and $K=\nu_r\nu/r$. The cones have zero $K$, the second drop has nonpositive $K$, and on the turn $|K|<.674/4.33<.156$. Reflection covers the other hemisphere. The terminal lower pole has principal curvature magnitudes $.72$ and $.5$: it has the same $K=.36$ but is nonumbilic. No Euclidean motion, including a reflection, can carry this open cap into $F_0$. For any compact embedded terminal completion its full image therefore has positive Hausdorff distance from the Euclidean orbit of $F_0$; the orbit of a compact nonempty set is closed, by compactness of rotations and boundedness of translations along any convergent sequence.

[Whole-sphere Cartesian developments](../notes/2026-12-10-r1599-two-exact-caps-and-the-connecting-annulus.md) used the two finite cap formulas as hard data. Their largest terminal metric errors occur in the angular entry on the intervening annulus. The cap certificate above does not transfer to that annulus.