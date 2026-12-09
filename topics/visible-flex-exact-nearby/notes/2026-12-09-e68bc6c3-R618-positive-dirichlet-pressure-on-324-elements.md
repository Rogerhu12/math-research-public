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
