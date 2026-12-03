# R352. Angular analyticity of the genuine turning trace and whole periodic waist

**Proved.** This is a regularity statement for the same actual unforced positive solution and whole negative continuation in [R347](R347-unconditional-whole-negative-continuation-of-the-genuine-positive-correspondence.md), on the original flat17 route. It is not a replacement by the independent small-parameter sphere of R351. The actual waist need not yet be planar. The width obtained here is positive, not numerically bounded below; no radial control inverse, successful exact matching, or final visible-family geometry is asserted.

The positive existence and root spaces are [R276](R276-the-unforced-positive-body-at-its-own-split-selected-far-parameters.md) and [R282](R282-prescribed-even-root-data-and-connected-fibers-of-finite-positive-readouts.md); same-root continuation and full period are [R345](R345-real-turning-continuation-and-the-whole-waist-slope-test.md). The genuine analytic intrinsic germ, restricted to its actual physical piece rather than an auxiliary continuation across other pieces, is [R133, equation (E.1)](R133-supplement-auxiliary-root-piece-analytic-extension-and-complete-complex-third-jets.md). The analytic interior regularity used below is Charles B. Morrey, Jr., *On the Analyticity of the Solutions of Analytic Non-Linear Elliptic Systems of Partial Differential Equations: Part I. Analyticity in the Interior*, American Journal of Mathematics **80** (1958), 198–218, [DOI 10.2307/2372830](https://doi.org/10.2307/2372830); the scalar interior argument is also given in his *Multiple Integrals in the Calculus of Variations* (1966), §5.8.



Fix an actual unforced member of R282 with zero prescribed even perturbation, continued by R347 to its true waist. Its full raw curvature functions at the intrinsic turning circle and at its own waist extend holomorphically to an angular strip of positive width. The same assertion holds for each sufficiently small prescribed even analytic perturbation in the R282 ball for which the angular slope of the prescribed even trace is below 7. In particular the odd waist coefficients of the original R347 candidate have an actual exponential bound for that same solution. The proof does not specify a lower width or solve the equation setting those coefficients to zero.

Write $t=r-a$ near the true root, $(u,v)=T^+$ for the full fields, $h=-\gamma\Pi v$, $S=u^2+Kv^2$, $d=-\beta I S$, $g_1=-\beta(1+S)u$, $g_2=\beta(1-S)v$. Here $I=\partial_y^{-1}P_\perp$ on the quarter-period circle with ordinary normalized mean $\Pi$. Freeze the radial functions $h(t),s_0(t)=\Pi S(t)$ of this member. Every real angular translate has precisely these same radial functions. R282 gives $C_tH^5$ since both the field and its radial derivative belong to $L^2_tH^5$. Its first-order equations then give $C_tH^4$ for the radial derivative on the open root cell. All uniform estimates below for the shrinking interval refer to this single true member.

At each strictly positive $P$ sufficiently small, the original angular profile $v(P,\phi)$ is analytic. The actual intrinsic metric is analytic on the original open root germ (the intrinsic local polynomial and trigonometric formulas in R133, auxiliary root-piece extension, (E.1), with the near-root compact bump identically zero). In a strictly positive interior patch choose a constant unit vector $e$ such that $|e\cdot N|>1/2$. Its genuine material immersion of R345 gives $z=e\cdot F$ and
$$
 \det\nabla^2_g z=K\det(g)(1-|\nabla_g z|^2),\qquad
 \nabla^2_g z=(e\cdot N)\mathrm{II}.
$$
The sign of $z$ may be chosen so this Hessian is positive definite locally, since $K>0$. This analytic scalar equation is uniformly elliptic locally at the true solution. The original first-order equations and $C_tH^5$ give continuous first derivatives of the material curvatures locally, in particular $z$ is $C^{2,\alpha}$ for $0<\alpha<1$. Interior elliptic bootstrapping and the interior analyticity theorem of C. B. Morrey, Amer. J. Math. 80 (1958), 198–218, DOI 10.2307/2372830, give analytic $z$ there. Thus $\mathrm{II}$ is analytic by the same identity with $e\cdot N=\pm\sqrt{1-|\nabla_g z|^2}$. At fixed $r$, the material-to-moving reparametrization has $\partial_\theta\phi=mC$, nonvanishing and analytic, and $v=1/(C\circ\Theta)$. Compactness of the real circle gives a positive strip for $v(P,\cdot)$. No estimate uniform in $P$ is assumed for this strip. At $0$ the whole prescribed even trace $v_0$ is an actual finite angular polynomial plus its own scalar mean when $\xi=0$, with $\|v_0'\|_\infty<6.001$ by R347. The odd trace has no a priori analytic hypothesis.

## A Dirichlet equation for actual translates

Solve the true common-flow ODE $\Phi_t=-d(t,\Phi)$, $\Phi(0,y)=y$, and write $U=u\circ\Phi,V=v\circ\Phi,J=\Phi_y,c=h/J$, with compositions at the same time. The unreduced equations give
$$
 U_t=-c K V_y+g_1,\qquad V_t=c U_y+g_2,\qquad
 J_t=\beta(S-s_0)J,\qquad J(0)=1.                                      \tag{1}
$$
Here and below local polynomials use the pulled-back pair. Reflection makes $\Phi-y$ odd, so $\Phi=y+I(J-1)$. The original odd mean is zero, hence $\Pi(JU)=0$. For a prescribed candidate $V$ solve for $U,J$ using the last ODE and
$$
 U=Q_J I[(J/h)(V_t-g_2)],\qquad Q_J f=f-\Pi(Jf)/\Pi J.                 \tag{2}
$$
These are necessary equations for every real translate, even though an arbitrary test function in the enlarged Dirichlet problem need not satisfy all original equations. We differentiate the even equation in (1), using $U_t=-cKV_y+g_1$ and substituting $U_y=(V_t-g_2)/c$ only on the original solutions. It gives the analytic enlarged scalar equation
$$
 V_{tt}+c^2 K V_{yy}=(h'/h-\beta(S-s_0))(V_t-g_2)-c K c_y V_y
 +(g_1)_U (V_t-g_2)+ c(g_1)_V V_y
 +(g_2)_{t,\mathrm{coeff}}+(g_2)_U(-c K V_y+g_1)+(g_2)_V V_t.        \tag{3}
$$
In particular $(g_1)_V$ is divisible by $K$. The term $(g_2)_{t,\mathrm{coeff}}$ differentiates explicit radial coefficients only. Every $V_y$ in the RHS is multiplied by $K$. For a translation parameter $z$ impose
$$
 V(0,y)=v_0(y+z),\qquad
 V(P,y)=v(P,y+z+I(J(P)-1)(y)).                                        \tag{4}
$$
The top profile in (4) is the original strictly interior moving-angle function, not the generally unknown-regularity pulled-back profile. For real $z$ the functions $U(t,y+z),V(t,y+z),J(t,y+z)$ solve (2)–(4) and the $J$ equation; the phase shift and full nonconstant Jacobian in (4) are essential.

## The short-slab linearization

Set $\tau=t/P$, $s=1$, $d_0=h(0)^2K'(a)>0$ (where $K'(a)$ is the original radial derivative), $\ell=(d_0P^3)^{1/2}$, and $D=-\partial_\tau^2-\ell^2\tau\partial_y^2$. Unspecified $L^2,C$ time norms here use $0\le\tau\le1$. Put
$$
 B_P(b)=\|b\|_{H^s}+\ell^{3/2}\|b\|_{H^{s+3/2}},\qquad
 N_P(f)=\|f\|_{L^2H^s}+\|f_\tau\|_{L^2H^s}+\|f_{\tau\tau}\|_{L^2H^s}
       +\ell^2\|\tau f_{yy}\|_{L^2H^s}.
$$
The domain with zero lower trace is equivalently parameterized by $(Df,f(1))\in L^2H^s\times H^{s+3/2}$, with that product norm using $B_P$ on its second factor. For precision one can define the domain by these parameters and the Dirichlet inverse; only the forward estimate
$$
 N_P(f)+\|f\|_{C H^s}+\|f_\tau\|_{C H^s}
      +\ell\|\tau f_y\|_{L^2H^s}
 \le C(\|Df\|_{L^2H^s}+B_P(f(1)))                                    \tag{5}
$$
is needed. For each Fourier frequency $n$, the squared zero-Dirichlet model norm of $-w''+\ell^2 n^2\tau w$ is exactly the sum of $\|w''\|_2^2,\ell^4n^4\|\tau w\|_2^2,2\ell^2 n^2\|\sqrt\tau w'\|_2^2$. The potential is nonnegative, and elementary Dirichlet ODE solvability and the identity give the inverse by Fourier summation. Ordinary time Poincaré and one-dimensional embedding bound the unweighted terms. For top datum $b_n$ lift by $b_n\tau e^{-\ell|n|(1-\tau)}$, whose displayed graph costs are at most $C(1+\ell|n|)^{3/2}|b_n|$ by direct integration. Finally $\ell^2\|\tau f_y\|^2\le\|\tau f\|\,\ell^2\|\tau f_{yy}\|$ in the same $L^2 H^s$ norm. The left side of (5) is also bounded by $C N_P(f)$ for its three additional terms as a direct consequence of time embedding and this interpolation.

Use complex Sobolev spaces with no parity restriction and keep the zero Fourier mode. For fixed $P$ equations (2) and the Jacobian ODE define analytic functions of $V$ near the true element, with $U,J\in C H^{s+1}$. Indeed at $t=0$ the operator for the unknown perturbation of $U$ is $1+I[(g_2)_U(0)\,\cdot/h(0)]$. Its $L^2$ remainder norm is at most $2(.211)(.651)(1.851)/4<.128$ by R347. The same $L^2$ inverse bound with a slightly larger constant holds for all small $P$, including $Q_J$ and $J$ close to $1$. The primitive gains one derivative and the fixed coefficients have uniform $H^4$ bounds, so the inverse is bounded on $H^1,H^2$ by applying its equation first in $L^2$ and then at each successive order. Thus the implicit function theorem first solves (2) pointwise and continuously in time with input $V,V_t,J$. For the Jacobian ODE the only product using an extra derivative of $V$ is $KV^2$. It belongs to $L^1H^{s+1}$ since $\|V^2\|_{H^{s+1}}\le C\|V\|_{H^s}\|V\|_{H^{s+1}}$ in dimension one and $K/t$ is bounded. The integral ODE is an analytic map by the analytic implicit function theorem on $CH^{s+1}$: its linearized Volterra inverse has convergent iterates bounded by $L^k/k!$ when $L$ is the integral of its operator norm. This argument and the $H^1$ angular algebra make (3), multiplied by $P^2$, analytic into $L^2H^s$. The right side of (4) is analytic into $H^{s+3/2}$: $I(J(P)-1)\in H^{s+2}$ and the fixed outer profile extends holomorphically around the compact real image. Taylor expansion in a complex $H^{s+2}$ neighbourhood converges by the Sobolev algebra and Cauchy's estimates on a smaller strip (with finitely many real Sobolev derivatives for its coefficients). The lower boundary is lifted explicitly by adding $(1-\tau)(v_0(y+z)-v_0(y))$.

Here are the estimates uniform as $P$ shrinks. Let $f=\delta V,W=P\delta U,j=\delta J$. Differentiating (2) gives, up to the variation of its weighted constant,
$$
 W= Q_J I[(J/h)(f_\tau-P(g_2)_V f-(g_2)_U W)+(Pj/h)(V_t-g_2)]
       - P\Pi(jU)/\Pi J .
$$
The final constant is the exact differential of the projection once the true projected field $U$ is used. The Jacobian variation is
$$
 j_\tau=\beta\{J(2UW+2PKV f)+P(S-s_0)j\},\qquad j(0)=0 .
$$
The inverse above gives pointwise $\|W\|_{H^{s+1}}\le C(\|f_\tau\|_{H^s}+P\|f\|_{H^s}+P\|j\|_{H^{s+1}})$. The $2PKV f$ term integrated in $H^{s+1}$ costs at most $C P^2(1+\ell^{-1}) N_P(f)=O(\sqrt P)N_P(f)$. Grönwall gives
$$
 \|W\|_{L^2H^{s+1}}+\|j\|_{C H^{s+1}}\le C N_P(f).                     \tag{6}
$$
In particular the variation of the real top clock gains two full angular derivatives from $N_P(f)$.

The derivative of the scaled equation (3), up to its common overall sign, is $D+E_P$, where $\|E_P f\|_{L^2H^s}=o(1)N_P(f)$. Indeed $c^2K/(t d_0)-1=o(1)$ in $CH^s$ since $J(0)=1$, and its variation as a coefficient costs $C P^3\|j\|_{C H^s}\|V_{yy}\|_{C H^s}$ in the equation. The lower row comprises polynomials and smooth rational functions of $U,V,J,J_y$ multiplying bounded fixed radial factors, $V_t$, or $K V_y$. The undifferentiated variations cost $O(P^2)(\|W/P\|+\|f\|+\|j\|+\|j_y\|)$. The differentiated variations cost $O(P)\|f_\tau\|+O(P^3)\|\tau f_y\|$. Fixed solution factors including $V_t,V_{yy},J_y$ are uniformly bounded in $CH^s$ and $K'=O(1)$. These bounds prove the estimate via (5),(6); the same estimates also allow the variation of $c_y$ in its stated term. Equation (5) and Neumann inversion now give, for every top $b$ and zero root, a unique solution of the homogeneous linearized interior equation, with $N_P(f)\le C B_P(b)$. An arbitrary $L^2H^s$ volume right hand side has the corresponding bounded solution with zero at both ends.

## The actual top clock

Call the response to $b$ just constructed $f_b$, and define $T_P b=v_\phi(P,\Phi(P,y)) I j_b(1)$. R282 and the actual common flow give uniform $H^{s+2}$ bounds for this multiplier by $C_tH^5$. Equation (6) gives
$$
 \|T_P b\|_{H^{s+2}}\le C B_P(b).                                       \tag{7}
$$
Thus for each fixed $P$ it is compact on the full top space $H^{s+3/2}$. Suppose that $1-T_P$ has a kernel for arbitrarily small $P$. Normalize $B_P(b)=1$. Then (7) and $b=T_Pb$ give $b$ bounded in $H^{s+2}$ and, on a subsequence, $b\to b_0$ in $H^{s+1}$ with $\|b_0\|_{H^s}=1$. We have $N_P(f_b-\tau b)\to0$ by (5), because the error $E_P f_b=o(1)$ and $\|D(\tau b)\|_{L^2H^s}=O(\ell^2)$. Hence $(f_b)_\tau\to b_0$ in $L^2H^s$. In the equations following (5) the true coefficients converge uniformly to their root values, and all $Pj$ and $PKV f_b$ terms vanish in the indicated norms. Consequently $W\to w$ in $L^2H^s$, with $w$ independent of $\tau$, and $j(1)\to2\beta_0 U_0 w$ in $H^s$. The limiting equations retain their complete mean and read
$$
 w=I[(b_0-(g_2)_{U,0}w)/h_0],\qquad
 b_0=v_0' I(2\beta_0 U_0 w).
$$
They force $b_0=0$: the $L^2$ feedback is at most
$$
 \frac{7\,(2)(.211)(.651)}{16[1-(2)(.211)(.651)(1.851)/4]}<.14 ,
$$
using $h_0>1$ and $\|I\|_{2\to2}=1/4$. This contradiction excludes kernels for all sufficiently small $P$. The compact Fredholm alternative gives a bounded inverse of $1-T_P$ at each such fixed $P$. Solving first the inhomogeneous zero-endpoint interior equation and then this top equation proves invertibility of the entire linearization of (3),(4) with prescribed lower trace, including the independent constant angular mode.

Choose one such $P$. The analytic implicit function theorem for (2)–(4) now gives an analytic solution in a complex parameter neighbourhood of zero. For real small $z$ uniqueness in this enlarged Dirichlet problem identifies it with the actual translates: they converge to the untranslated solution in the model domain, by strong continuity of angular translations on each Sobolev space of the actual fields. Thus the genuine root trace $u_0=U(0)$ has analytic translates into $H^{s+1}$. On Fourier taking the bounded coefficient functionals and using the identity theorem, the translated Fourier coefficient is $e^{inz}\widehat u_0(n)$. Evaluating on both imaginary signs gives a positive exponential Fourier rate. This argument proves strip analyticity on the given physical solution without hypothesizing uniqueness of the positive shooting, analytic far controls, or an analytic initial odd datum.

## From the root to the same actual waist

The material angular clock at the root is analytic since $\Theta_\phi=v_0/m_0$ is nonzero analytic, so the full material curvatures $B,C$ are analytic there. Locally the Codazzi equations solved for their radial derivatives involve analytic intrinsic germ factors, the known quotient $A=(K+B^2)/C$ with $C\ne0$, and at most one angular derivative. The radial initial line is noncharacteristic for this Cauchy formulation, including at $K=0$. The ordinary Cauchy–Kowalevski theorem gives analytic data propagation on a short negative interval, with compactness of the circle and local uniqueness gluing the patches. Transforming back to the original real angle, its solution agrees with R347 by R345's same-root uniqueness. The normalized angular clocks at each fixed radius use the same marked reflection angle.

For completeness, analyticity persists through the whole remaining compact strictly negative interval even with merely piecewise smooth radial coefficients. Use R345's true diagonal transport $R_\pm=u\pm qv$. On this strict compact interval $q,q^{-1}$ and the rate $|q_t|/q$ are bounded piecewise integrably and $\|R_\pm\|_\infty$ is bounded. Every positive angular derivative of its speed is $-\beta\partial_y^{i-1}P_\perp(R_+R_-)$, up to the common radial time orientation. The optical mean has no positive derivative. The only reactions are radial multiples of linear or cubic terms. By differentiating the classical characteristic equations, all finite angular orders propagate: the coefficient at the highest order is bounded and all other terms use already controlled lower orders. Equivalently obtain this finite-order statement by differentiating the characteristic flow and its integral sources, inducting on the order on the compact strict interval.

Put $M_i=\max_\pm\|\partial_y^i R_\pm\|_\infty$ and $A_N(t,z)=\sum_{i=1}^N z^iM_i/i!$ for real $z>0$, with $M_0\le M$ throughout. While $A_N\le1$, the positive-order cubic and linear reactions cost $C(t)A_N$ by the ordinary exponential-generating-function product rule. All differentiated speed costs are bounded by $C(t)z(M+1)^2\partial_z A_N$: the generating sum of speed derivatives of orders $i\ge1$ is bounded by $2|\beta|z(M+A_N)^2$ from the primitive identity, while the other factor is the sum of field derivatives of orders $k+1$ up to $N$, weighted by $z^k/k!$. The undifferentiated real speed transports the highest derivative and costs zero in the characteristic maximum inequality. Choose $z'= -C(t)(M+1)^2 z$ with $C$ dominating this speed coefficient and the reaction coefficients, integrable across the entire strict interval. The upper derivative of $A_N(t,z(t))$ is then at most $C(t)A_N$. Shrinking the initial positive $z$ from the true analytic slice until $A_N(0,z)<\tfrac12\exp(-\int C)$ for all $N$, this bootstrap closes uniformly. At the waist $z>0$ and the sums remain bounded as $N\to\infty$, proving the claimed positive angular strip there. The corresponding physical reciprocal, angular diffeomorphism, and ordered frame integration give analytic material angular curvatures and waist curve on possibly smaller positive strips. No radial moment inverse, planarity equality, geometric entry tolerance or fixed-metric family follows from an unquantified positive strip alone.

## Exact scalar comparisons and next interface

The two numerical inequalities in the short-slab proof are rational comparisons using the already registered R347 constants. In exact reduced form their left sides are
$$
\frac{254255211}{2000000000}<\frac{16}{125},\qquad
\frac{240381750}{1745744789}<\frac7{50}.
$$
Both follow by integer cross multiplication. No numerical integration or truncated Fourier test is involved in this proof. The compact top-clock argument keeps the full constant mode and every nonconstant mode, and the analytic implicit function theorem identifies its solution with the actual translated field rather than selecting a new positive branch.

To use this in R349's true metric descent, a subsequent argument must still prove either an actual admissible control inverse with losses payable by the available angular analyticity, or a convergent descent with controlled radial metric and a nondegenerate $C^2$ limit. The positive strip furnished here alone supplies neither of those assertions.
