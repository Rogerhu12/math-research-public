# R415. Differentiation of the true parabolic-rim circular moments at fixed full mixed data

Fix the actual positive disk and the complete physical mixed primitive $Q=Q_*$ of [R407](R407-complete-frozen-negative-mixed-curvature-attained-by-a-genuine-positive-cap.md). Use the inward orthonormal frame. Let $a_p(y)=a_0(y)+\sum_{i=1}^m p_i f_i(y)$, with smooth radial profiles supported in a fixed compact subset of $0<y<L$. For sufficiently small $p$, keep the entire boundary primitive equal to $Q$ in the material angle. For every smooth periodic test $\phi$, the genuine limiting-rim moment
$$
                      p\longmapsto \langle C_p(0,\cdot)\phi\rangle
                                                               \tag{1}
$$
is continuously differentiable. This holds simultaneously for any finite list of tests, including the nonconstant even cosine rows. The result also holds locally in any smooth finite-dimensional family of such interior changes to a disk in the common mixed chart described below. In particular, the differentiability is at the true parabolic rim. The available profile directions may be supported in any prescribed punctured polar neighborhood.

Here the compact subset, the finite family and a base metric are fixed when taking a derivative. Neither a lower bound on singular values nor surjectivity at the limiting rim is asserted. The positive-cut inverse theorem of R410 addresses a different domain.

## Common collars, primitives and uniform estimates

The true disk has a simple positive-side root $K(y)\asymp y$, a regular spherical pole, and a uniformly positive circular curvature in a collar. [R399](R399-finite-amplitude-full-physical-mixed-curvature-chart-on-the-R395-disks.md) constructs the genuine caps. Its inner barriers and the root geometry persist for small parameter changes. The original R399 core comparison functions and their strictly separated inner interface values persist by ordinary continuous dependence of the rotational comparison on a compact strict subannulus. The functions of $a,a',K,K',K''$ entering the global cofactor estimate keep strict margins on the fixed compact support. Both ends are unchanged. For the chart-existence argument one may keep the original collar and recheck its inequalities by uniform continuity on the part of its closure meeting the compact support: all signed strict tests of R399 persist under small smooth perturbations, while any limiting-root leading term is unchanged. The closed rotational pole remains regular because the new $a$ is specified directly and equals the old $a$ near the pole. These facts give actual mixed disks with uniform shape and collar barriers. Equivalently the theorem applies whenever these common-chart bounds have already been verified. The same reasoning applies near every member of the certified [positive moment family](../notes/2026-12-05-a95a6ced-positive-moment-endpoint/proof.md) with its own strict bounds, including $H=7.34$. The parameters in (1) change the metric only on the stated interior compact set, even when the base point belongs to the separate moment family.

Fix $1/2<\gamma<2/3$. [R413](R413-classical-root-curvature-and-strong-continuity-of-the-complete-mixed-chart.md) gives uniform $C^\gamma$ bounds on all three physical second form entries in a small closed collar, $C\ge c>0$ there, and smooth local compactness in the positive interior. In regular pole coordinates this compactness includes the pole. Normalize every primitive by $q_p(0,\theta)=Q(\theta)$. The primitives converge uniformly when $p\to p_0$: every subsequence has a convergent subsequence by $dq=(aA,a^2B)$, the common bounds and interior compactness, and R399 uniqueness identifies its limit. The interior convergences of the coefficients and tensors are smooth. The $C^\gamma$ estimates and uniqueness give convergence of all three entries at the boundary in any weaker Hölder norm. All these compactness statements concern the existing disks.

Take two such metrics. On their common root collar their tensors $S_i=II_i$ have the same determinant $K$ and satisfy the same Codazzi equations. Write $S=(S_1+S_2)/2$ with entries $(A,B,C)$, $w=q_1-q_2$, and $b=a_y/a$. R414 gives
$$
 Y=w_y,\quad T=w_\theta/a,\quad F=(CY-2BT)/A=-a\,\delta C,\quad
 P=(CY^2-2BYT)/A+T^2,\qquad
       F_y+\partial_\theta(w_\theta/a^2)+bY=0.                 \tag{2}
$$
In particular $\det S\ge K$. Let $\eta(y)$ equal one on a collar and vanish outside a slightly larger common collar. Test (2) by $\eta^2 w$. At a lower limit $\epsilon>0$ the boundary term tends to zero: for the actual pair, $F$ is bounded and $w(0)=0$. Integrate the lower-order term at fixed material angle, where $b w w_y=(b/2)(w^2)_y$. On the support of $\eta'$ use $|F|\le C\sqrt{P/\det S}$ and strict positivity of $K$. Completing the square gives, uniformly in the pair,
$$
                  \int \eta^2 P\le C_1\|w\|_\infty^2.           \tag{3}
$$
Here and below a constant denoted by $C_i$ is independent of the parameter difference. One can first integrate between $\epsilon$ and the fixed outer edge and let $\epsilon$ decrease; the integrand $P$ is nonnegative.

For clarity, use the fixed-period mass coordinate of R413 for this *averaged* tensor. Set $\alpha=\int_0^\theta aC\,d\theta$, $G=\int_0^\theta aA\,d\theta$, and follow $\alpha_y=bG$ at label $\beta$, with $\alpha(0,\beta)=\beta$. The identity $(aC)_y=B_\theta+a_y A$ and the reflection $B(y,0)=0$ give
$$
 \theta_y|_\beta=-B/(aC),\qquad \theta_\beta=J/(aC),\qquad
                 J_y=b(A/C)J,\qquad J(0)=1.
$$
Only Codazzi and the uniform positive $C$ enter this construction. Its period $\int_0^\pi a_* C(0,\theta)\,d\theta$ and both bi-Lipschitz constants are uniformly controlled. Write $z(y,\beta)=w(y,\theta(y,\beta))$. Completing the square in (2) gives exactly
$$
 P\,d\theta=\left(h z_y^2+k z_\beta^2\right)d\beta,\qquad
 h=J/(aA),\quad k=\det S/(aAJ).                                  \tag{4}
$$
In particular $h$ has a positive uniform lower bound. Since $z(0)=0$, (3), (4) imply
$$
 \|w(y,\cdot)\|_{L^2(d\theta)}\le C_2\sqrt y\,\|w\|_\infty .      \tag{5}
$$
Constants may absorb the normalization of angular measure. These estimates also hold for each scalar multiple of the pair difference. On fixed bands $0<\epsilon<y<Y$, energy lower semicontinuity can be applied in the original material coordinates. Equivalently, the mass flows converge there and their periods can be linearly rescaled to a common circle.

## A homogeneous uniqueness statement with zero energy trace

Take the linear equation (2) with $S$ the *base* tensor, hence $\det S=K$, and with $F$ defined by its linear expression in $w$. Suppose $w$ is bounded and smooth on the positive interior, including the regular pole, has finite energy (4) on the collar, and has zero root trace in $L^2(d\theta)$. We prove $w=0$. This also applies to differences of limits obtained from (3)–(5).

In the base mass coordinate put $B_0(\beta)=Q'(\theta(0,\beta))/a_*^2$ and $D_y(\beta)=y+B_0(\beta)^2$. This $B_0$ is Lipschitz. The $C^\gamma$ bound, the mass-line displacement $O(y)$, and $2\gamma>1$ give $|B(y,\beta)-B_0(\beta)|\le C_3 y^\gamma=o(\sqrt y)$. Thus
$$
 A=(K+B^2)/C\asymp D_y,\qquad h\asymp1/D_y,\qquad k\asymp y/D_y.
                                                                    \tag{6}
$$
All comparisons include the zeros of $B_0$. The exact transformed principal weak expression for a test $\psi$ is
$$
 \int [h z_y\psi_y-r z_\beta\psi_y+r z_y\psi_\beta+
                         k z_\beta\psi_\beta]\,dy\,d\beta,
 \qquad r=B/(aA)=BC/[a(K+B^2)].                                  \tag{7}
$$
For example, before transformation it is $\int(F\,\partial_y\psi+w_\theta\partial_\theta\psi/a^2)\,dy\,d\theta$ at fixed material angle. In (7) the symmetric energy is (4). The equation equates (7) to $\int b w_y\psi\,dy\,d\theta$ in the original material coordinate.

Fix a small positive collar end $Y$. For $k_0\ge\max(0,\sup_{y=Y}w)$ take $t=(z-k_0)_+$. Its value is zero at $Y$. It has finite energy and zero trace at $0$. Indeed $h\ge c>0$ gives an $L^2$ trace in $\beta$ by the ordinary one-dimensional integral; the assumed trace and uniform angular Jacobian identify it as zero. Along almost every label the fundamental theorem and Cauchy–Schwarz give
$$
  |t(y,\beta)|^2\le yD_y(\beta) E_y(\beta),\qquad
          E_y(\beta)=\int_0^y |t_s(s,\beta)|^2/D_s(\beta)\,ds.    \tag{8}
$$
Choose a smooth $0\le\chi_\delta\le1$, zero up to $\delta$, one above $2\delta$, $|\chi_\delta'|\le C_4/\delta$. On each strict annulus the truncated test $\chi_\delta t$ is admissible by ordinary Sobolev approximation. Put $I_\delta=(\delta,2\delta)$. From (8),
$$
 \int_{I_\delta}\int {t^2\over\delta^2D_y}\,d\beta\,dy
           \le C_5\int E_{2\delta}(\beta)\,d\beta=o(1).           \tag{9}
$$
This pays the cutoff term $\int \chi'_\delta h t_y t$ by Cauchy–Schwarz and (6).

For the remaining skew cutoff term mollify $r(y,\cdot)$ periodically in $\beta$ on scale $y$, obtaining $r_m$. At $|\beta-\beta'|\le y$, $D_y(\beta')\asymp D_y(\beta)$ by Lipschitz continuity of $B_0$. The $C^\gamma$ modulus of $B,C$ and $\left|\partial_B[B/(K+B^2)]\right|\le1/(K+B^2)$ give
$$
 |r-r_m|\le C_6 y^\gamma/D_y,\qquad
 |(r_m)_\beta|\le C_6y^{\gamma-1}/D_y .                         \tag{10}
$$
For the difference quotient in (10), every intermediate $B$ also has $K+B^2\asymp D_y$: the two values differ by $O(y^\gamma)$, and values of order $\sqrt y$ are already covered by $K\asymp y$. Differentiation of the mollifier uses its zero derivative integral. With $r_m$ use $tt_\beta=(t^2)_\beta/2$ and integrate around the period. By (8) its contribution has magnitude at most $C_7\delta^\gamma\int E_{2\delta}$. For the remaining coefficient, the magnitude is bounded by
$$
 C_8\delta^{\gamma-1/2}
 \left(\int_{I_\delta}\int {y|t_\beta|^2\over D_y}\right)^{1/2}
 \left(\int_{I_\delta}\int {t^2\over\delta^2D_y}\right)^{1/2}=o(1).
                                                                    \tag{11}
$$
No radial derivative of the mollifier is taken. On the positivity set of $t$, the derivatives of $z$ and $t$ agree. Thus (9)–(11) pay all boundary fluxes from (7). In the drift integrate $b\chi_\delta w_y t$ by parts at **fixed $\theta$**. The term with $\chi_\delta'$ again tends to zero by (8) and bounded angular Jacobians. There are no contributions at $Y$ since $t(Y)=0$. Taking $\delta\downarrow0$ gives
$$
       \int(h t_y^2+k t_\beta^2)
         =-\tfrac12\int b' t^2\,dy\,d\theta
         \le C_9Y^2\int(h t_y^2+k t_\beta^2).
$$
Here $b'$ is bounded near the root and $t$ has zero trace at $0$, so the last bound follows by integrating its vertical derivative in the mass coordinate, using $h\ge c$ and $\theta_\beta$ bounded. Choose $C_9Y^2<1$. We get $w\le\max(0,\sup_{y=Y}w)$ on that *whole* collar. Applying the calculation to $-w$ gives the lower comparison. Any nonzero global supremum of $|w|$ is now attained in the compact positive inner disk. R399's strong maximum principle, in its regular coordinates also at the pole, makes $w$ constant; its zero trace gives the asserted uniqueness.

## Metric differences and the derivative at the actual rim

Write $\mathcal G(a,q)=\partial_y[(a^2K+q_\theta^2/a^2)/q_y]-q_{\theta\theta}/a^2-bq_y$. The genuine equation is $\mathcal G(a,q)=0$. We use this expression on a compact annulus containing the support of the metric variation, separated from the pole and the root. Here $q_y=aA$ is bounded away from zero by positivity, the shape bound and the lower bound for $K$. For two nearby disks take the difference first in $q$ with the metric held fixed and then in $a$ with the primitive held fixed. The first difference has a linear uniformly elliptic principal operator on the connecting gradient segment: the quadratic form for the derivative, up to its sign, is (2) for the induced positive matrix $A=q_y/a,\ B=q_\theta/a^2,\ C=(K+B^2)/A$ at that gradient. The segment stays in a compact interior positive range. Coefficients and all their interior derivatives are bounded and converge, since the actual primitives do so there. The other difference is $O(|p-p'|)$ on the compact annulus in each fixed smooth norm; this follows directly from the displayed expression and $K=-a''/a$. Outside that annulus the difference equation is homogeneous. On a common polar neighborhood we use R399's regular nondivergence form (5). Its smooth positive principal tensors have uniform ellipticity, and the bounded drift extends continuously by zero at the pole, uniformly for these symmetric disks. Standard interior estimates there give compactness of the normalized primitive and the strong maximum principle. For instance the smooth principal part and uniformly bounded drift give local $W^{2,s}$ bounds for any fixed finite $s>2$ for bounded solutions by the interior elliptic estimate and absorption of the first derivative; compactness in $C^1$ on smaller disks follows. Higher interior estimates are only needed on strict annuli away from the pole.

First, uniformly in a neighborhood of the base parameter,
$$
               \|q_p-q_{p'}\|_\infty\le C_{10}|p-p'|.             \tag{12}
$$
Otherwise take a sequence of pairs approaching a common base with unbounded ratio, normalizing each difference to sup norm one. On the two common exterior components the equations are homogeneous, with zero boundary value at the root. By the ordinary maximum principle on strict subannuli and continuity to the root, and by the regular maximum principle on the inner polar disk, the global maximum of the absolute value is attained in a fixed compact positive annulus containing the profile supports. The normalized inhomogeneity tends to zero. Interior compactness gives a bounded homogeneous Jacobi solution attaining an absolute value of one in that annulus. Its root trace is zero by (5), passed first on each fixed circle and then as $y\downarrow0$. The strong maximum principle on the positive interior forces a constant, which contradicts that trace. This yields a uniform (12), with no derivative estimate at the root used to prove it.

Now take $p_n,p'_n\to p$, $t_n=|p_n-p'_n|>0$, and $(p_n-p'_n)/t_n\to v$. By (12) the quotients of the primitives are bounded. On interior compact sets they have convergent subsequences by the preceding elliptic argument. The limiting equation is the fixed linearization of $\mathcal G$ in $q$, with source $-D_a\mathcal G[\dot a]$ on the support annulus, where $\dot a=\sum v_i f_i$, and with the regular polar equation. Estimates (3) and (5) pass to give the base energy and zero $L^2$ trace. For the energy, first pass on each $\epsilon\le y\le Y$ using smooth convergence there and the material quadratic form (2), and then exhaust the collar; (4) for the base tensor identifies the resulting energy. The preceding homogeneous uniqueness proves that every subsequential limit is the same function $w_v$. The solution depends linearly on $v$: linear combinations solve the linear equation with the corresponding source, belong to the same bounded energy class, and uniqueness identifies them with the limits for that direction (using homogeneity to extend from unit directions). This characterization needs no boundary inverse at $y=0$.

Finally choose a fixed $y_1>0$ inside the common collar. R414's exact identity $\partial_y(a\,\delta C-b w)=(w_{\theta\theta}+W w)/a^2$, $W=a_y^2+a^2K$, holds on the entire collar, with $w(0)=0$. Thus
$$
 a_*\langle\delta C(0)\phi\rangle
 =\langle(a(y_1)\delta C(y_1)-b(y_1)w(y_1))\phi\rangle
       -\int_0^{y_1}{\langle w(\phi''+W\phi)\rangle\over a^2}\,dy .
                                                                    \tag{13}
$$
At $y_1$ the limit of $\delta C/t_n$ is determined by the interior gradient of $w_v$ via (2). The integral after division by $t_n$ converges by (12), interior convergence and dominated convergence. The resulting limit in (13) is linear in $v$. This holds also for two moving endpoints converging to the same $p$. It gives the finite-dimensional Fréchet derivative, by subsequence compactness of the unit sphere. It gives continuity of that derivative as well: for $p_n\to p$ and unit $v_n\to v$, choose a nonzero increment $s_n\to0$ so that the difference quotient at $p_n$ in direction $v_n$ differs from its already proved derivative there by at most $1/n$. The two-moving-endpoints conclusion gives its limit $D\langle C_p(0)\phi\rangle[v]$. Applying this to a basis proves the claimed $C^1$ result. The same argument works with any fixed continuous test whose distributional second derivative is a finite measure, using (12) in (13) and fixed-circle uniform convergence. In particular no differentiation of the pointwise root second form has been presumed. Establishing that these genuine derivatives span particular observables, or solving the whole circular matching equation, requires additional work.
