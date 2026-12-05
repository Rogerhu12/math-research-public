# Signed distance to a comparison surface transfers the whole normal tube from height, angle and actual curvature

**Proved.** Let $M_0$ be a compact oriented embedded $C^2$ surface with reach at least $R>0$. In its open $R$-tube let $f$ be signed distance, chosen positive in the direction of its normal, and $\pi$ nearest-point projection. Consider a second compact connected closed $C^2$ immersion $Y$. Suppose $|f(Y)|<R$ and its continuous unit normal $N$ satisfies $m(y)=N(y)\cdot\nabla f(y)>0$. Suppose also that $\pi Y$ has degree one. When $M_0$ is a sphere, this degree condition follows from transversality and connectedness, with consistent orientations. If $K$ bounds both absolute principal curvatures of $Y$, then each radius satisfying
$$
 0<r<\min\left\{K^{-1},\ \inf_{y\in Y}(R-|f(y)|)m(y)\right\}                 \tag{1}
$$
is a two-sided normal tube radius of the whole immersion. The starting immersion is consequently embedded. The comparison surface may vary with a family parameter when all bounds hold uniformly.

## The two signed barriers and all normal fibers

The eigenvalues of $D^2 f$ tangent to $f=q$ are $\kappa_i/(1+q\kappa_i)$, where $\kappa_i$ are the principal curvatures of $M_0$ in the convention $dN=dX\,S$. Differentiate $x\mapsto x+qN_0(x)$ and its normal to obtain this formula. Reach $R$ bounds $|\kappa_i|$ by $1/R$, sending the level eigenvalues into $[-1/(R-q),1/(R+q)]$. The Hessian vanishes on the normal.

Keep $N(y)$ fixed along the straight line through $y$ and put $q(d)=f(y+dN(y))$. For $|d|\le r$ the segment is inside the old tube by (1) and the distance bound $|f(y)|+|d|<R$. The tangential part of its unit velocity has squared norm $1-(q')^2$. Hence
$$
 -\frac{1-(q')^2}{R-q}\le q''\le\frac{1-(q')^2}{R+q},
 \qquad
 \left(\frac{(R-q)^2}{2}\right)''\le1,\qquad
 \left(\frac{(R+q)^2}{2}\right)''\le1 .
$$
At $d=0$ the first barrier derivative is $-(R-q(0))m(y)$. For $d\ge0$ it stays negative as long as $d<(R-q(0))m(y)$. The first derivative of the second barrier at zero is $(R+q(0))m(y)$. Integrating its upper second-derivative bound backwards shows that this first derivative stays positive for $-(R+q(0))m(y)<d\le0$. In particular $q'(d)>0$ throughout the requested interval.

Write $Y_d=Y+dN$. Its tangent plane has the same normal as $Y$ since $rK<1$. The derivative of $\pi$ has kernel spanned by $\nabla f$, so $q'(d)>0$ gives a local diffeomorphism $\pi Y_d$ at every material point. Compactness and the homotopy $\pi Y_d$ give a degree-one covering for every $d$. Each old normal fiber thus meets $Y_d$ once. Holding its old foot $x$ fixed, write this intersection as $x+b(d)N_0(x)$. Differentiate and take the scalar product with the current $N$. The tangential variation along $Y_d$ disappears and
$$
 b'(d)=1/[N\cdot N_0(x)]>0 .
$$
This orders all signed offsets along the same old fiber. The full normal bundle map is injective on the closed interval in (1). Any point at distance strictly less than $r$ from $Y$ has a normal nearest segment, giving uniqueness and the asserted reach.

## A version using height and curvature alone

Suppose $|f(Y)|\le h<R$. Set $B=K+1/(R-h)$. Along any unit-speed intrinsic geodesic of $Y$ the second derivative of $f$ has magnitude at most $B$, by the level Hessian and the normal acceleration bound. At a point choose the unit gradient direction or its negative, pointing toward the *nearer* endpoint of $[-h,h]$. If $b$ is the norm of the tangential gradient, after length $b/B$ the change toward that endpoint is at least $b^2/(2B)$. Completeness supplies the whole segment. Thus
$$
 |\nabla_Y f|^2\le 2h\left(K+\frac1{R-h}\right).
$$
If the right hand side is less than one, the normal can be oriented consistently so that
$$
 m(y)\ge\sqrt{1-2h(K+1/(R-h))}.
$$
For a spherical comparison and connected closed source this also gives the initial one-sheet projection, as above. For other topologies the degree condition in the first statement suffices. Therefore the surface has a whole two-sided tube of each radius below both $1/K$ and $(R-h)\sqrt{1-2h(K+1/(R-h))}$. If the actual two signed height extrema are known, the half-width of that interval can replace $h$ in the numerator of the gradient bound; the full maximum absolute height still bounds the level curvatures.

For example a comparison with $R=1$, $h\le .05$ and $K\le1.3$ gives reach at least $1/1.3$ by the two bounds. The transversality term alone exceeds $.830$. An angular or positional mesh requires its own enclosure of height and curvature before this conclusion applies.

## A comparison by an actual ambient deformation

Suppose $Y=\Phi(X)$ for $X\in M_0$, with $|\Phi(X)-X|\le h<R$ and $\|D\Phi(X)-I\|_{\mathrm{op}}\le d<1$. Orient $N$ by the original orientation. Since $D\Phi(X)^{\mathsf T}N$ is normal at $X$, the tangential component of $N$ there has norm at most $d$. The inner product of the normals is positive by the straight-line homotopy of invertible derivatives from $I$ to $D\Phi(X)$. The normal angle is therefore at most $\arcsin d$. Along the segment from $X$ to $Y$, at relative time $t$ the absolute signed height is at most $th$. The Hessian bound above controls the speed of the unit normal $\nabla f$ on this segment by $h/(R-th)$. Its total angular variation is at most $-\log(1-h/R)$. Thus, with
$
 \alpha=\arcsin d-\log(1-h/R)<\pi/2,
$
the whole-deformation radius supplied by (1) is bounded below by $\min\{1/K,(R-h)\cos\alpha\}$. The homotopy $\pi((1-t)X+tY)$ gives the original degree one since it stays in the open tube. Each time and each spatial point may use its own enclosing comparison immersion and its bounds when these refer to that complete time slice. If two invertible ambient maps carry the same entire initial surface into the comparison and candidate surfaces, the relative map used here is their composition with the inverse of the comparison map.

## Finite angular checks for the moving space sections

In the [degree-seven spatial latitude family](R939-two-finite-rotations-give-nonplanar-closed-material-latitudes-and-reduce-one-complete-sphere-metric-to-six-spatial-velocities.md), put $W=X_s\times X_u$ on a regular chart. For fixed radius and time, $X$ and its two-jets have angular degree at most seven. For a direction $z=(\cos v,\sin v)$ the exact curvature test $|II(z,z)|\le B I(z,z)$ is the nonnegativity of
$$
 B^2|W|^2 I(z,z)^2-(W\cdot X_{zz})^2 .
$$
Here $X_{zz}$ is the Hessian in the material variables applied twice to the constant direction $z$. This polynomial has degree at most 56 in material angle and four in direction angle. Another exact test is available on two radial circles for all ordered normal balls. For $D=X(s',v)-X(s,u)$ it is
$$
 |W(s,u)|^2 |D|^4-4r^2[W(s,u)\cdot D]^2\ge0.
$$
The two degrees in $(u,v)$ are at most $(56,28)$. On the same latitude write $v=u+\delta$. Both $|D|^2$ and $W\cdot D$ vanish to order at least two at $\delta=0$, the second by $W\cdot X_u=0$. As real Laurent polynomials they each divide exactly by $2-2\cos\delta=-(e^{i\delta}-1)^2/e^{i\delta}$. The ball test after division by its square extends through coincidence. Strict inequality there is precisely the strict curvature budget in the angular direction. Separate-pole charts and the continuous radius and time intervals still require control. Neither the finite-frequency statement nor (1) supplies those bounds for any particular computed surface.
