# Screened boundary energy for an entire disk with prescribed rim clock

**Theorem (proved).** Let a continuous positive disk metric $G$ admit a boundary-clock-preserving registration and a rotational metric $h$ with $(1-\epsilon)h\preceq G\preceq(1+\epsilon)h$, $0\le\epsilon<1$. Define the screened quadratic form
$$
 E_{\mu,G}(f)=\inf_{v|_{\partial}=f}\int_M(|dv|_G^2+\mu v^2)\,dA_G,\qquad \mu\ge0.
$$
For $T_\phi f(u)=f(u+\phi)$ and positive denominator, $R=E_{\mu,G}(T_\phi f)/E_{\mu,G}(f)$ gives $\epsilon\ge(R-1)/(R+1)$, for all masses, phases and traces. All interior reparametrizations fixing the boundary preserve these energies by change of variables.

**Proof.** Put $h_*=\sqrt{1-\epsilon^2}\,h$ and $K=\sqrt{(1+\epsilon)/(1-\epsilon)}$. The two eigenvalues of the Dirichlet integrand relative to $h_*$ are $\sqrt{\lambda_1/\lambda_2}$ and its inverse, where $\lambda_i$ are the relative eigenvalues of $G$ against $h$. The relative mass factor is $\sqrt{\lambda_1\lambda_2}/\sqrt{1-\epsilon^2}$. All three lie in $[1/K,K]$. Integration and minimization sandwich each energy between $K^{-1}E_{\mu,h_*}$ and $K E_{\mu,h_*}$. The middle form is rotation invariant, yielding $R\le K^2$.

For $\mu>0$ write $a=\sqrt{\det G}$ and $A=aG^{-1}$ in oriented planar coordinates. Any flux density $J\in H(\operatorname{div})$ gives
$$
 E_{\mu,G}(f)\ge2\langle f,J\cdot n\rangle_{\partial M}-
 \int\!\left[J^TA^{-1}J+\frac{(\operatorname{div}J)^2}{\mu a}\right].
$$
Expand the nonnegative squares with differences $\nabla v-A^{-1}J$ and $v-(\operatorname{div}J)/(\mu a)$ and integrate by parts. The weak minimizer gives equality with $J=A\nabla v$. A single trial lifting gives an upper bound on the energy of its trace. Consequently the numerator can be enclosed from below and the denominator from above without proving convergence of discrete eigenvectors. The massless case uses divergence-free flux.

## Exact density criterion

Assume separate verification that the harmonic extension $U$ of $(\cos u,\sin u)$ is a diffeomorphism of the closed disk. The Cauchy–Riemann square gives $\sum_i\int |dU_i|_G^2\,dA_G\ge2\int dU_1\wedge dU_2=2\pi$, with equality precisely for an oriented conformal coordinate. Under equality write $G=\rho(z)|dz|^2$. For the polarized form, the derivative in mass at zero on $e^{iju},e^{iku}$ is $\int z^j\bar z^k\rho\,d^2z$, for $j,k\ge0$. The harmonic extensions are the two monomials. Differentiability follows from the bounded inverse of the zero-boundary Dirichlet Laplacian, and the differentiated interior functions have zero trace, so their terms vanish by stationarity. Rotation invariance of the entire first mass derivative is equivalent to vanishing of every off-diagonal moment. The density and its rotation average therefore agree on all polynomial moments. Polynomial approximation on the closed disk proves equality of these two measures, hence $\rho$ is radial.

## Actual chiral cap positions 147 and 159

**Numerical evidence.** The [93rd cap and separately proved moving waist panel](R940-a-chiral-cylindrical-seat-admits-an-explicit-simultaneous-quarter-phase-panel-and-a-new-physical-cap-with-winding-meridians.md) continued for 54 actual XYZ steps in the [contact exchange](../scripts/r940_exchange_actual_chiral_focal_contacts_including_all_cartesian_knots_and_the_true_waist_arcs.py), run 48401910672, job 148653632964, artifact 16335265009, SHA-256 bd0b8bd27569bcdf93187f19de14a3824d45d8cfff98375497c57eba98447afe. On 51,336 new sites, $r\max|\kappa|$ dropped from 1.53158 to 1.04325 for $r=.284$. Independent relative Gram peak was .1821003. A quarter-phase material witness gave .8595192 on the sampled reconstruction.

The [screened world derivative](../scripts/r940_price_the_screened_boundary_energy_and_its_world_shape_derivative_on_the_complete_chiral_disk.py) assembles a consistent triangle mass matrix on two full disk grids with the actual pole and rim. For a normalized extremal trace, stationarity removes terms from differentiating the interior potential. On a triangle with edge matrix $P$, $g=P^TP$, area $a$, nodal values $u_i$ and edge differences $d$, set $q=g^{-1}d$, $b=d^Tq+\mu[(\sum u_i)^2+\sum u_i^2]/12$. Direct differentiation yields $\partial_P E=a[bPg^{-1}-2(Pq)q^T]$. The eigenvalue derivative subtracts the denominator derivative times the eigenvalue. Directional error was $1.46\,10^{-9}$.

Run 48403410769, job 148659008481, artifact 16334901204 (30,401 bytes), SHA-256 29d4e2bb0a97f8334282829a916fe36cfe1015e735fdc88b3d63d34d4de58065, accepted 12 true world steps. On the independent 66-ring, 196-angle grid, for $\mu=0,.5,2,8,32$, the discrete estimates $(R-1)/(R+1)$ changed from $(.05177,.03821,.02219,.01013,.00349)$ to $(.04122,.03033,.01726,.00774,.00260)$. Continuous lower bounds require the primal/dual enclosures above. The independent 51,336-site curvature price reached 1.031282. Relative Gram RMS reached .061947 while the independent peak rose to .198085, with canonical short meridian horizontal length 1.20646. The full tube and common metric remain open on position 159.
