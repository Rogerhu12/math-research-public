# An embedded ambient extension of both earlier-hinge hard motions

The [earlier lower hinge](R938-an-earlier-lower-disk-hinge-and-two-length-controlled-terminal-meridians.md) and its inclined upper disk extend to a family of embedded closed spheres starting at the *same complete initial scale-four sphere*. The new hinge in this result has mathematical unit speed. The original mild generator can be retained with its actual initial speed. The whole sphere retains the marked open set and the previously computed lower-tip displacement in the chosen frame. The revised material amplitude requires its own rigid alignment. All self and mixed radius-$.28$ point-ball comparisons on the two hard disks hold. The chosen intervening shoulder moves through an ambient diffeomorphism. Its induced metric and its reach are additional quantities.

## The whole lower disk

At each time the unmarked lower disk is a cylindrical extrusion. Its generating angle in arclength lies between $0$ and $.78+\Theta_0<.784$, and its curvature is nonnegative and at most $1/.32$ for the analytic initial mild profile: the two curved intervals are disjoint. The proof on the [original cylindrical disk](R938-a-complete-marked-reference-sphere-with-a-large-bending-disk-and-one-frozen-metric.md) uses only this curvature bound, monotonicity and a total turn below $\pi/2$. In the generating plane, with $T=(\cos\theta,-\sin\theta)$, integrate $T(w)\cdot T(s)=\cos(\theta(s)-\theta(w))\ge0$. Inserting $.32\theta'(w)\le1$ gives the requisite lower bound $.32\sin(\theta(s)-\theta(s_0))$. Differentiating squared distance to the two centers at $s_0$ yields both orders. An extra difference in the extrusion coordinate adds its square. Hence unmarked chords $d$ obey $2(.32)|n\cdot d|\le |d|^2$ for both sources.

The rightmost support point of any mark has $u\le-.43+1/80=-.4175$. Any point in or past the new bend has horizontal $x\ge-.40$, by positivity of its horizontal velocity. The unmarked squared margin at $.28$ for such a cross pair exceeds $(1-.28/.32)(.0175)^2>3\cdot10^{-5}$ with a non-strict first comparison allowed at an endpoint. The old position and normal mark allowances, $2^{-30}$ and $2\cdot10^{-7}$, consume less than $10^{-6}$ for chords of length at most $2R$ plus these allowances. For pairs entirely in the plane before the new bend use the marked graph Hessian bound below $1/50$, as before. This proves both self-ball inequalities on the marked lower disk. The indicated proof of the $.32$ unmarked bound uses the monotone unit-speed mild reference; a stored polynomial of slightly varying speed requires its own arclength curvature comparison. The upper is a rigidly moved original Enneper disk with its published $.28$ self-ball inequalities. The earlier-hinge support result already supplies the full-time mixed orders and the opposed-center comparisons.

## A triangular global extension

Suppress $y$, which will remain unchanged. Extend $\alpha$ constantly outside its new strip. Extend $C_t$ and $J_t$ linearly before and after the strip according to the terminal tangent on either side. On the plane introduce
$$
 \Phi_t(x,z)=\big(C_t(x)+(z+1)\sin\theta,\ -1-J_t(x)+(z+1)\cos\theta\big),
 \qquad\theta=t\alpha(x).
$$
On the actual initial lower disk this gives the new hard motion. In particular it includes the entire old mild bend under one rigid motion and leaves the marks unchanged. Let $\beta=.65t$, $b=(.10t,-.36t)$ and let $(h_t,f_t)=R_y(-\beta)(\Phi_t-b)$ in these two coordinates. This is the co-moving frame of the upper hard disk. For $v\ge-1.02$,
$$
 \partial_x h_t(x,v)=(1+(v+1)\theta')\cos(\theta-\beta)>0 .
$$
The factor in parentheses is at least $1-.02/.32$. The two affine ends have positive horizontal slopes, so there is a unique global inverse $x=\xi_t(X,v)$ at every specified horizontal $X$. For $\tilde f_t(X,v)=f_t(\xi_t(X,v),v)$ the quotient of the planar Jacobian by $\partial_x h_t$ gives
$$
 \partial_v\tilde f_t(X,v)=\sec(\theta-\beta)\ge1 .
$$
This is the derivative *at fixed co-moving $X$*.

Let $S$ be the previously defined clipped quintic smoothstep and $I(s)=\int_0^sS$. Put
$$
 g(z)=-1.02+.02\,I((z+1.03)/.02),\quad
 \chi(z)=1-S((z+.99)/.91),\quad
 L(d)=d-.12 I((d-.36)/.12).
$$
Thus $g\ge-1.02$, $0\le g'\le1$ and $g(z)=z$ on $z\ge-1.01$. Also $\chi=1$ below $-.99$ and $0$ above $-.08$, with $|\chi'|\le(15/8)/.91<2.07$. Finally $L$ is nondecreasing, is the identity on $d\le.36$ and is at most $.42$. Define the two successive maps in the co-moving frame by
$$
 X=(1-\chi(z))x+\chi(z)h_t(x,g(z)),\qquad
 Z=z+\chi(z)L\big(\tilde f_t(X,g(z))-g(z)\big).
$$
The first step at fixed $z$ is strictly increasing and onto in $x$. In the second step hold $X$ fixed and write $d=\tilde f_t(X,g(z))-g(z)$. We have $d_z=(\partial_v\tilde f_t-1)g'\ge0$, hence
$$
 Z_z=1+\chi'L(d)+\chi L'(d)d_z\ge1-2.07(.42)>.13 .
$$
As $z\to-\infty$ the correction is constant at each fixed $X$; as $z\to+\infty$ it vanishes. The second map also is a diffeomorphism of the corresponding real line onto itself. Composing the pair, reinstating the unchanged $y$, and then applying the actual upper $R_y(\beta),b$ gives a global ambient diffeomorphism. All maps and their inverses have at least two continuous derivatives, depend continuously on time with those derivatives on compact sets, and at $t=0$ the composite is the identity (here $d=0$ and $h_0=x$).

On the initial lower disk $z\in[-1.00441,-.999]$, so $g(z)=z$, $\chi(z)=1$. The previously established lower support bound in the co-moving frame gives $\tilde f_t(X,z)<-.064-.587<-.651$ there. Thus $d<.354<.36$; the saturation has no effect on this whole disk. Both steps recover $(h_t,f_t)$ exactly there before rotating back. On the upper disk $z\ge-.064>-.08$, the co-moving map is the identity. Both hard motions therefore agree on all their open caps and at the seams to second order on this single embedded image. The same embedding argument works for an initially embedded reference with a stored mild generator and the same position allowances, provided the **new** strip uses the displayed analytic $C_t,J_t$.

The explicit computational extension can also compose $g$ with a second saturation $v\mapsto v-.002 I((v+.999)/.002)$. Its derivative is between zero and one. It is the identity on the true lower range, and its upper value is $-.998$. The same global triangular proof applies. This removes the factor of the whole shoulder height multiplying the derivative of the hinge curvature in the horizontal step: above that saturation the normal offset of the slice is $.002$. The finite new strip still uses its own velocity polynomial and measured inverse residuals; the analytic secant identity uses the unit-speed version.

The chosen stationary open set $u<-.40$, its diameter bound, three stationary marks, and final lower-tip distance $>.886>.3D_0$ apply directly. The regularity of this ambient mapping away from the marks is locally $C^{2,1}$, as follows from the clipped polynomials, the positive inverse derivatives and the rotations. Thus it creates no new non-Lipschitz curvature exponents on the seed. The three unique mark exponents and their horizontal tangent planes identify the same three spatial marks in both images by the argument for the original complete reference. The three centers have non-collinear horizontal projections and different heights. Their affine plane is therefore neither vertical nor horizontal. After fixing them pointwise, an ambient rigid map is either the identity or reflection in that plane; the reflection does not preserve the horizontal tangent plane at a center. Hence the identity is the only possible congruence, and it contradicts the positive lower-tip distance. The free-rigid-motion distance is strictly positive by compactness of a bounded family of candidate rigid motions. This supplies a noncongruent embedded seed. Its material amplitude needs a separate quantitative bound; it does not assert that its intervening shoulder is isometric. Any later free Cartesian correction is measured on its own image.
