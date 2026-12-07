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
### A posteriori radial Dirichlet error

On an element $I=[a,b]$, write the exact local weak form with a test function vanishing at both ends as $B(U,z)=\int_I F_U^* z'+G_U^*z$. This permits a nonsymmetric parameter row. The field-field block used for harmonic extension is self-adjoint. If $Y_U(t)=F_U(t)-\int_a^tG_U(s)\,ds$, then for any constant vector $c_U$,
\[
 B(U,z)=\int_I(Y_U-c_U)^*z'.
\]
For a matrix of approximate harmonic extensions $U$, define $T=\int_I(Y_U-C)^*(Y_U-C)$. Use the convention in which $Y_U$ maps endpoint coefficients to angular vectors, so the matrix product here acts on endpoint coefficients. Suppose the exact field-field Dirichlet form has $B(z,z)\ge d_I\|z'\|_2^2$, $d_I>0$, on the whole zero-trace space. If $S_U$ is the weak form on these chosen extensions and $S$ the exact Dirichlet-to-Neumann form, then
\[
 0\le S_U-S\le T/d_I .
\]
Indeed, the difference of approximate and true extensions has zero trace and solves the residual equation. Completing the square, or applying the Dirichlet inverse to this actual residual, gives the inequality. Distinct test and trial extensions have a bilinear error bounded by the product of the two residual norms divided by $d_I$. Border and source lifts use their own right-hand sides in the same identity.

The time partition for this estimate can contain any number of field knots inside a meridian element. On a common subinterval of length $h$, form the primitive of $G$ with its incoming value from the preceding subinterval. For Bernstein coefficients $g_0,\ldots,g_n$ the primitive has coefficients $I_0, I_{i+1}=I_i+h g_i/(n+1)$. Degree-elevate the flux and primitive to the same degree $d$, subtract the chosen global constant, and call their difference $b_i$. Its center Gram is exactly
\[
 h\sum_{i,j=0}^d
 \frac{\binom di\binom dj}{(2d+1)\binom{2d}{i+j}} b_i^*b_j.
\]
If the full flux and value coefficients have pointwise operator error radii $e_F,e_G$, augment the residual norm on that subinterval by $\sqrt{h}(e_F+E_{\rm prior}+h e_G)$, where $E_{\rm prior}$ is the sum of the preceding lengths times their local $e_G$. This handles jumps of the approximate flux at its own coefficient knots by the weak identity. The angular material basis is orthonormal and the angular norms above use its Euclidean coefficient norm. An approximate local bubble solve need only have the prescribed endpoint trace; its residual is present in this calculation.
For a scalar unit segment with $B(u,z)=\int(u'z'-u z)$ and linear endpoint trials $1-x,x$, the centered flux-primitive Gram has diagonal $1/45$ and off-diagonal $7/360$. The exact even endpoint eigenvalue error is $\tan(1/2)-1/2$. The bound above gives $[24(1-1/\pi^2)]^{-1}$, which encloses it. This test uses the full zero-end Poincaré constant and charges the mass term with its physical sign.

A coarse panel may have an indefinite finite Dirichlet bubble matrix $A_L$. Split its remaining zero-end space as $L\oplus H$ in the time-derivative norm, and write $C=B_{HL}$. If $A_L$ is invertible and $B_{HH}\ge d_H I$, its effective high block has the lower bound
\[
 B_{HH}-CA_L^{-1}C^*\ \ge\ \left[d_H-\|C (A_L^{-1})_+^{1/2}\|^2\right]I .
\]
Thus a positive value in brackets also certifies the endpoint error divided by this value for a trial whose exact low residual is zero. With a nonzero low residual $r_L$, the exact extra quadratic term is $r_L^*A_L^{-1}r_L$, and the high residual becomes $r_H-CA_L^{-1}r_L$. This preserves the sign of a finite radial resonance. The high-bubble derivative is orthogonal to degree $0,\ldots,p-1$. Integrating each normalized Legendre function gives two neighboring modes, and yields $\|z\|_2\le h(2p-1)^{-1}\|z'\|_2$. These are conditional tests on the actual local blocks.

### A directed 355-mode endpoint test at the rotation-locked 25-mode field

Take the physical panel [4.9485,4.9495] with all 355 coupled material field modes, left trace equal to the binary64 square root of two times cos(1062θ), and right trace zero. The three time-cubic arrays are the ones produced by the eight-column procedure above; their parent metric and scalar input are unchanged. The source freezes the recovered polynomial's Bernstein coefficients as binary64 dyadics, independently of the design linear solve. It restricts them to the three exact time cells and evaluates the flux and value rows by interval matrix-vector multiplication. In each subinterval it integrates the Bernstein value coefficients with their incoming vector, subtracts the same constant flux vector throughout the panel, and bounds the squared angular norm by the Bernstein convexity inequality. All opposite modes and the complete eight-channel bank's principal and potential radii enter. The supplied cone bounds yield full zero-end derivative coercivity above .42878280 at the comparison coefficients.

For transfer to the actual locked R580 scalar weak form, use the field-form difference 4.179799e-6 from the locked terminal caps note, enlarged to 4.5e-6. For the interior raw comparison the original type correction costs less than 1e-8, since the additional tangential coefficient is bounded by |F|/(|C|W^{3/2}) at the original field. Its extra potential costs less than 3·1.885e-9/.629^{5/2} (even allowing the radial area factor 2.973 this remains below 6e-8). All original cut terms vanish in a bilinear pairing with a test supported on this panel. Extend the polynomial by a linear ramp of width 1/1024 at each endpoint and then by zero. The exact endpoint traces and Bernstein energy give the full material H1 norm E of this extension. A zero-end test obeys H1 norm at most J times its radial derivative norm, with J²=1+(1+1062²)(.001/π)². Thus the locked residual costs at most the computed reference residual plus 4.5e-6 J E, and the locked derivative lower bound costs an additional 4.5e-6 J².

For degree six the extension has E<53.74813. The reference solution's endpoint energy excess is below 2.332e-10 and the locked-solution excess is below **1.642e-7**, with locked zero-end derivative coercivity above .42877778. These are errors of using this particular polynomial instead of the exact local Dirichlet extension **in the respective actual form**. The computation uses all angular interactions on the specified panel and one prescribed trace. The other traces, propagation between panels, the two polar interfaces and the complete terminal lower bound require separate control.


[Directed panel evaluation](r508_physical_material_integral/material_terminal_lift_residual.py) · [Degree-four and degree-six receipts](2026-12-07-e68bc6c3-R581-locked-radial-polynomial-receipt.json)

### All endpoint heights on a locked material panel

At the actual R580 field use the certified meridional solution and compact metric ranges $E<4.505093\,10^{-11}$ and $|\xi|<2.482509\,10^{-7}$. The local-coefficient source reuses the original physical differentiation formulas. It inserts the recovered six jets on each of the 480 polar and 96 middle intervals, splitting off the compact metric support. In the potential it keeps both residual terms. The sample-cell comparisons use the raw radial, mixed and angular differences from the signed bank. The original bank potential contains only the geometric term, so retaining the original residual on the error side costs a further nonnegative bound already included in that formula. The six columns of the local tape bound the four field differences and the flux and value differences of the scaled metric column. Enlarge endpoint intervals before testing overlap, take the largest of all intersecting rows and check the complete clock has no gap. The 577 rows have SHA-256 `eb2144198e18b67149e8bc52e410aaf0a75a6e78c39e7145d53ba30f1aeb7fa0`.

On the same three signed cells in [4.9485,4.9495], add the four local field differences to the respective multiplication-operator radii. Write $h$ for panel length, $w=1062h/\pi$ and $t=h/\pi$. Subtract $\delta D+2w\delta S+w^2\delta G+t^2\delta V$ from the full zero-end cone bound. This gives $d>0.42878242$. The unscaled degree-six left trace of the previous section now has actual endpoint energy excess below $1.146606\,10^{-8}$.

For the full map take both endpoint copies of the 355 physical cosine coefficients. In raw cosine coordinates use diagonal $T_j=34\langle\cos^2(3j\theta)\rangle\sqrt{144+9j^2}$ and prescribe $T^{-1/2}$ at both ends. Group all 710 columns in disjoint consecutive blocks of at most 40. Each block uses a fully coupled seven-control-point polynomial lift. Integrate the signed Bernstein flux and value polynomials and use the Frobenius norm in the residual calculation. If the two bounds for block $i$ are $a_i,b_i$, Cauchy–Schwarz on the block decomposition gives the operator bound $\sum_i(a_i+b_i)^2/d$ on the scaled form excess. The source pads the final sum for rounding the endpoint diagonal and accumulating the blocks. The full local Loewner inequality at this actual field is
\[
0\le T^{-1/2}(S_U-S)T^{-1/2} < 2.312771\,10^{-10} I.
\]
Here $S_U$ is the true physical form evaluated on the frozen polynomial lifts. The estimate concerns all coupled endpoint heights on this panel. Replacing $S_U$ by a computed comparison-coefficient matrix, the two border loads, the remaining panels and the end-cap propagation each require their own bounds.

[Locked local coefficient evaluator](2026-12-07-e68bc6c3-R581-locked-terminal-local-coefficients.mjs) · [Trace and coefficient receipts](2026-12-07-e68bc6c3-R581-locked-terminal-local-coefficients-receipt.json)

### Comparison with the finite signed cubic matrix

Let $S_6^0$ be the exact real degree-six Galerkin Dirichlet form for the frozen center cubics, with their full angular matrices. It is the Schur complement of the zero-end polynomial block. The common degree-six lift $U$ used above lies in that Galerkin space. If $\varepsilon_D,\varepsilon_S,\varepsilon_G,\varepsilon_V$ bound the actual coefficient differences from the cubics, let $E_d,E_a,E_v$ bound the root mean squares of $U',\partial_\theta U,U$, respectively, as maps from scaled endpoint coordinates into the normalized physical angular space. The direct form change on these lifts costs
\[
 g=h(\varepsilon_DE_d^2+2\varepsilon_SE_dE_a+\varepsilon_GE_a^2+\varepsilon_VE_v^2).
\]
For example, the derivative coefficients $A_i$ in the Bernstein basis give $E_d^2\le\|\sum_i A_i^* W A_i/p\|$, where $W=\operatorname{diag}(1,1/2,\ldots,1/2)$ and $p$ is the number of derivative control points. This inequality keeps every angular cross term of the trace. The implementation encloses the double-precision Gram products in operator norm and bounds the largest eigenvalue by the largest absolute row sum.

For the full 710-column panel above the three bounds are 70.014015, 4.536178 and .035016, giving $g<9.323318\,10^{-7}$. The exact center-cubic zero-end coercivity costs at most another $4.625\,10^{-11}$ from the reference cone. The computed center residual of the frozen trial gives a finite-bank Galerkin energy excess below $8.69\,10^{-13}$. Combining the two variational extrema with the already certified true excess gives, on both scaled endpoints,
\[
 -9.325631\,10^{-7}I \le S_{\rm R580}-S_6^0\le 9.323328\,10^{-7}I.
\]
Here both forms are positive-energy oriented. This bounds the actual, continuous radial map directly against a specified, finite-dimensional reference form. Summing or propagating such inequalities requires control of the corresponding endpoint amplitudes throughout the physical cylinder.

[Directed coefficient Gram comparison](r508_physical_material_integral/material_terminal_form_change.py) · [Physical-grid common-cell evaluator](r508_physical_material_integral/material_terminal_panel_grid.py)

### Actual graded cells, both border loads and internal traces

Run 47945023249 evaluated twelve cells of the 2,795-element degree-six mesh with both caps, shell endpoints, phase anchor and turning regions represented among the sampled locations. The scalar time knots are cut exactly at both physical element boundaries; the outward affine coefficient conversion is included in the comparison to the original cubic bank. Every computation uses both endpoints and all 355 angular modes. The energy error of the frozen harmonic extension on the seven sampled core and turning cells is below $1.178\,10^{-9}$. The corresponding complete signed comparison with the exact degree-six cubic form costs at most $1.922\,10^{-6}$. On the five outer positive cells the energy error bounds above range from .005012 to .604546. In the largest example, [6.434979893153251,6.446959786306502], the direct coefficient cost is only $2.208\,10^{-6}$ and the rest of the enclosure comes from the radial trial. Thus these coarse positive elements do not provide the precision of the sampled core elements.

Both eliminated parameter loads can also be compared without solving another inhomogeneous Dirichlet problem. For $f$ equal to the physical metric load (in the coordinate $16\dot\eta$) or frozen exterior load, its condensed value on endpoint data is $f(Hx)$, where $H$ is the homogeneous harmonic extension for the same field. Insert the common lift $U$. If $a_1,a_0$ are the true and finite energy excesses and $d_1,d_0$ their zero-end lower bounds, the absolute column error costs the direct $(f_1-f_0)(U)$ error plus $\|f_1\|_{Z'}\sqrt{a_1/d_1}+\|f_0\|_{Z'}\sqrt{a_0/d_0}$. Here the dual uses the material radial derivative norm on zero-end tests. Subtracting a constant angular vector from the flux of such a load preserves its action. On the original three-cell panel this bounds the reference metric flux by $5.777\,10^{-5}$ on zero-end tests. The resulting two actual Schur load errors on all 710 endpoint coordinates are **below $7.013\,10^{-10}$ and $1.285\,10^{-10}$**, respectively. The two global gauge functionals are evaluated on the reconstructed field as before.

To refine an outer positive panel, subdivide it before selecting the shared trial. Each subelement first returns its full two-ended field matrix. Solve the complete block tridiagonal system for its interior heights with both external endpoints prescribed. Use these computed maps to select piecewise degree-six polynomials. Freeze a single common dyadic height at each junction, so every resulting function belongs to $H^1$. The true certificate integrates the primitive of the value term across **all** junctions and subtracts a single flux constant on the entire macrointerval. This includes the internal conormal jumps against tests with nonzero internal heights. The direct coefficient cost uses the actual 710-column assembled trial on each subelement. The finite comparison is the true Galerkin extremum on the entire refined space, including all its internal angular trace variables. No inverse used to select the trial is assumed exact.

[Actual grid comparison](2026-12-07-e68bc6c3-R581-graded-terminal-panel-receipt.json) · [Both border loads](r508_physical_material_integral/material_terminal_border_maps.py) · [Joint positive panel assembly](r508_physical_material_integral/material_terminal_refined_panel.py)
