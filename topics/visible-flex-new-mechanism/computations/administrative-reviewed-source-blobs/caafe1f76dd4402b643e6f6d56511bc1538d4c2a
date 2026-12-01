# Four measured eigenvalues and two secondary cubic stresses on the same trial meridian

The [two-crossing sixth-order result](R935-two-secondary-angular-crossings-force-a-sixth-order-mixed-bending.md) requires a four-mode meridian, a simple mixed quartic ray, and two nonzero cubic pairings on that same geometry. This run tests all three numerical signals. Its source is the official static H106 selector, including its actual meridian rectangle and three strict mixed brackets. A new trial starts from the midpoint polynomial $U$ and changes the positive radial factor to
\[
 V(z)=\sqrt{U(z^2)}\exp\left((1-z^2)\sum_{i=0}^8 c_iT_i(2z^2-1)/(i+1)^2\right).
\]
Every finite real coefficient vector gives an even analytic meridian, with positive factor and unchanged tip value. The changing profiles each define their own metrics.

On $\xi\in[0,L]$, $z=\tanh\xi$ and $u=\operatorname{sech}\xi$, use the centered half-cell Neumann condition at zero and Dirichlet condition at the far edge for $-\partial_\xi^2+j^2-(j^2-1)V_{\xi\xi}/V$. Rank two distinct forced odd secondary modes by the size of the minimum-norm linear response needed to move all four selected eigenvalues to zero. The selected Sturm indices stay fixed on all subsequent grids. A damped Newton step uses the derivative of this discrete self-adjoint operator against its own normalized eigenvectors. Each finer grid independently corrects the profile coefficients and then recomputes its first eigenfunctions, second fields, quartic and secondary cubic works. All nine selected pairs and failed attempts are retained. The three grids change both spacing and physical truncation length.

For a pure first mode let its real circular fields be $a\cos jp,b\sin jp,c\cos jp$, with $a=u y_j$, $b=-a/j$ and $c=(\rho b_\xi-\rho_\xi(ja+b))/(ju^2)$, where $\rho=uV$. The strain uses the actual anisotropic tensor on full Cartesian derivatives in $\xi,p$. For each even harmonic $j>0$ of the quadratic tensor components $E\cos jp,J\sin jp,G\cos jp$, solving for $\beta=b/u$ at second order gives
\[
 H_j\beta=\frac{j[E+(V_{\xi\xi}/V-1)G]/2+J_\xi+2zJ}{Vu^2},\quad
 a=-G/(2\rho)-jb,\quad c=\frac{\rho b_\xi-\rho_\xi(ja+b)+J}{ju^2}.
\]
At zero frequency use $a=-G/(2\rho)$ and $c_\xi=(-E/2-\rho_\xi a_\xi)/u^2$ with $c(0)=0$. There are twelve positive quadratic channels and the zero channel. The full Fourier wave includes both derivatives of its rotating cylindrical basis. For the cubic strain of the first and second fields, the secondary scalar projection is evaluated after integrating the $J_\xi$ term by parts on the half-line,
\[
 a_j=\int_0^\infty
  \frac{j y_j[E+(V_{\xi\xi}/V-1)G]/2+
       [(\log V)_\xi y_j-(y_j)_\xi]J}{Vu^2}\,d\xi .
\]
Neumann parity with $J(0)=0$ and the far-end Dirichlet condition eliminate the endpoint terms. The cofactor work is proportional to $(j^2-1)a_j/j$ in a common normalization; half-line normalization is allowed since only the root and the vanishing of paired works are tested.

Polarize the first modes to recover the two homogeneous quartics in the mean and traceless horizontal tensors. Each coefficient is first computed from all its contributing Euler terms; the recorded residual of both partial derivative identities checks this assembly. Root selection uses the resulting degree-five polynomial, real $x$, and $0<s<1$. Recompute the full quadratic response on both principal axes $q=\pm\sqrt{s}$ and record both primary and both secondary cubic projections there. An approximate material diameter and principal curvature on each horizontal reflection meridian are additional diagnostics for the candidate surface. Running the same quartic assembly on the unmodified octic on all grids permits a direct comparison of its three squared anisotropies with the authenticated brackets; the eigenfunction normalization changes the numerical mixed ratio.

The finite half-line cutoff, spatial differentiation, linear solves, sampled integration and polynomial roots use ordinary floating arithmetic. Small discrete eigenvalues at several resolutions, stable nonzero couplings, and a small reciprocity residual would identify a candidate for a separate analytic proof. They do not certify the existence of the four exact simultaneous modes, exclude all other sectors, establish a sixth-order jet on the measured binary profile, or determine reach at a nonzero load. The public artifact retains each coefficient vector and each independently recomputed response, together with the final exclusive fee for that job.
