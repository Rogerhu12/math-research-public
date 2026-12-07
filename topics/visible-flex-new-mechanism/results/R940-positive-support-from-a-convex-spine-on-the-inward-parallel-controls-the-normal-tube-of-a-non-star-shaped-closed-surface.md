# A normal-radius criterion from a convex set inside the normal rays

Let $F:M\to\mathbb R^3$ be a $C^2$ immersion of a compact connected surface without boundary, with a continuous choice of unit normal $N$. Let $r>0$, and suppose each principal curvature has absolute value at most $1/r$. Let $K$ be a nonempty compact convex set of any dimension, with Euclidean nearest-point projection $\pi$. It suffices to check the one-sided support inequality
$$
 N(p)\cdot\left[C(p)-\pi(C(p))\right]>0,\qquad C(p)=F(p)-rN(p)
$$
at every material point. Under this hypothesis $F$ is an embedding, $M$ is a topological sphere, and its image has reach at least $r$. For $K=\{0\}$ this recovers the previously used positive support test. A vertical segment permits the support to be measured from different heights on a returning sidewall.

**Propagation to every parallel.** Fix $p$ and write $G(t)=N\cdot[F+tN-\pi(F+tN)]$. For $t_2>t_1$, the nonexpansiveness of Euclidean projection onto a closed convex set gives
$$
 G(t_2)-G(t_1)\ge (t_2-t_1)-
 |\pi(F+t_2N)-\pi(F+t_1N)|\ge0.
$$
Thus $G(t)>0$ for $-r\le t\le r$. For $|t|<r$ the curvature assumption makes $F_t=F+tN$ an immersion and $N$ remains its selected unit normal. Every point of $F_t$ lies outside $K$.

**One intersection on each ray.** For $x\notin K$ put $k=\pi(x)$ and $\nu=(x-k)/|x-k|$. The nearest point of $k+b\nu$ is $k$ for every $b>0$, by the projection variational inequality. The map $x\mapsto(k+\nu,|x-k|)$ is therefore a homeomorphism from $\mathbb R^3\setminus K$ to $\partial(K+B_1)\times(0,\infty)$, with inverse continuous also along normal-direction changes of a nonsmooth convex $K$. The parallel body $K+B_1$ is a compact convex body with interior, and its boundary is a topological sphere.

Project $F_t$ to $\partial(K+B_1)$ along these rays. This is locally a homeomorphism. Indeed a small immersed surface patch is the zero hypersurface of a $C^1$ defining function with gradient a positive multiple of $N$. Its derivative along the fixed ray direction is positive by $G(t)>0$. The unit ray direction is continuous in the basepoint on $\partial(K+B_1)$. In a smaller product neighborhood the defining function increases strictly along every nearby ray, and has opposite signs at the two ends of a common short ray interval. Existence, uniqueness and continuous dependence of the crossing follow by the intermediate-value theorem. Compactness of the parameter surface now makes the projection a covering of the whole sphere. The target is simply connected and the source is connected, so it is a homeomorphism. In particular each parallel is an embedded surface and each ray meets it exactly once.

**Different parallels stay disjoint.** Fix a ray $k+b\nu$ and let $b=b(t)>0$ denote its crossing. Local differentiability with respect to $t$ follows from transversality and the ordinary inverse function theorem in an immersion chart with this fixed ray. Taking the scalar product of the crossing's velocity with $N$ gives
$$
 b'(t)=1/(\nu\cdot N)>0 .
$$
Hence the entire open normal bundle $|t|<r$ has a single-valued inverse. Every closest point to a compact smooth boundaryless surface is a normal foot, which yields the stated reach.

**Application to a vertical capsule.** Take $K=[-L,L]e_y$. With subscripts $h$ for horizontal components, the required scalar is exactly
$$
 C_h\cdot N_h+N_y\,[C_y-\operatorname{clip}(C_y,-L,L)].
$$
The first term suffices when the inward center lies within the two end heights. Beyond an end the expression is support relative to that endpoint. Testing this scalar together with the two principal curvatures on one actual closed world field suffices; finite samples of either condition need a covering or a separate continuous bound. A failed segment test is specific to that particular sufficient condition.
