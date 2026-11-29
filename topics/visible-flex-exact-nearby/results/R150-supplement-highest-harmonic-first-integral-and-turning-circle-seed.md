# R150 supplement. A complex first integral for the actual highest Darboux harmonic

**Proved finite-dimensional reduction.** The highest angular equation of a height, with the radial metric coefficient still free, integrates once explicitly. The phase of the highest coefficient may vary. The lower angular equations and actual cap matching remain separate.

## Exact integral and reconstruction of the highest coefficient

Write $g=ds^2+a(s)^2d\theta^2$, $a>0$ of class $C^2$, and use the conformal radial coordinate $d\xi=ds/a$. A prime denotes $d/ds$, a dot denotes $d/d\xi$, and $u=a'=\dot a/a$. Let $c(s)$ be the coefficient of $e^{im\theta}$ of a height with finite angular order at most $m\ge1$. In particular $c$ may be complex. The coefficient $2m$ in its exact Darboux equation is
$$
(aa'c'-m^2c)c''+m^2(c'-a'c/a)^2
=aa''(c'^2-m^2c^2/a^2). \tag{1}
$$
Indeed in the Hessian determinant each factor producing $2m$ must carry the top frequency. The radial, angular and mixed entries of the Hessian at frequency $m$ are $c''$, $aa'c'-m^2c$, and $im(c'-a'c/a)$, respectively. This gives (1) from the Gauss equation.

On a connected interval where $c\ne0$, put $y=\dot c/c$. Then (1) is exactly
$$
(uy-m^2)\dot y=(y^2-m^2)[\dot u-u(y-u)]. \tag{2}
$$
To check, substitute $c'=cy/a$, $c''=c(\dot y+y^2-uy)/a^2$, $aa''=\dot u$. The terms without derivatives on the left simplify to $u(y-u)(y^2-m^2)$. No division by $uy-m^2$ is required.

Anywhere also $y^2\ne m^2$, take either continuous square root $q$ of $y^2-m^2$ on the interval. Differentiation without division by $uy-m^2$ gives
$$
\frac d{d\xi}\frac{u-y}{q} =
\frac{(y^2-m^2)\dot u+(m^2-uy)\dot y}{q^3}
=-u\,\frac{u-y}{q}.
$$
Consequently
$$
\frac{a^2(u-y)^2}{y^2-m^2}
=\frac{(a^2c'-aa'c)^2}{(ac')^2-m^2c^2}
=\kappa \tag{3}
$$
is a single complex constant on that interval. All squares here are bilinear complex squares, never absolute-value squares. In particular the search for the top coefficient reduces to the algebraic equation
$$
(a^2-\kappa)y^2-2a^2u y+a^2u^2+\kappa m^2=0 \tag{4}
$$
and the quadrature $c(\xi)=c(\xi_0)\exp(\int_{\xi_0}^\xi y(t)\,dt)$. The converse on a connected interval with $y^2\ne m^2$ holds even for $\kappa=0$: if $\kappa\ne0$, $a(u-y)/q$ takes values in the two square roots of $\kappa$ and is continuous, hence constant; if $\kappa=0$ then $y=u$ identically and (2) holds. Any $C^1$ branch solving (4) under the stated domain requirements therefore yields (1). The exceptional branches $y=m$ and $y=-m$ themselves solve (2) identically; they give $c=C e^{\pm m\xi}$ for every positive $C^2$ function $a$. Values at $c=0$ or $y^2=m^2$ must be tested against the undivided equation (1); a single common $\kappa$ across different components is not asserted.

For example, from a true rotational collar a nonzero transverse coordinate has $m=1$, $c=\gamma a$ with constant $\gamma\ne0$. At every adjoining point with $|a'|\ne1$ and $c\ne0$ equation (3) forces $\kappa=0$ throughout the connected regular component containing that point, preserving exactly $c=\gamma a$. A finite-data departure cannot occur at an ordinary such point. In particular a scalar root of (4) found past a putative branch change must be joined at the genuine singularity, not prescribed independently.

## A constructive top-mode onset at a real radial turning circle

The degeneration at $a'=0$, $c=0$ has a different effect. An explicit exact solution of (1) starts there with a zero two-jet. This example concerns equation (1) alone and exhibits new possible starting data for the full lower-mode equations.

Fix $a_0>0$, any positive integer $m$, and an odd integer $p\ge3$. For $|\xi|<p/m$ expand the real analytic even function $G(\xi)=\sqrt{1-(m\xi/p)^2}=\sum_{j\ge0}g_{2j}\xi^{2j}$. Define
$$
a(\xi)=a_0\sum_{j\ge0}\frac{p\,g_{2j}}{p-2j}\xi^{2j}.
$$
The denominators are nonzero; the series converges on the stated open interval, and $a>0$ near zero. It satisfies
$$
\dot a-(p/\xi)a=-a_0(p/\xi)G(\xi).
$$
Take $c=C\xi^p$ for $\xi>0$, $C\ne0$, and $c=0$ for $\xi\le0$. Then $c$ is $C^2$ through zero. On $\xi>0$, $y=p/\xi$ and $a(u-y)=-a_0\sqrt{y^2-m^2}$ for $0<\xi<p/m$, so (1) holds by (3). On the other side and at zero it holds directly. The same $a$ is analytic across zero, and after passing to $ds=a\,d\xi$ it satisfies
$$
a(0)=a_0,\quad a'(0)=0,\quad
a_0a''(0)=-\frac{m^2}{p(p-2)}.
$$
These are true arclength derivatives. In particular this onset has positive Gaussian curvature at the joining circle and does not contradict a uniqueness estimate requiring $|aa'|$ bounded away from zero. It is not an isometric immersion certificate.

## The remaining two equations for a fixed-phase first harmonic

For $x=d(s)+b(s)\cos\theta$, let $h=d'$, $v=b'$, $w=b/a$. The true nontrivial angular equations other than (1) (with $m=1,c=b/2$) are just
$$
u h h'- (v-uw)^2/a+u'(1-h^2-w^2)=0,\qquad
(uv-w)h'+u h v'-2u'h v=0. \tag{5}
$$
To see this, the exact three Hessian entries are $h'+v'\cos\theta$, $(uw-v)\sin\theta$ and $a[uh+(uv-w)\cos\theta]$. Compare the constant, linear and quadratic coefficients in $\cos\theta$. The quadratic coefficient is (1); (5) is the constant and linear pair. In particular even an exact quadrature (4) cannot pay these two independent identities. On the exceptional branch $y=+1$, $v=w$, $w'=(1-u)w/a$. Where $w(1-u)\ne0$ the second equation integrates to $h=C a(1-u)^2$; this includes $C=0$ by uniqueness of the linear equation. The first equation becomes
$$
a u'\left[1-w^2-\frac{1+u}{1-u}h^2\right]=(1-u)^2w^2-u^2h^2. \tag{6}
$$
Thus one explicit family of positive-belt shooting problems uses only the first-order unknowns $(a,u,w)$, $a'=u$, $w'=(1-u)w/a$, and (6). Integrating through a zero of its bracket requires the undivided (6) and the signed normal and immersion tests of R150.

A planar start with $a'=1$, $a>0$, $0<|w|<1$ cannot leave that start on this exceptional branch with a single fixed finite $C$. At this point the denominator in (6) has the nonzero continuation $1-w^2-C^2 a^2(1-u)^3(1+u)$, so the first-order system extends smoothly with $u=1,w=\mathrm{const}$ as its unique solution. This final test has exactly the specified branch and initial angle as scope.
