# No Lipschitz active principal line even with measurable sign switching

**Proved.** On the same peak sphere as in [the transverse oscillation theorem](./R940-the-saturated-equilibrium-has-no-patch-with-one-fixed-active-sign-and-a-uniform-gap-in-the-other-curvature.md), there is **no** nonempty open patch with a Lipschitz unoriented line field such that, almost everywhere, it is principal with curvature of absolute value $k=1/R$ and the other principal curvature has absolute value at most $k-\delta$ for a fixed $\delta>0$. In particular one cannot evade the one-sign theorem by arbitrarily frequent switches of the active sign along a Lipschitz system of principal lines. This applies to a rough meridian system on a surface of revolution off its poles when the parallel curvature has a gap.

The argument has two ingredients. Codazzi makes the sign a function of one scalar coordinate. The focal balance makes a nonzero signed projection of its measure have a density of bounded variation in that same coordinate.

## The active vector is geodesic

Localize off the finite net and the mirrors. Work with a Lipschitz orthonormal frame $a,b$ for the actual $C^1$ metric $G$, $a$ the active direction, $A=dX(a)$ and $B=dX(b)$. All these fields are Lipschitz. Write
$$
       \partial_a N=\alpha A,\qquad \partial_b N=\beta B,\qquad
       |\alpha|=k,\quad |\beta|\le k-\delta,\qquad
       d=\langle\nabla_a a,b\rangle_G .
$$
In distributions
$$
                          b\alpha=(\alpha-\beta)d .                 \tag{1}
$$
Indeed expand $\partial_b\partial_a N-\partial_a\partial_b N=\partial_{[b,a]}N$ and pair with $A$. The term from $-\partial_a(\beta B)$ paired with $A$ is $\beta d$, while $[b,a]$ has $a$ component $d$. In this computation derivatives of bounded functions act on Lipschitz compactly supported tests by integration by parts. Products by Lipschitz coefficients obey the product rule, justifying the commutator as well by cancellation of mixed distributional derivatives in charts.

A bounded function with bounded weak derivative in a nonvanishing Lipschitz direction has absolutely continuous restrictions with this derivative along almost every local flow line. Here is one verification. In a small chart convolve the function. The difference between differentiating the convolution in the field and convolving the directional derivative tends to zero locally in $L^1$. The commutator is uniformly bounded from local $L^1$ to interior $L^1$ by the integral of $|x|\,|D\varphi_\ell(x)|$ times the Lipschitz bound and the term with the divergence of the field. It tends to zero on smooth inputs and hence on $L^1$ inputs by approximation. Use the bi-Lipschitz flow coordinates from a transverse segment, obtained by the flow Lipschitz bounds in both directions and transversality. The smooth functions and their time derivatives converge in $L^1$ there, proving the restriction assertion by Fubini and weak differentiation.

Apply this to (1). An absolutely continuous function taking only the two values $\pm k$ almost everywhere is constant. Thus $d=0$ almost everywhere by the gap. The one-form $G(a,\cdot)$ is weakly closed, since on $(a,b)$ its exterior derivative is $d$. On a smaller disk it equals $dt$ with $t\in C^{1,1}$, by mollification and the ordinary local potential formula. In particular
$$
        a(t)=1,\quad b(t)=0,\quad \nabla^2_G t(a,a)=0
                   \ \text{a.e.},\qquad \alpha=k z(t)\ \text{a.e.} \tag{2}
$$
for a measurable sign $z$. For the last assertion take a smaller flow rectangle of $b$, using $t$ on the transversal. This is a bi-Lipschitz coordinate there. The sign is constant on almost every $b$ line.

## Calibration does not allow sign cancellation at the same point

Let $\rho$ be the focal measure of [the physical equilibrium](./R940-actual-principal-curvature-saturation-almost-everywhere-with-no-exception-for-other-contacts.md), so its spatial projection has full support. It is supported in the directions $\pm a$ locally. This follows as in the transverse oscillation theorem by freezing $a$ in the mollification estimate, using the bound $k-\delta(1-G(v,a)^2)$ for either signed normal Hessian at a $G$-unit vector $v$. Define the positive spatial projection $m$ and the signed projection $n$ obtained by including the contact sign $\epsilon$ in that pushforward. One has
$$
                                |n|=m.                              \tag{3}
$$
Indeed (3) of [the circular reduction](./R940-every-short-two-point-contact-is-a-probability-of-focal-variations-on-a-real-circle.md) says that the **spatial** functions $N\cdot\nabla_G^2 X_\ell(a,a)$ converge in $L^1(\rho)$ to $\epsilon k$. A subsequence converges almost everywhere. The limit sign is therefore a function of the base point alone. This proves (3) without asserting that $X$ has classical second derivatives $m$-almost everywhere.

At every Lebesgue value $t_0$ of $z$, on the level $t=t_0$ the same mollified expressions tend to $-k z(t_0)$ locally uniformly. In fact, freeze $a,N,G$ in the smoothing and use (2). The error in averaging the sign in a ball of radius $\ell$ centered on that level is bounded by
$$
         C\ell^{-1}\int_{|u-t_0|\le C\ell}|z(u)-z(t_0)|\,du
$$
by the bi-Lipschitz coordinates. All other errors are uniformly $o(1)$ from the continuous coefficients and bounded Hessians. Consequently
$$
                  dn=-z(t)\,dm                                      \tag{4}
$$
on the inverse image of the Lebesgue values, as an identity of restricted measures. We have not assumed that the rest has zero $m$-mass.

## A nonzero projection of bounded variation

Choose a small rectangle and a constant ambient vector $e$ with $N\cdot e>1/2$ there. For a smooth nonnegative cutoff $\chi$ supported in the rectangle put
$$
                         \nu=t_\#(\chi (N\cdot e)n).
$$
By (3) and full spatial support, $\chi$ can be chosen so that $\nu$ has nonzero total mass. Indeed otherwise the signed measure $(N\cdot e)n$ vanishes on all smooth tests, hence is zero there. Test the equilibrium by
$$
                            V=\chi e\, f(t)
$$
and its reflected copies for any smooth compactly supported scalar $f$ in the coordinate interval. The only term involving $f''$ gives precisely $\int f''\,d\nu$ per copy by (2). To see this also on a singular measure, mollify $V$ in the chart. The derivatives of order at most one converge uniformly. In the second derivative contraction the Hessian of $t$ contributes zero in the limit uniformly on the compact support: freeze the continuous Christoffel symbols and Lipschitz direction $a$ under convolution of the bounded Hessian, then use (2). All remaining coefficients of $f''$ are continuous. Thus the test is valid.

The remaining focal terms cost at most $C(\|f\|_\infty+\|f'\|_\infty)$, as do the lacunary variation by (3) of the superlacunary proof, the off-net terms and the diameter pairs. Hence
$$
               \left|\int f''\,d\nu\right|
                         \le C(\|f\|_\infty+\|f'\|_\infty).         \tag{5}
$$
This implies $\nu=g(t)\,dt$ with $g$ locally of bounded variation. Indeed to test the first derivative against an arbitrary scalar test $h$ in a relatively compact interval, subtract a fixed smooth test of integral one times $\int h$ and take the compactly supported primitive as $f$. Its $C^1$ norm is bounded by a constant times $\|h\|_\infty$. The subtracted term has a fixed derivative, so (5) bounds the distributional first derivative of $\nu$ as a measure. Taking its local indefinite integral leaves only a constant distribution. This proves the density assertion.

A nonzero one-dimensional bounded variation density has a subinterval on which it has one strict sign almost everywhere, by taking a nonzero continuity point of its regulated representative. On this subinterval the sign $z$ is constant almost everywhere by (4) and the positivity of $\chi(N\cdot e)$. Indeed on Lebesgue values of the opposite required sign the projected measure would have the wrong sign, and the non-Lebesgue values have zero length. The chosen interval can be taken inside the coordinate range. On its open inverse image (1) of the transverse oscillation theorem now holds, a contradiction. This excludes the mixed-sign case under the stated line and gap hypotheses.
