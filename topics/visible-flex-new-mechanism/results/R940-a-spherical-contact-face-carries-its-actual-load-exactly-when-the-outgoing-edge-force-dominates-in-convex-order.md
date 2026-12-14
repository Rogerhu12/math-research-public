# A spherical contact face carries its actual load exactly when the outgoing edge force dominates in convex order

**Proved.** This treats the degenerate starting edge $D=0$ of the [regular belt calculation](./R940-the-pressure-density-and-the-end-forces-of-regular-alternating-rolling-belts.md) in the case of an actual spherical face. Work at unit reach with the [signed load](./R940-no-antipodes-signed-offset-loads-and-actual-contact-pressure-on-the-fixed-middle-sphere.md) and the [all-focal representation](./R940-every-actual-double-contact-can-be-spread-as-positive-focal-pressure-on-its-entire-short-arc.md). Let $a_0$ be a positive center with a spherically convex normal region $K$ in an open hemisphere, nonempty interior and smooth boundary. The face is $x=a_0-n$, $n\in K$, with $N=n$. Suppose the adjacent surface all around this boundary is a negative belt as in the [outgoing belt formula](./R940-rolling-from-an-actual-spherical-contact-face-separates-the-next-centers-and-determines-the-adjacent-belt.md), with smooth data up to the common edge. Only a collar is needed initially.

Denote by $s$ arclength on $\partial K$, by $f(s)$ the inward unit conormal in the normal sphere and by $\kappa(s)\ge0$ its geodesic curvature, $f'=-\kappa n'$. The adjacent normal and centers are
$$
      N(s,t)=\cos t\,n(s)+\sin t\,f(s),\quad
      b(s)=a_0-2n(s),\quad a'(s,t)=b(s)+2N(s,t).
$$
Here $t>0$ is central angle. In this orientation the face carries the negative of the following positive load measure in the given normal coordinate, and the adjacent belt has nonnegative area load:
$$
 \begin{aligned}
       d\gamma(n)&=4 w_-(a_0-2n)\,d\omega(n), \quad n\in K,\\
       g(s,t)&=4(1-\cos t+\kappa(s)\sin t)\, w_+(a'(s,t)).
 \end{aligned}                                                       \tag{1}
$$
Use $d\omega$ for unit spherical area. Let $p$ be the positive position measure of the belt's negative focal pressure in the arc direction. It satisfies $p_{tt}+p=-g\,ds\,dt$ in the open belt, with value and derivative traces as transverse measures.

Then the starting trace $p(0)$ must be zero. Write $d\zeta=\partial_t p(0)$, a nonnegative measure on $\partial K$. The exact condition for supporting the face by a finite nonnegative focal pressure with this incoming force is as follows. Choose a unit vector $e$ with $n\cdot e>0$ on $K$, and put
$$
              z(n)=n/(e\cdot n)\in\{z:e\cdot z=1\},\qquad
              K'=z(K).
$$
One must have
$$
          \int_{K}\psi(z(n))(e\cdot n)\,d\gamma(n)
              \ \le\
          \int_{\partial K}\psi(z(n))(e\cdot n)\,d\zeta(n)             \tag{2}
$$
for every continuous convex function on the compact convex planar region $K'$. Conversely, assuming zero starting trace and (2), the face can supply exactly the pressure needed at this edge, for **every smooth ambient variation**. Thus (2) is equivalent to face compatibility. This sufficiency is local to the face and its interface. It does not assert compatibility at the other end of the belt or existence of the whole geometry.

In particular the vector moments satisfy
$$
                       \int_K n\,d\gamma=\int_{\partial K}n\,d\zeta .  \tag{3}
$$
If the outgoing belt continues to another regular sign switch at $\ell(s)<\pi$, the actual measure to test is
$$
                d\zeta(s)=\frac{\int_0^{\ell(s)}
                      \sin(\ell(s)-t)\,g(s,t)\,dt}{\sin\ell(s)}\,ds .    \tag{4}
$$
All the data in (1)–(4) then come from the physical surface and the reference weights.

## The starting trace at the spherical edge

In the open face only positive pressure is possible. At the edge itself negative pressure is also absent. Indeed a positive volume fraction of every small kernel ball lies over the spherical side where $D_SN=-I$ in tangent directions, giving a strict gap for the negative sign in the nonnegative focal center estimate of the [rolling-center proof](./R940-rolling-centers-localize-pure-pressure-even-at-C11-regularity.md). Fatou's lemma excludes that sign over the edge. The remaining pressure there can initially be included in the positive measure on the closed face.

Use the [joint center identity](./R940-convex-center-potentials-localize-pressure-even-for-accumulating-double-feet.md) in its all-focal form
$$
      \int(1+L_b)G\,dF_+-\int(1+L_a)G\,dF_-=\int G h\,dA .            \tag{5}
$$
In the adjacent belt $L_a$ is $\partial_{tt}$ along the arcs. Use tests of the form $G(a,b)=(a-a_0)\cdot w\,\eta((a+b)/2)$, supported over a small edge neighborhood by the cutoff $\eta$, with $w$ an arbitrary constant vector. Both $G$ and $(1+L_b)G$ vanish at every positive record on the closed face since $a$ is fixed. Integration by parts on the outgoing arcs is legitimate by the trace calculation in the regular belt proof. The strip's area term cancels against (1), and $G(s,0)=0$, $\partial_t G(s,0)=2 f(s)\cdot w\,\eta(a_0-n(s))$. Thus
$$
                          \int \eta(a_0-n) f\cdot w\,dp(0)=0.
$$
As $f$ has unit length, localization and the three coordinate tests give $p(0)=0$. Nonnegativity of the pressure then gives $\partial_t p(0)\ge0$ in transverse measures. This last assertion also follows by testing against nonnegative transverse functions and differentiating their scalar longitudinal integrals at zero. Formula (4) is now the regular belt Dirichlet calculation at two zero traces.

## The equation on the closed face

For a smooth scalar function $q$ on the normal sphere write
$$
                \mathcal A q(n,u)=\nabla^2_{\mathbb S^2}q[u,u]+q(n)
$$
on unit tangents $u\perp n$. Under (5) a test $G=q((a-b)/2)$ takes these values for $(1+L_b)G$ on the positive face. Indeed, holding $a=a_0$ and moving along a unit great circle of normals gives the focal second derivative. One may use ambient extensions and a position cutoff equal to one near the face and supported in its union with the collar. The identity including the remaining start force is therefore
$$
                 \int \mathcal A q\,dF_+
                         =\int_{\partial K} q\,d\zeta-\int_K q\,d\gamma.
                                                                         \tag{6}
$$
The measure on the left is restricted to the closed face. Its direction sign is immaterial because the Hessian is quadratic. Taking $q(n)=n\cdot w$ yields (3).

This identity is also sufficient for the ambient force matching. For any ambient field $V$ take $q(n)=n\cdot V(a_0-n)$. The positive focal variation on the face is $-\mathcal A q$ by differentiating along the model great circle, including at boundary sites. The left side of the ambient pressure equation contributed by face pressure and face load is therefore $-\int_{\partial K}q\,d\zeta$. The starting endpoint of the negative belt contributes exactly the opposite value and has zero derivative term by $p(0)=0$. This proves the matching for arbitrary ambient fields. Also any nonnegative solution of (6) has only tangential directions on the edge itself. To see this use, near an edge patch, the squared signed spherical distance to the edge multiplied by a smooth localization and a cutoff to a strip of width $\epsilon$ equal to one at the edge. Values tend uniformly to zero and second derivatives stay bounded. On the edge the limiting Hessian is twice the localized conormal square, and away from it the test eventually vanishes. Dominated convergence gives the assertion.

## Convex order and positive representation

Associate to $q$ its degree-one extension $Q(y)=|y|q(y/|y|)$ on the positive hemisphere cone. Its Hessian at $n$ restricted to the tangent plane is $\nabla^2_{\mathbb S^2}q+qI$, and radial directions form a kernel. Consequently $\mathcal A q\ge0$ on the closed face if and only if the restriction of $Q$ to $K'$ is convex. Indeed the latter tests second derivatives in the affine plane, which together with the radial direction span space. Interior convexity suffices by continuity up to the boundary. Moreover
$$
                        q(n)=(e\cdot n)\,Q(z(n)).
$$
Thus (6) implies (2) first for smooth convex functions on an open neighborhood of $K'$. For a continuous convex function on $K'$, precompose by a small dilation toward an interior point so it is defined and convex in a neighborhood, then smooth with a sufficiently small nonnegative convolution kernel. Uniform continuity gives uniform convergence on $K'$.

Suppose now (2) holds. On the space of continuous functions on the compact unit tangent bundle over $K$, consider the linear subspace of functions $\mathcal A q$ for smooth $q$. Define a functional on this subspace by the right side of (6). It is well-defined: if $\mathcal A q=0$, both signs satisfy the nonnegativity condition, so the functional vanishes by (2). It is positive for the same reason and its domain contains the constant one. Its norm is its value on one. Extend it preserving the norm by Hahn–Banach. The extension is positive since its value on one still equals its norm, as is seen by testing $1-f$ for $0\le f\le1$. Riesz representation gives a finite nonnegative measure solving (6). This proves sufficiency.

In particular the total face pressure is exactly $\zeta(\partial K)-\gamma(K)$. For $e\cdot n\ge c>0$ throughout $K$, the moment identity also gives $\zeta(\partial K)\le\gamma(K)/c$. A vanishing face load therefore forces zero pressure and zero outgoing force for this interface. A nonzero face load requires the full family of convex inequalities, not just the vector balance. The argument for a negative face follows by reversing the orientation and exchanging signs.
