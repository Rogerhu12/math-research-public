# Whole frozen clock: resolved defect and an invertible block refinement

This continues the *same entire metric* in R1373. It does not supply the missing macroscopic displacement. The completed public input is frozen-second.npz, SHA-256 **17a6fd2a9cdbf943c17a508a62db6453c0c6b18adb7f782c59d0ffdd7e810d7e**, from run **47737425084**, job **146360873526**, artifact **16028726234**. The canonical tensor file is **9ece4b3a46aab2af4c5550c34d7d217fbb74041518a7ef7fc7c358fee3323129**; its complete 1925 signed frequencies and three complex coefficient rows have content digest **3980db349b7c94946c6481aba2daeabad42a319b830f8834b22eb42c1fdfc474**. The existing all-domain bound on this input is $2.674\,10^{-9}$.

## What the actual residual says

The new complete source larger_clock_residual_spectrum.py evaluates the actual Cartesian first derivatives and that literal tensor. At the exact bandwidth of the $128\times6\times3$ world, the $514\times48\times14$ numerical grid resolves all finite Fourier frequencies of its Gram tensor. The FFT is a numerical diagnostic, not a directed interval certificate.

The native completed diagnostic gave sampled relative operator error $2.0581402399541013\,10^{-9}$. For the coefficient table only, scale the three raw defect rows by the global means $\bar E,\sqrt{\bar E\bar G},\bar G$. The sum of the absolute scaled coefficients was $2.1261500951752022\,10^{-8}$. Its time-frequency-zero part was $2.087779760258983\,10^{-8}$; the $|k|=1$ part was $3.774967504756149\,10^{-10}$ and each $|k|\ge2$ part was at most $3.052\,10^{-12}$. The largest angular sectors were $|m|=2$ ($1.0649705504575275\,10^{-8}$) and $|m|=12$ ($5.041017712237454\,10^{-9}$). The $129\le|n|\le192$ meridian sector still contributed $2.9022432864675254\,10^{-10}$. Thus increasing angular and meridian bandwidth is warranted; the time tail is already smaller. These are coefficient diagnostics with the displayed normalization, not alternative definitions of the geometric error.

## The change of unknowns

All actual equations and inequalities remain those of larger_clock_frozen_metric.py. For a preconditioner only, take the axisymmetric, time-independent part of the present cylindrical world:
$$
X_0(s,q)=(r(s)\cos q,r(s)\sin q,z(s)).
$$
For $\phi=mq+ku$, an increment has cylindrical components
$$
(R(s)\cos\phi,\ T(s)\sin\phi,\ Z(s)\cos\phi).
$$
Direct differentiation in the moving cylindrical basis gives
$$
\begin{aligned}
\delta E&=2(r'R'+z'Z')\cos\phi,\\
\delta F&=[rT'-r'T-m(r'R+z'Z)]\sin\phi,\\
\delta G&=2r(R+mT)\cos\phi.
\end{aligned}
$$
Use the inherited positive, meridian-dependent row weights. For each angular index, put every allowed radial Fourier coefficient in the complete sampled matrix $D_j$ of these three displayed rows. The actual angle/time quadrature supplies the factor $\sqrt{N_qN_u/2}$. Zero angle and zero time have the ordinary constant-mode factor instead. The omitted identically zero tangential mode is omitted from both matrices.

For $D_j^TD_j=V_j\operatorname{diag}(\lambda_i)V_j^T$ set
$$
P_j=V_j\operatorname{diag}
\left(\max\{\lambda_i,\eta^2\lambda_{\max}\}^{-1/2}\right)V_j^T,
\qquad \eta=10^{-5}.
$$
Each block is positive definite. Its appropriate principal submatrix is also positive definite for the exceptional constant sector. Every actual coefficient occurs in exactly one block; the source checks that complete coverage. Consequently the assembled $P$ is an invertible linear change of unknowns, without deleting any physical direction.

For each outer solve write $x=x_{\rm origin}+Py$. If the original complete residual and Jacobian are $\mathcal R(x)$ and $J_x$, the solver receives exactly
$$
\mathcal R(x_{\rm origin}+Py),\qquad J_y=J_xP,\qquad J_y^*=P^TJ_x^*.
$$
The code uses the actual matrix transpose in the adjoint. The reference rotational world is used only for $P$; it never replaces the true Cartesian Gram, the frozen target, any curvature or normal-chord row, or the material witness. Inactive-row shortcuts remain the original exact shortcuts. The full metric arrays are checked byte for byte in every saved successor.

## Complete run recipe and present status

The source larger_clock_frozen_blocks.py includes the full block construction, retained geometry, nonlinear solve, complete checkpoint writer and a directional/adjoint check of the transformed physical Gram operator. The public workflow visible-larger-6b811939-frozen-blocks.yml authenticates both parent files by the full hashes above, uses Python 3.12 / NumPy 2.3.5 / SciPy 1.17.0, and runs:

- $160\times8\times3$, three passes of at most 18 evaluations, LSMR limit 350, $\eta=10^{-5}$;
- all-domain exact rational Gram verification on 8192 radial cells;
- if that bound is still above $10^{-11}$, $192\times10\times4$, two passes of at most 14 evaluations, LSMR limit 500, followed by 16384-cell verification.

The parameter domains, all time coordinates and the complete target tensor remain identical. Every new physical coefficient starts at zero; all old coefficients are retained. The continuous checker includes the entire angle/time spectrum. Geometric samples from a successor do not inherit the old world's global geometry proof.

The local $160\times8\times3$ pilot and the $128\times6\times3$ transformed-operator check were both killed with exit 137 before returning a successful result. The host then went offline. No accepted preconditioned step or completed operator check is claimed here. The complete source and public run continue the calculation under the repository's normal Actions resources. The already completed residual diagnostic above is separate from those interrupted runs.
