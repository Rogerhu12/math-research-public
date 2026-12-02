# Actual sphere positions from a small common connection defect before metricity

Let $\Sigma$ be the material sphere, with a smooth positive contravariant symmetric tensor $G$, a smooth time-independent torsion-free connection $\nabla$ on $T\Sigma$, and a spatially smooth family of covariant symmetric two-tensors $b_t$. For the asserted continuity of the actual positions in $C^2$, assume, for instance, that $t\mapsto b_t$ is continuous in $C^3$ on the compact parameter interval, with $G$ and $\nabla$ fixed and smooth. Pointwise continuity of the coefficients in time would not give this spatial-norm conclusion. Put $g=G^{-1}$. The following construction produces positions with a uniform error against this single metric using first derivatives of $G$. It applies, in particular, to a trial inverse metric from the common-connection elliptic recovery. Give $T\Sigma\oplus\mathbb R$ the inner product $g+ds^2$. The following real linear connection may have nonzero metric derivative:
$$
\mathbb D^t_U(v,a)=(\nabla_Uv-aG\,b_t(U,\cdot),\,U(a)+b_t(U,v)).
$$
Its metric derivative has only the tangential block $\nabla g=-g(\nabla G)g$, since the two mixed terms cancel. Its solder form $\omega(U)=(U,0)$ is still exactly covariantly closed by symmetry and torsion-freeness. Write $c_t(U,V,\cdot)=(d^\nabla b_t)(U,V,\cdot)$. For two material coordinate directions $e_1,e_2$, the curvature blocks of $\mathbb D^t$ are
$$
\begin{pmatrix}
R^\nabla(e_1,e_2)-H G\epsilon &
-G c_t-(\nabla_1G)b_t(e_2,\cdot)+(\nabla_2G)b_t(e_1,\cdot)\\
c_t & 0
\end{pmatrix}.
$$
Here $\epsilon=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$, $H=\det(b_t(e_i,e_j))$, and a covector is a column in the top right and a row in the bottom left. Direct expansion gives the lower left from Codazzi. The upper right comes from the covariant derivative of $G b_t$; the scalar lower-right entry vanishes by symmetry of $b_t G b_t$. The formula also holds in a moving frame when the curvature commutator includes its bracket term. Thus the curvature uses only *first* derivatives of $G$, along with the already measured connection curvature and Codazzi defect.

Use the unit round material sphere as auxiliary domain. Trivialize this rank-three Euclidean bundle smoothly and isometrically: for any oriented background immersion $X_r$ with metric $g_r$ and normal $n_r$, use $\mathcal I(v,a)=dX_r(L_0v)+a n_r$, $L_0=(g_r^{-1}g)^{1/2}$. The solder becomes $\beta_0=\mathcal I\omega$, a pointwise isometry from $g$ into $\mathbb R^3$. Denote its least and greatest singular values relative to the round metric, taken over the surface, by $m>0$ and $M$. The connection becomes $d+A$ and $d\beta_0+A\wedge\beta_0=0$. Let $e$ bound $\|A(v)+A(v)^T\|_{\rm op}$ for every round unit vector $v$, and let $f$ bound the operator norm of the curvature on every oriented round orthonormal pair. The number $e$ is the norm of the metric derivative in the chosen orthonormal trivialization. These may be uniform bounds for the entire time interval. Define
$$
L=e^{\pi e},\qquad \delta=2\pi L^4 f,\qquad \eta=13\pi (M/m)L^5 f .
$$
If $\delta<1$, there is a smooth global matrix field sending the solder to a one-form whose exact Hodge part $dY_t$ satisfies, for every $g$-unit tangent vector $v$,
$$
(1-\delta)/L-\eta\ \le\ |dY_t(v)|\ \le\ L+\eta .
$$

To prove this assertion let $Q_N,Q_S$ solve $\partial_\theta Q=Q A_\theta$ in polar coordinates along radial rays from the two poles. Set $Q_N(N)=I$ and choose the south initial value by development from the north pole along longitude zero. Each development has path length at most $2\pi$. Along a unit speed path, $(QQ^T)'=Q(A+A^T)Q^T$. Integration gives $\|Q\|,\|Q^{-1}\|\le L$ for both gauges. For their angular defects $B_\phi=(\partial_\phi Q-Q A_\phi)Q^{-1}$, differentiation in $\theta$ gives $-\operatorname{Ad}_Q F_{\theta\phi}$. The defect has zero polar initial limit. Hence the northern and southern bounds are $L^2 f(1-\cos\theta)$ and $L^2 f(1+\cos\theta)$. The transition $T=Q_SQ_N^{-1}$ is independent of $\theta$ and equals the identity on longitude zero. At the equator $\|\partial_\phi T\|=\|B_\phi^S T-T B_\phi^N\|\le2L^4 f$. The shortest angular path gives $\|T-I\|\le\delta$.

Use a smooth latitude cutoff $\chi$ increasing from zero to one on $[\pi/3,2\pi/3]$ with $|\chi'|\le2$, constant outside. Define $P=(1-\chi)Q_N+\chi Q_S$ using each gauge only where smooth. Since $P=[I+\chi(T-I)]Q_N$ on the overlap, its singular values are between $(1-\delta)/L$ and $L$ there and also obey these bounds on the caps. The angular component of $dP-P A$ divided by $\sin\theta$ is bounded by $\sqrt3 L^3 f$ on its supports. Its meridian component is bounded by $2\delta L=4\pi L^5 f$. Their Euclidean combination is at most $13L^5 f$ on round unit vectors. Smoothness at the poles follows from radial parallel development in normal coordinates.

Finally $\beta=P\beta_0$ has $d\beta=(dP-P A)\wedge\beta_0$, so the round norm of its curl is at most $26 M L^5 f$. On the unit round sphere the exact Hodge part satisfies $\|dY_t-\beta\|_\infty\le(\pi/2)\|*d\beta\|_\infty$. Indeed the coexact part is obtained by applying the rotated Green gradient to the mean-zero curl, there are no harmonic one-forms, and the integral of the norm of that kernel is $\pi/2$. The kernel has pointwise magnitude $\cot(\theta/2)/(4\pi)$ and integration against $2\pi\sin\theta\,d\theta$ gives the constant directly. A $g$-unit tangent vector has round length at most $1/m$, proving the bounds. The $C^3$ continuity of the coefficients gives $C^2$ continuity of the normalized radial development on the closed cap charts by parameter dependence for linear ODEs and their spatial derivatives. The resulting one-form varies continuously in $C^2$, hence in $C^{1,\alpha}$ for fixed $0<\alpha<1$. The scalar round Hodge solve on mean-zero functions is bounded from the divergence of such one-forms in $C^{0,\alpha}$ to $C^{2,\alpha}$. Thus the normalized actual positions vary continuously in $C^2$.

If the lower endpoint of the bound is positive, the maps are immersions, and the relative Gram error against the single $g$ is bounded by
$$
b=\max\{(L+\eta)^2-1,\ 1-((1-\delta)/L-\eta)^2\}.
$$
When $b<1$ the relative Gram error measured against the *actual* initial position $Y_0$ is at most $2b/(1-b)$ by comparison of the two quadratic forms with $g$. The initial diameter comes from $Y_0$. Existence of an embedded path with the required motion and reach still needs separate estimates. This argument can be used with genuine uniform spatial and temporal residual bounds. Nodal readings alone do not supply those bounds.

Related exact recovery and the orthogonal curvature gauge are in [the common-connection metric theorem](R935-all-time-elimination-of-the-common-torsion-free-connection-and-recovery-of-its-positive-metric.md) and [the two-polar rotation gauge](R935-two-polar-rotation-gauges-and-a-whole-sphere-Gram-bound-from-the-curvature-defect.md).
