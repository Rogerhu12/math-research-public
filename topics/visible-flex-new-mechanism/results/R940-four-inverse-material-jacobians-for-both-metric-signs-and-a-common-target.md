# Four inverse material Jacobians for both metric signs and a common target

## A finite test for true relabeling

**Proved.** Consider a continuous family of spatial $C^2$ embeddings $Z_t$ of the material sphere, for instance the [transverse scalar chart](./R940-a-single-transverse-scalar-with-degree-ten-geometry-for-the-entire-nearby-thick-sphere.md). Write $G_t=Z_t^*e$. Fix a smooth auxiliary metric $\gamma$ on this sphere. For a family of $C^2$ vector fields $V_t$ continuous in spatial $C^2$, define
$$
       \phi_t(p)=\exp_p^\gamma V_t(p),\qquad F_t=Z_t\circ\phi_t^{-1}.
$$
The conditions below guarantee that these inverses exist. They allow the physical metric $G_t$ and its derivatives to be evaluated at the original labels. No Taylor approximation to the displaced physical differential is required. In particular one need not bound third derivatives of the physical position to use the test.

Fix $p,t$ and suppress their subscripts. Let $u=|V|_\gamma$, $B=\nabla^\gamma V$. For $u>0$ let $P$ denote the orthogonal projector onto the line perpendicular to $V$. Let $\Pi$ be parallel transport from $p$ to $y=\phi(p)$ along the defining geodesic. Suppose $|K_\gamma|\le k$ along that geodesic, $x=u\sqrt k\le\pi/2$. A uniform bound suffices. Form the four maps on the original tangent plane
$$
       J_{a,c}=I+B+(a-1)P+(c-1)P B,\qquad
       a\in\{\cos x,\cosh x\},\qquad
       c\in\{\sin x/x,\sinh x/x\}.                                  \tag{1}
$$
At $x=0$ use only $J=I+B$. Require each determinant to be positive. If one positive comparison metric $g$ satisfies
$$
 (1-\epsilon)J^*\,(\Pi^*g_y)\,J
       \ \preceq\ G_t(p)\ \preceq\
                 (1+\epsilon)J^*\,(\Pi^*g_y)\,J                       \tag{2}
$$
for every $p,t$ and all four maps in (1), where $0<\epsilon<1$, then the entire family $F_t$ has relative spectral error at most $\epsilon$ for $g$. The notation $J^* H J$ uses the transpose in $\gamma$-orthonormal frames. A lower and upper matrix bound $H_-\preceq\Pi^*g_y\preceq H_+$ may be substituted by using $H_+$ on the left and $H_-$ on the right. Strict tests give strict conclusions.

Every physical image is unchanged by these relabelings, hence so are all reaches and the physical diameters. In the setting of the transverse chart one can take all data equivariant under the three coordinate reflections. Then each axial label is fixed since no nonzero tangent vector there is invariant under both reflections fixing the point. In particular the marked half-chord and unmarked image arguments of that result still apply.

### Geodesic variation

Parameterize the geodesic on $0\le s\le1$ and use a parallel orthonormal frame with first direction along its velocity. Vary the initial label in direction $w$ and the initial velocity through the field $V$. The variation $A$ has initial data
$$
                      A(0)=w,\qquad D_s A(0)=B w .
$$
Commuting the two covariant derivatives of the variation and using the geodesic equation gives $D_s^2A+R(A,\dot c)\dot c=0$. Thus the first component is affine in $s$, and the perpendicular component satisfies
$$
                      a''+q(s)a=0,\qquad q(s)=u^2 K_\gamma(c(s)).
$$
The two fundamental solutions have initial data $(1,0)$ and $(0,1)$. Denote their endpoint values by $\alpha,\beta$. Parallel transport back to the initial plane gives
$$
     \Pi^{-1}d\phi= I+B+(\alpha-1)P+(\beta-1)P B .
$$

For the first solution the Volterra equation is
$$
           a(s)=1-\int_0^s(s-r)q(r)a(r)\,dr ,
$$
and for the second replace $1$ by $s$. Iterating the integral and bounding $|q|\le x^2$ bounds the absolute values by $\cosh(xs)$ and $\sinh(xs)/x$. The terms are bounded by $(xs)^{2j}/(2j)!$ and $s(xs)^{2j}/(2j+1)!$ respectively. For the sine solution the first-zero comparison with $\sin(xs)/x$ gives $\beta\ge\sin(x)/x$ for $x<\pi$. For the cosine solution, when $x\le\pi/2$ the same argument gives $\alpha\ge\cos x$. In detail, subtract the corresponding constant-curvature solution and use the kernel $\sin(x(s-r))/x$ against $(x^2-q(r))a(r)$, nonnegative up to any first zero. Thus $(\alpha,\beta)$ lies in the rectangle used in (1).

### Why the four tests suffice for the two opposite inequalities

In this frame all matrices in (1) have the same first row. The actual derivative after parallel transport is in their convex hull, and the determinant is affine on this hull. The positive corner determinants therefore imply local invertibility at every point. Compactness and simple connectivity make $\phi_t$ a diffeomorphism of the sphere. Spatial $C^2$ continuity of the time-dependent inverse follows by compactness and the derivative formulas for an inverse.

For fixed positive $H=\Pi^*g_y$, the map $J\mapsto J^*H J$ is convex in the matrix order. This proves the left inequality of (2) for the actual derivative. For the other side, let $J=\sum_i t_i J_i$ with convex weights on the four corners. In two dimensions the adjugate is linear. Consequently
$$
           J^{-1}=\sum_i
               \frac{t_i\det J_i}{\sum_jt_j\det J_j}\,J_i^{-1} .
$$
The right inequality of (2) is equivalent to $J^{-*}G_t J^{-1}\preceq(1+\epsilon)H$. Convexity in $J^{-1}$ proves this at the actual derivative as well. This handles the lower metric estimate without taking an interior extremum of a matrix quadratic. Finally transfer the inequalities along $\phi_t$ to obtain the asserted estimate for $F_t$.

One can search for an unrestricted common tensor without differentiating it. At a fixed destination $y$, take for each time $p=\phi_t^{-1}(y)$. Push the four candidate forms at $p$ to $y$ using the inverses of $\Pi J_i$, obtaining
$$
                   (\Pi J_i)^{-*}G_t(p)(\Pi J_i)^{-1}.                 \tag{3}
$$
The test is now the usual relative spectral comparison of this enlarged family at a single point. For example the [four-direction comparison](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md) applies. For constant $k$ the four fields vary continuously even at $V=0$ since the coefficients multiplying the possibly discontinuous $P$ tend to zero. If at every $y$ some tensor satisfies (2) strictly for all four corners and all times, the same choice in local coordinates works on a neighborhood by compactness in time. A finite smooth partition of unity gives a single smooth comparison metric by convexity of the inequalities in $g$. The four-corner problem is sufficient for the actual motion. Its infeasibility alone does not exclude the motion.

## A direct quantitative allowance at the original labels

It is also possible to work only with at-point values and derivative bounds for the comparison metric. Assume
$$
        m\gamma\preceq g\preceq M\gamma,\qquad
        \|\nabla^\gamma g\|\le L,\qquad
        |V|\le a,\qquad\|B\|\le d<1 .
$$
Use the norm bounding $|(\nabla_w g)(v,v)|$ on pairs of unit vectors. Define
$$
\begin{aligned}
 z&=a\sqrt k,\qquad Q=I+B,\\
 e&=\cosh z-1+d(\sinh z/z-1),\\
 \delta&=\sqrt{M/m}\ e/(1-d),\qquad \rho=La/m .
\end{aligned}
$$
If $\delta,\rho<1$, the map is a diffeomorphism and
$$
 (1-\rho)(1-\delta)^2 Q^*g_p Q
     \preceq \phi^*g
     \preceq (1+\rho)(1+\delta)^2 Q^*g_p Q .                          \tag{4}
$$
This estimate needs only the absolute curvature bound and hence also works without the restriction $z\le\pi/2$. In fact the Volterra series bounds after removing the first term give $|\alpha-1|\le\cosh z-1$ and $|\beta-1|\le\sinh z/z-1$. Thus the transported differential differs from $Q$ by at most $e$ in $\gamma$-operator norm. Acting on $w$, the error in $g_p$-length is at most $\delta |Qw|_{g_p}$ using the smallest singular value $1-d$ in $\gamma$. This also gives invertibility. Transport of $g$ along the defining geodesic changes it by at most $La$ in $\gamma$-operator norm. Combining the two estimates proves (4).

For a desired tolerance $\epsilon$, compare $G_t$ directly to $Q^*g_p Q$. It suffices that the relative tolerance $\tau$ used there satisfy
$$
 \tau\le \min\big\{
           1-(1-\epsilon)(1+\rho)(1+\delta)^2,\ 
            (1+\epsilon)(1-\rho)(1-\delta)^2-1
            \big\}.                                                 \tag{5}
$$
The full matrix quadratic in $B$ remains present. In particular this does not require an upper bound on the derivative of the moving $G_t$.

### Numerical scales for the thick reference

The [improved physical sphere](./R940-a-single-physical-vertex-change-beats-the-four-direction-obstruction-on-the-entire-thick-motion.md) has reach at least $.298749$. Take as $\gamma$ the induced metric of a fixed smooth approximation to any one pose sufficiently close in spatial $C^2$. A reflection-equivariant approximation can be obtained by smooth averaging on the round material sphere. Principal curvatures of the original pose have absolute values at most $1/.298749$, so the Gauss equation and $1/.298749^2<11.205$ permit $k=11.21$ after smoothing. Use $d=.010$ and $\epsilon=10^{-6}$. The following are sufficient upper thresholds for $\tau$ in ppm, rounded down.

| $a$ | $m$ | $M$ | $L$ | Sufficient $\tau$ in ppm |
|---:|---:|---:|---:|---:|
| .00020 | 1 | 1 | 0 | .545 |
| .00010 | 1 | 1 | 0 | .886 |
| .00010 | .9998 | 1.0002 | .003 | .586 |
| .00001 | .9998 | 1.0002 | .010 | .898 |

These follow by substitution in (5), for instance by bounding both hyperbolic series through the fourth power of $z$ and adding $z^6/700$ for each tail since $0\le z<.001$. Each of the last two rows assumes the displayed comparison bounds. No such derivative bound on a numerical center is inferred from its small pointwise error. If using $g=\gamma$ with an original pose of class $C^{2,1}$, strict tests involving its metric, its connection and the fixed bound 11.21 continue to hold for all sufficiently close smooth approximations, by uniform continuity in the first metric jet. This gives a way of using the original coordinate expressions before selecting one smooth reference.

This test can be combined with the scalar chart or applied to pure relabelings. It does not construct suitable $V_t$ or prove convergence of any refinement.
