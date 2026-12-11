# R2143. Weak scalar Gauss moments on the fixed sphere suffice for actual metric convergence with a curvature budget

**Proved global reduction.** On the fixed R2118 initial sphere, a bounded sequence of prescribed principal curvatures and uniform-in-time weak cancellation of one signed curvature residual suffice to reconstruct actual global maps with uniformly converging Gram matrices. A subsequent spatial smoothing can retain the same order of metric error and the prescribed principal-curvature upper bound up to a vanishing error. This allows a candidate sequence to use weak curvature moments while keeping the same material domain, metric and full time interval. For the topic thresholds one must still exhibit a nonstationary scalar branch with those moments, support, and macroscopic displacements. [R2139](R2139-reconstructing-whole-sphere-maps-from-one-nonzero-gauss-residual.md)

## Removing the nonconstant scalar curvature from the connection

Use the notation, outward initial orientation and second-form sign of R2139. Fix $mh\le g\le Mh$, where $h$ is round of radius one and $g=P_0^*e$. For an invariant $W^{1,p}$ scalar $H$, $p>2$, let $B=B(H)$ be its global Codazzi tensor, $S=g^{-1}B$, $\kappa=\||S|_{\mathrm{op},g}\|_\infty$ and
$$
 \omega=(K-\det S)\,dA_g,\qquad f=\omega/dA_h,\qquad
 \mu=(4\pi)^{-1}\int_{S^2}\omega .
$$
Choose the round coexact one-form $a$ with $da=\omega-\mu\,dA_h$. Equivalently rotate the gradient of the mean-zero Green potential of $f-\mu$, with its sign chosen to give the stated exterior derivative. Set $u=\|a\|_{h,\infty}$.

Let $J$ rotate the tangent plane by $+\pi/2$ in its $g$ orientation and set $J\nu=0$ on the unit normal of $E=TM\oplus\mathbb R$. With curvature convention $R(X,Y)=[\nabla_X,\nabla_Y]-\nabla_{[X,Y]}$, the tangential curvature of the connection $\nabla^B$ in R2139 is $-\omega J$. For example $R^g(e_1,e_2)e_1=-Ke_2$ in a positive orthonormal basis; the two shape terms add $(\det S)e_2$. Replace this metric connection by
$$
 \widetilde\nabla=\nabla^B+aJ .
$$
The quadratic term in $a$ vanishes. At a positive $h$-orthonormal pair $X,Y$ the new curvature equals
$$
 -\mu J+a(Y)\nabla^B_XJ-a(X)\nabla^B_YJ .
$$
Here $(\nabla^B_XJ)(V,s)=(sJSX,-\langle JSX,V\rangle_g)$, so its operator norm is $|SX|_g$. The vector $a(Y)X-a(X)Y$ has $h$-norm at most $u$. Thus the new curvature on such a pair is bounded by $b=|\mu|+\sqrt M\,\kappa u$. The new torsion $d^{\widetilde\nabla}\theta$ has norm at most $\sqrt M\,u$ on the same pair. These estimates require no derivatives of $S$ beyond weak Codazzi.

Repeat the polar gauges, equatorial alignment and latitude blend of R2139 with $\widetilde\nabla$. Put
$$
 k=\sqrt3\,b,\qquad q=(7\pi/3)k,\qquad
 s=q+\pi\sqrt{M/m}\,(k+2q+u/2).
$$
The cap gauges have covariant derivative at most $k$. The blend $U$ differs from an available cap isometry $U_i$ by at most $q$, has operator norm at most one by convexity, and $\|D_{\widetilde\nabla}U\|_h\le k+2q$. For $\alpha=U\theta$ the torsion adds at most $\sqrt M\,u$ to the bound $2\sqrt M(k+2q)$ for $\|\star_h d\alpha\|_\infty$. The round Hodge projection $dF$ onto exact forms and the integral $\pi/2$ of the Green gradient yield
$$
 |dF(v)-U_i\theta(v)|\le s|v|_g,\qquad
 (1-s)^2g\le F^*e\le(1+s)^2g\quad(s<1).
$$
At the realized initial $H_0$ the residual, $a$ and $\mu$ vanish; the same base identification and translation as in R2139 recover $P_0$. For each fixed continuous $W^{1,p}$ scalar movie the map is continuous in spatial $C^2$. The finite regularity follows from the elliptic and radial-gauge arguments of R2139 and the round Poisson equation for $a$. The displayed bound is uniform without a common $W^{1,p}$ norm across levels.

## A finite moment bound with an explicit remainder

For $x,y$ on the embedded auxiliary unit sphere put $c=x\cdot y$. Up to sign the tangent gradient kernel of the round Green function is $(y-cx)/(4\pi(1-c))$. Its rotation does not change its norm. The integral of this vector kernel against a constant is zero by rotation symmetry. Define the finite tangent polynomial
$$
 P_N(x)=\frac1{8\pi}\sum_{j=0}^{N-1}\int_{S^2}
             (y-(x\cdot y)x)\left(\frac{1+x\cdot y}{2}\right)^j\,\omega(dy)
$$
using the signed measure $\omega=f\,dA_h$. Only the three-coordinate moments of $\omega$ through total degree $N$ occur. The error kernel at distance $r$ has norm $(4\pi)^{-1}\cot(r/2)\cos^{2N}(r/2)$. Its exact $L^1$ norm on the round sphere is
$$
 I_N=2\int_0^{\pi/2}\cos^{2N+2}v\,dv
 =\pi\binom{2N+2}{N+1}4^{-(N+1)}
 \le\sqrt{\pi/(N+1)} .
$$
The inequality follows from $\cos v\le e^{-v^2/2}$ on this interval. Hence
$$
 u\le\sup_x |P_N(x)|+I_N\|f\|_\infty .
$$
In particular, $\kappa\le\kappa_*$ on a fixed $g$ implies $\|f\|_\infty\le M(\|K\|_\infty+\kappa_*^2)$. If the signed moment of every fixed monomial tends to zero uniformly in time, $\mu$ tends to zero by the constant moment. For fixed $N$ the polynomial $P_N$ tends to zero uniformly in both variables $x,t$. First choosing $N$ large, then the refinement level large, gives $u\to0$ and $s\to0$ throughout the interval. This uses the fixed material coordinates and one fixed initial comparison. The explicit tail can be very coarse near a solver tolerance; a separately enclosed coexact potential can be used directly in the same estimate.

## Bounding actual normal curvature without a common Hölder modulus of the prescribed forms

Consider a sequence as above with uniform $\kappa\le\kappa_*$ and let $s_n$ be the full-time bound. All constants below depend only on fixed choices and $\kappa_*$. For $s_n>0$ tending to zero use spatial smoothing radius $r_n=\sqrt{s_n}$ in a fixed finite smooth atlas, independently of $t$. In local fixed source frames the matrices of $\widetilde\nabla$ are bounded: the metric and its first derivatives are fixed, $S$ is bounded, and $u=O(s_n)$. The blend $U$ is uniformly Lipschitz, since its covariant derivative is small. Thus $\alpha=U\theta$ is uniformly Lipschitz and
$$
 \|dF-\alpha\|_\infty=O(s_n),\qquad
 (\nabla^g_X\alpha)(Y)= B(X,Y)\,U\nu+O(s_n)|X|_h|Y|_h .
$$
Indeed the two error terms in the latter formula are $(D_{\widetilde\nabla}U)(X)\theta(Y)$ and $U a(X)J\theta(Y)$. The derivative $\nabla^g$ here differentiates an ordinary Euclidean target and subtracts the fixed source Levi-Civita connection, exactly as in R2139.

For a global position $V$, define $S_r V$ by taking its componentwise coordinate convolutions with a centered nonnegative smooth mollifier of radius $r$ and summing them with a fixed smooth nonnegative partition of unity evaluated at the output point. Use compactly contained supports and slightly larger coordinate charts. Define
$$
 \widehat F=P_0+S_r(F-P_0) .
$$
This keeps the exact initial map at every level, and continuity in spatial $C^2$ at all times. The following estimates explain both the centering and the radius choice.

At $x$ and a fixed unit tangent vector, the derivative of $S_rF$ is an average of the corresponding coordinate-constant directional derivatives of $F$ at nearby points, apart from cutoff derivative terms. In each chart $dF$ differs by $O(s_n)$ from the uniformly Lipschitz form $\alpha$, hence its modulus over this neighborhood is at most $C(r+s_n)$. Centering cancels the first Taylor term in the convolution of $F$ itself, so the contribution from derivatives of cutoff functions is $O(r^2+r s_n)$, using $\sum d\chi_j=0$. Every averaged derivative has squared length equal to its corresponding $g$-squared length up to $O(s_n)$. The $g$-squared lengths average to $|v|_g^2+O(r^2)$ by the fixed $C^{1,1}$ metric and the centered mollifier, chart by chart. All the vectors being averaged are within $O(r+s_n)$ of $dF_x(v)$, including across charts on an overlap. The identity that the squared length of an average is the average squared length minus the variance therefore gives Gram error $O(s_n+r^2)$. The fixed $C^{2,1}$ initial correction $P_0-S_rP_0$ has $C^1$ norm $O(r^2)$ by centering. Thus the same Gram estimate holds for $\widehat F$.

For second derivatives, differentiate the convolution of the first derivative by parts. Replacing $dF$ with $\alpha$ costs $O(s_n/r)$ because the derivative of the scaled smooth kernel has $L^1$ norm $O(1/r)$. In the ensuing averages of $\partial\alpha$ subtract $\Gamma(g)(x)d\widehat F$; transporting the coordinate Christoffel matrices from $y$ to $x$ costs $O(r+s_n)$ since they are fixed Lipschitz functions. Derivatives of the chart cutoffs cost $O(r+s_n)$ by the first-derivative oscillation and the partition identities. The fixed initial correction has $C^2$ norm $O(r)$. It follows, for any $g_x$-unit $v$, that $(\nabla^g d\widehat F)(v,v)$ differs by $O(r+s_n/r+s_n)$ from a convex average of
$$
           B_y(v_j,v_j)\,U_y\nu ,
$$
where $v_j$ is extended with constant coordinate components in each chart. Its squared $g_y$-norm is at most $1+O(r)$. Each of these vectors has Euclidean norm at most $\kappa_*(1+O(r))$ since $\|U\|\le1$. Contraction with the actual unit normal and division by the actual squared tangent length give
$$
 \|\widehat F^*e-g\|_{g,\mathrm{op}}=O(s_n),\qquad
  \max_i|\kappa_i(\widehat F)|\le\kappa_*+O(\sqrt{s_n}).
$$
Here the first norm denotes the norm of the indicated tensor difference relative to $g$. The estimates do not identify rapidly oscillating prescribed tensors pointwise with the realized tensors. If $s_n=0$ the original flat development already realizes $B$ exactly, and no smoothing is required. Position change in smoothing tends uniformly to zero and the new normals differ uniformly from the native positively oriented $U_i\nu$ by $O(\sqrt{s_n})$ by the differential estimate.

## Remaining physical conditions

If $\rho>.1D_0$, $\kappa_*<1/\rho$, the native positive cap normals and the original reconstructed $F$ satisfy the strict weighted-support margin of R2139 for one fixed positive definite $W$, and there are uniform strict margins in the two macroscopic displacement tests, all these properties persist on the smoothed maps for sufficiently large levels. The weighted-flow argument of R2034 then gives all-time embedding and reach $\ge\rho$. These are conditions on an actual scalar branch and its reconstructed positions. The constant branch also has vanishing moments but has no displacement. This result supplies a weaker sufficient equation and a geometric error transfer; it supplies no numerical trajectory satisfying these remaining obligations. [R2034](R2034-a-convex-full-jet-test-for-the-moving-normal-tube.md)
