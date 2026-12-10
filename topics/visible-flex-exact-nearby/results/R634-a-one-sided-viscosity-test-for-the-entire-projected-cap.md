# An inequality on the fixed plane domain suffices, without boundary regularity of the trial

Assume all hypotheses of the [hemispherical period theorem](R634-the-angular-period-forces-the-full-trace-on-a-hemispherical-parallel.md). Use its notation, in particular $g_b=p\cdot X_b$ for the measured height, $P_b=-Jh_b$, and extend $R$ smoothly to all larger arguments with $0<m\le R'\le M<\infty$ and bounded $R''$. Put
$$
 F(x,P)=R'(t(x,P)),
$$
where $t$ is the larger admissible algebraic root with $t\ge |x|^2$ and $R(t)\ge |P|^2$. It exists for all $P$, and $F$ is locally Lipschitz, including at double roots, by the root estimates of the projected chart.

A necessary and sufficient condition for the full matching immersion is existence of a Lipschitz locally convex function $v$ on the closed star domain (local convexity is required in its interior) satisfying
$$
 \det D^2 v\ge F(x,\nabla v)\quad\text{in the viscosity sense},\qquad
 v|_{\partial G}=g_b,\qquad
 \limsup_{\delta\downarrow0}\frac{g_b(x)-v((1-\delta)x)}{\delta}
                 \le P_b(x)\cdot x \quad(x\in\partial G).
 \tag{1}
$$
Viscosity here means that every smooth upper test has the indicated lower determinant bound at contact. No sign condition for a lift of $v$, radius bound for its gradient, or quantitative smallness of its two-jet is required.

## Interior solution by a supremum

Necessity is immediate. For sufficiency take the supremum $U$ of all continuous locally convex viscosity subsolutions with boundary values $g_b$. We may replace each by its maximum with $v$. These maxima are subsolutions since an upper test touches an active function. Their interior slopes are uniformly bounded by the Lipschitz constant of $v$: at any point and in any unit direction use the first exit of the straight ray and compare the supporting line to the boundary value, using the lower bound by $v$ at the starting point. The domain has smooth boundary, hence the supremum extends continuously to the given values and is Lipschitz. It is locally convex and invariant under the threefold rotations by the invariance of the entire class.

The upper-test inequality passes to $U$ by a strict touching perturbation and maximization of approximating members minus the test in a compact ball. If a smooth lower test with positive semidefinite Hessian had determinant strictly above $F$, it could be lowered by a small positive quadratic about contact, then raised by a sufficiently small constant and maximized with $U$ in a small ball. This would give an admissible larger member. This proves the equation in the convex viscosity sense.

Here are details of interior regularity to make explicit the roles of convexity and dimension. Almost everywhere twice differentiability of convex functions gives $\det D^2 U\ge m$ almost everywhere by adding arbitrarily small positive quadratics to the second-order expansion. This lower bound holds for the Alexandrov measure since its absolutely continuous density is this determinant. The planar strict convexity theorem applies on each interior ball. Take the local convex conjugate on a smaller closed ball and a neighborhood of any interior supporting slope, so the maximizer is unique and interior. For a positive definite upper test to the conjugate, local Legendre duality gives a lower test to $U$ whose Hessian is the inverse; for a semidefinite upper test first add an arbitrarily small positive quadratic. Thus the conjugate has Alexandrov measure at least $1/M$ times area, and is strictly convex too. In particular $U$ is differentiable, since a segment of supporting slopes would give an affine segment of the conjugate. For compact subsets $E$ in a sufficiently small such chart, the conjugate measure of $\nabla U(E)$ equals $|E|$, hence $|\nabla U(E)|\le M|E|$. This bounds the Alexandrov density of $U$ above without assuming nonsingularity of that measure in advance. Lower and upper tests at twice differentiability points now give equality with $F$ almost everywhere.

Use the local $C^{1,\beta}$ estimate for strictly convex solutions with bounded positive density. Since $F$ is Lipschitz on the relevant compact sets, the density is Hölder and the interior $C^{2,\alpha}$ estimate gives a positive definite classical solution. The planar strict convexity assertion and the two regularity results used here are recalled in Guido De Philippis and Alessio Figalli, [*The Monge–Ampère equation and its link to optimal transportation*](https://arxiv.org/abs/1310.6167), 2014, Section 2.4, paragraph preceding Theorem 2.19 and Theorems 2.14 and 2.19. All applications are local on balls or compact sections. Convexity of the outer curve of $G$ is unnecessary.

## The sign condition at the offset curves

Parametrize the rim by positive Euclidean arclength $s$, writing $x=x(s)$, $e=x'$, $\nu=-Je$. Use $x_\delta=(1-\delta)x$, $P_\delta=\nabla U(x_\delta)$, and $P_\delta^0$ the gradient of the genuine collar height at $x_\delta$ in the angular chart, defined for all sufficiently small $\delta$. The boundary slope condition, $U\ge v$ and radial convexity imply
$$
 x\cdot P_\delta\le x\cdot P_b.
$$
Also $x\cdot P_\delta$ has a uniform positive lower bound since $\nabla U(0)=0$ and the Hessian is positive on a fixed smaller compact disk. Write
$$
 P_\delta^0-P_\delta=d_\delta\nu+r_\delta e.
$$
Then $|r_\delta|\le C\sqrt\delta$ and $d_\delta\ge-C\sqrt\delta$. Indeed $U(x_\delta)-g_b(x)=O(\delta)$ uniformly and $\partial_s^2 U(x_\delta)$ is bounded below by a fixed negative constant by the chain rule and convexity. Taking two one-sided difference quotients at steps $\sqrt\delta$ proves the tangential estimate. Use $x\cdot\nu>0$ uniformly to get the second bound.

Interpolate from $P_\delta^0$ to $P_\delta$ linearly in $\lambda\in[0,1]$ at each $x_\delta$. The positive lift $l$ is bounded below uniformly throughout these strips. Otherwise a converging sequence as $\delta\to0$ would give a point on the limiting inward gradient segment, with $x\cdot P$ bounded below positively, violating the strict lift calculation of the period theorem. That calculation works even for the extended $R$. On every sufficiently large interior disk bounded by an offset curve the squared pair thus has index zero at the edge, hence no interior zeros by the holomorphic factor argument. The solution is smooth inside and its angle integral is $2\pi$. The genuine collar has this same integral on the offset by closedness and homotopy.

## No derivative cost at the actual edge

Let $P^\lambda=(1-\lambda)P_\delta^0+\lambda P_\delta$. The period computation, with $\partial_\lambda P^\lambda=-d_\delta\nu-r_\delta e$, gives
$$
 d\alpha(\partial_\lambda,\partial_s)
  =d_\delta\frac{l}{\Delta}(\partial_s P^\lambda\cdot e)
       +O\big(\sqrt\delta(1+|\partial_s P_\delta|)\big).
 \tag{2}
$$
This follows from the same calculation with $dx_\delta/ds=(1-\delta)e$. The two-form is bilinear in the two tangent vectors to the graph in $(x,P)$ space, and all its coefficients are uniformly bounded on these strips. In particular no derivative of $r_\delta$ occurs in the error estimate. The factor $\partial_s P^\lambda\cdot e$ is positive and is at least $c(1-\lambda)$ by the positive definite Hessian of the true collar. Its integral in $s$ is uniformly bounded by integration by parts using the bound for $P^\lambda$.

Choose $\delta\downarrow0$ along a sequence with
$$
 \delta\int_{\partial G}\operatorname{tr}D^2 U(x_\delta)\,ds\longrightarrow0 .
$$
Such a sequence exists by integrating the Laplacian on interior disks using the uniform gradient bound, and by the uniformly positive area Jacobian in $(s,\delta)$. For a positive matrix $H$ one has $|He|^2\le\operatorname{tr}(H)\, e^TH e$. Cauchy–Schwarz and the previous tangential integral estimate therefore give $\sqrt\delta\int|\partial_s P_\delta|\,ds\to0$. The two periods are equal. Integrate (2) over the strip. The negative part of $d_\delta$ costs $O(\sqrt\delta)$, while $l/\Delta$ has a uniform positive lower bound. It follows that $\int|d_\delta|\,ds\to0$. The radial derivatives have a pointwise monotone limit by convexity. Hence that limit agrees with $x\cdot P_b$ almost everywhere, and the full gradients tend to $P_b$ almost everywhere along radial lines.

## Filling across the edge

Extend $U$ on the outside by the measured collar height. To allow an arbitrary extension of $R$ in (1), we establish continuity of the glued gradient before using the two-column norm test. Almost everywhere agreement alone would not justify that maximum argument.

The glued function is locally convex across the rim. Distributionally its first derivative is the piecewise gradient since values agree, and for its second derivative the boundary terms cancel by the bounded gradients and almost everywhere radial limits, integrating first on the offset domains. The interior Hessian has locally finite mass by the trace bound. On a small ball across the rim, every supporting slope at a rim point lies on the normal line through $P_b$, by tangential differentiation, and is uniformly bounded by local Lipschitz continuity. At points of agreement of both radial derivatives the only slope is $P_b$. The entire subgradient image of this rim arc thus has planar measure zero: it lies in the smooth gradient curve together with the Lipschitz image of a null set of parameters times a bounded interval. Hence there is no singular Alexandrov measure on the rim.

The glued function on this ball now has Alexandrov density bounded above and below by positive constants. The same strict convexity and $C^{1,\beta}$ estimates give **continuous** gradient across the rim, so the interior radius bound follows from the two-column norm test by ordinary maxima. In particular all choices of the extension give the same equation inside. Across the rim use the genuine collar extension for $R$ in the density. Its algebraic lift has $l>0$ there and the gradient is continuous, so the density is Hölder. The interior second derivative estimate and elliptic bootstrapping give smoothness through the seam. The period theorem applies and reconstructs the full isometric immersion.

In fact **every** trial in (1) must itself be the solution. This explains the difficulty of producing even a weak lower barrier. At a smooth upper test $q$ to the trial, the arithmetic-geometric mean inequality gives
$$
 \operatorname{cof}(D^2 U):D^2(q-U)
 \ge 2\sqrt{F(x,\nabla U)}\left(\sqrt{F(x,\nabla q)}
                           -\sqrt{F(x,\nabla U)}\right)
 \ge -C|\nabla(q-U)|.
$$
Here $D^2q\ge0$ by local convexity, and $\nabla q$ is bounded by the Lipschitz constant of the trial. Thus $v-U\le0$ satisfies a subsolution inequality with a smooth uniformly positive principal matrix and a bounded first-order cost. For completeness if it is negative on a ball and zero at a point tangent to the ball, compare it in the outer half annulus with
$$
 -\epsilon(e^{-A|x-x_0|^2}-e^{-A r^2}),
$$
where $x_0,r$ are the center and radius of the ball. For large $A$ this test has strictly negative cofactor contraction even after adding $C$ times its gradient norm. For small $\epsilon>0$ it dominates on both boundaries, hence throughout by the upper test at a hypothetical positive maximum of the difference. An interior first zero is impossible since the same function, nonnegative outside the ball, would be an upper test there. This gives strict negativity in the interior unless there is identity, by enlarging interior balls to first contact. An interior tangent ball at any outer boundary point then forces a strict radial derivative deficit for $v-U$ in the inward direction since $x\cdot\nu>0$, contradicting (1).

The same comparison shows that once one has obtained $U$, even a separate convex Lipschitz subsolution that just lies below $g_b$ on the rim and touches with the measured radial slope at one point must equal $U$. For domination one can use the same maximum argument for $v-U$ after subtracting its maximum if positive. In particular a collection of global quadratic lower barriers touching with the correct slopes point by point cannot establish this result unless they are one and the same exact quadratic solution. Existence for the intended physical seam remains to be proved.
