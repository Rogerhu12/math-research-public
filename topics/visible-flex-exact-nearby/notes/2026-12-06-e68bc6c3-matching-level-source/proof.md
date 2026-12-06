# A common level domain for the entire true frozen seam

Fix the frozen primitive $Q=Q_*$, donor $C_*$ and an actual R422 disk as in [R481](../../results/R481-a-positive-scalar-threshold-identity-for-the-complete-frozen-seam.md). Its positive circular return is $C_g$. Use material-angle period $\pi$, $m=Q(0)=0$, $M=Q(\pi/2)$ and reflection about both axes. The coordinate, profile and integrations below are in the same material angle for every metric.

Put
$$
 z(y)=\int_0^y a^{-2},\quad h(z)=1/a(y),\quad
 \kappa=h''/h=a^4K,\quad G(z)=\int_0^z\kappa(v)\,dv.
$$
Then $h(0)=1/a_*$ and $h'(0)=-v_*$. In particular one nonnegative scalar profile $\kappa$ determines $h$ and $G$ by a linear initial-value problem and an integral. For $Q(\theta)<x\le M$ define $U(x,\theta)=z(y)$ at the unique level $q(y,\theta)=x$. Extend $U$ by zero for $x\le Q(\theta)$. R481 gives $q_y=aA>0$ in the strict interior and a common collar ending by $y=.238035$ at $v=a_y=.403$, above all these thresholds. The terminal pole is above $M$ by a fixed positive amount. Thus the same subgraph is used for all genuine disks, $U<.238035/1.14^2<.184$, and its active volume density satisfies
$$
 .307< b(U)=-h(U)h'(U)=a_y/a<.50.
$$
Indeed $a\ge a_*>1.14$ through this first collar and $a<1.31$. Also $v_*/a_*<.568/1.14<.50$ and $b_y=-K-b^2<0$. Strictly active points have $v>.403$. Continuity of the extension of $U$ across the graph, including the two axes, follows from strict increase of $q$ along each meridian and compactness: if levels approach a boundary value and their positive inverse radii stay away from zero, a convergent subsequence violates that strict increase at its limiting angle.

## The physical trace is the entire boundary source

As distributions on the common cylinder $x<M$ the true fields satisfy
$$
 U_{\theta\theta}+\partial_x^2 G(U)
 = b(U){\bf1}_{x>Q}+a_*C_g(\theta)\delta_{x=Q(\theta)}.             \tag{1}
$$
The graph measure on the right uses $d\theta$ as its parameter, without an additional line-length factor. In the open active set, $P=aC=(\kappa+q_\theta^2)/q_z=\kappa(U)U_x+U_\theta^2/U_x$. The Codazzi identity in the $z$ variable is $P_z=q_{\theta\theta}+bq_z$ with the angular derivative at fixed $z$. Multiplying by $U_x$ and expanding gives
$$
 \partial_x(\kappa(U) U_x)+U_{\theta\theta}=b(U).
$$
The two $U_\theta U_{x\theta}$ terms and the two $U_\theta^2 U_{xx}$ terms cancel exactly.

To pass through both degenerate axes, crop at $y=\epsilon>0$, put $c=z(\epsilon)$ and $Q_\epsilon(\theta)=q(\epsilon,\theta)$. Extend $U-c$ and $G(U)-G(c)$ by zero below this smooth graph. Their second derivatives have a combined graph coefficient
$$
  -Q_{\epsilon,\theta}U_\theta+\kappa(c)U_x
 = (Q_{\epsilon,\theta}^2+\kappa(c))U_x
 = a(\epsilon)C(\epsilon,\theta).
$$
All expressions in this equality are evaluated at the crop. In the interior the above differential identity applies. Let $\epsilon$ decrease to zero. The two zero extensions converge uniformly on compact subcylinders. The volume densities are bounded and converge off the limiting graph. At the interface, $Q_\epsilon\to Q$ uniformly and $a(\epsilon)C(\epsilon,\cdot)$ converges weak-* to the R399/R413 physical rim, with its uniform shape bound. Hence each smooth compact test has the stated limiting graph pairing. This proves (1) without tangential division by $Q'$ or a claim of differentiability at an axis. The formula specifies every angular test against the entire graph.

## A single-level condition and its monotonicity

On the closed quadrant use the angle and level integrations
$$
 (\mathcal A f)(x,\theta)=\int_\theta^{\pi/2}(\eta-\theta) f(x,\eta)\,d\eta,\qquad
 (\mathcal T f)(x,\theta)=\int_m^x (x-\xi) f(\xi,\theta)\,d\xi ,
$$
and put $\nu=(x-Q)_+$, $H(z)=h(z)h'(z)$. For every true disk define
$$
 \mathcal F(U,\kappa)=\mathcal T U+\mathcal A G(U)
             +\mathcal A\mathcal T\!\left[H(U){\bf1}_{x>Q}\right].
$$
It satisfies the full identity
$$
 \mathcal F(U,\kappa)=a_*\mathcal A[C_g\nu].                      \tag{2}
$$
First integrate (1) twice in $x$, starting below $m$ where both left fields vanish. The indicator is fixed by $Q$. Then apply $\mathcal A$. At each $x<M$, strict quadrant monotonicity of $Q$ implies that $\mathcal T U$ vanishes in a neighborhood of $\pi/2$. Thus the two boundary terms in integrating its angular second derivative vanish. Equivalently $(\mathcal TU)_{\theta\theta}$ is the bounded function $a_*C_g\nu+\mathcal T[b(U){\bf1}_{x>Q}]-G(U)$ in distributions, so the angular integrations use its $W^{2,\infty}$ representative. Each integrated side extends continuously to $x=M$ by dominated convergence. In particular,
$$
 C_g=C_*\quad\Longleftrightarrow\quad
 \mathcal F(U,\kappa)(M,\cdot)=a_*\mathcal A[C_*(M-Q)] .            \tag{3}
$$
Indeed the second angular distributional derivative recovers $a_*(C_g-C_*)(M-Q)$, and $M-Q>0$ on the open quadrant. The two axes have zero angular measure and reflection recovers the entire circle. This is equality of physical weak traces. Another nonnegative angular integration $\mathcal A$ on both sides leaves the equivalence exact by the same differentiation.

For $S=a_*\mathcal A[C_g\nu]$ equation (2) gives the two-sided strip
$$
 S+\tfrac{.307}{2}\mathcal A\nu^2
 \ \le\ \mathcal T U+\mathcal A G(U)\
 \le\ S+\tfrac{.50}{2}\mathcal A\nu^2.                            \tag{4}
$$
The operator $\mathcal F$ preserves pointwise order of profiles $U$ for fixed $\kappa$ and fixed indicator, because $G'=\kappa\ge0$ and $H'=h'^2+\kappa h^2\ge0$. It also preserves order of the intrinsic curvature control at a fixed $U$ in the common collar. More precisely, let $\kappa_2\ge\kappa_1\ge0$ on the relevant common $z$ interval, with the two R422 initial values, and put $D(z)=\int_0^z(\kappa_2-\kappa_1)$. The difference $l=h_2-h_1$ has zero Cauchy data and satisfies $l''=\kappa_2l+(\kappa_2-\kappa_1)h_1$. The Volterra integral equation, or its nonnegative iterates, yields $l,l'\ge0$, $l\le z l'$ and $l'\ge D/1.31$. Since $h_2>1/1.31$ and $h_1'\ge-.568$,
$$
 H_2-H_1=h_2l'+h_1'l
 \ \ge (1/1.31-.184\cdot.568)l'\ \ge .50 D.
$$
Consequently the finite control increment on the full integral expression obeys
$$
 \mathcal F(U,\kappa_2)-\mathcal F(U,\kappa_1)
 \ \ge\ \mathcal A D(U)+.50\,\mathcal A\mathcal T[D(U){\bf1}_{x>Q}].      \tag{5}
$$
This conclusion includes strict increments wherever the positive integrals on its right are nonzero. Varying the genuine disk also varies its level field $U$. Equations (2)–(5) give an order test for both variables and a prescribed full-angle target; they do not give order for the inverse problem or the existence of a controlled cap with that target.

## Outward enclosures of the two single-level targets

The [linear-angle observer](force.mjs) and its [1025 closed intervals](force.json) enclose $S_1=a_*\mathcal A[C_*(M-Q)]$. Applying $\mathcal A$ again gives $S_2=a_*\int_\theta^{\pi/2}(\eta-\theta)^3 C_*(\eta)(M-Q(\eta))\,d\eta/6$. Its [cubic-angle observer](force-cubic.mjs) and [second table](force-cubic.json) give a smoother exact single-level target with smaller absolute enclosure. For example
$$
 .064945016114\le S_1(0)\le .065323852690,\qquad
 .006587334458\le S_2(0)\le .006594438720 .
$$
The greatest knot radii are respectively below $.000189418289$ and $.000003552132$. An upper bound between nodes is the linear interpolation of the upper endpoints. For the lower bound interpolate the lower endpoints and subtract $.000000059122$ for $S_1$, or $.000000072947$ for $S_2$. Both exact targets vanish at the upper axis.

Here are the arithmetic details. Use the same integer $Q_c$, semicircle cosine grid, 17 outward donor intervals, $a_c$, raw radius bracket and normalized material moments as the [scalar threshold proof](../2026-12-06-e68bc6c3-matching-threshold/target.md). The input error in $(M-Q)-(Q_c(\pi/2)-Q_c)$ is at most $.00000001824$ by the oscillation bound; using the common upper axis costs one oscillation. The length prefactor converting quadrant mean to angular integral is $\pi/2$. For $\theta=i\pi/(2N)$, $N=8192$, with $i$ divisible by eight, use
$$
 f_\ell(\eta)=(\eta-\theta)_+^\ell [Q_c(\pi/2)-Q_c(\eta)]/\ell!,
 \qquad \ell=1,3 .
$$
The nodes are normalized quadrant trapezoidal weights $1/(2N)$ at both endpoints and $1/N$ inside. Exact integer suffix sums of $k^j(Q_c(\pi/2)-Q_c(k\pi/(2N)))\cos(2n k\pi/(2N))$, $0\le j\le\ell$, give the 17 discrete moments of each test. The corresponding suffix sums with $j\le2\ell$ and the squared primitive difference give its discrete squared norm. All integer products use scale $10^{24}$ for angular values; powers of integer node indices are exact.

For the discrete low projection $p$, the same normalized orthogonality and piecewise linear interpolation proof as for the previous target gives $\|f_\ell-p\|_2<.000424110949$ and $.000007839320$ respectively over all target nodes. For the linear-angle kernel, on each *individual* cell the weak second derivative is bounded by $2(.237)+(\pi/2)(1.15)<2.284$; the only interior angular derivative jump is exactly at the grid knot $\theta$. The cubic bound is $(\pi/2)(.216)+(\pi/2)^2(.237)+(\pi/2)^3(1.15)/6<1.670$. Consequently the interpolation remainder on each cell is valid without regularizing the knot. Replacing angular nodes by the integer grid costs less than $2\cdot10^{-19}$ in either test (node primitive error $<10^{-18}$ actually $<4\cdot10^{-20}$ by its stated $[(2\cdot384+1)+.2(20N)]10^{-24}$ inequality). Each low moment has error below $10^{-19}$ from using the approximate cosine table at the actual approximate test nodes. The additive $10^{-18}$ energy allowance covers $2\sum w_j|p_j|10^{-19}$: by discrete orthogonality and Cauchy–Schwarz, $\sum w_j|p_j|\le\sqrt{33}\|f_\ell\|_{2,N}+10^{-15}<2$. Errors between rounded true-node test values and stored test values can alternatively be added in norm after the discrete orthogonality step. The source allows $10^{-17}$ in the final interpolation error on top of the positive integer square root.

Use $C_{16}$ from the earlier proof with bounds $.863,.880,12.545$ on its first three derivative norms starting at order zero. For $\ell=1,3$, $\|(C_{16}f_\ell)''\|_\infty$ on each physical cell is at most $7.30,4.00$ respectively by the product rule. Pay each input moment radius, the complete donor tail $.247\|f_\ell-p\|_2$, the composite-trapezoidal error for this product, and $.807\cdot.00000001824$ times an upper bound $1.571,.647$ of the respective angular factor. All values are multiplied by $a_c\pi/2$, with an additional absolute rounding reserve exceeding the physical radius difference times the maximal integral. Finally $0\le S_1''=a_*C_*(M-Q)<.201$ and $0\le S_2''=S_1<.248$, so convexity and the mesh width $\pi/2048$ give the quoted continuous interpolation bounds. The tables enclose every donor frequency and every material angle at this one true level.
