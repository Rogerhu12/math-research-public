# Complete exterior height response at a shrinking fourfold umbilic hole

Fix a strictly positive graphical closed subdisk of the fourfold R433 donor of material outer radius \(R\), with positive vertical normal. Denote its height by \(z_*\), metric by \(g\), and umbilic curvature at zero by \(H>0\). On \(\rho<r<R\) use this same physical metric. Prescribe \(z=z_*\) on the outer circle and the mean-free trace of \(z-z_*\) on the inner circle to equal \(\rho^2 b\), with \(b\) even, fourfold and of zero angular mean. Select the free inner additive constant by requiring the horizontal development period of the solution to equal the donor's.

For each sufficiently large fixed half-integer \(s\) there are \(\epsilon,C>0\), independent of small \(\rho\), such that this problem has a genuine local solution \(v=z-z_*\), twice continuously differentiable in \(\|b\|_{H^s}<\epsilon\). The mean-free outward-from-the-hole radial height derivative of the difference \({\cal D}_\rho(b)=P_{\ne0}\rho^{-1}\partial_r v(\rho,\cdot)\) maps \(H^s\) to \(H^{s-1}\). Its first two derivative norms are uniformly bounded, and
\[
 \big\|D{\cal D}_\rho(0)+|D_\theta|\big\|_{H^s\to H^{s-1}}=o(1).
\]
Thus the derivative at \(b\) differs from \(-|D_\theta|\) by at most \(o_\rho(1)+C\|b\|_{H^s}\). Conormal density in \(d\theta\), oriented outward from the hole and divided by \(\rho^2\), has linear limiting multiplier \(-H|D_\theta|\). Inner Hu Cauchy input, continuation beyond the outer Dirichlet circle, and quantitative shape on the complete modified disk require further arguments.

## Exact nonlinear period and residual

Use Hu's Darboux residual \(N(z)\) per unit Cartesian material area. Its derivative is \(L_z\eta=\operatorname{div}(A_z\nabla\eta)\), where in the Euclidean orthonormal polar frame \(A_z=E D^{-3/2}\operatorname{cof}(\nabla^2_g z)\). The density normalization matters. Hu's (3.10) differentiates the connection form into an exact one-form plus the rotated vector \(A_{z_t}\nabla V\) at every admissible \(z_t=z_*+tV\), even when \(N(z_t)\ne0\). Set
\[
 L=L_{z_*},\quad A_*=A_{z_*},\quad
 G(V)=\int_0^1(A_{z_t}-A_*)\nabla V\,dt,\quad
 F(V)=N(z_*+V)-N(z_*)-LV .
\]
Then \(F(V)=\operatorname{div}G(V)\) in distributions. The exact change of the period of this connection is the integral of \((A_*\nabla V+G(V))\cdot e_r\) with measure \(ds=r\,d\theta\), up to a common sign and normalization. For a solution with original angular period \(2\pi\), the developed opposite half-circuit velocities cancel by fourfold periodicity, giving translation closure too. [Hu, Proposition 3.1, (3.3)–(3.10)](https://hexagonmath.org/pdf/2611.00534v1#page=18).

Even if the Cartesian coefficients lack high derivatives across the original pole, \(A_*(t\,\cdot)\to HI\) in every fixed smooth norm on unit-scale annuli as \(t\downarrow0\). Adjoining \(r^2\) as a state, the R433 equations in \(\log r\) form a smooth autonomous ODE at the limiting equilibrium \((0,p_*,0,H,1)\). Iterated Lie differentiation gives convergence to zero of every positive-order \(\log r\) derivative of the state. The explicit scaled metric, slope and covariant Hessian formulas then suffice; the limiting Hessian is isotropic.

## Uniform nonlinear bound

Put \(k=s+1/2\in\mathbb N\), \(k\ge5\). Cover the annulus by overlapping dyadic bands of radius \(t\) and thickness comparable to \(t\), starting at \(\rho\) and ending with an outer band of comparable size to \(R\). The cover includes slightly enlarged bands with bounded overlap; both circular boundaries use fixed smooth charts after rescaling. For \(U_t(y)=U(ty)/\rho^2\) set
\[
 \|U\|_X=\rho^{-2}\|\nabla U\|_{L^2}
       +\sup_t \|\nabla_y U_t\|_{H^{k-1}(\mathrm{band})}.
\]
Use the space of even fourfold height fields with outer trace zero. At each fixed \(\rho\) this is Banach by ordinary Sobolev completeness. Inner trace means are free. Local height norms modulo constants are bounded by the corresponding gradient norms.

For \(V\) in a small \(X\) ball define \(U=T(b,V)\) by the linear variational problem with outer zero trace, mean-free inner trace \(\rho^2b\), and
\[
 \int A_*\nabla U\cdot\nabla\psi=-\int G(V)\cdot\nabla\psi
\]
for all \(\psi\) of outer trace zero and constant inner trace, including arbitrary such constants. Lax–Milgram applies on the gradient energy space for each fixed \(\rho\). A fixed radial cutoff of the harmonic exterior lift \(\rho^2\sum b_j(\rho/r)^j\cos j\theta\) costs at most \(C\rho^2\|b\|_{H^{1/2}}\) in energy norm. Test against \(U\) minus this lifting. Uniform ellipticity gives
\[
 \rho^{-2}\|\nabla U\|_2\le C(\|b\|_{H^{1/2}}+\rho^{-2}\|G(V)\|_2).
\]
The inner boundary condition in the weak equation is zero total flux of \(A_*\nabla U+G(V)\). This variational problem does not divide by the logarithmic capacity of the hole.

Use both expressions for the same nonlinear residual:
\[
 \rho^{-2}\|G(V)\|_2\le C\|V\|_X^2,\qquad
 \sup_t\|(t^2/\rho^2)F(V)(t\,\cdot)\|_{H^{k-2}}\le C\|V\|_X^2 .
\]
Indeed, \(A_{z_*+\tau V}-A_*\) is pointwise bounded by \(C\|V\|_X\) while \(\|\nabla V\|_2\le\rho^2\|V\|_X\). On each scaled band, in \(H^{k-2}\), the physical slope and Hessian increments cost at most \(C\rho^2t^{-1}\|V\|_X\) and \(C\rho^2t^{-2}\|V\|_X\). The scalar \(N\) is a smooth function of slope and Hessian with uniformly bounded scaled background coefficients. Its exact pointwise Taylor remainder starts at second degree. The Sobolev product estimate gives \(O(\rho^4t^{-4}\|V\|_X^2)\) before multiplication by \(t^2/\rho^2\), and \(t\ge\rho\). Bounds with one or both factors replaced by directions hold for the first and second derivatives. Higher smooth coefficient bounds yield continuity uniformly on a slightly smaller ball. The scalar remainder is taken directly to avoid differentiating the Hessians inside \(G\).

On each scaled band the strong equation for \(U_t\) is \(\operatorname{div}_y(A_*(t\,\cdot)\nabla_y U_t)=-(t^2/\rho^2)F(V)(t\,\cdot)\). The ordinary interior or Dirichlet-boundary \(H^k\) estimate on nested bands bounds its gradient \(H^{k-1}\) norm by its local gradient \(L^2\) norm, this source \(H^{k-2}\) norm and, at the inner boundary, \(C\|b\|_{H^{k-1/2}}\). To remove the inner constant, subtract the trace mean and apply Poincaré with zero boundary mean on the larger unit band. At interior bands subtract the volume mean, at the outer band use the zero trace. The local scaled \(L^2\) gradient is bounded by the global energy term above. Consequently
\[
 \|T(b,V)\|_X\le C(\|b\|_{H^s}+\|V\|_X^2),\qquad
 \|D_VT(b,V)\|_{X\to X}\le C\|V\|_X .
\]
The same proof bounds \(D_V^2 T\) uniformly. Contraction gives \(\|v\|_X\le C\|b\|_{H^s}\). The uniformly bounded resolvent of \(I-D_VT\) and differentiation of the fixed point equation give the first and second derivative bounds. The inner trace theorem for \(\partial_{|y|}v_\rho\) gives \(H^{s-1}\). Integration of \(C\rho^2\|b\|_{H^s}/r\) bounds the absolute height offset by \(C\rho^2\|b\|_{H^s}\log(R/\rho)\), which does not enter any derivative or period equation.

## Strong operator limit

At zero input denote the linear solution by \(U\) and write \(U^0=\rho^2\sum b_j(\rho/r)^j\cos j\theta\), \(j\in4\mathbb N\). Take a fixed cutoff \(\chi\) equal to one on \(r<R/3\) and zero near \(R\). For \(\rho<r<\eta<R/3\) compare the two tensors \(A_*,HI\). On \(r>\eta\), the energy norm of \(U^0\) divided by \(\rho^2\) is bounded by \(C(\rho/\eta)^4\|b\|_{H^{1/2}}\) by angular orthogonality and the lowest nonzero frequency four. This bound also pays for the cutoff derivative. Test with \(U-\chi U^0\), which has constant inner trace. The uncut harmonic field has zero total inner flux and its weak equation accepts this same test, extended as zero beyond \(R\). Thus
\[
 \rho^{-2}\|\nabla(U-\chi U^0)\|_2
 \le C\{\sup_{r<\eta}|A_*-HI|+(\rho/\eta)^4\}\|b\|_{H^{1/2}} .
\]
Put \(\eta=\sqrt{\rho R}/2\). On the inner rescaled band \(1<|y|<3\), the difference divided by \(\rho^2\) has constant inner trace and solves the equation with scalar source \(-\operatorname{div}_y[(A_*(\rho\,\cdot)-HI)\nabla_y(U^0(\rho\,\cdot)/\rho^2)]\). The harmonic lifting is \(H^k\) there with norm \(C\|b\|_{H^{k-1/2}}\) by its Fourier formula. The coefficient error tends to zero in all needed smooth norms. The nested boundary estimate above now gives \(o(1)\|b\|_{H^s}\) for the difference of the complete radial derivative at \(|y|=1\) in \(H^{s-1}\). The harmonic radial derivative is exactly \(-|D_\theta|b\). Multiplication by \(A_*(\rho\,\cdot)\) gives the corresponding limiting linear conormal density.
