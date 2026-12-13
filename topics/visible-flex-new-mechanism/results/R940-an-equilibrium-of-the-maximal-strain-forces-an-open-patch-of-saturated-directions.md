# An equilibrium of the maximal strain forces a whole open patch of saturated directions

**Proved.** Let $X$ be a $C^2$ embedded compact closed surface with a $C^1$ comparison metric $g$ and positive maximal relative error $e<1$. Put $A=dX^t dX$, $\lambda_\pm=1\pm e$ and
$$
           K_\pm=\{p:\det(A(p)-\lambda_\pm g(p))=0\}.
$$
If no displacement strictly decreases all peak slots to first order, there is a point of $K_+\cap K_-$ in the closure of the interior of at least one of $K_\pm$. In every neighborhood of that point one has one of the following.

* There is an open patch of simultaneous saturation, so that both relative stretches are constant there.
* There is an open patch of one simple saturated direction, foliated locally by straight spatial segments which are also geodesics of $g$ after parametrization at constant material speed.

No star condition or symmetry is needed. In particular, if near each two-sign contact both closed sets have **empty interior**, one can strictly decrease the peak. This improves the [zero-area condition](./R940-straight-segments-cannot-hold-a-zero-area-peak-of-the-fixed-metric-error.md), since nowhere dense closed sets may have positive area. Another sufficient condition is to exclude only open two-sign patches and open ruled patches of the specified saturated type near those contacts. Individual straight segments are allowed.

## Transfer of a nonzero force gives interior

Assume an obstructing equilibrium measure. As in the zero-area proof take a farthest point $p$ in its base support from a point of space, with positive maximal distance. Both signs must be active there. On a small rectangle around $p$ take the two transverse simple lines as coordinate directions, with
$$
             X_x=aU,\qquad X_y=bV,\qquad a,b>0,
$$
where $U,V$ are orthogonal unit vectors, $C^1$ in these coordinates. The scale factors need only be continuous. The equations of equilibrium take the form
$$
  \partial_x(U\mu)=\partial_y(V\nu),\qquad
  \partial_x\mu=\beta\nu,\qquad \partial_y\nu=\alpha\mu,               \tag{1}
$$
with $\mu,\nu$ nonnegative and $\alpha=-U\cdot V_x$, $\beta=-V\cdot U_y$ continuous. The two supports lie in $K_+,K_-$ respectively. We claim that in any such rectangle either the common vector distribution in (1) vanishes or one support contains an open rectangle.

First suppose $\alpha\mu$ is nonzero. Choose a smaller rectangle on which $\alpha$ has fixed sign and absolute value at least $c>0$, with positive $\mu$ mass. Reverse the transverse coordinate if necessary so that $\partial_y\nu\ge c\mu$ on it. For a nonnegative smooth function $\chi(y)\le1$ compactly supported there, form the projection of $\chi\mu$ to the $x$ axis, choosing $\chi$ for positive mass. By (1) this one-dimensional measure has distributional derivative a finite measure locally. Hence on a still smaller interval it equals $u(x)\,dx$ for a function of bounded variation. Indeed subtract the indefinite integral of its derivative, after which the distribution is constant. The density is bounded below by a strictly positive number on some nonempty open interval $I$, up to null sets. One may take a positive continuity point of its bounded variation representative and then a sufficiently small interval, since the discontinuities of that representative are at most countable.

Take a nonempty open interval $J$ above the support of $\chi$ inside the smaller rectangle. Then
$$
                         \nu\ \ge\ c_1\,dx\,dy \quad\text{on }I\times J
$$
for some $c_1>0$. To see this, test in $x$ by any nonnegative bump on $I$. The resulting nonnegative measure in $y$ has nonnegative distributional derivative dominating the corresponding projection of $c\mu$. Its density is nondecreasing and on $J$ is at least the integral of $\chi$ against that derivative, giving the asserted bound on products of nonnegative tests. This also gives it on the rectangle by approximation by sums of nonnegative products. The case $\beta\nu\ne0$ is interchanged.

If both right sides vanish, $\mu=dx\,d\eta(y)$ and $\nu=d\zeta(x)\,dy$ locally. The remaining equation is $U_x\mu=V_y\nu$. If this is nonzero, a component of $U_x$ has one strict sign bounded away from zero on a smaller rectangle of positive $\mu$ mass. Since $V_y$ is bounded, $\mu\le C\nu$ there. Integrating in $y$ over an interval of positive $\eta$ mass implies $\zeta\ge c_2\,dx$ on the corresponding open $x$ interval. Again there is an open rectangle in the support. This proves the claim including possibly singular measures.

## From the local alternatives to an actual ruled patch

The common vector distribution cannot vanish on any neighborhood of $p$. Otherwise the two fluxes there are separately divergence free. The strictly positive increasing radial cutoff test at the exposed support point from the zero-area proof contradicts this, applied separately with the appropriate signs. More explicitly, replace the center $Q$ by $2Q-X(p)$ to make $p$ the unique farthest support point, then cut off above a squared distance just below this maximum. The support of the test on the measure is inside the chosen neighborhood. For each unsigned flux the derivative along its line has positive contraction with the corresponding spatial tangent wherever the cutoff is positive. At least one flux has positive mass there.

It follows that arbitrarily near $p$ one support contains an open rectangle. If both signs are active throughout that rectangle the first conclusion holds. Otherwise pass to a smaller open rectangle disjoint from the other closed contact set. For instance, on a positive patch of this kind (1) says $\partial_x\mu=0$ and $U_x\mu=0$. Since the measure has full support there, $U_x=0$ everywhere by continuity. The other sign gives $V_y=0$ in the interchanged case. This gives the straight foliation and constant stretch. Each line is a $g$-geodesic by the first variation argument in the [connection theorem](./R940-a-saturated-straight-geodesic-must-join-the-two-types-of-contact.md), which uses only the one-sided metric inequality along the line. The asserted closure property follows by taking a subsequence of rectangles with fixed sign.

The argument applies at each maximizing time of a $C^2$-continuous motion. Under either sufficient condition the [whole-time descent construction](./R940-strict-physical-descent-on-the-entire-time-interval-at-one-fixed-analytic-metric.md) gives one polynomial in time and ambient coordinates strictly improving the true maximum at fixed $g$ and retaining all strict geometric margins. For near-minimizing movies of the [polynomial middle search](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md) with uniform geometric slack and $C^2$ compactness of individual poses among embeddings, a positive limiting error thus forces an actual open patch of one of the two stated types on a limiting pose. This use requires $C^2$ compactness. With just $C^{1,1}$ regularity the signs of $\alpha,\beta$ need not persist on rectangles.
