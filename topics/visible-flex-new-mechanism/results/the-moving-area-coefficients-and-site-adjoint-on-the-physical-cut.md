# The moving harmonic area coefficients and their physical adjoint on the saved material cut

R937 derives the two elliptic adjoints for the magnitude of an area-normalized harmonic moment against a longitudinally symmetric metric. Here the base and the target may both have nonconstant angular density. The angular phase, the full physical scale, the two true rim registrations and the site's influence on the protected graft have to be retained. The smooth curvature-moment theorem gives a separate sufficient continuum test.

Write \(\xi=p/L,\ h=H\) on the normalized cut cylinder, of physical flat height \(T=L/C\). The coefficients of the metric multiplier on the doubled flat rectangle are
\[
 M_{kl}=\frac{C}{L^2}\int_M\phi_{kl}(p,H)\,dA,\qquad
 \phi_{kl}(p,H)=e^{-2\pi ikp/L}\cos(\pi lH).
\]
Indeed \(dA=\Lambda(L^2/C)d\xi dh\); the even extension in height has these complex Fourier coefficients for both signs of \(l\). In particular \(M_{00}=CA/L^2\). The moving comparison keeps the signed complex residual \(e^{2\pi ik\theta/L}M_{t,kl}-M_{0,kl}\), the log-capacity ratio and the two angular rim discrepancies of the true-rim theorem. The positive sign in front of \(\theta\) comes from replacing \(\xi\) by \(\xi+\theta/L\) in the target density. Equality of every coefficient forces equality of continuous multipliers by uniqueness of Fourier series on the doubled cylinder. Equal capacities and the two matched rim points then give the smooth registered closed isometry. This interpretation needs the genuine chart on the true essential cut.

## The matching forward and transpose derivatives on the physical triangles

Fix the stored annulus vertices \(x\), faces \(f\), two rim index lists, and the disk face lifts and map \(\mathrm{src}\) from disk vertices to annulus vertices. Check \(\mathrm{src}[\mathrm{diskfaces}]=f\). A local face uses the three vertices from the disk to lift its circle angle continuously. The lift differs by a fixed integer multiple of \(L\) across a cut. The reference lift and \(L\) do not change during a variation. Assume noncollapsed physical triangles and unchanged connectivity. Let \(E_f\) have rows \(x_1-x_0,x_2-x_0\), \(g=EE^T\), \(A=\sqrt{\det g}/2\), \(B=A g^{-1}\). Let \(D_fv=(v_1-v_0,v_2-v_0)^T\). Assemble \(K=\sum D_f^T B_fD_f\) on annulus vertices. In a lifted angular expression, \(D_fp\) uses the three actual disk-face values; its variations are single-valued annulus vertex fields.

The two linear systems for \(H,p\) are the zero-variation equations for their Dirichlet energies. Set \(H=0,1\) on the two rims, and pin the single-valued correction to the disk's reference angular lift at one fixed annulus vertex. The \(p\) equation uses all test vertices except the one pin, including rim vertices. In the available stiffness assembly the rotated gradient of \(H\) in the conjugate fit has zero pairing against every single-valued vertex variation: the pairing is a fixed multiple of \(\sum_f\int_f dH\wedge dv=\int_{\partial M}H\,dv=0\). The two Dirichlet traces are constant, and interior edges cancel exactly in this identity. Thus \(p\) also satisfies \(\sum_fD_f^TB_fD_fp=0\) on its free vertices. The right hand side of its differentiated equation involves the lifted gradient of the **full** angle, not just the single-valued correction.

For physical velocities \(\dot x\),
\[
 \dot g=\dot E E^T+E\dot E^T,\quad
 \dot A=(A/2)g^{-1}:\dot g,\quad
 \dot B=\dot A\,g^{-1}-A g^{-1}\dot g\,g^{-1}.
\]
For \(v=H,p\), solve \(K\dot v=-\sum_fD_f^T\dot B_fD_fv\) on the respective free vertices with zero constrained variations. Then \(\dot C=\sum_f(D_fH)^T\dot B_f(D_fH)\) by stationarity. Use the same barycentric quadrature with weights summing to one on each reference triangle in the forward and reverse maps. Calling it \(Q_f\), the discrete forward action reads
\[
 \dot M_{kl}
 =(\dot C/L^2)\sum_f A_fQ_f(\phi)
 +(C/L^2)\sum_f\{\dot A_fQ_f(\phi)
    +A_fQ_f(\phi_p\dot p+\phi_H\dot H)\}.
\]
The fields and variations in \(Q_f\) come from the same barycentric interpolation. A derivative of the angular phase contributes the additional \(2\pi i k\dot\theta/L\) times the rotated target coefficient. The two lifted point discrepancies add the same interpolation of \(\dot p\) at their fixed physical target labels, minus \(\dot\theta\); prescribed base data stay fixed. Fixed label weights require that the physical mark and its material address agree throughout the variation. With a moving label one must include its derivative. Add \(\dot C/C\) for the logarithmic capacity row.

Here is the real Euclidean transpose. For residual rotation \(R_k=e^{2\pi ik\theta/L}\), replace the complex covector by \(\overline{R_k}y_{kl}\) before forming the unrotated physical pairing. For the two circle discrepancies choose continuous local lifts throughout differentiation, without rewrapping a perturbation across the angular cut. With the rotation so absorbed, define \(\Psi=\Re\sum_{kl}\overline{y}_{kl}\phi_{kl}\) for a real pairing of complex outputs. The direct face area force is \(\beta_f=(C/L^2)Q_f(\Psi)\). The capacity coefficient is \(v_C=L^{-2}\sum_f A_fQ_f(\Psi)\), plus the covector for log capacity divided by \(C\). Scatter the physical nodal loads \(b_H,b_p\) from \((C/L^2)A_fQ_f(\Psi_H \lambda_j)\) and \((C/L^2)A_fQ_f(\Psi_p \lambda_j)\), where \(\lambda_j\) is the barycentric test at that quadrature point. Include the two rim interpolation loads in \(b_p\). Solve \(Kz_H=b_H,\ Kz_p=b_p\) with the same respective homogeneous constraints as the forward derivatives. The pinned angular solve applies even when the selected complex and rim covectors have nonzero sum: the angular origin has been fixed and the pin carries the reaction. For a closed-angle phase variable with physical target angle unpinned, its constant and the phase must instead be gauged together.

Write \(h_f=D_fH,\ b_f=D_fp,\ \operatorname{sym}V=(V+V^T)/2\). Then
\[
 T_f=\operatorname{sym}\left(v_C h_fh_f^T-(D_fz_H)h_f^T-(D_fz_p)b_f^T\right),\qquad
 U_f=A_f\left[\tfrac12(\beta_f+T_f:g_f^{-1})g_f^{-1}-g_f^{-1}T_fg_f^{-1}\right].
\]
The forward pairing after the two adjoints is exactly \(\sum_f[\beta_f\dot A_f+T_f:\dot B_f]=\sum_f U_f:\dot g_f\). The physical force on the two edge rows is \(2U_fE_f\): scatter row one to vertex one, row two to vertex two, and minus their sum to vertex zero. The real scalar phase force is the pairing with the phase derivative of every rotated output minus the two rim covectors. A real and imaginary output stack must use the same real pairing in both directions. The area derivative includes every quadrature weight and the capacity prefactor; neither a moving magnitude normalization nor a face-dependent phase has been introduced.

For the symmetric three-point rule exact to degree two, one has an independent quadrature bound for each PL face coefficient. For either sign put \(d_\pm=\operatorname{osc}_f(-2\pi k p/L\pm\pi lH)\) from its three lifted vertex phases. Expand the exponential around the midpoint of the phase interval to order two. The continuous and discrete averages agree through degree two, and both have a remainder at most \((d_\pm/2)^3/6\) in modulus. Since \(\phi\) is the mean of the two exponentials, its face error is at most \((d_+^3+d_-^3)/48\), also at most two. This controls quadrature of the finite interpolation. The errors in the underlying discrete harmonic fields and in the surface geometry require separate bounds.

## Transposition through a moving analytic graft

For a differentiable branch of the entropic skin let \(a(x)=2x-\sum_i\pi_i(x)c_i\) and use squared-weight variables \(Q_i=q_i^2\). Direct differentiation of its minimized objective at its unique minimizer gives, at fixed world \(x\) and fixed entropy scale,
\[
    S'_\tau(x)=\sum_i\pi_i(x)\big[(c_i-a(x))\cdot\dot c_i-\dot Q_i\big].
\]
In the protected tube let \(P_j\) be the true ribbon foot at the current spatial \(x_j\), \(w_j=\chi(u_j)\eta(z_j)\). This is a fixed world-coordinate Frenet chart of the genuine ribbon for an explicitly site-only variation. Thus \(G'(x_j)=S'_\tau(x_j)-w_jS'_\tau(P_j)\) at fixed \(x_j\); use \(w_j=0\) off the tube. Move each physical vertex by solving \(G(x_j+t_jd_j)=0\) on its fixed transverse line, where \(\nabla G(x_j)\cdot d_j\ne0\). The implicit function theorem gives \(\dot x_j=-d_jG'(x_j)/(\nabla G(x_j)\cdot d_j)\). Copies of the same geometric vertex, especially along the genuine cut, must use identical lines and roots. Their physical forces add for a shared spatial or site variation. The two rim copies remain distinct vertices for the Dirichlet or angular field equations. At a protected true vertex \(x_j=P_j,w_j=1\), the site variation cancels identically. For a physical adjoint force \(b_j\) put \(v_j=-(b_j\cdot d_j)/(\nabla G(x_j)\cdot d_j)\). Its influence on site \(i\) is the sum over \(j\) of
\[
 \begin{aligned}
 \partial_{c_i}&:\quad v_j\{\pi_i(x_j)(c_i-a(x_j))
                  -w_j\pi_i(P_j)(c_i-a(P_j))\},\\
 \partial_{Q_i}&:\quad -v_j\{\pi_i(x_j)-w_j\pi_i(P_j)\}.
 \end{aligned}
\]
These sums can use vertex and site blocks in the two directions. The implicit denominator contains the complete world gradient including the cutoff and chart terms. At a given base shape, finite perturbations must solve the actual perturbed roots afresh. A claimed through-path must separately retain its chart, whole diameter and reach and all the true physical labels. The parent PL torus is only an initial data source until each analytic surface point and its correspondences have been independently established.

## A finite triangulation's conformality check

The two discrete minimizing fields need not give an isothermal chart face by face. In normalized, physical-length coordinates \(W=(p,H/c)\), suppose the mapped faces form a positively oriented global chart and let \(s_1\ge s_2>0\) be the two singular values of \(DW\) with respect to the physical triangle metric. The pushed-forward physical area density is \(\sigma=1/(s_1s_2)\); the physical metric in the chart is \(\sigma A\), where \(A\) has determinant one and eigenvalues \(e^{\pm d}\) with \(d=\log(s_1/s_2)\). For the canonical translation and normalized-height rescaling with derivative \(\operatorname{diag}(1,\alpha)\), the relative Gram eigenvalues are bounded below and above respectively by
\[
 (\sigma_t/\sigma_0)e^{-(d_0+d_t)}\min(1,\alpha^2),\qquad
 (\sigma_t/\sigma_0)e^{d_0+d_t}\max(1,\alpha^2).
\]
The two target quantities are evaluated at the registered point. This follows by Rayleigh quotients and applies almost everywhere on the common refinement of the two face maps. A folded harmonic chart needs repair before this interpretation. Even a zero residual in all finite area coefficients contains no information about the remaining distortions unless the true charts are conformal or these factors are controlled. Rigid physical velocities must annihilate the geometric moment derivative. Uniform scaling with fixed reference \(L\) leaves \(K,C,H,p\) fixed and sends each moment derivative to twice that moment per unit scale; this last identity is a check on the physical area factor. Centered differences on independently re-solved states and the two real transpose dot products, at the physical and site levels, are necessary numerical cross-checks for an implementation.
