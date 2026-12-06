# The two retained translation disks fix the exact signed curvature left to every smooth closing surface

Let \(p,q\) be the specified clipped odd generators, with constant positive end values \(P=\tanh(.99\cdot3.2)\) and \(Q=(.004/.3)\tanh(.3\cdot.85)\). The metric on either true material disk is \(dx^2+2pq\,dx\,dy+dy^2\), and its Gaussian curvature obeys
\[
 K\,dA=\frac{p'(x)q'(y)}{(1-p(x)^2q(y)^2)^{3/2}}\,dx\,dy
       =\partial_x\partial_y\arcsin(p(x)q(y))\,dx\,dy .
\]
The two derivatives can have either sign in the short clipping transitions. The formula integrates across every such cell. The support of their product is contained in \([-3.22,3.22]\times[-.87,.87]\), in the true material disk, and below the positive oblique cut \(x=3.27-Pf(y)\) used in [the complete rectifying return](R940-the-two-complete-oblique-rims-admit-an-explicit-whole-time-rectifying-bridge-with-a-directed-initial-diameter-below-9.905.md). Integrating over that small rectangle gives exactly \(4\arcsin(PQ)\) per disk. The reflected disk has the same Gaussian curvature and positive area measure.

A closed \(C^2\) surface \(M\) retaining both such pieces therefore requires
\[
 \int_{\text{additional pieces}}K\,dA=2\pi\chi(M)-8\arcsin(PQ).
\]
The existing rectifying annulus and any ordinary cylindrical receiver have zero Gaussian curvature throughout. In this identity material boundaries are counted once, coincident open collars are retained as the same surface, and the final joins are \(C^2\). Since \(0<8\arcsin(PQ)<.028\), every admissible Euler characteristic leaves a nonzero budget. Closing this particular pair of disks requires additional curved material.

There is also an unsigned lower bound valid for any genus. Orient a compact embedded completed surface by its outward normal. Every direction on the unit sphere occurs as the normal at a global maximum of the corresponding height. Its Hessian there is semidefinite, so these are images of points with \(K\ge0\). The area formula for the \(C^1\) Gauss map gives zero spherical area to the image of the \(K=0\) points. Thus, with boundary seams of area zero, the positive-curvature portion of additional material satisfies
\[
 \int_{\rm additional}K_+\,dA\ge 4\pi-\sum_{\rm retained\ disks}\int |K|\,dA.
\]
Write \(P_m=\tanh(.99\cdot3.21)\), \(Q_m=(.004/.3)\tanh(.3\cdot.86)\). The actual taper increases to one maximum and decreases to the constant value on each positive half-line. Hence the total variations of \(p\) and \(q\) are bounded respectively by \(2(2P_m-P)\) and \(2(2Q_m-Q)\). The two disks together have total absolute Gaussian curvature bounded by
\[
 \frac{8(2P_m-P)(2Q_m-Q)}{(1-P_m^2Q_m^2)^{3/2}}<.029 .
\]
The final loose inequality follows, for example, from \(P_m<1,\ P>.995,\ Q>.0033,\ Q_m<.0034\). It leaves more than \(12.53\) units of additional total positive curvature. If the completed surface has reach at least \(r>0\), \(K_+\le r^{-2}\). The positive-curvature portion of its additional material must therefore have area exceeding \(12.53r^2\). No prescribed genus or correspondence of the new added pieces was used. The estimate accounts for overlaps by considering disjoint portions of the final surface. It measures the scale of the required closing pieces and places no upper bound on the area available in them.
