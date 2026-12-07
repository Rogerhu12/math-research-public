# The exact finite matching matrix through material mode 354

At the fixed-width, fully matched R571 point, the bordered \(E_{354}\) Gauss derivative is invertible exactly when a **357 by 357** complex matrix is invertible. Its field part is a difference of two unitary 355 by 355 matrices. The construction retains every angular interaction, both true polar responses and both physical parameters and gauge rows. The two intermediate positive wings, the angularly resolved local inverse and the normalization of their endpoint maps can be bounded without an inertia test. The singular values of the final matrix have not been enclosed here.

## Nonuniform radial nodes for the complete central variational form

Use the two already eliminated [positive wings](2026-12-07-e68bc6c3-R575-positive-wing-reduction.md), whose inner ends are \(a=4.670,c=6.233\). Split the center at the 23 interior cuts of the R539 middle coefficient groups. On each group let \(D,S,G,V\) be the positive diagonal lower bound and the absolute mixed, negative tangential and potential costs from the [R575 mesh](2026-12-07-e68bc6c3-R575-intermediate-meridional-mesh.mjs). Charge the weak residual-potential bound \(\rho\) by subtracting it from \(D\) and adding it to \(G,V\). This estimate holds after summing over the entire material cylinder. For fields supported on the mixed interval extend by zero, keeping all coefficient interactions of the actual field.

Put \(n=3m,\ v_j=G(3j)^2+V\). The reference width divided by 3.14 is
\[
 q=(D-.06)/(nS+\sqrt{(nS)^2+v_m(D-.06)}).
\]
On a group of length \(L\), use \(\lceil L/(3.14q\sqrt{v_m/v_j})\rceil\) equal intervals for coefficient \(j\), with at least one interval. Each coefficient vanishes at its own nodes in the resulting kernel. If \(p_j\) is its actual spacing divided by 3.14, the full \(L^2\) mixed loss is bounded by \(2S\max_j(3jp_j)\|\partial_\tau u\|^2\), by Cauchy–Schwarz before angular projection and scalar Poincaré afterwards. The value and angular losses together cost at most \(\max_j(v_jp_j^2)\|\partial_\tau u\|^2\), by Parseval. The checker evaluates these two maxima independently. Neither estimate requires a common grid or modewise diagonalization of the physical coefficients.

| Highest angular mode | Central nodes and the two parameters | Central zero-node \(H^1\) inverse |
|---:|---:|---:|
|46|3421|28.815|
|96|13261|29.558|
|192|50186|29.558|
|354|166275|29.622|

For 354 the lowest mode has 24 intervals, the highest 923. The recomputed lower bound is .06000106855 in radial derivative norm; the \(H^1\) conversion uses the group-specific \(1+\max_j(1+9j^2)p_j^2\). Each wing has its original positive zero-trace inverse. The central kernel and the wings are orthogonal in the integral norm and energy because all components vanish at the two common cuts. Extend each nodal vector by any fixed trace lift and apply exact Schur elimination. This gives a variational alternative of dimension 166275 that can be assembled without propagating a Cauchy frame. [Directed checker](2026-12-07-e68bc6c3-R581-graded-meridional-mesh.mjs) · [Receipt](2026-12-07-e68bc6c3-R581-graded-meridional-mesh-receipt.json)

## Two bounded wing graphs

Use the real orthonormal material cosine basis, with constant one and all other cosines multiplied by \(\sqrt2\). Set \(\Omega_{jj}=\sqrt{144+9j^2}\) and \(T=34\Omega\). At either inner end let \(\Lambda\) be the true wing conormal in its outward direction. The zero-trace coercivity in R575 gives existence of the weak wing Dirichlet solution, with its original natural polar boundary; consequently \(\Lambda\) is self-adjoint. Its scaled matrix \(K=T^{-1/2}\Lambda T^{-1/2}\) satisfies \(-.26I\le K\le1.001I\), uniformly through the stated compression.

For the upper bound take in the first four meridional units of each wing the comparison field with coefficient \(h_j\sinh((4-t)\Omega_j)/\sinh(4\Omega_j)\) at inward distance \(t\) from the interface; extend by zero. It reaches neither original cut. Throughout these wings the gradient matrix is positive and its largest eigenvalue is below \((16.2+.028181/.049)/.629^{3/2}<34\). The actual value coefficient is below 4000 in absolute value by the R575 bounds (also on the two fixed-width collars). Since \(34(144)>4000\), the comparison energy is at most \(34\sum_j\Omega_j\coth(4\Omega_j)|h_j|^2\). The Dirichlet solution minimizes the wing energy. For the lower bound apply the same positive ground-state identity as in R575 at the interface with arbitrary trace: the nonnegative bulk and the actual matched polar term leave a boundary multiplier of absolute value at most \(34|f'/f|\le34(3.043)\). This scalar bound uses the conormal of the radial ground state; it is taken in the original material boundary measure. Since \(\Omega\ge12I\), the lower scaled bound follows. Thus each Cayley inverse \((K\pm iI)^{-1}\) costs at most one, and the inverse of \(I-(K+iI)(K-iI)^{-1}\) costs at most \(\sqrt{1+1.001^2}/2<.708\).

## The 357-dimensional test

On the central interval write the symmetric scalar form in normal coordinates as
\[
 \int(v'^*D u'+v'^*C u+v^*C^*u'+v^*H u)\,d\tau .
\]
The matrices are full material compressions; \(D\ge.099I\). With \(p=Du'+Cu\), the equations are \(u'=D^{-1}(p-Cu),\ p'=C^*u'+Hu\) for the homogeneous field. Add the two physical columns as known inhomogeneous terms; include their meridional flux in \(p\) if necessary. Bounded coefficients suffice for the finite Cauchy evolution. Define \(y_\pm=T^{-1/2}p\pm iT^{1/2}u\). In this convention the left interface has \(p=\Lambda_Lu\), the right has \(p=-\Lambda_Ru\), before adding their full wing parameter or data responses.

The homogeneous left-launched solution space has dimension 355 and zero Wronskian. The central fundamental solution preserves this property. At every section its projection onto \(y_+\) is injective, since zero Wronskian gives \(\|y_+\|=\|y_-\|\) and zero Cauchy data give the zero solution. It is therefore a graph \(y_-=S(\tau)y_+\) with \(S\) **unitary at every section**. This argument uses the finite coupled material operator itself. Neither a Dirichlet pole nor an invertibility assumption on a shorter two-sided problem enters.

For a direct implementation write \(y_+'=A y_++B y_-+f_+\), \(y_-'=C_1y_++D_1y_-+f_-\) by the displayed substitutions. The initial unitary is \(S(a)=(K_L-iI)(K_L+iI)^{-1}\). The graph and the column offsets \(d\) then obey
\[
 S'=C_1+D_1S-SA-SBS,\qquad d'=(D_1-SB)d+f_--Sf_+ .
\]
For an accumulated gauge \(G y_++b\) propagate \(G'=-G(A+BS),\ b'=-G(Bd+f_+)\) between any direct gauge contributions. Include left and right wing Dirichlet and forced solutions when evaluating each gauge; equivalently evaluate both original linear functionals on the reconstructed global field. At the right let \(R=(K_R+iI)(K_R-iI)^{-1}\). The first 355 rows of the closing matrix are \((S(c)-R)y_+(c)\) plus the two *actual* parameter mismatch columns. Append both gauge rows and their two responses. Its unknowns are \(y_+(c),16\dot\eta,\dot\kappa\). Physical normalization of the right row uses the invertible factor \(I-R\) just estimated.

For completeness, arbitrary weak loads admit the same elimination: extend the two wing traces, solve their coercive zero-trace problems, and represent a central bounded \(H^1\) functional by the integral against \(v,v'\) of two \(L^2\) vectors. Subtract its derivative-test coefficient from \(p\); the forced first-order system has \(L^2\) right side and well-defined conormals. Conversely any closed Cauchy trajectory reconstructs a solution of the original weak problem. All constituent maps are bounded at this finite angular index. Alternatively, the variational elimination above gives index zero, so equality of the two kernels in the homogeneous 357-dimensional construction also proves the invertibility criterion. This criterion gives a numerical target for the remaining material feedback. It does not provide an upper bound on the inverse of the closing matrix.
