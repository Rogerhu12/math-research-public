# Clamped harmonic moments of a closed moving annulus

A prescribed position and transverse tangent on each of the two open hard collars give a necessary bending budget on the entire intervening annulus. This applies to the original R937 fixed material after any admissible registration fixing those collars. It also yields global spatial trial directions from both ports, even when the budget does not exclude the material.

## 1. Boundary observations and rolling radius

Let $g$ be the fixed annulus metric. Suppose that a $C^2$ immersion $X$ has induced metric $h$ with $(1-\eta)g\preceq h\preceq(1+\eta)g$, $0\le\eta<1$. Take the cuts inside the two prescribed open collars, where $h=g$ and the actual world six-jets are known. Let $r>0$ be any required lower rolling radius, so $|k_i|\le1/r$ on the moving region. Put $A=\int dA_g$ and $\Gamma=\int K_h\,dA_h$. Gauss–Bonnet on the annulus gives $\Gamma=-\int_{\partial A}k_{\rm geo}\,ds$. Its boundary integral is fixed by the two prescribed open collars, with the induced boundary orientations. The classical identity extends to $C^2$ regular parametrizations by approximation in $C^2$ on the compact domain with boundary. The normal, Gaussian curvature density and the boundary geodesic-curvature integrals converge under that approximation.

For a vector field $\Psi$ valued in the ambient $\mathbb R^3$ with three scalar $g$-harmonic components, define
$$
 {\cal B}(\Psi)=\int_{\partial A}
 [\,\Psi\cdot dX(\nu_g)-X\cdot d\Psi(\nu_g)\,]\,ds_g .
$$
Here $\nu_g$ is the outward *material conormal*, so the signed transverse tangents are used on both ends. This observation uses no unknown mixed or interior derivatives. For smooth harmonic tests Green's formula and the equality of both metrics in the collars give
$$
 {\cal B}(\Psi)=\int_A\Psi\cdot\Delta_h X\,dA_h+
 \int_A(dX:d\Psi)_h\,dA_h-\int_A(dX:d\Psi)_g\,dA_g .
$$
Weak harmonic tests with the same boundary flux identity give the same result by approximation. In a $g$-orthonormal frame the two eigenvalues of the energy coefficient $\sqrt{\det h}\,h^{-1}$ are reciprocal, in $[\kappa^{-1},\kappa]$, where $\kappa=\sqrt{(1+\eta)/(1-\eta)}$. Also $|dX|_{g,\mathrm{HS}}\le\sqrt{2(1+\eta)}$. The total curvature bound follows from
$$
 |\Delta_h X|^2=(k_1+k_2)^2=k_1^2+k_2^2+2K_h.
$$
Consequently $C_\eta=2(1+\eta)A/r^2+2\Gamma$ must be nonnegative, and every such vector-valued test satisfies
$$
 |{\cal B}(\Psi)|\le
 \sqrt{(1+\eta)C_\eta}\,\|\Psi\|_{L^2(g)}
 +(\kappa-1)\sqrt{2(1+\eta)}\,\|\nabla_g\Psi\|_{L^1(g)}. \tag{1}
$$
This near-isometry estimate uses the true induced curvature of $X$ and its known total. It requires no derivative bound on $h-g$. For an exact isometry there is also the pointwise improvement $|k_1+k_2|\le r^{-1}+rK_g$. Indeed $(r^{-1}\pm k_1)(r^{-1}\pm k_2)\ge0$ gives both signs. Thus one may substitute $\int_A(r^{-1}+rK_g)^2\,dA_g$ for $C_0$ when this gives a smaller verified upper bound.

For real linearly independent scalar harmonic tests $\psi_j$ put $Q_{ij}=\int\psi_i\psi_j\,dA_g$ and $b_{j\alpha}={\cal B}(\psi_j e_\alpha)$. At $\eta=0$, Bessel's inequality applied to all three actual Cartesian components yields
$$
 \sum_{\alpha=1}^3 b_\alpha^\mathsf T Q^{-1}b_\alpha\le
 \int_A|\Delta_g X|^2\,dA_g\le C_0. \tag{2}
$$
Equivalently the lower quantity is the squared norm of the least $L^2(g)$ vector forcing realizing the selected observations. At positive $\eta$, insert the resulting test $\Psi=\sum_{j,\alpha}(Q^{-1}b_\alpha)_j\psi_j e_\alpha$ into (1). Tests chosen numerically can be enclosed afresh at the original fixed metric. A coarse or satisfied inequality supplies no existence conclusion.

## 2. Two signed boundary conditions for every Fourier mode

Write the original rotational material as $m^2dt^2+D^2(d\phi+c\,dt)^2$ on the span between the certified cuts. In $u=\int m/D\,dt$, $\alpha=\phi+\int c\,dt$, $0\le u\le L$, it is $D(u)^2(du^2+d\alpha^2)$. The input at each end is its full registered curve $X$ and $X_u=(D/m)(X_t-cX_\phi)$ evaluated at $\phi=\alpha-\int c\,dt$. Integrating by parts has endpoint signs $+$ at $L$ and $-$ at $0$.

For one complex Fourier coefficient of order $n\ge0$, let $\varphi_0,\varphi_1$ solve $\varphi''-n^2\varphi=0$ with endpoint values $(1,0),(0,1)$, and let $H=\varphi_0X_0+\varphi_1X_L$. The two moments of any acceleration $f=D^{-2}(X''-n^2X)$ are, component by component,
$$
 \int_0^L \varphi_i f D^2\,du=b_i,\qquad
 b_0=H'(0)-X'_0,\quad b_1=X'_L-H'(L).
$$
The unique least-norm forcing is $f=\varphi_0c_0+\varphi_1c_1$, with $c=Q_n^{-1}b$ and $(Q_n)_{ij}=\int_0^L\varphi_i\varphi_jD^2du$. This positive matrix is shared by the three spatial components. Adding to $H$ the zero-Dirichlet solution of $Y''-n^2Y=D^2 f$ gives both true transverse traces: its endpoint derivatives are $-\int\varphi_0D^2f$ and $+\int\varphi_1D^2f$. The minimum squared bending energy in this mode is $b^*Q_n^{-1}b$. Sum with weight $2\pi$ for $n=0$ and $4\pi$ for $n>0$ using the normalized Fourier transform. Any finite partial sum gives the bound in (2).

For an actual solver the low-frequency part of this clamped extension can supply a displacement relative to the corresponding frequencies of the current registered shape. Pull that difference back through the actual angular and radial registration, then project it into spatial columns supported away from both prescribed open collars. This final projection preserves every prescribed boundary two-jet. Its image need not minimize the auxiliary energy. Any proposed finite change still requires evaluation of all three Gram entries, both directions of the rolling-ball condition, the held displacement, and the registered endpoint conditions on the actual closed shape. No numerical lower bound or completed bridge is asserted here.
