# Common material levels in parallel planes force a rigid orbit, even for a connected limit

**Proved.** Let $M$ be any connected closed smooth surface, $g$ a positive Lipschitz metric, and $u:M\to\mathbb R$ a fixed $C^{1,1}$ material function. Write $\mathcal L$ for the connected components of all level sets of $u$. Consider a set of $C^{1,1}$ isometric embeddings of $g$ connected in the $C^1$ topology. Assume that **for each embedding** $X$ there exists a unit vector $e_X$ such that $e_X\cdot X$ is constant separately on each member of $\mathcal L$. No common heights, prescribed level speeds, convexity of the planar curves, curvature signs, or differentiability in time are required.

Then all these embeddings lie in a single rigid orbit with their original material labels. The same conclusion applies to a compact connected limit of thick near-isometries when the level errors tend uniformly to zero, as specified below. In particular a solution cannot rely on bending a whole closed stack by changing only its planar sections and their spacings. On the three-mirror sphere one must allow material that leaves such planes, or abandon their common direction, somewhere along the motion. The result includes families with vertical cylindrical regions and critical sets of positive area. Compare the earlier [warped geodesic-section test](./R940-planar-closed-geodesic-sections-of-a-warped-Hu-annulus-force-a-cylinder-or-a-surface-of-revolution.md), where even the section planes inside a single surface were allowed to turn, but a special metric was required.

## A regular circle measures its own transverse speed

We may assume $u$ nonconstant, since a closed surface cannot be immersed in a plane. Regular values are dense in its range. For completeness, in a compact coordinate subchart the critical set has zero-length image. On any area-null subset of the critical set use disk covers centered there with arbitrarily small sum of squared radii and the quadratic Taylor bound. At almost every remaining critical point the differential of $Du$ exists and vanishes, by Lipschitz differentiability and density of the zero set. At each such point the oscillation from its value in any ball of radius $r$ is at most $\epsilon r^2$ for all sufficiently small $r$. Choose arbitrarily small balls centered there so this estimate holds on their fivefold enlargements. The disjoint ball covering lemma now bounds the outer length of the image by $C\epsilon$, since the original balls lie in a bounded subchart. Exhaust the charts and let $\epsilon$ decrease to zero.

A regular level is a finite union of closed embedded $C^{1,1}$ curves. Its components persist as circles on an open interval about that value: flow the Lipschitz vector field $\nabla_g u/|\nabla_g u|^2$ in a band free of critical points. Fix an orientation on one regular circle to choose the common plane direction continuously across the family. Indeed the vector area $\frac12\int X\times dX$ on this circle is nonzero by the planar enclosed area formula and simplicity, and its unit direction fixes the sign. Call the chosen direction $e$. The height $h=e\cdot X$ depends on the embedding.

Now use **any** one regular circle $C$ of $u$ and its continuation in the band. The height on this annulus is a function of $u$, of class $C^{1,1}$ by taking a local smooth transverse arc and using $u$ on the arc as parameter. Thus along $C$ we have
$$
                dh=\lambda\,du,\qquad
                \lambda=\lambda(X,C)\in\mathbb R .
$$
This scalar depends continuously on $X$ by evaluation at one point. Orient $C$ and use its common arclength $s$, material tangent $\tau$ and conormal $\nu=\nabla_g u/|\nabla_g u|$. Set $T=dX(\tau)$ and $V=dX(\nu)$. Since $V$ is a unit vector perpendicular to $T$,
$$
       V=p e+q(e\times T),\qquad p=\lambda f,\qquad
       f=|\nabla_g u|>0,\qquad q^2=1-\lambda^2 f^2 .              \tag{1}
$$
The signed geodesic curvature $c(s)=T'(s)\cdot V(s)$ in $L^\infty(C)$ is independent of the embedding. Here is a direct justification even when the derivatives of the metric have no trace on $C$. Vary the material curve by a smooth vector field supported in a coordinate neighborhood, with initial variation $W$ along the curve. Its length is the same for all embeddings, at every variation parameter. For each embedding the derivative at zero is $-\int T'\cdot dX(W)\,ds$. Indeed the varied velocity differs by $O(|t|)$ in $L^\infty$ since $dX$ is Lipschitz. Expand the length to first order, integrate the linear term by parts, and use uniform convergence of the position difference quotients. Since $T'\cdot T=0$, this determines $c$ by all tests $g(\nu,W)$, using local smooth fields spanning the tangent planes. No simultaneous exceptional null set over the family is needed.

Suppose $\lambda^2$ changes. By connectedness its range contains a nontrivial interval inside $[0,\|f\|_\infty^{-2})$. For any such value $z=\lambda^2$, the sign of $q$ is constant on $C$. The signed planar curvature is $c/q$ a.e. Its integral has absolute value $2\pi$ by turning of a simple regular closed plane curve. This version for $C^{1,1}$ follows also by smoothing in the plane in $C^1$, preserving simplicity and the tangent degree, then integrating a Lipschitz lift of the tangent angle. Consequently
$$
       \left|\int_C \frac{c(s)}{\sqrt{1-z f(s)^2}}\,ds\right|=2\pi .
$$
The integral is real analytic for $-\infty<z<\|f\|_\infty^{-2}$ by local uniform power expansion. Its square must be constant throughout this interval. But the integral tends to zero as $z\to-\infty$, since $\min_C f>0$. This contradiction proves that $\lambda^2$ is fixed. Continuity and connectedness fix $\lambda$ itself, including the zero case.

It follows that $dh$ is the same in every frame at all regular values. These points are dense in $\{du\ne0\}$ by the submersion property and density of regular values. On the interior of $\{du=0\}$, height is locally constant by the level-component assumption. Continuity now gives a single differential on $M$, so after height translations there is a single height $h$.

## Getting across all vertical regions

For two frames choose rotations carrying their chosen directions to the third axis. Denote the horizontal maps by $Y_0,Y:M\to\mathbb R^2$. We have
$$
           dY_0^* dY_0=dY^*dY=g-dh\otimes dh .
$$
The common matrix has rank one or two, with rank one precisely on $Z=\{|\nabla_g h|=1\}$. Where it has rank two the two horizontal differentials have the same orientation, since their signed area in any fixed material basis is continuous along the connected family, independent of the rotations used and never zero there. Everywhere there is a unique $Q(p)\in SO(2)$ with $dY=Q\,dY_0$. Even at rank one, one nonzero vector and its matched vector determine the unique rotation, and the Gram entries determine the other column. This formula with a local nonzero vector shows that $Q$ is locally Lipschitz.

Take a local angle $\theta$ of $Q$. Exterior differentiation of the differential identity gives $d\theta\wedge dY_0^i=0$ a.e. for both components, by the weak product rule. Off $Z$ this makes $d\theta=0$ a.e. On $Z$, $dY_0$ has kernel spanned by $\nabla_g h$, so $d\theta(\nabla_g h)=0$ a.e. there too. Thus $Q$ is invariant on **every** trajectory of the Lipschitz field $\nabla_g h$. For a direct proof, flow for a bounded time. Each time map is locally bi-Lipschitz. Fubini and the chain rule give constancy along almost every trajectory, then along all by continuity. The compact manifold gives a complete flow.

Off $Z$, $Q$ is locally constant by its zero weak derivative. Every trajectory enters this open set in finite forward time, since otherwise its height would increase at rate $|\nabla_g h|^2=1$ forever on a compact surface. Pulling a constant neighborhood back by that time map shows that $Q$ is locally constant everywhere. Connectedness gives one global rotation. Integration of $dY=Q\,dY_0$ finishes the rigidity proof.

## Direct restriction on fixed-input refinement

Define the material error
$$
  b_u(X)=\min_{|e|=1}\sup_{C\in\mathcal L}
           \sup_{p,q\in C}|e\cdot(X(p)-X(q))| .
$$
This is invariant under Euclidean congruence and is $2$-Lipschitz for the uniform norm. For fixed $M,g,u$, a fixed positive lower reach bound and fixed positive lower marked motion in absolute units, there is a positive lower bound on the larger of the whole-movie metric error and $\sup_t b_u(X_t)$. This claim is qualitative, with no numerical comparison of the bound to one ppm.

Otherwise take a sequence with both errors tending to zero. Normalize one material point to the origin and use the [connected compact limit in material coordinates](./R940-a-critical-curvature-density-point-locks-its-sign-through-every-exact-thick-sphere-motion.md#a-vanishing-strain-sequence-with-no-time-modulus). That proof works on any connected closed $M$: the short-distance estimates, local geodesic midpoints, uniform $C^{1,1}$ bound on the limits and Hausdorff compactness of sets of maps use no property specific to the sphere. It gives a compact $C^1$-connected set of $C^{1,1}$ isometric embeddings, all with $b_u=0$. The minimum in $b_u$ is attained by compactness of the unit sphere. These embeddings therefore form one rigid orbit by the result just proved. A pair with marked separation bounded below survives in that same set by compactness and continuity of the optimal alignment distance, a contradiction.

In the diameter normalization of the question, $D_0$ cannot tend to zero if all reaches are at least $.1D_0$ and the errors tend to zero on a fixed positive metric. To see this, first note that a lower bound on **absolute** reach is needed for the displayed compactness argument. For a closed $C^2$ surface of reach at least $D_0/10$, both-sided normal coordinates to distance $D_0/20$ have volume Jacobian at least $1/4$. The initial normal tube lies inside a ball of radius $1.05D_0$ centered at an initial point. Its volume is at least $\operatorname{area}(X_0)D_0/40$. Hence $D_0^2$ is bounded below by a positive constant times the initial area, which tends to the positive area of $g$. Both absolute bounds therefore follow in the stated problem. The obstruction applies to refinement through errors tending to zero with asymptotically planar parallel material levels. It leaves room for motion with genuinely nonplanar material circles or with changing relative directions of the section planes.
