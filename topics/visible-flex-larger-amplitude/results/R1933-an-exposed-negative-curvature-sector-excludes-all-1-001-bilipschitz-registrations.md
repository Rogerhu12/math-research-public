# R1933 A negative-curvature sector excludes every 1.001-bilipschitz registration of the rounded sphere

For all sufficiently small smoothings of the type in R1929, the endpoint $q=.67$ and middle $q=0$ cannot be matched by any map whose distances and inverse distances have Lipschitz constant at most $1.001$ in the intrinsic metrics. This includes completely free re-registration of every part of the closed sphere. The obstruction comes from a genuine two-dimensional patch of the filling. It does not exclude other fillings with the same embedded belt and meridian strips. A replacement must change the interior geometry.

## An exposed patch of the rounded core

Take the initial inclination magnitude $q=.67$ in R1925. Use its orthonormal directions $e_x,e_u,e_r$, with $(x,u,r)=(x,0,0)$ corresponding to $(x,Y,C_s)$ in world coordinates. For
$$
 0<\theta<\pi/3,\qquad 0<\beta<\pi/4
$$
write $R=2.01$ and consider the core point
$$
 x=x_*+(R-2\sin\theta)\sin\beta,\quad
 u=R-(R-2\sin\theta)\cos\beta,\quad
 r=2-2\cos\theta .
$$
Its active linear test is the unique angle $\beta$, strictly inside the R1925 range, and the minimum D equals $2\sin\theta$. Thus (2) there holds at equality. The other walls are strictly inactive. Here are details to check the extent of this patch. Use the endpoint bounds of the R1925 plateau check, with
$$
\begin{gathered}
 .742<h<.743,\quad 1.350<\ell<1.351,\quad
 .691<C_s<.692,\quad C>1.533,\quad A>3.082,\\
 1.074<Y<1.075,\quad x_*<1.252,\quad V>3.764 .
\end{gathered}
$$
The world coordinates are $y=Y-qu+hr$ and $z=C_s+hu+qr$. Thus
$$
 y\ge Y-qR(1-1/\sqrt2)+2h-2>.15,\qquad
 C_s<z<C_s+hR+q<V.
$$
The y estimate uses $q\cos\beta\sin\theta+h\cos\theta\le1$. Since $u>2\sin\theta$, the axial distance test $u^2+(2-r)^2>4$ and $y<O$ give $y<y_0(z)$. For the low x wall, $x-p-qu\le-2\sin\theta/c$ by the terminal angular test. For the upper one,
$$
 \begin{split}
 x+\ell(z-C)&=x_*+\ell(C_s+hR-C)+(R-2\sin\theta)
  (\sin\beta-\ell h\cos\beta)+\ell qr\\
 &\le1.252+1.351(.692+.743R-1.533+.67)<3.082
 \end{split}
$$
because $\ell h>1$. These inequalities prove exposure over the indicated open rectangle.

Adding the outward unit normal gives the physical surface
$$
 (x_*+(R-\sin\theta)\sin\beta,\quad
 R-(R-\sin\theta)\cos\beta,\quad 2-\cos\theta)
$$
in the same translated orthonormal coordinates. Its intrinsic data are
$$
 g=d\theta^2+(R-\sin\theta)^2d\beta^2,\qquad
 K=-\frac{\sin\theta}{R-\sin\theta}.
$$
The eight symmetry copies therefore contribute at least
$8(\pi/4)(1-\cos(\pi/3))=\pi$ to the total negative Gaussian curvature in the circular limit. On compact subrectangles away from the prescribed collars the R1929 approximation converges smoothly. Indeed the core boundary is smooth there and its normal map is regular at distance one, as the displayed parametrization shows. Its nearest projection is unique. The defining function being mollified is then smooth on an ambient neighborhood. The retained strips and their distance replacements may be chosen clear of the compact subrectangle used below.

## A ball on the full smooth endpoint

Centre the ball at $(\theta,\beta)=(.616,\pi/8)$, using the corresponding local graph location on the smoothed sphere. Take radius $b=.43$. Even the rectangle
$$
 .17<\theta<1.047,\qquad .01<\beta<.77
$$
contains every path of length at most b starting there, for all sufficiently close smoothings. This follows by integrating speed in the two coordinates up to a possible first exit. In the limiting metric the smaller meridional margin is $.431$ and the angular margin costs at least $(.77-\pi/8)(2.01-\sqrt3/2)>.431$. Both are strict.

Along every unit-speed geodesic from this centre, up to arclength b we have
$$
 -K(s)\ \ge\ f(s)=\frac{.615-s}{2.01}+\frac{(.615-s)^2}{5}.     \tag{1}
$$
In the limit $\theta\ge.616-s$. The function $\sin\theta/(2.01-\sin\theta)$ is increasing on the rectangle. For $0\le t\le.616$ it is at least $t/2.01+t^2/5$ at t. Substitute $\sin t\ge t-t^3/6$ and clear the positive denominator. After removing $t^2$ the lower bound on the remaining expression is
$$
 1/2.01-2.01/5+(1/5-1/6)t-t^2/(6\cdot2.01)-t^3/30>0 .
$$
The extra .001 in the limiting angular margin and smooth convergence on the rectangle give (1).

There is no cut before this radius. For instance the short geodesics are minimizing by the following direct argument. Write $P(s)$ for such a unit-speed segment of length l and $Q(s)$ for a competing path on the same interval. By integration by parts, $|P''|\le1/r$ and the two tangent balls of the smooth sphere, $r=.999$,
$$
 \int_0^l (|Q'|^2-|P'|^2)\,ds
 \ge \int_0^l |Q'-P'|^2\,ds-r^{-2}\int_0^l |Q-P|^2\,ds .
$$
This is strictly positive for any different path with the same ends when $l<\pi r$ by the interval Poincaré inequality. Constant-speed competitors suffice. The negative curvature in (1) also excludes conjugacy there.

Let J be the Jacobi density of geodesic polar coordinates in any direction. It has initial values $0,1$ and $J''=-KJ$, so $J\ge s$ and
$$
 J(s)\ge s+\int_0^s (s-t)t f(t)\,dt .
$$
Integrating in angle and radius gives for the actual endpoint area
$$
 \begin{split}
 \frac{|B(b)|}{\pi b^2}
 &\ge 1+\frac1{b^2}\int_0^b (b-t)^2 t f(t)\,dt\\
 &=1+b^2\left[
 \frac{.615/12-b/30}{2.01}
 +\frac{.615^2/12-.615b/15+b^2/60}{5}
 \right]>1.00402 .                                            \tag{2}
 \end{split}
$$

## Comparison with any centre at the middle

At $q=0$ the R1925 core is convex. Its upper part is a truncated square pyramid, the lower part its reflection, and the middle slab a box. The original ambient distance function to the core is convex. So is its mollification. At this phase the retained belt and meridian patches have nonnegative outward shape operator, since all their turns are nonnegative and the angular smoothing preserves monotonicity. Their local signed distances have nonnegative Hessian near the level. In blending these functions as in R1929, the only possible negative contribution to the Hessian tends uniformly to zero by the first-order convergence and fixed cutoffs. The gradients have magnitude tending to one, and all principal curvature magnitudes remain bounded. Thus the complete middle surface has $K\ge-.0001$ for all sufficiently close choices.

At any point on this middle surface, the area of a ball of radius $l\le.431$ is at most
$$
 2\pi\frac{\cosh(.01 l)-1}{.0001}<1.000002\,\pi l^2
$$
for positive l. This follows from the same polar Jacobi equation with the opposite comparison, or by integrating only until the cut in each direction. A $1.001$-bilipschitz identification sends the endpoint ball into such a middle ball of radius $1.001 b$ and can shrink area by at most the factor $1.001^2$ using two-dimensional Hausdorff measure. This would give an upper bound $1.000002(1.001)^4<1.00402$ for (2), a contradiction.

In particular simply smoothing more accurately, or changing the whole interior material clocks on this family, cannot achieve a refining common metric. The calculation also specifies an intrinsic ball-area requirement for a changed middle surface if the endpoint patch is kept.
