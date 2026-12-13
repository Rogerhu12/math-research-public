# A quadratic reach budget for straight interpolation of material positions

**Proved.** For whole closed embedded controls one can check every intermediate time without evaluating either the focal test or the two-foot test at any interior time. The losses use squared **differences** between the controls. For the second derivatives only the difference of the two intrinsic connections is needed. In particular the second fundamental forms need not be close.

For example let two embeddings have the [sixth-middle bounds](./R940-seventeen-complete-thick-spheres-below-72-ppm-with-a-physical-sixth-level-middle.md) of 72 ppm and reach $\rho=.298732$. In the same physical units suppose
$$
\begin{aligned}
 \|X_1-X_0\|_\infty&\le .0047,\\
 \|dX_1-dX_0\|_{g,\infty}&\le .010,\\
 \sup_{|v|_g=1}|(\nabla^1-\nabla^0)(v,v)|_g&\le .024 ,
\end{aligned}                                                        \tag{1}
$$
where the connections are for the two actual induced metrics. Then **every point of the straight material chord** is an embedding, the Gram error is at most 97 ppm relative to the very same $g$, and the reach is at least $.2987225$. This exceeds $2.987224/10$. A chain with the same conditions does not accumulate these prices. These thresholds are sufficient tests for inserting real positions in the time gaps. The 17 labels alone are not asserted to meet (1).

## General version and metric bound

Let $X_i$ be finitely many $C^2$ embeddings of a common closed connected surface in three-space with reach at least $\rho$. Suppose the induced metrics satisfy
$$
             \alpha^2 g\le G_i\le\beta^2 g,\qquad 0<\alpha\le\beta .
$$
Write $F=\sum_i w_i X_i$ for any nonnegative weights summing to one, constant across the surface but allowed to vary with time. Use uniform upper bounds $V_0,V_1,V_\nabla$ for
$$
\begin{aligned}
 &\tfrac14\sum_{i<j}w_iw_j |(X_i-X_j)(p)-(X_i-X_j)(q)|^2,\qquad p,q\in M,\\
 &\sum_{i<j}w_iw_j |(dX_i-dX_j)(v)|^2,\qquad |v|_g=1,\\
 &\sum_{i<j}w_iw_j |(\nabla^i-\nabla^j)(v,v)|_g^2,\qquad |v|_g=1 .
\end{aligned}                                                        \tag{2}
$$
These are variances, independent of separate translations of the controls. Put $a^2=\alpha^2-V_1>0$. A sufficient test for the complete tube at $0<R\le\rho$ is
$$
\begin{aligned}
     1+\frac{V_1}{a^2}
       +\frac{\rho^2\beta^2 V_\nabla}{2\alpha^2a^2}
           &\le\frac{\rho}{R},\\
     R^2+V_0 &\le\rho^2\sin^2\!\left(\frac{\pi\alpha R}{2\beta\rho}\right).
\end{aligned}                                                        \tag{3}
$$
Then $F$ is embedded with reach at least $R$ and
$$
                        a^2g\le G_F\le\beta^2g .
$$
In fact $G_F=\sum_iw_iG_i-\sum_{i<j}w_iw_j(dX_i-dX_j)^*e$, proving the last assertion and immersion. Here the pullback notation for the difference means its pointwise squared Euclidean norm as a quadratic form. Any verified sharper bounds on $G_F$ may be used to improve $a$ in the focal estimate or to reduce the upper speed $\beta$ of $F$ in the second line of (3).

## Focal test by a common tangential subtraction

Fix $|v|_g=1$. In any one coordinate system write $C_i=\Gamma_i(v,v)$ for the Christoffel expression of $G_i$, and $\bar C=\sum w_i C_i$. The differences $C_i-\bar C$ are intrinsic. Let $D^2_{vv}$ denote the ordinary coordinate second derivative with the vector held constant. We have
$$
 D^2_{vv}X_i-dX_i\bar C=\mathrm{II}_i(v,v)+dX_i(C_i-\bar C)
$$
with **orthogonal** summands, using the vector second fundamental form. The first length is at most $G_i(v,v)/\rho$ by the tangent limit of the reach inequalities. Put $b_i=G_i(v,v)$. The length of the sum is at most
$$
 \sqrt{(b_i/\rho)^2+\beta^2 |C_i-\bar C|_g^2}
       \le b_i/\rho+\rho\beta^2 |C_i-\bar C|_g^2/(2\alpha^2).
$$
Take the convex combination and project onto the normal of $F$. The subtracted term disappears, leaving $\mathrm{II}_F(v,v)$. The variance identity gives $\sum w_i|C_i-\bar C|_g^2\le V_\nabla$, and $\sum w_i b_i\le G_F(v,v)+V_1$. Dividing by $G_F(v,v)$ proves the first line of (3) sufficient to bound both absolute principal curvatures by $1/R$. This calculation uses neither a derivative of the normal along the time parameter nor a positive lower bound on any principal curvature.

## Complete chord test

We include the distance argument to handle possible self-intersections in the interpolation. For a unit-speed curve with curvature bounded by $1/b$ and length $0<l\le\pi b$, write $T$ for the tangent and $\Delta$ for its chord. Integrating the projection onto $T(l/2)$ gives $|\Delta|\ge2b\sin(l/(2b))$ by the angular bound $|s-l/2|/b$ on the tangent turn from the midpoint. Put $c=l/(2b)$ and take any unit $N$ orthogonal to $T(0)$. The vector $W=\cos(c)N-\sin(c)T(0)$ has initial angle $\pi/2+c$ to the tangent. Hence
$$
        W\cdot\Delta\le\int_0^l\cos(\pi/2+c-s/b)\,ds=0 .
$$
The angle on the right stays nonnegative since $c\le\pi/2$. It follows that $N\cdot\Delta\le\sin(c)|\Delta|$: otherwise the component on $T(0)$ is at most $\cos(c)|\Delta|$ and the displayed inequality fails (the endpoint $c=\pi/2$ is immediate). Using both normal signs gives
$$
                        |N\cdot\Delta|\le|\Delta|^2/(2b).              \tag{4}
$$
These tests apply to shortest intrinsic geodesics on the abstract material surface with an induced metric, before injectivity is known. Indeed a compact immersion gives a $C^1$ metric, and an arclength minimizer satisfies the geodesic equation by the first variation. Locally the conjugate momentum has bounded weak derivative by the energy equation, giving a continuous velocity and then $C^2$ regularity. Its spatial acceleration is normal and bounded by the absolute curvature bound.

For each **control** $X_i$, an intrinsic distance $u$ gives a chord of length at least
$$
            2\rho\sin\!\big(\min\{u/(2\rho),\pi/2\}\big).
$$
The short case was just proved. For $u\ge\pi\rho$ minimize the chord on this closed set of pairs. At equality of the distance threshold use the short case. At an interior minimum the nonzero chord is normal at the first point, hence has length at least $2\rho$ by the control reach. This proves the assertion.

For a material pair of $g$-distance at most $\pi R/\beta$, the induced $F$-distance is at most $\pi R$, so the short case gives a nonzero chord for distinct points and (4) with $b=R$. For every other pair all control intrinsic distances are at least $\pi\alpha R/\beta$. Therefore by the same variance identity used for the differential,
$$
 |\Delta F|^2
 \ge 4\rho^2\sin^2\!\left(\frac{\pi\alpha R}{2\beta\rho}\right)-4V_0
 \ge 4R^2 .
$$
This gives (4) trivially for the remaining chords as well as injectivity. The compact immersion is now an embedding, and (4) gives reach at least $R$: at a point of either normal of distance less than $R$ the squared distance to any distinct surface point is strictly greater. This proves the full test.

## Constants and use in time refinement

In (1) take $\alpha^2=1-.000072,\ \beta^2=1+.000072$ and the three squared right sides divided by four for (2), since $w_0w_1\le1/4$. Thus $a^2=.999903$. With the resulting upper bounds the first line of (3) permits a radius above $.29872261$. At $R=.2987225$ the second line has slack above $1.50\cdot10^{-7}$, also by $\cos^2 u\ge1-u^2$ with $u=(\pi/2)(1-\alpha R/(\beta\rho))$. The test applies to each complete chord and at shared endpoints the maps and their spatial derivatives agree, giving a continuous family in the $C^2$ topology. At a fixed metric and fixed spatial labels the error cost of inserting the whole link is at most one quarter the squared maximum differential jump. This also gives a sufficient time-step rule for refinement towards zero.

For an exact common metric one has $V_\nabla=0$ identically. With $\alpha=\beta=1$ the focal radius bound then simplifies to $\rho(1-V_1)$. More generally one can test the intrinsic connection difference using the first derivatives of the Gram forms alone, via the Christoffel formula in any common chart. The small zeroth-order Gram discrepancies of the disk trials are not by themselves estimates of that difference. For higher-degree Bernstein paths the same proof applies directly if the **control maps** have the asserted geometry. A certificate at interpolation knots alone does not imply those hypotheses on the controls.
