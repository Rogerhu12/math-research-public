# Two angular resonances impose a physical radius cost, and the exact tail-length budget is explicit

**Proved.** This result concerns an exact radial metric and the positive regular Liouville reconstruction. It does not infer Gaussian curvature from a small relative tensor error, and it does not construct a nonlinear bent annulus. It strengthens the radius and length accounting for the [actual two-mode central interval](R940-two-prescribed-angular-Dirichlet-modes-fit-on-a-short-physical-annulus-with-a-uniform-gap-to-every-other-mode.md).

## 1. A radius bound independent of the chosen positive initial solutions

Let $V$ be a continuous real potential on $[0,T]$. Suppose the first two eigenvalues of the Dirichlet operator $-d^2/dy^2+V$ are $4$ and $9$. Let $u_i>0$ solve

$$
-u_i''+Vu_i=i u_i,\qquad i=0,1,
$$

and suppose $W=u_0'u_1-u_0u_1'>0$ at the outer endpoint $y=0$. Orient $y$ from the outer to the inner endpoint. In the physical reconstruction

$$
r(y)=a\,u_1(y)/u_0(y),\qquad a>0,
$$

the radius decreases strictly, since $r_y=-aW/u_0^2$ and $W'=u_0u_1>0$. Then, for **every** such choice of positive solutions,

$$
\frac{r(0)}{r(T)}>\frac32. \tag{1}
$$

More precisely, if $\lambda_n$ are all the Dirichlet eigenvalues, the ratio is strictly larger than $\prod_{n\ge1}\lambda_n/(\lambda_n-1)$. Thus choosing a different positive radius solution cannot reduce the limiting Dirichlet product that appeared in the earlier concrete reconstruction.

### Proof

Scale $u_0,u_1$ independently so that both have value one at zero. This does not change the endpoint radius ratio. Write $\beta_i=u_i'(0)$; the Wronskian assumption gives $\beta_0>\beta_1$.

Let $S_1$ solve the energy-one equation with $S_1(0)=0$, $S_1'(0)=1$. It is strictly positive on $(0,T]$. Otherwise its first positive zero would give the first Dirichlet eigenvalue one on a subinterval, whereas domain monotonicity bounds that eigenvalue below by the full interval's first eigenvalue four.

Let $v_\lambda$ have the common initial conditions $v_\lambda(0)=1$, $v_\lambda'(0)=\beta_0$. Then

$$
v_0=u_0,\qquad
v_1=u_1+(\beta_0-\beta_1)S_1>u_1>0. \tag{2}
$$

Consider the self-adjoint operator with the left Robin condition $f'(0)=\beta_0f(0)$ and right Dirichlet condition $f(T)=0$. Its quadratic form has domain $\{f\in H^1:f(T)=0\}$ and equals

$$
q[f]=\int_0^T(f'^2+Vf^2)\,dy+\beta_0f(0)^2.
$$

The positive solution $v_1$ gives the exact ground-state identity

$$
q[f]-\int_0^T f^2\,dy
=\int_0^T v_1^2\left|(f/v_1)'\right|^2dy. \tag{3}
$$

The right-hand side is positive for every nonzero $f$ in the form domain; because $v_1$ is positive and bounded away from zero on the compact interval, a weighted Poincare inequality makes the lower bound uniform. Hence its eigenvalues $\mu_n$ satisfy $\mu_1>1$. Restricting the form domain further by $f(0)=0$ gives the Dirichlet problem, so the variational principle yields $\mu_n\le\lambda_n$ for every $n$.

For completeness, the required determinant identity can be obtained from a Green-function calculation. Let $z_\lambda(T)=0$, $z_\lambda'(T)=-1$ be the right solution. For $0\le\lambda\le1$ the diagonal Green function of the Robin/Dirichlet operator is

$$
G_\lambda(y,y)=\frac{v_\lambda(y)z_\lambda(y)}{v_\lambda(T)}.
$$

Differentiating the equation for $v_\lambda$, multiplying by $z_\lambda$ and integrating the Wronskian gives

$$
\frac{d}{d\lambda}\log v_\lambda(T)
=-\int_0^T G_\lambda(y,y)\,dy
=-\sum_{n\ge1}\frac1{\mu_n-\lambda}. \tag{4}
$$

All denominators are positive on this interval; the series converges there by the quadratic eigenvalue growth of a regular finite-interval Sturm–Liouville operator. Integrating (4),

$$
\log\frac{u_0(T)}{v_1(T)}
=\sum_{n\ge1}\log\frac{\mu_n}{\mu_n-1}
\ge\sum_{n\ge1}\log\frac{\lambda_n}{\lambda_n-1}
>\log\frac43+\log\frac98. \tag{5}
$$

The final strict inequality follows from the positive terms of all subsequent eigenvalues; strict eigenvalue interlacing is not needed. Finally (2) increases the ratio further when $v_1(T)$ is replaced by $u_1(T)$. This proves (1) and the stronger product bound.

For the specific spectrum $4,9,23m^2+1/4$ for $m\ge3$, the latter product is exactly the previously calculated limiting ratio, between $1.5$ and $1.527$. The earlier positive regularizations approach that product and therefore have the correct nearly minimal radius cost. The same proof replaces $3/2$ by $\lambda_1\lambda_2/[(\lambda_1-1)(\lambda_2-1)]$ whenever the first two Dirichlet eigenvalues are greater than one. Small retuning of those energies has an explicit continuous effect on this bound.

## 2. The sharp intrinsic length budget of a monotone radial tail

Let

$$
g=d\ell^2+r(\ell)^2\,du^2,\qquad r_\ell>0,
$$

on a tail whose radii run from $a$ to $b$. Suppose $|K|\le R^{-2}$ and put $Z=r_\ell^2$. Its two endpoint values are $A>0$, $B>0$. Direct differentiation gives

$$
K=-r_{\ell\ell}/r,\qquad
\frac{dZ}{d(r^2)}=-K. \tag{6}
$$

Write $\Delta=(b^2-a^2)/R^2$. A necessary endpoint condition is $|A-B|\le\Delta$. Every such tail obeys

$$
Z(r)\ge Z_*(r):=
\max\left\{0,\ A-\frac{r^2-a^2}{R^2},\
B-\frac{b^2-r^2}{R^2}\right\}. \tag{7}
$$

If $\Delta<A+B$, this lower envelope is strictly positive. The full radial length has the finite bound

$$
L\le L_*:=\int_a^b\frac{dr}{\sqrt{Z_*(r)}}. \tag{8}
$$

For compatible endpoint data the two lines in (7) meet at

$$
c^2=\frac{a^2+b^2+R^2(A-B)}2,\qquad
Z_*(c)=\frac{A+B-\Delta}{2}>0.
$$

Thus (8) is the explicit sum of two elementary integrals:

$$
L_*
=R\left[
\arcsin\frac{c}{\sqrt{a^2+R^2A}}
-\arcsin\frac{a}{\sqrt{a^2+R^2A}}
+\int_c^b\frac{dr}{\sqrt{r^2+R^2B-b^2}}
\right]. \tag{9}
$$

The last primitive is $\operatorname{arcosh}(r/\sqrt{b^2-R^2B})$ if $b^2>R^2B$, $\log r$ if equality holds, and $\operatorname{arsinh}(r/\sqrt{R^2B-b^2})$ otherwise. Its argument stays in the real domain because the lower envelope is positive.

This bound is optimal for the intrinsic curvature constraint: the piecewise affine $Z_*$ in the coordinate $r^2$ has $|K|=R^{-2}$ on its two sides. Convolve the V-shaped corner with a nonnegative smooth kernel supported away from the endpoints. The result lies above the convex envelope, equals its affine portions near the endpoints, and retains the slope bound; its lengths approach (8). In the saturated endpoint case the envelope is already a single smooth line. This optimality says nothing about the spatial position of an isometric embedding.

At the critical equality $\Delta=A+B$, the two affine bounds meet at zero, but their inverse square-root has only an integrable singularity. Thus

$$
L\le\int_a^b\frac{dr}{\sqrt{Z_*(r)}}<\infty. \tag{10}
$$

Formula (9) extends to equality by an improper integral, with $c^2=a^2+R^2A=b^2-R^2B$. A smooth positive rounding from above approaches this finite bound. A plateau at height $\varepsilon$ can have only order-$\varepsilon$ width when there is no surplus in $\Delta$; it cannot create unbounded length.

Only the strict inequality $\Delta>A+B$ permits arbitrarily large intrinsic length under the Gaussian constraint alone. Take $Z=\varepsilon$ on an interior interval whose width in $r^2$ tends to $R^2(\Delta-A-B)>0$, connect to the specified endpoint values with slopes of magnitude at most $R^{-2}$, and smooth the corners while keeping that bound. The plateau length diverges as $\varepsilon\downarrow0$. This distinction at critical width is part of the statement.

## 3. Consequence for the actual flat-sleeve budget

A true flat circular sleeve has $Z=1$. A central radial graph of slope at most $\eta$ has $Z\ge(1+\eta^2)^{-1}$. Consequently a monotone outer tail can acquire arbitrarily long intrinsic length under the Gaussian-curvature constraint only if

$$
b^2-r_+^2>R^2\bigl[1+(1+\eta^2)^{-1}\bigr]. \tag{11}
$$

Combining (1) with (11), a necessary condition for this particular way of supplying unbounded length is

$$
b^2>\frac94\,r_-^2+
R^2\bigl[1+(1+\eta^2)^{-1}\bigr]. \tag{12}
$$

For $R=1$, $r_-=2.19$ and nearly horizontal central data, the right side tends to $12.791225$, so the threshold outer radius is about $3.57648221$. This explains why the $b=3.4$ layout lacks this long-tail mechanism while $b=3.65$ has room for it. A tail below the threshold can still have a finite length given by (9); exclusion of a particular hard pose requires comparing that actual upper bound with its required path length, as already done for the smaller hard pair. Neither (11) nor (12) is a universal nonexistence theorem for nonmonotone metrics or different central spectra.

An exact isometric embedding with reach at least $R$ has both principal curvatures bounded in magnitude by $R^{-1}$, hence satisfies the Gaussian bound used above. A mere $C^0$ error in the metric tensor does not provide such a derivative bound. All uses of this lemma must preserve that distinction.

## 4. A genuinely different central input: higher adjacent modes

If the two first Dirichlet eigenvalues are $n^2,(n+1)^2$ with $n\ge2$, the same positive-solution argument gives

$$
\frac{r_+}{r_-}>
\frac{n^2}{n^2-1}\frac{(n+1)^2}{(n+1)^2-1}
=\frac{n(n+1)}{(n-1)(n+2)}
=1+\frac2{(n-1)(n+2)}.
$$

| Adjacent angular modes | Necessary radius-ratio factor from these two eigenvalues |
| --- | --- |
| 2, 3 | $3/2$ |
| 4, 5 | $10/9$ |
| 6, 7 | $21/20$ |
| 10, 11 | $55/54$ |

The higher eigenvalues add positive factors. This gives a concrete reason to change the angular pair when the low pair leaves insufficient true radial space. The [complete adjacent-mode quadratic identity](R940-adjacent-angular-modes-have-an-explicit-quadratic-relative-tilt-and-zero-first-harmonic-endpoint-flux.md) retains the first-harmonic relative tilt mechanism for each of these pairs. A smaller necessary ratio is not by itself a completed natural-end match, a curvature bound on a spatial bridge, or a finite motion.
