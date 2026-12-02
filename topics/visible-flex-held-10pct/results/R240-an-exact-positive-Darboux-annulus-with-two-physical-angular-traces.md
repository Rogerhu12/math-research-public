# R240. Exact Darboux solutions on the full positive-curvature annulus with the two R236 angular boundary shapes

**Proved.** On the original $g=E(r)dr^2+r^2d\theta^2$ of R212, $a=.018\le r\le b=.2566$, take the actual two angular Dirichlet traces of R236 (raw 5b2249d6, FIELD a32758ca, septic JET 12b904a4). Fix the sign $U=\pm z$ so its covariant Hessian is positive definite, and put $k(r)=\int_b^r w(s)\,ds$. For each $.00066\le\epsilon\le.005$ there is a unique strictly convex classical solution $v_\epsilon$ of
$$
 \det_g\nabla^2 v=K(1-|\nabla v|_g^2),\qquad
 v|_{\partial}= (U+\epsilon k)|_{\partial}.
$$
Both nonconstant physical boundary functions are exactly preserved. The outer height is preserved. For $\epsilon=.00066$ the one change of relative boundary height is less than $1.12\cdot10^{-5}$, and $\|v_\epsilon-U\|_\infty<2.9\cdot10^{-5}$. Multiplication by the original sign returns to the physical height convention. The solutions cross all original material window joins, have $|\nabla v_\epsilon|_g<.081$, and preserve both original angular symmetries.

The flat horizontal metric has a constant angular rotation $2\pi(1+\sigma_\epsilon)$ on its universal cover. At $\epsilon=.00066$,
$$
 -5.2\cdot10^{-9}<\sigma_\epsilon<3.86\cdot10^{-6}.
$$
The rotation is strictly increasing in $\epsilon$ and $\sigma_{.005}>4.2\cdot10^{-9}$. This gives an exact original scalar solution, and a quantitative one-dimensional period to determine. The displayed bounds do not establish a zero of that period. An exact common Cartesian boundary slope with the adjoining pieces, and an isometry of the full closed surface, remain open.

## A strict subsolution made from the actual finite field

Here $\det_g H$ is the determinant of the endomorphism $g^{-1}H$. Put $Q=q/r^2=EK$, $p=\nabla U$, and $D_U=1-|p|_g^2$. The R236 residual in its exact coordinates is $F_U=E(\det_g\nabla^2U-KD_U)$; it is unchanged by the choice of sign. R236 and R238 prove globally
$$
 Q>.027,\quad 1.000053<E<1.005,\quad
 |F_U|<.00003442,\quad |p|_g^2<.006492 .
$$
The original $w$ is positive at the inner end and cannot vanish by the bound for $E$. The sign of $w'$ is positive by $Q>0$. Consequently $\nabla^2 k$ is positive definite, with radial and angular eigenvalues $w'/E^2$ and $w/(rE)$. Its gradient has squared norm $1-1/E$ and $\det_g\nabla^2k=K/E$. The R238 argument $AB-C^2>0$ proves that the continuous R236 Hessian has constant definite sign, giving the choice $U$ above.

For two positive definite two-dimensional matrices $H,L$, the mixed coefficient of $\det(H+tL)$ is at least $2\sqrt{\det H\det L}$: diagonalize $H^{-1/2}LH^{-1/2}$ and use its two eigenvalues. For $P=\nabla k$, expand the unmodified Darboux equation to obtain
$$
 F_{U+\epsilon k}\ \ge\
 F_U+2\epsilon Q
  \left[\sqrt{(D_U+F_U/Q)/E}+\langle p,P\rangle_g\right]
 +\epsilon^2 Q .
$$
The root is greater than $.993$ and the scalar product is greater than $-.0058$. For all the stated parameters the right hand side exceeds $7\cdot10^{-7}$. Thus $V_\epsilon=U+\epsilon k$ is an actual strict locally convex subsolution, with $\|\nabla V_\epsilon\|_\infty<.0806+.005(.071)<.081$. The inner height shift is bounded by $\epsilon (b-a)\sqrt{.005}$. No new metric or radial forcing has been introduced.

## Dirichlet existence through the thirteen material windows

We give the finite-regularity passage because the smooth theorem cannot literally be applied to every material join. Bo Guan, *The Dirichlet problem for Monge-Ampère equations in non-convex domains and spacelike hypersurfaces of constant Gauss curvature*, Trans. Amer. Math. Soc. 350 (1998), 4955–4971, Theorem 5.1, treats arbitrary compact smooth Riemannian domains with smooth boundary and a positive smooth right side $\psi(x,v,\nabla v)$. A locally strictly convex subsolution with the prescribed boundary values suffices. Uniqueness holds if $\psi_v\ge0$. This theorem does not assume convexity of $\psi$ in its gradient argument. [Author's paper, §§2 and 5](https://people.math.osu.edu/guan.19/Papers/guan1998a-tams.pdf)

The actual $w$ is a finite piecewise polynomial whose two derivatives match at the window boundaries, so $w\in C^{2,1}$ and $K=ww'/(rE^2)\in C^{1,1}$. It is smooth one-sided in fixed neighborhoods of both endpoints. Smooth $w$ only away from these neighborhoods, using a radial mollifier and cutoff. Thus $w_j\to w$ in $C^2$ with uniform $C^{2,1}$ bounds, the endpoint neighborhoods are fixed, and $g_j=(1+w_j^2)dr^2+r^2d\theta^2$, $K_j=w_jw'_j/(r(1+w_j^2)^2)$ have uniform $C^{2,1}$ and $C^{1,1}$ bounds respectively. Choose a smooth positive function $\chi(t)$ equal to $1-t$ on $0\le t\le 1/10$ and constant for $t\ge1/2$. Apply Guan's theorem to the smooth positive right side $K_j\chi(|\nabla v|_{g_j}^2)$ with the same boundary trace. The same $C^2$ function $V_\epsilon$ is a strict subsolution for all sufficiently large $j$, with a uniform positive Hessian lower bound by compactness and convergence. All its boundary traces are smooth finite trigonometric polynomials plus constants.

The solution $v_j$ lies above $V_\epsilon$ by comparison. Every unit-speed $g_j$ geodesic in this annulus reaches the boundary in finite forward time. Indeed its conserved angular momentum $m=r^2\dot\theta$ gives $(1+w_j^2)\dot r^2=1-m^2/r^2$, and a radial turn at $r=|m|$ is a strict minimum, with integrable square-root travel time. For any starting point and any unit direction, convexity along its forward geodesic to the boundary gives
$$
 \partial_{\dot\gamma(0)} v_j\le
 [v_j(\gamma(\ell))-v_j(\gamma(0))]/\ell
 \le [V_\epsilon(\gamma(\ell))-V_\epsilon(\gamma(0))]/\ell
 \le\|\nabla V_\epsilon\|_{\infty,g_j}.
$$
Thus $|\nabla v_j|<.082$ for large $j$ and the right side is exactly $K_j(1-|\nabla v_j|^2)$. This also bounds the heights uniformly.

For clarity, the second-order constants needed in passing to the limit can be taken uniform. In Guan (1998), §5, (5.2)–(5.12), the boundary estimates use the common strict convexity of the subsolution, the positive lower determinant and gradient bounds, first derivatives of the logarithm of the right side on the bounded gradient range, and the boundary geometry and data. In this construction the metric, the entire right side as a function of its arguments, the subsolution and all boundary jets in fixed boundary collars are independent of $j$. The global Hessian estimate referred to in that proof is the interior maximum calculation of Guan and Y. Y. Li, *Monge-Ampère equations on Riemannian manifolds*, J. Differential Equations 132 (1996), 126–139, §2(b), (2.18)–(2.26). Its commutators (1.5)–(1.8) use curvature and its first covariant derivative. Its differentiated logarithmic right side (2.20)–(2.25) uses at most two derivatives in $(x,v,p)$ and the uniform positive lower bound; its lower estimate for $\nabla_{11}\log\psi$ allows the negative term $-C(1+\lambda_1^2)$ and imposes no gradient convexity there. The $-b(v_j-V_\epsilon)$ term uses the uniform positive Hessian of $V_\epsilon$. The full 1996 existence theorem has an additional gradient-convexity assumption; the general-gradient existence theorem used here is the 1998 one. The uniform bounds just listed give a common upper Hessian bound via (2.26); the positive determinant gives a common positive lower eigenvalue. [Guan and Li, interior estimate](https://people.math.osu.edu/guan.19/Papers/gl96-jde.pdf)

Interior Evans–Krylov compactness now applies to $\log\det$ on this compact ellipticity range: the coordinate connection terms use Lipschitz gradients, and the coefficients and logarithmic right sides have uniform Lipschitz bounds. Boundary $C^{2,\alpha}$ estimates may be used just on the fixed smooth boundary collars with these common ellipticity and $C^2$ bounds and fixed smooth Dirichlet traces (Guan 1998, (2.18), localized). Interior estimates cover their inner edges. A subsequence therefore converges in $C^2$ to a solution across all joins, with a positive definite Hessian up to the two ends. First difference quotients and Schauder estimates give $C^{3,\alpha'}$ for some $\alpha'>0$: the original $K$ is $C^{1,1}$, the Christoffel symbols are $C^{1,1}$, and the coefficients of the first linearized equation are $C^\alpha$. The difference of any two strictly convex solutions with these data solves a uniformly elliptic linear equation without zeroth-order term, by integration along their segment; uniqueness and both angular symmetries follow. Repeating the geodesic estimate for the limit recovers the original $.081$ gradient bound.

For the stated height comparison let $\eta=.00066$ and $C_0=\max_{\partial}U$. The function $W=(1-\eta)U+\eta C_0$ has
$$
 F_W=(1-\eta)^2 F_U-(2\eta-\eta^2)Q<0 .
$$
Both $V_\epsilon$ and $W$ have positive definite Hessians. On the boundary $W\ge U\ge V_\epsilon$, so the maximum principle gives $V_\epsilon\le v_\epsilon\le W$. The intrinsic diameter is bounded by $2(b-a)\sqrt{1.005}+\pi a<.536$, using the inner circle and two radial rays. Hence $W-U\le .00066(.0806)(.536)<2.9\cdot10^{-5}$. The other height inequality follows from the relative shift bound at the minimum parameter.

## The actual constant rotation and its scalar derivative

Use the physical $s=v_r,\ t=v_\theta/r$. The horizontal metric $g-dv^2$ is positive and flat by R236's curvature identity applied to the exact equation. Its original angular connection satisfies
$$
 \Omega=\frac{1+st_\theta/(1-t^2)}{\sqrt{ED}},\qquad
 \partial_s\Omega=\frac{s+Et_\theta}{(ED)^{3/2}},\qquad
 D=1-t^2-s^2/E .
$$
The curvature identity gives constant $\langle\Omega\rangle=1+\sigma_\epsilon$. Each convex field in question has $s+Et_\theta>0$, since this is $rE$ times its positive tangential covariant Hessian entry in the R236 normalization. Along a straight segment of two boundary slopes with the same angular trace, this remains true. At the inner end $v_{\epsilon,r}\ge V_{\epsilon,r}$ and at the outer end $v_{\epsilon,r}\le V_{\epsilon,r}$ by interior comparison and common trace. Consequently
$$
 \langle\Omega(V_\epsilon)(a)\rangle-1
 \ \le \sigma_\epsilon\le\
 \langle\Omega(V_\epsilon)(b)\rangle-1.
$$
The sign choice of $U$ preserves its original rotation. For $U$ the physical R238 bounds are $|\langle\Omega(U)\rangle-1|<6.597\cdot10^{-9}$ and $G=\langle s+Et_\theta\rangle\in(.0003,.081)$. Increasing $s$ by $\epsilon w$ therefore increases the mean rotation by at least $\epsilon(.00728)(.0003)/(1.005)^{3/2}$ at the inner end. At the outer end the increase is at most $\epsilon(.071)(1.011)(.081+\epsilon(.071))$, using $D\ge1-.081^2$ along this positive-slope segment. These inequalities give the stated bounds and the strictly positive lower bound at $.005$.

If $\epsilon_2>\epsilon_1$, the inner Dirichlet height strictly decreases and the outer trace stays fixed. The strong maximum principle and the outer Hopf lemma applied to the difference yield $v_{\epsilon_2}<v_{\epsilon_1}$ in the interior and $v_{\epsilon_2,r}>v_{\epsilon_1,r}$ at every outer angle. The positive rotation derivative proves the strict increase asserted above. If the remaining constant $\sigma$ is zero, $\pi$-symmetry makes the true angular frame antiperiodic and both translation periods vanish. For the solutions proved here the original residual is already zero throughout the whole annulus; the interval for $\sigma_{.00066}$ alone does not pay the remaining rotation condition.

There is also an exact finite-difference expression for the remaining scalar derivative. Write $\mathcal P(v)=D^{-3/2}(\det_g H-KD)$, $H=\nabla^2v$. For any spacelike $v$,
$
 \mathcal P'(v)y=\operatorname{div}_g(D^{-3/2}\operatorname{cof}_g(H)\nabla y).
$
Indeed $\operatorname{div}_g\operatorname{cof}_g(H)=-K\nabla v$ in two dimensions and $\operatorname{cof}_g(H)H=(\det_g H)I$. Differentiating the weight produces exactly the remaining first-order terms. On a material circle the variation of $\int\Omega\,d\theta$ is its oriented (increasing-$r$) conormal flux. Explicitly this is $\int D^{-3/2}(rB y_r-Cy_\theta)/\sqrt E\,d\theta$, where $B=(v_{\theta\theta}+rv_r/E)/r^2$ and $C=(v_{r\theta}-v_\theta/r)/r$. To verify the angular term, integrate the variation in $t_\theta$ by parts; the effective derivative in $t$ is $(t-s_\theta)/(\sqrt E D^{3/2})$.

For $y=v_{\epsilon_2}-v_{\epsilon_1}$ let $\mathcal A$ be the integral of $D^{-3/2}\operatorname{cof}_g(H)$ along the straight segment between the two solutions. All its matrices are positive definite, and $\operatorname{div}_g(\mathcal A\nabla y)=0$. Both oriented circle fluxes equal $2\pi(\sigma_{\epsilon_2}-\sigma_{\epsilon_1})$ by the displayed derivative. The two constant difference traces therefore give the exact identity
$
 \int\langle\mathcal A\nabla y,\nabla y\rangle_g\,dV_g
 =-2\pi(\epsilon_2-\epsilon_1)k(a)
       (\sigma_{\epsilon_2}-\sigma_{\epsilon_1}).
$
This also proves strict monotonicity and represents its secant slope by the positive Dirichlet energy of the original linearized operator.

Run `node keep_dirichlet_subsolution_guard.mjs` in the topic's `scripts/resume_980f70e5/` for the rational numerical implications of R236 and R238 used here. The original input identities and the executed full continuous estimates appear there: fixed marked metric 8cbc474e, original geometry 80c24803, full physical field a32758ca and continuous Gram receipt b0063a4c, and complete radial guard cd4020d0.
