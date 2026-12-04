# All lengths of upward planar meridians with prescribed endpoints and a bound on unsigned curvature

Fix a radius $r>0$, two physical points and their upward unit tangents in a vertical plane. Write $T(\theta)=(\sin\theta,\cos\theta)$ in horizontal and vertical coordinates. Let $\theta_0,\theta_1\in[-\pi/2,\pi/2]$ and let $D$ be the vector from the first point to the last. Consider unit-speed $C^{1,1}$ paths satisfying $|\theta'|\le1/r$ with nondecreasing height. No restriction on the number of reversals of bending is imposed.

Choose
$$
 -\pi/2\le m\le\min(\theta_0,\theta_1),\qquad
 \max(\theta_0,\theta_1)\le M\le\pi/2.
$$
There are two orders. Let $\Gamma$ be the three traversals $\theta_0,m,M,\theta_1$, or $\theta_0,M,m,\theta_1$. Along each traversal integrate with positive angular arclength $|d\theta|$. Define
$$
 C=r\int_\Gamma |d\theta|,\qquad
 V=D-r\int_\Gamma T(\theta)|d\theta|,\qquad
 c=(m+M)/2,\quad w=(M-m)/2 .
$$
A physical length $L$ is attainable if and only if at least one such choice satisfies
$$
 L-C\ge |V|,\qquad T(c)\cdot V\ge(L-C)\cos w. \tag{1}
$$
This formula includes $m=M$ and $w=\pi/2$ without division. In the latter case horizontal straight subarcs at both extreme headings can make the upper feasible length infinite.

For necessity take the minimum and maximum headings of the path and choose their order of attainment. Split the path at those visits. Its arclength distribution in heading dominates $r|d\theta|$ on each associated traversal. For a nonnegative continuous $f$ this follows from $\int f(\theta)\,ds\ge r\int f(\theta)|\theta'|\,ds\ge r|\int_{\theta_a}^{\theta_b} f(v)\,dv|$. The positive residual measure has mass $L-C$ and vector integral $V$. Its normalized integral belongs to the convex hull of the corresponding arc of the unit circle. For $0\le w\le\pi/2$ that convex hull is exactly the closed unit disk cut by $T(c)\cdot v\ge\cos w$. If the residual mass vanishes the first inequality forces $V=0$.

For sufficiency the two inequalities give a positive measure with the prescribed mass and vector, supported on at most three headings by the planar convex hull theorem. Travel along $\Gamma$ at angular speed $1/r$ in absolute value. During the $m$ to $M$ traversal or its reverse, insert a straight segment of the corresponding length at each of the at most three selected headings. This constructs an actual unit-speed path with the exact two positions, two tangents, curvature bound and length. When $m=M$ use a single straight segment. If $-\pi/2<m\le M<\pi/2$, height increases strictly. Horizontal atoms at the limiting headings require a separate check for a strict height graph. Smooth joining at prescribed second derivatives, confinement to a radial shell, positive radius, and ordered normal balls constrain a completed physical mirror further.

This is a test on each registered spatial mirror. The section of a reflection-invariant surface by its fixed mirror is a geodesic wherever regular, so a surface bound $|\kappa|\le1/r$ implies the meridian curvature bound. For two such mirrors on the same annulus with exact intrinsic metric $ds^2+p(s)^2du^2$, their physical lengths must agree if they are registered as the two material meridians. At relative metric error $\epsilon$ their length ratio is at most $\sqrt{(1+\epsilon)/(1-\epsilon)}$. A positive gap between the two outer enclosures obtained from (1) rules out all these upward graphs at that error. Overlap only becomes an actual pair after choosing a common length and satisfying (1) for both axes. For C² carriers it remains necessary to match each actual meridian curvature to the hard opening and to supply the transverse derivatives.

A second test is independent of equivariance. For any map of a complete annulus onto itself taking boundary components to the physical hard rims $A,B$, let $d_*$ be the larger of $\max_{a\in A}\operatorname{dist}(a,B)$ and $\max_{b\in B}\operatorname{dist}(b,A)$, using ordinary world distance. A radial material segment through the selected hard point gives $d_*\le L\sqrt{1+\epsilon}$. Every actual curve lying in the annulus and meeting both boundaries has length at least $L\sqrt{1-\epsilon}$ by integration of the material radial coordinate. Consequently one exhibited crossing curve of length $s_*<d_*$ implies $\epsilon\ge(d_*^2-s_*^2)/(d_*^2+s_*^2)$. The physical crossing curve and the furthest hard point can have different material labels.