# Complete end-trace and interior Green residuals in a common physical tangent space

Use the true two-ended harmonic potential and the zero-boundary [normalized-gradient Poisson test](R940-a-zero-trace-Poisson-test-of-the-whole-normalized-Green-gradient-gives-a-second-radiality-criterion-and-an-energy-error-bound.md) on one fixed oriented material triangulation. Write $K=K(X)$ for its positive definite interior Dirichlet stiffness matrix, $f=f(X)$ for the full load obtained after solving the harmonic problem, and $\psi=K^{-1}f$. The interior weak half energy is $J=f^TK^{-1}f/2$. Its residual has one entry per interior material vertex.

Fix a current $K_0=K(X_0)$. The locally defined vector $R(X)=(K_0^{-1/2}K(X)K_0^{-1/2})^{-1/2}K_0^{-1/2}f(X)$ has $|R(X)|^2=2J(X)$. At the current shape the middle matrix is the identity, so the differential of the inverse square root there is $-dS/2$. Consequently
$
 dR=K_0^{-1/2}(df-\tfrac12dK\,\psi).
$
The right-hand side includes changes in the test metric and the harmonic input. Given world columns $V_\alpha$, form $s_\alpha=df[V_\alpha]-dK[V_\alpha]\psi/2$. Their positive semidefinite Gauss--Newton matrix is $H_{\alpha\beta}=s_\alpha^TK_0^{-1}s_\beta$, obtained by positive Poisson solves. The linear term $\psi^Ts_\alpha$ equals the full physical derivative of $J$. Keeping $df$ alone would omit the test-metric derivative.

For a single coordinate column $V=e_c\phi$, each physical triangle has tangential nodal gradient $\nabla\phi$. If $P=\nabla u$, the derivative of the bilinear energy against a *fixed* test with gradient $b$ is the face area times
$
 b\cdot \{(\nabla\phi)_cP-e_c(\nabla\phi\cdot P)-P_c\nabla\phi\}.
$
Assemble the negative of this derivative as a source in the original two-ended equation to obtain $du$ at every unrestricted and boundary node. With $h=|P|$,
$
 d\log h=(P\cdot\nabla(du)-P_c\,\nabla\phi\cdot P)/h^2 .
$
If $D_i(u)=(u_{i-1}-u_{i+1})/2$ cyclically on a face, its contribution to $df_i$ is $(D_i(du)-D_i(u)\,d\log h)/h$. The stiffness derivative acting on $\psi$ is assembled by the same energy formula with $P=\nabla\psi$. For the end energies take all nodal traces of $du$, subtract their means, and apply the original exact registered end operators. Thus the end quadratic includes every discrete Fourier mode simultaneously.

Each matrix supplies a finite model for a new physical step. Its linear component can be audited against the previously computed independent full shape adjoint; the nonlinear shape, every complete registered energy, all sampled focal and support constraints, and the physical radius must still be reevaluated. The ranks, spectra and any step are properties of the given finite material meshes and chosen physical directions. This construction assumes positive triangle areas and nonzero discrete harmonic gradient on every included face.
