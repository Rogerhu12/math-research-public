# Two explicit flux errors and a quadratic bound on the interior moment

**Proved.** In the [marked harmonic area test](./R940-harmonic-coordinate-area-moments-test-the-complete-disk-including-its-conformal-scale.md) it is unnecessary to pay the full linear error of both coordinate solves when testing the moments. The adjoint already used for shape derivatives gives a corrected moment with a quadratic remainder. Here are fluxes for the actual physical support chart, including the polar endpoint and mirror patterns.

## General statement

Use the notation of the marked disk result. Let $Z$ be the exact harmonic coordinate pair, $Y$ an admissible approximation with exactly the prescribed boundary, $P$ a scalar $C^2$ function with Hessian operator norm at most $H$ on the convex hull of their ranges. Write $E$ for the physical Dirichlet form, $C$ for any Dirichlet Poincaré constant, $\mu$ for physical area. Let $B$ be any approximate vector adjoint with zero boundary, and suppose the following hold for all zero-trace $v$,
$$
 |E(Y,v)|\le r\sqrt{E(v)},\qquad
 |E(B,v)-\int \nabla P(Y)\cdot v\,d\mu|\le b\sqrt{E(v)} .
$$
Then for $I(Z)=\int P(Z)d\mu$,
$$
 |I(Z)-[I(Y)-E(B,Y)]|\le br+\tfrac12 H C^2r^2.       \tag{1}
$$
In particular, for the real part of $e^{i\theta} z^2$ one may use $H=2$ globally. Neither $Y$ nor $B$ needs to solve its discrete equations exactly, and one need not clip the coordinate pair for polynomial tests.

Indeed $e=Z-Y$ has zero boundary and $E(e)=-E(Y,e)\le r\sqrt{E(e)}$. The constant and linear terms of Taylor expansion integrate to $I(Y)+\int\nabla P(Y)\cdot e\,d\mu$. The second term differs from $E(B,e)=-E(B,Y)$ by at most $br$. The remaining integral is bounded by $H\|e\|_{L^2(\mu)}^2/2$. This proves (1). For a test and adjoint in one conforming Galerkin solve with exact integration, the scalar correction vanishes by Galerkin orthogonality, but its actual value should be retained when the numerical quadrature or spaces differ.

## Explicit comparison fluxes

Use coordinates $(u,a)$ with $0\le u<1$, waist at zero and pole at one. For
$$
 X=h n_a+h_a\tau_a+z(u)Z_{\rm vert},\qquad
 \rho=h+h_{aa}>0,\quad w=\sqrt{z_u^2+h_u^2}>0,\quad \nu=h_{ua}/\rho,
$$
put $L=\rho/w$ and $M=w/\rho$. The area density is $W=\rho w$ and
$$
 E(f)=\int L(f_u-\nu f_a)^2+M f_a^2\,du\,da .
$$
These formulas follow from $X_u=h_u n_a+h_{ua}\tau_a+z_u Z_{\rm vert}$ and $X_a=\rho\tau_a$. Thus the physical flux of a scalar $f$ and the dual norm density of any discrepancy $q$ are
$$
 \mathcal F(f)=(L(f_u-\nu f_a),\ M f_a-\nu L(f_u-\nu f_a)),\qquad
 |q|_*^2=\frac{(q^u)^2}{L}+\frac{(q^a+\nu q^u)^2}{M}.
$$
For a component of the adjoint load $g=\partial_j P(Y)$ use the elementary primitive
$$
 Q_g^u(u,a)=\int_u^1 W(v,a)g(v,a)\,dv,\qquad Q_g^a=0 .
$$
It has $-\operatorname{div}Q_g=Wg$. For scalar functions $U,V$ periodic in $a$ put $\operatorname{rot}U=(U_a,-U_u)$. Require finite dual energies and that $U,V$ be regular single-valued functions on the disk, for instance smooth up to the pole in Cartesian disk coordinates. Taking separate choices for the two components, one may set
$$
 r^2=\sum_j\int|\mathcal F(Y_j)-\operatorname{rot}U_j|_*^2\,du\,da,\qquad
 b^2=\sum_j\int|\mathcal F(B_j)-Q_{\partial_jP(Y)}-\operatorname{rot}V_j|_*^2\,du\,da .
$$
Integration by parts against zero-boundary tests and the dual Cauchy inequality give both hypotheses. The waist term vanishes because of the tests, so no data for $U,V$ at the waist are prescribed. At the pole, for bounded load and $W=O(1-u)$, $Q^u=O((1-u)^2)$ and angular derivatives of the regular functions are $O(1-u)$. The boundary integrals on shrinking coordinate circles therefore vanish for smooth tests, and the identities extend by energy completion. If $L$ is comparable to $1-u$ and $\nu$ is bounded, the flux of the load has integrable squared dual norm even at the pole. All integrals are over the whole circle. With both coordinate mirrors one can use a quadrant provided that the full test and flux functions have the indicated global regularity and parity. The rotated-gradient potential changes scalar parity across each reflection because rotation interchanges tangent and normal. The radial primitive retains the scalar load parity in its $u$ component.

For a numerical load $\tilde g$ with a certified $L^2(\mu)$ error, the residual bound for the true load increases by at most $C\|g-\tilde g\|_{L^2(\mu)}$ by the same Dirichlet inequality. This allows polynomial primitives for $W\tilde g$ with an explicit separate error. One can minimize the two dual discrepancies by ordinary least squares over scalar potentials independently of the coordinate solve.

Applied separately at two clocks, (1) subtracts two computable error intervals from the absolute difference of the corrected integrals. Compare the positive part of that result with the right hand side of the [common-metric inequality](./R940-harmonic-coordinate-area-moments-test-the-complete-disk-including-its-conformal-scale.md) using the exact energy upper bound $E(Z)\le E(Y)$. A strict violation rules out the specified tolerance for any interior registration preserving this material disk and its boundary clock. Quadrature values of these expressions alone are numerical evidence.
