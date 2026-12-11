# R1878. A complete moving graph with the actual fixed balanced metric from latitude 3.2 through the pole

**Proved.** For the R1808 polynomial sphere at $b=.004,d=d_*$ in the aligned R1820 frames, the entire closed northern material disk $x\ge16/5$ has a continuous family of $C^2$ **embeddings** realizing its full fixed metric, with both true marked endpoints. Each is a graph over a strictly convex plane domain. The corresponding southern disk is obtained by inversion. On the rim a new height is prescribed and the horizontal coordinates and pole height are developed from the equation. These data replace the fixed circle and pole combination excluded by R1870. No numerical upper limit on the principal curvatures of the interpolated caps is asserted.

## Actual subsolutions for every phase

Denote the closed northern disk by $M$, its metric by $g$, its Gaussian curvature by $K$, the aligned physical endpoints by $P_0,P_1$, and their downward heights by $h_i=-(P_i)_z$. Write
$$
 \mathcal D(h)=\det_g\nabla_g^2h-K(1-|dh|_g^2),\qquad u=(h_0+h_1)/2 .
$$
The directed bounds below hold for the entire balanced bracket. In particular
$$
 K>.111,\qquad \nabla^2 h_i>0,\qquad
 |dh_i|^2<1-.0600015,\qquad
 \mathcal D(u)/K>-.06+8\cdot10^{-9}.
 \tag{1}
$$
The norms and all Hessians here are for $g$. Define
$$
 \alpha=4t(1-t),\qquad
 b_t=\frac{(1-t)h_0+t h_1}{\sqrt{1-.06\alpha}},\qquad \varphi_t=b_t|_{\partial M}.
$$
The determinant and squared gradient are quadratic and both endpoint Darboux defects vanish. Thus
$$
 \mathcal D(b_t)=\frac{\alpha(\mathcal D(u)+.06K)}{1-.06\alpha}\ge0.
$$
The $b_t$ are uniformly strictly convex. By (1) their squared slopes are bounded by $(1-.0600015)/.94<1$. This gives a genuine subsolution on the whole material cap, including the rim, with a common strict slope margin. Only the two true solutions at the ends are used to select the data.

## Regularity of this particular pole

The metric is smooth away from the pole. Here are details sufficient for finite-regularity elliptic continuation through it. Write $B=.5704$, $\sigma=e^{-Bx}$ and $\nu=2/B>3.50$. The generating coefficient $V$ for $G''=VG$ is analytic in $e^{-2x}$ at zero and tends to $B^2$. The two indicial powers of that variable are $\pm B/2$ and have nonintegral difference. The convergent regular-singular expansion gives
$$
 G=\sigma^{-1}A(\sigma^\nu)+\sigma C(\sigma^\nu)
$$
with analytic $A,C$ and $A(0)>0$, by the positive growing branch certified on the tail. The profile $h$ of R1600 equals $\sigma^2$ times an analytic function of $\sigma^\nu$ by its logarithmic derivative. Consequently $\rho=1/G$ and $\sigma$ differ by an invertible positive factor analytic in $\sigma^2,\sigma^\nu$. Conversely $\sigma/\rho$ is analytic in the independent variables $\rho^2,\rho^\nu$, by the implicit function theorem at the positive limiting ratio. Integrating $z'=L/G^2$ term by term gives $z_\infty-z$ equal to $\rho^2$ times such an analytic function. Also $G'/G$ and the profile $P$ are analytic in those two variables.

The horizontal perturbation has harmonics one and three times $\rho h$ and the vertical perturbation has harmonic two times $h(G'/G+P/2)/L$. In Cartesian coordinates $(\rho\cos q,\rho\sin q)$ the terms without $\rho^\nu$ are smooth by parity. The first remaining powers have orders at least $2+\nu$ with smooth angular factors and differentiated expansions. The positions are $C^{5,\mu}$ for $0<\mu<.5$, including after the constant linear transformations. Thus $g$ is $C^{4,\mu}$ and $K$ is at least $C^{2,\mu}$. No smoothness of all orders at the pole is needed.

## Solving the equation, including the slope and second-derivative bounds

Solve on the strictly convex branch
$$
 \det_g\nabla^2 y_t=K(1-|dy_t|^2),\qquad y_t|_{\partial M}=\varphi_t .        \tag{2}
$$
Here strict convexity means positivity of the covariant Hessian. We give the continuation details to distinguish this gradient dependence from a right side convex in the gradient.

First replace $1-|p|^2$ by a smooth positive function of $|p|^2$ agreeing on a neighborhood of $[0,(1-.0600015)/.94]$. Use the same extension throughout. This is still a subsolution problem, with right side independent of the unknown height. On the strictly convex branch, log determinant and the mean value formula between two functions give a linear elliptic comparison operator with first-order drift and zero constant term. This proves uniqueness and $y_t\ge b_t$ for any solution of the modified problem. A strictly convex function has maximum on the boundary, giving also a uniform height bound.

The gradient norm of a strictly convex solution has maximum at the boundary. Indeed its squared norm has differential $2\nabla^2y_t(\nabla y_t,\cdot)$, which cannot vanish at a positive interior maximum. At a boundary maximum that differential is a positive multiple of the outward conormal. Inverting the positive definite Hessian shows $\partial_{\rm out}y_t>0$. Tangential derivatives agree with those of $b_t$ and $\partial_{\rm out}y_t\le\partial_{\rm out} b_t$ there. Hence the maximum norm is at most the maximum subsolution norm. The modified equation is exactly (2) at every solution.

For the boundary estimates use B. Guan, *The Dirichlet problem for Monge–Ampère equations in non-convex domains and spacelike hypersurfaces of constant Gauss curvature*, Trans. Amer. Math. Soc. 350 (1998), 4955–4971, [§5, Lemma 5.2 and the proof of Theorem 5.1](https://math.osu.edu/~guan.19/Papers/guan1998a-tams.pdf). These are local boundary estimates on a Riemannian manifold. The barrier there uses uniform strict convexity of the comparison function, the solution lying above it with the same boundary data, the gradient bound and positive lower and upper bounds on the right side. The mixed estimate and the double-normal estimate (5.4)–(5.8) give a uniform boundary Hessian bound. All these inputs have just been supplied. The collar, coefficients, boundary values and subsolutions are smooth with uniform bounds of every required order there. We invoke the boundary estimate only, avoiding any assumption of infinite differentiability of the pole or gradient convexity of the right side.

For an interior estimate set $p=\sqrt{1-|dy|^2}$, $B_y=\nabla^2y/p$ and $S=\operatorname{tr}_g B_y$. Then $\det_g B_y=K$ and $B_y$ is Codazzi. Indeed $p_i=-(B_y)_{ij}y^j$, and the skew terms from differentiating $1/p$ cancel the curvature commutator of $\nabla^2y$ by the two-dimensional cofactor identity and $\det_g B_y=K$. Commuting derivatives in Codazzi gives
$$
 \Delta B_y=\nabla^2 S+K(2B_y-Sg).
$$
In an orthonormal frame this follows by replacing $\nabla_k(B_y)_{ij}$ by $\nabla_i(B_y)_{kj}$ in the traced second derivative, using $\operatorname{div}B_y=dS$ and the two curvature terms $K(B_y)_{ij}$ and $K((B_y)_{ij}-Sg_{ij})$. At an interior maximum of $S$,
$$
 \Delta K=\operatorname{cof}B_y:\Delta B_y+|\nabla S|^2-|\nabla B_y|^2
 \le K(4K-S^2).
$$
The positive lower bound for $K$ and bounded $\Delta K$ give a uniform upper bound for $S$ there. The boundary estimate and the slope margin give that bound on the boundary as well. These differentiations are legitimate by interior Schauder bootstrap for a strictly elliptic $C^{2,\beta}$ solution, since the fixed $g,K$ have the indicated regularity. We now have uniform upper and positive lower bounds for the eigenvalues of $\nabla^2 y$ by the equation.

For completeness continue in $t$ from $y_0=h_0$. The linearization of log determinant minus log right side has a positive definite principal matrix, first-order drift and no zero-order term. Its Dirichlet inverse on Hölder spaces exists by the linear elliptic Dirichlet theorem and the maximum principle. This gives openness by the implicit function theorem. The preceding uniform ellipticity, concavity in the Hessian and smooth boundary estimates give global $C^{2,\beta}$ compactness in a smaller exponent by the interior Evans–Krylov estimate and the boundary Hölder estimate for the uniformly elliptic concave Dirichlet equation, as used in Guan §§2 and 5. In charts the Hessian argument is $D^2y-\Gamma\,Dy$, and the arguments stay in a fixed compact positive definite set. Lower derivatives have uniform Lipschitz bounds and the data on the boundary collar are smooth. This proves closedness. One can bootstrap any limit back to the fixed small Hölder exponent used for openness. Uniqueness gives continuity of the solutions in $C^2$, with higher spatial continuity near the boundary. At $t=1$ the solution is exactly $h_1$.

## Recovering the entire marked disk and excluding self-intersections

Set $g'=g-dy^2$. It is positive with uniform lower eigenvalue relative to $g$. The graph of $y$ in the product $(M,g')\times\mathbb R$ has first form $g$ and second form $B_y$ with suitable orientation. Indeed its vertical unit normal component is $p$ and the covariant height Hessian is $p B_y$. The ambient sectional contribution in its Gauss equation is $p^2 K_{g'}$. Equation (2) therefore implies $K_{g'}=0$. Develop this flat metric on the simply connected disk to the plane by a parallel oriented coframe and its two primitives. There is no period. Normalize by putting the pole at the horizontal origin and the first Cartesian material direction there along positive ambient $x$. The vertical coordinate of the immersion is $-y_t$. Dependence of parallel transport on the coefficients gives strong $C^2$ continuity. At the two ends this normalization agrees with the actual marked horizontal components by the aligned endpoint formulas.

On the rim use intrinsic arc length $s$, its positive tangent $T$, inward conormal $D$ in the surface, and $N=T\times D$ with vertical component $p>0$. Let $Z=-y$. Write $T_s=k_gD+k_n N$. Then
$$
 \det(T_{xy},(T_s)_{xy})
 =\frac{k_g(1-Z_s^2)-Z_{ss}D_z}{p}.
$$
Here $Z_s$ and $Z_{ss}$ are ordinary derivatives of the prescribed boundary height, independent of the unknown transverse derivative. The directed lower bound for $k_g(1-Z_s^2)-|Z_{ss}|$ is $.15939$. Thus the projected curve has positive signed curvature. Its turning number is one because the oriented horizontal differential is invertible on the disk and the boundary tangent winds once in a Cartesian trivialization. Hence it is a simple strictly convex oval. The positive local degree of the projection and the winding number of its boundary give exactly one preimage of each interior point and zero outside. No interior point can map to the oval by openness. Thus the horizontal projection is one-to-one on the closed disk. The graph is strictly concave upward in the sense that the ordinary planar Hessian of $Z$ is negative definite.

Reflection $q\mapsto-q$ leaves both the metric and the Dirichlet values invariant. Uniqueness and the normalization give reflection of the actual graph in the $xz$ plane. The positive $q=0$ material radius from the pole develops to the positive horizontal $x$ half-axis, since its projected derivative never vanishes and starts positive. This fixes the boundary lift for an attached annulus.

## Directed checks and reproducibility

Use the same rotating frame, inversion bracket, pole enclosure and true aligned jets as [R1870](R1870-a-nonlinear-height-barrier-forces-the-pole-to-move-at-half-time.md). For each endpoint the test checks its squared vertical normal and the radial entry of the downward Hessian. The determinant is $K$ times that squared normal in orthonormal coordinates. The midpoint calculation uses $-\det_g\nabla^2((h_0-h_1)/2)-K|d((h_0-h_1)/2)|_g^2$ to avoid cancellation. The four original jobs gave the following strict lower bounds for the combined continuum. Indices are in units of $1/640$.

| Meridian indices | Checks | $K$ | $.06+\mathcal D(u)/K$ | Both squared vertical normals | Both radial entries |
|---|---:|---:|---:|---:|---:|
| 2048 to 2272 | 5409 | .786 | .0000193 | .0600015 | 2.025 |
| 2272 to 2592 | 4066 | .503 | .0000163 | .266 | 1.064 |
| 2592 to 3456 | 6685 | .188 | .0000221 | .552 | .448 |
| 3456 to infinity | 19327 | .111 | $8\cdot10^{-9}$ | .889 | .362 |

For the boundary bound let $v=|(P_0)_q|$. Each endpoint height gives first and second derivatives $h_q/v$ and $(h_{qq}-v_qh_q/v)/v^2$. Use their maximum absolute values over the two ends divided by $\sqrt{.94}$ to majorize the full interpolating traces. The geodesic curvature is the true inward component of $(P_0)_{qq}/v^2$. The 8192 closed half-circle boxes give $k_g>.33959$, $1-Z_s^2>.98300$ and the stated determinant numerator bound. Reflection covers the remaining half.

Run 48751776006 returned the four full radial bands. Its fifth job reached the final boundary reduction and failed with a missing function name. Run 48751972243 evaluated just that boundary at doubled angular resolution with an explicit directed minimum. [Original identities and results](../notes/r1878-complete-cap-verification.json) include the failure. The [complete repaired code](../scripts/r1878/polar_barrier.py) applies to all five sections. The first source is recovered by setting the rim count to 4096 and replacing the explicit minimum list by the call to margins(rows) as in the retained [source differences](../scripts/r1878/first-source.diff). The immutable workflows supply the same three dependencies as R1870, with WORD=0, PART=waist and SECTION=0 through 4.

This solves the complete caps on one physical metric without assuming that arbitrary Cauchy data can be integrated stably in the elliptic region. The two remaining shoulders and the quantitative normal tube on the moving surface remain to be solved.
