# New real eight-component bounds from the positive meridional collars

At the R607 rotation lock, 324 more whole elements of the R618 response satisfy the .001 R600 criterion. All 403 elements with measured jets that still exceeded this threshold in the first signed-graph layer entered the calculation. Of the 2,319 elements in that layer, 2,240 now meet it. The separate element 2032 brings the total with a real eight-component certificate to 2,241. [First signed-graph layer](2026-12-09-e68bc6c3-R618-real-material-jets-on-118-elements.md).

The 79 remaining elements from this layer are 0–1, 11–12, 16, 22, 27, 33, 38, 85–140, 142–144, 149, 154, 160, 165, 396–399 and 4116–4118. On element 11 the radial and mixed Hessian bounds are .000633856 and .001180167. At 4116 they are .003718286 and .034047581, and at 4118 they are .003835560 and .004875951. The original south and north cut traces meet their separately certified bounds. Another 1,799 elements still require their two graph prices. All counts use the complete physical real-angle jets on the full element. [Original polar cuts](2026-12-09-e68bc6c3-R618-two-physical-cut-energy-budgets.md).

## Positive-interval pressure

Take a closed interval of certified cells lying entirely in one positive collar, away from the supports of the cutoff and the nonconstant metric. Let \(A,E,D\) denote the actual compressed principal multipliers and \(P\) the projection onto the 355 physical orders. For fixed positive numbers \(a,d\), put \(p=P(Ah_\tau+Eh_\theta-f_P)\), \(r=P[f_P-(A-a)h_\tau-Eh_\theta]\), \(s=P[f_A-Eh_\tau-(D-d)h_\theta]\), and \(v=P(f_V-Vh)\). The frozen scalar equation is \(a(-\partial_\tau^2+n^2 d/a)h_j=-r_j'+v_j-in s_j\), in the complex Fourier convention \(n=3j\). In these collars \(f_P=f_A=0\). Keep the actual metric and frozen-profile value terms in \(f_V\).

Use coordinates \(0\le t,\sigma\le L\) on the interval, \(k=|n|\sqrt{d/a}\), and \(G=\sinh(k\min(t,\sigma))\sinh(k[L-\max(t,\sigma)])/(k\sinh(kL))\). Write \(B_j\) for the homogeneous solution between the two actual height traces. The distributional derivative of \(G_\sigma\) in \(t\) equals \(\delta_t-K\), where
\[
 K(t,\sigma)=k\cosh(k\min(t,\sigma))\cosh(k[L-\max(t,\sigma)])/\sinh(kL).
\]
The integral of \(K\) in \(\sigma\) is one. For \(n=0\), \(B_0\) is affine, \(G=\min(t,\sigma)(L-\max(t,\sigma))/L\), and \(K=1/L\). Thus the full continuous pressure has the representation
\[
 p_j(t)=a B'_j(t)-\int K(t,\sigma)r_j(\sigma)\,d\sigma+
          \int G_t(t,\sigma)[v_j(\sigma)-in s_j(\sigma)]\,d\sigma.
\]
The weak test used to derive it is \(G(t,\cdot)\), which belongs to \(H^1_0\). Differentiation takes place after the height identity, and the point contribution from \(r\) cancels in \(p=a h_\tau-r\). In the optional narrow-Hessian splitting the term \(-A q_{\tau\tau}\) in the physical value source is integrated by parts over the complete frozen interval. Since the Dirichlet kernel is identically zero at either source endpoint as a function of interior \(t\), \(G_t\) has zero source-end trace there. The mixed derivative of \(G\) leaves a point \(P(Aq_\tau)(t)\), the \(K P(Aq_\tau)\) integral, and the \(G_t P(A_\tau q_\tau)\) integral. The Codazzi estimate already used in the physical radial equation prices the last coefficient. Take the smaller complete value-source bound from this splitting and the original physical determinant bound.

For each original cell, the retained time polynomial and its continuous radial complement give separate \(L^2\) bounds for \(h_\tau\) and \(h_{\tau\theta}\). The local multipliers and their angular commutators then bound \(r,s\) and their angular derivatives. Apply Cauchy–Schwarz to the physical sine/cosine coefficients with masses \(m_0=1,m_j=1/2\) and the cell \(L^2\) time integral. The two actual cut values use their independent \(1.01^j\) trace sums. At an interior end the stored height, angle and second-angle estimates apply at that node. For every target coordinate the nonnegative exponential kernels and their squared source-cell integrals are bounded on four target and four source subintervals. The two pressure bounds can each select among four interval lengths.

For sup estimates split a principal multiplier into its frozen scalar, its stored real trigonometric polynomial, and its compressed residual. The finite projection of a bounded function has sup norm at most \(1+\log(709)<8.63\) times its sup norm by integrating the Dirichlet kernel majorant \(\min(709,\pi/|x|)\). An operator-norm residual contributes at most \(\sqrt{709}\) times that error to the finite sup estimate. Where the resulting lower inverse denominator is positive, compare \(D\) with \((d/a)A\) in the radial Hessian equation. The constant multiple acts directly on the complete angular Hessian. Keep the oscillatory coefficient difference, both scalar ports, the known narrow Hessian, and the separate polar tail. All estimates apply on the original entire open target element.

The original meridional mesh, real scalar and two parameter bounds, and the existing zero-trace energy estimates are used unchanged in each calculation. The complete arrays give the two selected widths and pressure bounds as well as all eight physical components. The script and the 16 identified outputs provide the executable calculation. [Dirichlet kernel and physical pressure](r508_physical_material_integral/material_terminal_positive_green_pressure.py) · [All 16 computations](https://github.com/Rogerhu12/math-research-public/actions/runs/48213961462).

| Part | Job | Artifact | ZIP SHA256 |
|---:|---:|---:|---|
| 0 | 147996924814 | 16240399676 | f3c613494e6f52700a4e70d9ef59db35b3e793cf20604322da4793701996fbe7 |
| 1 | 147996924892 | 16241992251 | 7c39bd5811a6eb8dc7c35311f48d5dd8e3e762abbaef0f82023554d385073f25 |
| 2 | 147996924778 | 16241872350 | fdd42b997f66b4f4f857c6081af004dcc06f124c733a98585cbeba082f79b9bb |
| 3 | 147996924852 | 16241293454 | 6594f688aaee16e87ea453c06fd85912066c9546979f40c1822a2fa840b13407 |
| 4 | 147996924951 | 16242064660 | f7e0cc416f965e1d1a7f57d7d433dc586b4b035ae45f5fec131d43dea3d5ec69 |
| 5 | 147996924906 | 16242313983 | 2e63ead7adec4aed1a2f8c5356e5414e6a4f245c3168589c644b8d4b83b030ec |
| 6 | 147996924839 | 16242234545 | b249978e23a27b2bc2e0b15869d48d40fd64354ce2047efafc49ddbdbaf9175d |
| 7 | 147996924842 | 16241782693 | 516536376e302c378ccf9360946d8edb85514318cdb79e69ff44d14e31dadd8f |
| 8 | 147996924755 | 16241837756 | 168a95c364bc4c214d5ed4294d31088fdf79c1bfea09479e495f2edaba0fefd6 |
| 9 | 147996925078 | 16241513544 | 8d56e51a3b863afef8e106868946bf4d758e4130a60cb1b3033d3c13dbc861c7 |
| 10 | 147996924847 | 16243000078 | a4f5629080a1baf786e6e6ade3a243d7339d6b980244568938b13eaaea992b6e |
| 11 | 147996924750 | 16241897629 | 283f47b8350b76d913c41f70abc935717ea4a007898302842b12cce5c592fe40 |
| 12 | 147996925363 | 16242815647 | 0851fa90cce152841af256fe59d50e796421e9eb0ec077ed90e66ee1f031b756 |
| 13 | 147996926951 | 16242214953 | 82f331a56816f8bf0370cc106c0a0e822dd17322b409ec53cec0bded96ed0fa3 |
| 14 | 147996927297 | 16242790781 | 35cbb112938b29b76669f388da18d23145ca1d6d71b87e514c39a23eb11f143e |
| 15 | 147996927092 | 16243150356 | 0a460fe713c6414d743a608a1307d56cf5d560a3ab50a131baffce7dca8f6c0d |


## Subtracting the known field in the positive collars

A second estimate certifies 69 of the 79 remaining elements in this layer. This gives 2,309 of the 2,319 elements, and 2,310 with the independent certificate on element 2032. The ten outstanding indices in this layer are 85, 86, 88, 396–399 and 4116–4118. On the complete first element the real bounds for \((H_{ss},H_{s\theta},H_{\theta\theta})\) are \((.000928617,.000258276,.000628011)\). On element 11 they are \((.000602456,.000261786,.000560915)\). On complete element 4118 they are still \((.003834015,.004257662,.002439479)\). The real-angle calculation covers every time and physical angle of each passing element.

Fix the actual collar metric and write \(q=v_A-v_b\), including the complete polar lift. The field differential of the scalar Gauss numerator at the new field satisfies
\[
 F_A-D_vF_A[q]=F_{g_A}(v_b)-\det H(q)-K|\nabla q|^2 .
\]
Indeed, the two Hessian factors and the mixed entry depend affinely on \(q\). The quadratic part of \(-KW\) is \(K|\nabla q|^2\). Subtracting the differential at the final field reverses the entire quadratic part. Differentiating \(J=W^{-3/2}\) adds \(3F_ADW_A[q]/(2W_A)\) inside the resulting bracket for \(FJ\). Price \(F_{g_A}(v_b)\) by the genuine original \(1.885\,10^{-9}\) bound and the constant metric scaling in the collar. Keep the separate scaled metric and frozen-profile output terms.

Apply the Dirichlet formula above to \(x=h-Pq\). Add the actual \(q\) trace, first derivative and second angular derivative allowances at both ends of each interval. Subtract the complete field differential first and return \(B_A(I-P)q\) as all three weak sources. Its only nonzero angular tail in these collars comes from the polar restoration on the first and last elements. With the stored width \(s=.015\) in \(X=3\theta\), two shifted Parseval bounds give a factor \(\sqrt2e^{-355s}\) for each tail in \(L^2_\theta\). Summing the positive and negative coefficient tails gives the factor \(2e^{-355s}/\sqrt{1-e^{-2s}}\) for the corresponding point bound. Return \(Pq\) at the evaluation point. The radial Hessian uses the original projected equation with the improved slope and mixed derivative. The three parameters, polar boundary terms and unrestricted radial complement remain included through the original response and trace measurements. [Centered source and actual polar prices](r508_physical_material_integral/material_terminal_positive_centered_pressure.py) · [Physical cut extension](2026-12-08-e68bc6c3-R606-explicit-polar-family.md).

[Run 48217106680](https://github.com/Rogerhu12/math-research-public/actions/runs/48217106680) contains the eight complete outputs.

| Part | Job | Artifact | ZIP SHA256 |
|---:|---:|---:|---|
| 0 | 148007632911 | 16243497954 | fad3445f4cb7594da6a102dfad49f43603be506a0eb778c20cd276ed56a7dcfa |
| 1 | 148007632627 | 16243721607 | 1a35fd544474f335ef44a36157e815ae58b15134a16294ab7923de2e27edaffa |
| 2 | 148007633079 | 16244091236 | 3601652e467a2871e7ec1541e466b6a1694193c0ff6854f8667c0e3dd174554b |
| 3 | 148007632866 | 16244635161 | 1426064c562495ea06df160fced9629ee512f04372950c1cc5b4e80d35aec1c8 |
| 4 | 148007632865 | 16243591740 | 37e61253b496b5532bd09aa5e9d2986577473e677aa09e41a5655f5d9b61d4a0 |
| 5 | 148007632970 | 16243721732 | 35190174bf6dccb61b31009539d7ceeaf4bb4b9e6631a3cdd885de6df6737b36 |
| 6 | 148007633001 | 16243558154 | 3d2aa3f9c03155e02fc16eb5d51946c7ab669071c8e8d8b97b139a289086177d |
| 7 | 148007632930 | 16244290874 | 4df2bb894173a776b895ad3a1dd93870b3bf5374615aa4ffbfdafc25ecf297ed |


## Robin comparison at the two physical cuts

Five further whole elements, 85, 86, 396, 397 and 4118, meet the real eight-component threshold .001. The exterior north element 4118 has radial, mixed and angular Hessian bounds .000401709, .000081675 and .000080520. Thus 2,314 of the 2,319 elements in this layer pass, and element 2032 brings the number independently verified to 2,315 of 4,119. For 88, 398 and 399 only the radial Hessian bound still exceeds the threshold (.001005892, .004036320 and .005511029). For 4116 and 4117 the mixed Hessian bounds are .034047581 and .003298050.

Take inward distance \(t\) from either genuine cut to an interior section \(L\). Write \(n=3j,\ k=|n|\sqrt{d/a}\) for the positive diagonal comparison, and \(p=ax'-r\) for the radial pressure. The Fourier equation \(a(-x''+k^2x)=-r'+v-in s\) has the physical condition \(p(0)=a_e|n|x(0)+e\). Here \(a_e=.225620999\) south or .143429934 north. Put \(u(t)=\cosh kt+\rho\sinh kt,\ \rho=a_e/\sqrt{ad}\). The height kernel and the regular part of its mixed derivative are
\[
 G(t,s)=\frac{u(\min(t,s))\sinh(k(L-\max(t,s)))}{k u(L)},\qquad
 G_{ts}=\delta_{t=s}-\frac{u'(\min(t,s))\cosh(k(L-\max(t,s)))}{u(L)} .
\]
Consequently the free height at \(L\) has multipliers \(u(t)/u(L)\) and \(au'(t)/u(L)\) for height and pressure. The cut error has multipliers \(-G(t,0)/a\) and \(\cosh(k(L-t))/u(L)\). Integrating by parts in \(s\) prices the \(r\) load by \(G_s/a\) for height. In the pressure expression the diagonal delta cancels the subtracted \(r\). The zero mode uses \(G=L-\max(t,s)\) and retains the physical cut mean.

Use the full polar error \(.00015\|h_S\|_{H^{1/2}}\) or \(.00012\|h_N\|_{H^{1/2}}\), with the northern metric term \(3.4432437\,10^{-5}|16\,\delta\eta|\) paid in angular \(L^2\). For the comparison after subtraction of the known field, subtract its actual radial and mixed flux and restore \(a_e|D|Pq\) at the cut. The complete four-component kernels above act on all 355 angular coefficients. The restricted radial energy, continuous body loads, cut means and interior traces have the prices proved above. The implementation takes the minimum of proved comparisons on each of the ten remaining elements. The artifact contains all eight bounds for each element. [Calculation at the original physical cuts](r508_physical_material_integral/material_terminal_physical_robin_height.py), [run 48219152103](https://github.com/Rogerhu12/math-research-public/actions/runs/48219152103).

| Elements | Job | Artifact | ZIP SHA256 |
|---|---:|---:|---|
| 85, 86 | 148014569714 | 16244746526 | 496b655918ad2ded76f24fc3aa164e60ca6e89893ce67d36d3bc45b8eebb7d44 |
| 88, 396 | 148014569637 | 16243753929 | 2d7c2c6969e9849f67aaae1e89e40c83c526fda8c663b5ec9a88e7069026bf82 |
| 397, 398 | 148014569650 | 16244502235 | 16fa5f8af988f17bb8ef7f18a42b0471e8daa820fc1b5fb88721571e03253ef0 |
| 399, 4116 | 148014569399 | 16244827640 | 8117385a4ceeb6517fbc5ffc553498d9d3bd8e24529a382e6a3532fd7cdab8e6 |
| 4117, 4118 | 148014569743 | 16244457561 | 88020d85f3f93245807326fb078e35d6fe8f7940e356d4aca3fbaaf678383074 |
