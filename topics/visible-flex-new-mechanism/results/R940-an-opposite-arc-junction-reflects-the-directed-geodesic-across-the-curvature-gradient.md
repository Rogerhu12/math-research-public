# An opposite arc junction reflects the directed geodesic across the curvature gradient

**Proved.** In the [opposite-junction theorem](./R940-at-a-junction-of-opposite-contact-arcs-the-angle-and-the-whole-quadratic-tangent-are-forced.md), assume the Gauss curvature admits a second-order accurate linear approximation at the junction in tangent graph coordinates, i.e. the error of its affine Taylor expression is $O(|z|^2)$. This holds in particular on a $C^{1,1}$ isometric image of a smooth metric. With $c=r^2K(p)$ and the unit inward tangents $v,w$ of the positive and negative arcs, put
$$
                 n=\frac{v-w}{|v-w|},\qquad L\perp n,\quad |L|=1 .
$$
Then
$$
                            dK_p(L)=0.                                           \tag{1}
$$
Thus if $dK_p\ne0$, the common asymptotic line of the two quadratic tangent pieces is tangent to the level of $K$. With a directed traversal into the junction along the first arc and out along the second, the tangent changes from $-v$ to $w$ by **reflection across the line of the gradient**. In particular $K$ and its first arclength derivative are continuous across the corner and
$$
                    \left|\frac{dK}{ds}\right|=\frac{|\nabla K|}{\sqrt{1-c}}     \tag{2}
$$
there. This also gives (2) at a critical point. At $c=0$ the directed tangent continues straight along the gradient line if regular. No differentiability of either second form across the two sectors is assumed.

## A cubic upper estimate from one arc

Work in length units $r$, with the actual graph $G$ along $N(p)$ and first coordinate $x$ pointing along $v$. In these units write the curvature as $c+A x+B y+O(|z|^2)$, and put
$$
        Q=\tfrac12(x^2+c y^2),\qquad P=\tfrac12 A x y^2+\tfrac16 B y^3,\qquad
        g=G-Q-P .
$$
We show that for all sufficiently small $R>0$, and **every** Borel choice of $x(y)$ with $|x(y)|\le R$,
$$
                   \int_{-R}^R g(x(y),y)_+\,dy\le C R^5 .                        \tag{3}
$$
This one-sided trace estimate is used in place of a pointwise third-order expansion at the interface.

On a disk of radius $30R$ the graph Hessian $H=D^2G$ has norm at most $1+C R^2$ by the principal curvature bound and $|\nabla G|=O(R)$. Also $\det H=c+A x+B y+O(R^2)$ a.e. by the graph curvature formula. Therefore
$$
          g_{xx}=H_{11}-1\le C R^2,\qquad
          g_{yy}=(1-H_{11})H_{22}+H_{12}^2+O(R^2).
$$
The lower bound $H_{22}\ge-1-O(R^2)$ and the positive semidefinite matrix $(1+CR^2)I-H$ give
$$
                    g_{yy}-g_{xx}\ge-CR^2,\qquad \Delta g\le CR^2 .               \tag{4}
$$
Indeed the upper bound on $H_{12}^2$ is $(1-H_{11})(1-H_{22})+O(R^2)$ since $H$ is bounded. On the positive $x$ axis within the disk we have $g=1-\sqrt{1-x^2}-x^2/2=O(R^4)$ and $g_y=0$ from the contact circle and its tangent sphere.

Consider the disk centered at $(6R,0)$ of radius $3R$. Its points satisfy $x>|y|$, and the associated characteristic triangles down to the $x$ axis are inside the larger disk. The wave bound in (4) and these initial data imply $g\ge-CR^4$ there by the wave formula, justified by smoothing as in the quadratic proof. Subtracting a fixed multiple of $R^2 |z-(6R,0)|^2$ from $g$ gives a superharmonic function there. Its value at the center is $O(R^4)$, so the mean inequality and the lower bound give
$$
                         \int_{B_{3R}(6R,0)} |g|\le CR^6.                         \tag{5}
$$

For fixed $|y|\le R$, $x\mapsto g(x,y)-C R^2 x^2$ is concave on $[-R,9R]$. This follows first on a.e. slice and then on all slices by continuity. For $|x|\le R$ compare to the line extrapolated from $x_1\in[4R,5R]$, $x_2\in[7R,8R]$. The function at $x$ lies **below** this extrapolated line, with uniformly bounded coefficients. Thus
$$
                g(x,y)_+\le C\big(|g(x_1,y)|+|g(x_2,y)|+R^4\big).
$$
Average $x_1,x_2$ over their intervals and integrate in $y$. Both averaging rectangles lie in the disk in (5), proving (3).

## Compare the two cubic terms

Let $P_v$ be the above cubic in the coordinates for $v$. For the second arc apply (3) to $-G$ with first axis $w$, obtaining $P_w$ from the **same** scalar curvature and its derivatives in that frame. Intrinsically, with $\ell$ the linear part of the curvature in our length units, both are given by
$$
               P_a(z)=\frac{|z|^2-(a\cdot z)^2}{6}
                              \big(\ell(z)+2(a\cdot z)\ell(a)\big),
                           \qquad a=v,w.                                        \tag{6}
$$
The quadratic theorem gives $Q_v+Q_w=0$ on the common line $z=sL$. In fact the unit vectors are $v=uL+bn$ and $w=uL-bn$ for a choice of sign of $L$, where
$$
                 u=\sqrt{-c/(1-c)},\qquad b=1/\sqrt{1-c}.
$$
In each of the two frames the transverse coordinate of $sL$ has magnitude $b|s|$. Since $b>0$, (3) applies to this entire line segment $|s|\le R$ by the linear change of variable. Summing the two upper bounds gives
$$
          \int_{-R}^{R} \big(-P_v(sL)-P_w(sL)\big)_+\,ds\le CR^5 .
$$
The integrand comes from an odd cubic. A nonzero cubic would cost a positive constant times $R^4$, so $P_v(L)+P_w(L)=0$. By (6) this is $b^2(1+2u^2)\ell(L)/3=0$. This proves (1) and the reflection and derivative conclusions follow from the formulas for $v,w$.

On an exact image the hypothesis on the curvature Taylor error follows by composing the smooth intrinsic curvature with the local inverse of the $C^{1,1}$ marking in graph coordinates. Thus any finite consecutive chain of opposite contacts on such an image carries the function $f=K/(1-r^2K)$ with continuous arclength derivative and [the single-arc inequality](./R940-a-single-saturated-circular-geodesic-forces-a-Jacobi-inequality-and-a-second-equality-test.md) $f''+f/r^2\le0$ even distributionally across every junction. This final assertion assumes the strict upper curvature gap along the chain.
