# R3553. A material flow with no curvature cost

Let $Y$ be the fixed initial immersion of a closed material surface, $G=(dY)^T dY$, and let $X_t$ be a continuous movie into spatial $C^2$, $g_t=(dX_t)^T dX_t$. Use dimensionless prices. A material flow allows the error of the entire movie to be reduced without changing any image surface. The following tests are sufficient. They are not asserted here for the full W13 refinement.

**A quantitative step.** Take a continuous family of spatial $C^2$ vector fields $W_t$ on the material surface and denote their flows by $\Phi_t^s$, with the clock $t$ held fixed. Use the actual new maps
$$
 X_{t,s}=X_t\circ(\Phi_t^s)^{-1}.
$$
Require $W_t=0$ at the initial clock and on any other fixed closed clock set. Use $W_t$ zero at the marked points. If the prescribed reflections fix each mark with no nonzero common invariant tangent vector, equivariance already ensures the latter condition. Use flows in the material differentiable structure, including across the seams.

At every label take $G(u,u)=1$. Put $p=g_t(u,u)$ and $M=\max |p-1|\in(0,1)$ over all labels, directions and times. By changing labels and projective directions bijectively, the **true** price at step $s$ is
$$
 M_s=\max |p/a_s-1|,\qquad a_s=((\Phi_t^s)^*G)(u,u).
$$
Indeed the numerator of the squared stretch quotient at $\Phi_t^s(x)$ on $d\Phi_t^s(u)$ is exactly $p$. This keeps the physical reference $G$ fixed, with no pairing of a later map with an adjustable initial metric.

Let $B_t=\mathcal L_{W_t}G$, the Lie derivative. Suppose $K$ bounds its relative spectral norm and
$$
 \sigma B_t(u,u)\ge\delta>0\quad\text{whenever}\quad
 \sigma(p-1)\ge M-\epsilon,\qquad \sigma\in\{-1,1\}.
$$
For $0\le s\le S$ suppose $|a'_s-a'_0|\le D<\delta$ and
$$
 2(1+M)(e^{KS}-1)<\epsilon .
$$
Then at every pair $0\le a<b\le S$,
$$
 M_b\le M_a-(b-a)(1-M)e^{-2KS}(\delta-D).
$$
Indeed $a'_s=((\Phi_t^s)^*B_t)(u,u)$, so $e^{-Ks}\le a_s\le e^{Ks}$. Each signed quotient changes by at most $(1+M)(e^{KS}-1)$. A maximizing triple with sign at $b$ must therefore start in the indicated band. Along that entire trajectory
$$
 \frac{d}{ds}\sigma(p/a_s-1)=-\sigma p a'_s/a_s^2
 \le -(1-M)e^{-2KS}(\delta-D).
$$
Test back to $a$. Uniform continuity gives $D\to0$ as $S\to0$. When the relative operator norm of $\mathcal L_{W_t}B_t$ is bounded by $J$, one may use $D=JS e^{KS}$ by integration. This last estimate also holds for $C^1$ piecewise smooth $G$ with $B_t$ locally Lipschitz and the second Lie bound on the closed smooth pieces. Along the flow the resulting functions are locally Lipschitz. At any differentiability argument take a sequence approaching it in one closed piece and use the smooth extension there to identify the derivative. This requires only finitely many pieces for that clock.

The step preserves spatial $C^2$ regularity and continuity into it. Reach, curvature, embedding and all geometric image estimates are unchanged. The two material marks and their order are unchanged. No second derivative of the **moving** Gram enters these costs.

**The graph obstruction for this restricted variation.** Suppose $M$ is attained at a fixed time and the maximizing labels there form a finite graph as in R3541. A field giving $\sigma B_t(u,u)>0$ on the active triples exists if and only if there is no following network in the graph. Use a nonempty set of whole edges geodesic for $G$, each with the same sign $\sigma$, having its unit tangent active with this sign along its length. Give each edge a positive constant weight. At each vertex require the weighted outgoing $G$-unit tangents to sum to zero, including both ends of loops.

In fact a network annihilates every derivative after summing the edge integrals with these weights, since
$$
 B_t(T,T)=2G(\nabla_T W_t,T)=2\,dG(W_t,T)/ds
$$
along a unit speed geodesic with length parameter $s$. Conversely, if no field works, apply R3541's separation to $\sigma B_t(u,u)$. It gives a nonzero signed tensor measure $S=S_+-S_-$ on the graph annihilating every $B_t$, with the two positive parts in orthogonal active eigenspaces. Arbitrary first jets at a point, localized as in R3541, exclude atoms since the symmetric part of a freely prescribed covariant derivative is arbitrary. Vanishing traces and arbitrary transverse derivatives on an edge eliminate all but the tangent component of $S$. These arguments use only $C^1$ tests, allowed by approximation with $C^2$ fields.

Use length for $G$ on an open edge. The surviving signed scalar measure $\nu$ satisfies $\int G(\nabla_T W,T)\,d\nu=0$ for all localized traces $W$. Taking $W=fT$ shows $\nu=c\,ds$ for a constant $c$. If $c\ne0$, integration by parts gives $\nabla_T T=0$. Orthogonality of the two active spaces forces the tangent to be active with sign $\operatorname{sign}(c)$. The tangent extends to each finite length end by the geodesic equation with bounded Christoffel symbols in a local chart. The vertex terms give equilibrium there. Equilibrium splits by sign since the active spaces are $G$-orthogonal also at the ends. Either nonempty sign class gives the asserted network.

For the full movie, if no maximizing clock allows such a network, compactness yields the quantitative band condition for some $W_t,\delta,\epsilon$. Indeed each field works on active triples at nearby maximizing clocks, and one may take a finite partition of unity in time and average over the finite material symmetries preserving $G$ and all $g_t$. A fixed closed set of clocks of price strictly below $M$ can be avoided. Here the assertion with marked points uses the reflection hypothesis above.

**A spatial test.** It suffices that each connected component of each maximizing graph lie, in its image under $Y$, in some open ball of radius $1/\kappa$ with $\kappa>0$ bounding the absolute principal curvatures of $Y$. The center $O$ can depend on the component. On that component $f=|Y-O|^2/2$ has positive definite material Hessian since
$$
 \operatorname{Hess}_G f(T,T)=1+(Y-O)\cdot\mathrm{II}_Y(T,T)>0
$$
on unit vectors. A network is impossible by testing its equilibrium against $\operatorname{grad}_G f$ and integrating this Hessian with the positive weights. In particular one may take a ball of radius $.3307$ when the initial reach exceeds $.3307$. This test concerns each connected component separately and requires no global geodesic coordinates.
