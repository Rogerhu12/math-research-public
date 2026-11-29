# R888. Both marked boundary circles as loads for an actual change of the physical connector

The two lips of the R873 shell each have material domain \(A=[0,1]\times\mathbb R/(2\pi\mathbb Z)\). The two copies of the angular coordinate on \(\partial A\) have separate labels. The Cartesian surface of Run96 defines \(g_0\) at phase zero and \(g_t\) at the same labels at every later phase. Both marks remain fixed under the Run98 material registration. We use a family of boundary measurements to change the Cartesian surface itself. The shape gradients below include the derivative of the physical phase-zero surface wherever its static coefficients change.

## 1. An intrinsic physical response, including its sensitivity to local area

Let \(g\) be a uniformly positive continuous metric on the closed annulus. Write \(b=\sqrt{\det g}\) and \(A_g=b g^{-1}\) in the fixed periodic coordinates \(x,\psi\). For \(\mu\ge0\) and separately prescribed real traces \(h=(h_0,h_1)\in H^{1/2}(\partial A)\), put
\[
 Q_{\mu,g}(h)=\min_{u|_{\partial A}=h}
  \int_A (Du)^TA_g Du+\mu b u^2 .
 \tag{1}
\]
The minimizer is unique. Subtract any extension of the trace and use the Poincaré inequality on functions vanishing at both rims. The resulting coercive bilinear form gives a unique weak solution. Its dependence on the trace is linear. We use \(E_{\mu,g}(h,k)\) for the polarized form, obtained by inserting the two respective minimizers into the integral. At \(\mu=0\), a common constant on both rims spans the kernel. A constant on just one rim is a genuine cross-rim load. At positive \(\mu\) the form is strictly positive on all nonzero traces.

A boundary-fixing \(C^1\) diffeomorphism carries the competitors in (1) bijectively to the competitors for its pulled-back metric. Change of variables in the energy and area gives
\[
 E_{\mu,\Phi^*g}=E_{\mu,g}.
 \tag{2}
\]
Its smoothness here suffices for the variational formula. To produce the desired surface family we use actual spatial \(C^2\) reparametrizations and preserve their whole marked boundary jets as in R886 and Run98. Equation (2) remains valid independently on each complete lip. For the classical zero-screening change of variables see Greenleaf, Lassas and Uhlmann, *Mathematical Research Letters* 10 (2003), pp. 685–686, equations (4)–(6). [Primary article](https://www.intlpress.com/site/pub/files/_fulltext/journals/mrl/2003/0010/0005/MRL-2003-0010-0005-a011.pdf)

For \(g_s=e^{2s f}g\) in dimension two, \(A_{g_s}=A_g\) and \(b_s=e^{2sf}b\). The first variation proved below gives
\[
 \left.\frac{d}{ds}E_{\mu,g_s}(h,k)\right|_{s=0}
       =2\mu\int_A f\,u_hu_k\,b .
 \tag{3}
\]
The zero-screening measurements therefore discard a genuine shape variable. Positive screening measures its signed correlations with the actual solutions in the interior. For the trace \(1\) on both rims, the minimizer at \(\mu=0\) is the constant 1. Subtracting that function in the weak equation shows \(u_{\mu,1}\to1\) in \(H^1\) as \(\mu\downarrow0\). Testing the weak equation against the zero-trace function \(u_{\mu,1}-1\) gives \(Q_{\mu,g}(1)=\mu\int_A b u_{\mu,1}\). In particular \(Q_{\mu,g}(1)/\mu\to\int_A b\). We also take the actual total area as a separately differentiated component at all levels.

## 2. The tolerance paid by any marked material registration

Assume that a marked registration attains
\[
 (1-\epsilon)g_0\preceq \Phi^*g_t\preceq(1+\epsilon)g_0,\qquad 0\le\epsilon<1 .
\]
In a \(g_0\)-orthonormal frame the two metric eigenvalues are \(a,c\in[1-\epsilon,1+\epsilon]\). The area factor is \(\sqrt{ac}\); the relative conductivity eigenvalues are \(\sqrt{c/a}\) and \(\sqrt{a/c}\). Put \(d=\sqrt{(1+\epsilon)/(1-\epsilon)}\). Thus for every finite family of boundary loads the true matrix inequalities are
\[
 c_\mu E_{\mu,0}\preceq E_{\mu,t}\preceq d E_{\mu,0},\qquad
 c_0=d^{-1},\quad c_\mu=1-\epsilon\ \ (\mu>0).
 \tag{4}
\]
Indeed the lower and upper energy comparisons hold for every competitor before taking its minimum. Use (2) on the second physical metric. The area ratio of each complete marked lip lies in \([1-\epsilon,1+\epsilon]\). This argument covers all angular and radial relabelings that fix both marked circles pointwise. It makes no assumption that the fixing extends conformally across a collar. Values at \(\epsilon=10^{-6}\) apply directly to the required physical Gram comparison.

A violated exact inequality in (4) at even one phase requires a change in the physical metric. It cannot be remedied by further fitting that phase's material map. Agreement of finitely many forms supplies specific shape equations and a physical readout. The final pointwise Gram, signed normal tube, grip and unmarked shape distance still require their own measurements.

## 3. Upper and lower bounds on the same continuum response

Every linear trial extension with the correct traces supplies an upper matrix \(U\) by evaluating (1). For a periodic flux \(p\in H(\operatorname{div};A)\), put \(C(p,h)=\int_{\partial A} h\,p\cdot\nu\), using the signed lower and upper boundary fluxes in material coordinates. When \(\mu>0\), integration by parts and completion of squares yield
\[
 Q_{\mu,g}(h)\ \ge\
  2 C(p,h)-\int_A\left(p^T A_g^{-1}p+
                 \frac{(\operatorname{div}p)^2}{\mu b}\right),
 \tag{5}
\]
with both nonnegative costs inside the same integral. At \(\mu=0\) use a divergence-free flux and omit the last integral. To verify (5), use \(C(p,h)=\int Du\cdot p+u\,\operatorname{div}p\) for each admissible extension. Bound both products by their respective quadratic squares, then minimize over \(u\).

Maximize (5) on a single fixed linear flux space for every load. If \(D\) is its positive cost matrix and \(C\) its matrix of trace pairings, the resulting response is \(L=C^T D^{-1} C\), and \(L\preceq E\preceq U\). Linearity of the optimized flux gives this full matrix ordering on arbitrary real combinations of the specified traces. For \(\mu=0\), the fluxes \((c+\chi_\psi,-\chi_x)\) are exactly divergence-free for periodic \(\chi\), including a freely chosen constant radial flux \(c\). Keeping the independent \(c\) is essential for the mean cross-rim trace. The constant scalar \(\chi\) contributes no flux and is removed. For \(\mu>0\), both components of \(p\) can have independent periodic coefficients. Their represented divergence enters the cost at its actual value.

With exact integrations, positive eigenvalues in either \(L_t-d U_0\) or \(c_\mu L_0-U_t\) therefore disprove the specified tolerance for the tested metrics. One can also lower bound the best possible Gram error by varying \(\epsilon\) in (4), with the same matrices. Positive quadrature approximations need independent continuum integration bounds before a numerical sign becomes such an exclusion. The Run100 measurements keep the primal and dual spectra, their gaps, and the signed physical excesses at \(10^{-6}\); they identify them as finite computations.

## 4. Cartesian derivative on the same frozen physical family

Consider a differentiable change of the Cartesian coefficients within the open domain of regular physical fields. For fixed coordinates, set \(Z=(F_x,F_\psi)^T\) with rows in \(\mathbb R^3\), so \(g=ZZ^T\). Then
\[
 \delta g=(\delta Z)Z^T+Z(\delta Z)^T,\quad
 t_g=\tfrac12\operatorname{tr}(g^{-1}\delta g),\quad
 \delta b=b t_g,\quad
 \delta A_g=t_g A_g-b g^{-1}\delta g\,g^{-1}.
 \tag{6}
\]
A fixed trace has a tangent solution with zero trace at both boundaries. The weak equation for its two unperturbed solutions cancels both tangent-solution terms. Consequently
\[
 \delta E_{\mu,g}(h,k)=
 \int (Du_h)^T\delta A_g Du_k+\mu\,\delta b\,u_hu_k .
 \tag{7}
\]
An elementary justification works with continuous bounded coefficients. Subtract the two weak Dirichlet equations and use coercivity on the zero-trace space to bound the solution difference by a constant times the coefficient difference. Test the polarized energy difference using these solutions; the part quadratic in their difference vanishes after division by the variation parameter. This proves (7) for an actual differentiable \(C^0\)-metric curve. The corresponding formula is exact for a fixed finite Galerkin space and fixed quadrature as long as its stiffness matrix remains positive definite. There the weak equation is precisely the finite stationarity equation. The area derivative is \(\int \delta b\).

For any symmetric response cotangent \(Y\) on the trace columns, stack the actual solution gradients in \(G\) and values in the row \(v\). The local cotangents to \(A_g,b\), before the quadrature weight, are \(P=GYG^T\) and \(m=\mu vYv^T\). Formula (6) gives
\[
 N=\tfrac12(\langle P,A_g\rangle+mb)g^{-1}-b\,g^{-1}P g^{-1},
 \qquad \delta_Z E^*[Y]=2NZ .
 \tag{8}
\]
The cotangent of the direct area term is (8) with \(P=0\) and its chosen scalar \(m\). A fixed flat reference for normalizing the load matrices has no shape derivative. Equation (8) includes the volume dependence at the same physical sample as the tangential one. In a rescaled coordinate \(x=l/L\), multiply the Cartesian \(F_l\) row by \(L\) in the forward map and multiply its returned cotangent by \(L\) in the transpose map.

For the response difference at time \(t\) and at time zero, the actual shape derivative is (7) evaluated at \(F_t\) **minus** (7) evaluated at \(F_0\). The single physical word contains common static controls. The phase-zero cotangent accumulates the negative of every phase cotangent before the corresponding real five-arc Cartesian transpose. The physical endpoint moment constraints, donor geometry, and Cartesian two-jets are inherited from the same Run96 representation in both directions. A fresh independent initial target for each phase would give a different derivative and a different problem.

## 5. What a finite physical correction achieves

For finitely many phases and loads, collect the normalized response differences and the relative flat-reference area differences in \(R(z)\), using a single physical static and temporal coefficient vector \(z\) for both lips. Along with the signed normal-flow terms and actual Gram residuals of R876 and the Run96 shell, the matrix-free least-squares update uses (7) and (8). For a direction \(w\) with \(R(z)\cdot D R(z)w<0\), Taylor's definition supplies a positive interval of true descent for the squared response cost. More quantitatively suppose on \(\|h\|\le r\) that \(\|DR(z+h)-DR(z)\|\le M\|h\|\). Then
\[
 \|R(z+h)\|\le\|R(z)+DR(z)h\|+\tfrac12 M\|h\|^2 .
\]
If a right inverse \(T\) of \(DR(z)\) exists on the chosen independent residual coordinates, let \(a=\|R(z)\|\), \(B=\|T\|\). When \(2Ba\le r\) and \(2MB^2 a<1\), the map
\(y\mapsto -R(z)-[R(z+Ty)-R(z)-y]\)
is a contraction of \(\|y\|\le2a\) into itself. It yields one physical word with exactly those selected response differences zero. The conditions are explicit and conditional. Neither an injectivity theorem for all inverse-boundary data nor a right inverse for these physical five-arc words is being assumed. A finite solve is evaluated by its actual new energies, the comparison between the registered and unregistered boundary responses, and its final three Gram and normal-pair measurements.

In this application the registered shell fixes both complete donor cores and both pairs of marked boundary circles. Run98's material displacement is a clamped quintic spline in the transverse coordinate and periodic Fourier series in the angle. Its exact-rational derivative-control bound gives a global lifted lower Lipschitz constant of \(1/50\) after the declared scale, so each represented material map is an actual \(C^2\) diffeomorphism. Thus the continuum invariance in (2) applies to this physical shell, including its complete cutoff and fitting regions. The terminal computation still compares all actual registered Cartesian jets with the true initial metric, and measures physical curvature and all normal pairs. The energy program moves the physical shape that these material maps act on. The README conclusion remains open.
