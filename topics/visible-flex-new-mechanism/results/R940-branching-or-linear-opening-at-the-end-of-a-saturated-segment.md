# A branch or a linear opening at a scalar contact, without second derivatives on the line

**Proved.** In the [bounded metric derivative alternative](./R940-the-saturated-chord-alternative-with-only-bounded-first-derivatives-of-the-material-tensors.md), the limiting sphere may be only $C^{1,1}$. Take smooth $g$ and a straight saturated connection from the scalar contact $p$ to the opposite double contact. Choose any initial part $[0,l]$ of this connection. Use $\lambda=1+\sigma e$, $r=|X_y|$, $U=X_y/r$ along it in $g$ Fermi coordinates, $h=\sigma(\lambda-r^2)$, and let $R$ be a lower bound on reach. Define
$$
 (H,V)=
 \begin{cases}
   (h,\ \lambda K_g+r'^2+r^2|U'|^2), &\sigma=+1,\\
   (h/r^2,\ -\lambda(K_g/r^2+1/R^2)+\lambda r'^2/r^4),&\sigma=-1 .
 \end{cases}
$$
Only one-dimensional a.e. derivatives occur here. Then for nonnegative convex piecewise linear $f$ with $f(l)=0$,
$$
    \int_{(0,l)} H f\,d f''+\int_0^l V f^2\,ds
        \le f(0)^2\,\liminf_{a\downarrow0} H(a)/a .                     \tag{1}
$$
If there is **any other outgoing saturated straight geodesic of the same sign at $p$**, including the reverse direction, then $H(a)=o(a)$ and the right hand side vanishes. The same vanishing holds if the first form is differentiable at $p$. Thus in either case one recovers the [curvature test](./R940-the-curvature-cost-of-a-saturated-straight-geodesic-at-positive-limiting-error.md) with its reach relaxation for the lower sign.

In particular, if $K_g\ge0$ throughout an initial interval for the upper sign, or $K_g\le-r^2/R^2$ there for the lower sign, there is a **unique** outgoing straight saturated direction at that scalar point. The transverse stretch defect opens at least linearly. More precisely, for every $x\in(0,l)$ in such an interval
$$
               \liminf_{a\downarrow0} H(a)/a
                  \ge H(x)(l-x)/(4lx)>0 .                              \tag{2}
$$
Here and below take the segment with one-sign simple interior as in the connection theorem. These conclusions do not require that the metric of the limiting pose be differentiable on the contact sets.

## Variations fixing both ends

First take arbitrary piecewise linear $f$ with both endpoint values zero. We prove that the left side of (1) is nonpositive. Put $X(s,0)=P+\sqrt\lambda sT$.

For the upper sign take $X(s,\eta f(s))$. Its difference quotient relative to $X(s,0)$ converges uniformly to $frU$ and is bounded in $W^{1,\infty}$ by the Lipschitz differential. Spatial energy minus $\lambda l$ equals exactly the integral of the squared velocity difference by the two fixed ends. Divide by $\eta^2$, apply weak lower semicontinuity and compare to $\lambda$ times the change of the material energy. The result is
$$
                 \int |(frU)'|^2\le\lambda\int(f'^2-K_g f^2).
$$
Expand and integrate by parts as in the smooth calculation.

For the lower sign take a different path. Use the unique nearby point $Z_\eta(s)$ on the image satisfying
$$
    (Z_\eta-X(s,0))\cdot T=0,\qquad
    (Z_\eta-X(s,0))\cdot U(s)=\eta f(s).
$$
The differential in material coordinates at the base point is diagonal with entries $\sqrt\lambda,r$. Local solution and uniform Lipschitz dependence in $s$ follow on finitely many subintervals by the inverse function theorem, with $T,U$ treated as parameters. Uniqueness patches them. The endpoints are fixed. Writing the material coordinates as $(x_\eta,y_\eta)$, Taylor expansion gives uniformly
$$
         x_\eta=s+O(\eta^2),\qquad y_\eta=\eta f/r+O(\eta^2).
$$
Differentiating the two equations a.e. also gives $x_\eta'=1+O(|\eta|)$ and $y_\eta'=O(|\eta|)$. The error in the derivative of the moving projection has a factor $Z_\eta-X(s,0)$.

For the spatial energy, $Z_\eta'\cdot T=\sqrt\lambda$ and $Z_\eta'\cdot U=\eta f'+O(\eta^2)$ since $Z_\eta-X(s,0)=\eta f U+O(\eta^2)$ and $U'\cdot U=0$. Write $N$ for the normal on the segment. The angle between the two normals has sine bounded by $|\eta f|/R+O(\eta^2)$. Indeed the graph over the tangent disk has differential of norm $O(|\eta|)$ in the relevant neighborhood and its ordinary Hessian has norm at most $(1+O(\eta^2))/R$ a.e. by the curvature bound. The latter also follows by expanding the two tangent ball inequalities at twice differentiable graph points. Convolution on smaller disks gives the same Lipschitz bound for the gradient throughout. Apply it over the projected displacement $\eta f U$. By tangency this gives
$$
 |Z_\eta'\cdot N|\le \sqrt\lambda |\eta f|/R+O(\eta^2).
$$
Thus spatial energy is at most $\lambda l+\eta^2\int(f'^2+\lambda f^2/R^2)+o(\eta^2)$. In the material energy the linear term in $x_\eta'-1$ integrates to zero. Discard its square and use weak lower semicontinuity for $y_\eta/\eta$, with the Fermi expansion $J^2=1-K_g y^2+o(y^2)$. The lower metric constraint implies
$$
    \lambda\int\bigl((f/r)'^2-K_g f^2/r^2\bigr)
                     \le \int(f'^2+\lambda f^2/R^2).
$$
This yields the second row of (1) after integration by parts. There is no substitution of a pointwise Gaussian curvature at exceptional points.

For general $f$ replace it on $[0,a]$ by the linear ramp from zero to $f(a)$, taking $a$ before its first interior kink. The new change of slope at $a$ is $-f(0)/a$. All integrals over the shrinking interval involving $V$ vanish by boundedness. A subsequence gives (1). The two-segment test through $(0,1),(x,(l-x)/(2l)),(l,0)$ gives (2).

## Two straight directions remove the endpoint loss

Use normal coordinates of $g$ at $p$, the first axis along the connection. Identify the spatial tangent plane with $\mathbb R^2$ by $dX_p/\sqrt\lambda$ and denote orthogonal projection in this frame by $\Pi$. At scales $a\to0$ form
$$
     W_a(z)=\frac{\sigma}{a^2}
          \bigl(\sqrt\lambda\,az-\Pi(X(az)-X(0))\bigr).
$$
These maps and their derivatives vanish at zero and have uniformly Lipschitz derivatives on any fixed ball. Take any diagonal $C^1_{\rm loc}$ limit $W$ on the plane. The sign of $A-\lambda g$, $g(az)=I+O(a^2)$, and the $O(a)$ normal component of the differential give
$$
          \operatorname{sym}DW\ge0,\qquad
     \lim H(a)/a=\frac{2\sqrt\lambda}{d_0}\,\partial_2 W_2(1,0)
$$
along that subsequence, with $d_0=1$ for the upper sign and $d_0=\lambda$ for the lower. In the second formula one can use the normal-coordinate second axis instead of the parallel perpendicular direction, since they differ by $O(a^2)$ along the chosen ray.

The limit is monotone, meaning $(W(z)-W(q))\cdot(z-q)\ge0$. It vanishes identically on both rays, since the geodesics are radial and their spatial images are straight at constant speed. The zero set of a continuous everywhere-defined monotone map is convex. Indeed any convex combination $b$ of zeros satisfies $W(z)\cdot(z-b)\ge0$ for all $z$, so approach $b$ along lines from either side. For two nonparallel rays $W$ therefore vanishes on their whole sector, forcing $DW(1,0)=0$ by continuity. For opposite rays, monotonicity against $(t,0)$ for every real $t$ gives $W_1=0$ on the whole plane. Semidefiniteness now implies $\partial_1 W_2=0$. Hence $\partial_2 W_2(1,0)=\partial_2 W_2(0,0)=0$ as well. This proves $H(a)=o(a)$ since the sequence was arbitrary. If the first form is differentiable at $p$, all derivatives of the semidefinite difference from $\lambda g$ vanish there, with the same consequence.

This leaves in particular the possibility of a single outgoing direction with linear opening, or a connection entering a suitable curvature region immediately. The estimates concern the limiting pose in a strict-slack minimizing sequence, not the curvature of a whole approximate movie inferred from a small Gram error.
