# The weak Gauss force has small signed primitives on every physical meridian

For every material angle and every interval $I$ of clock length at most $5.76$ in the R607 certified material span,
$$
 \left|\int_I N_A(t,\theta)\,dt\right|<4.2\,10^{-9},\qquad
 \left|\int_I\partial_\theta N_A(t,\theta)\,dt\right|<6.8\,10^{-6}.
$$
Here $N_A=w^2F_A/W_A^{3/2}$ is the true unprojected physical density. The estimates are for signed integrals, with arbitrary endpoints and every frequency. The [full physical weak bound](R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md) is $\delta<1.220\,10^{-15}$ for the dual of physical $H^1(dt\,d\theta/(2\pi))$, and the [analytic strip](../notes/2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md) gives $|N_A|<M=.79$ for $|\Im(3\theta)|\le s=.015$. The exterior polar force is zero.

At $\theta_0$ take $D_J=1+2\sum_{j=1}^J\cos(3j\theta_0)\cos(3j\theta)$, or its derivative in $\theta_0$ for $m=1$. The squared angular norms of these kernels are at most $C_0=2J+1$ and $C_1=3J(J+1)(2J+1)$; their squared angular-derivative norms are at most $C_1$ and $C_2=(162/30)J(J+1)(2J+1)(3J^2+3J-1)$. On $I$ use the smaller of one and the two linear ramps of width $h$ increasing from each endpoint, extended by zero outside. This cutoff has squared derivative integral at most $2/h$ and missing mass at most $h$, also if the two ramps meet before reaching one. Apply weak duality to its product with the actual kernel for the even threefold field. The endpoint omission may be estimated on the full field before angular truncation; its true derivative is bounded by $200M$ by Cauchy. The Fourier tail on the cutoff is bounded by the strip moments. For $L=|I|\le5.76$ this gives
$$
 E_m=\delta\sqrt{C_m(2/h+L)+LC_{m+1}}+
 hM(200)^m+2ML\sum_{j>J}(3j)^m e^{-sj}.
$$
Use $J=2005$, $h=1.6\,10^{-9}$ for $m=0$ and $10^{-8}$ for $m=1$. With $q=e^{-s}$ and $n=J+1$ the sums are $q^n/(1-q)$ and $3q^n[n/(1-q)+q/(1-q)^2]$. Direct rational upper rounding uses $q<9851120/10^7$ by the alternating exponential Taylor bound through order four. The three contributions are below $2.82\,10^{-9},1.265\,10^{-9},5.24\,10^{-11}$ for $m=0$ and $4.85\,10^{-6},1.581\,10^{-6},3.26\,10^{-7}$ for $m=1$.

For a radial scalar or matrix multiplier $B(t,\theta_0)$ the same kernel test multiplied by $B$ at this fixed angle gives
$$
 \left\|\int_I B(t,\theta_0)\partial_\theta^m N_A(t,\theta_0)\,dt\right\|
 \le E_m\|B\|_\infty+\delta\sqrt{C_m}\|\partial_t B\|_{L^2(I)} .
$$
The product rule in the $H^1$ norm yields the last term by the triangle inequality. The tail and boundary estimates still use only the multiplier supremum; fixed unit dual projections give the matrix operator version. At this cutoff the last prefactors are below $7.8\,10^{-14},2.70\,10^{-10}$. Alternatively the primitive bound times $\|B(t_1)\|+\mathrm{Var}(B)$ follows from integration by parts. No angular derivatives of $B$ enter either weighted test.

## The positive reference graph and the exact Cartan sources

Let $\rho=\sqrt{2v_A-|\nabla v_A|^2}=\sqrt{W_A}$ and $h_A=(g-\nabla^2v_A)/\rho$ in the original inward convention. Write $S,P,Q$ for $w$ times its radial, mixed and angular entries and $z_i=dv_A(e_i)$. Differentiating $\rho^2$ gives $d\rho=h_A(\nabla v_A,\cdot)$. Commutation of third derivatives and the two-dimensional cofactor identity then give
$$
 (\nabla_i h_A)_{jk}-(\nabla_j h_A)_{ik}
 =(K-\det h_A)(z_i g_{jk}-z_jg_{ik})/\rho.
$$
Indeed the metric curvature commutator supplies the $K$ multiple, and substituting the preceding formula for $d\rho$ supplies its negative determinant multiple. Set $k=w^2K$. With $F_A=\det(g-\nabla^2v_A)-K W_A$ in orthonormal entries, $w^2(\det h_A-K)=\rho N_A$. Thus $Q_t-P_\theta-uS=-z_1 N_A$ and $P_t-S_\theta+uP=z_2 N_A$, using the same frame convention throughout. A simultaneous opposite scalar-force convention reverses both source signs.

On a positive portion with $Q>0$ replace its radial entry by $\widehat S=(k+P^2)/Q=S-\rho N_A/Q$. This is an actual positive symmetric tensor with the exact prescribed determinant. The two remaining scaled Codazzi defects are
$$
 Q_t-P_\theta-u\widehat S=(u\rho/Q-z_1)N_A,\qquad
 P_t-\widehat S_\theta+uP=(z_2+(\rho/Q)_\theta)N_A+
                              (\rho/Q)\partial_\theta N_A .
$$
The [positive physical form weights](../notes/2026-12-08-e68bc6c3-R607-positive-form-weights.md) supply positive ranges. Radial orthogonal transport with these coefficients has its angular-connection error given by variation of constants with the displayed sources. The multiplier estimates permit signed pricing including the orthogonal propagator. Actual multiplier norms, positivity of the raw spherical Jacobian and any correction on the true collars still have to be checked to deduce a further whole-wing comparison.
