# A primal and two flux comparisons can enclose the complete closed-sphere rotational price on one physical surface

Use the reflected upper physical disk \(\Omega\) and its actual positively oriented Green potential \(u\), with equator value zero and one unit logarithmic pole. Write \(w(v)=\operatorname{sech}v\), \(*\) for the Hodge star on physical one-forms and
\[
A(v)=w(v)\,*dv/|dv|_g.
\]
At zeros of the trial derivative choose \(A(v)=0\). For \(u\), its normalized conformal disk coordinate has nonzero derivative off the pole. The upper Neumann problem for \(A(u)\) represents the entire reflected-sphere objective. In the normalization of the [full physical price](R940-the-full-round-sphere-price-and-its-physical-adjoint-include-the-true-analytic-pole-and-waist-for-arbitrary-interior-traces.md),
\[
\sqrt{J_{\mathrm S}}=\sup_\phi \frac{\int_\Omega\langle A(u),d\phi\rangle_g\,dA_g}{\|d\phi\|_2},
\]
where \(\phi\in H^1(\Omega)\) with nonzero gradient and either overall sign is allowed.

Let \(v\) have zero waist trace and the same logarithmic singularity as \(u\). Require \(v-u\in H^1_0(\Omega)\). Across any artificial inner circle the two pieces of \(v\) must have the same trace. An angular Fourier approximation truncated differently on the two sides requires a conforming correction before it can be used here. Let \(Z\) be any physical flux one-form with the same distributional source as \(du\) on test functions vanishing on the waist, and with \(Z-dv\in L^2\). One choice is the appropriately oriented rotated differential of a degree-one circle coordinate on the punctured disk, with the correct pole singular part. Smooth single-valued corrections can improve this flux. With \(\delta=\|dv-Z\|_2\) one has \(\|d(v-u)\|_2\le\delta\): the source cancels in \(Z-du\), whose pairing with \(d(v-u)\) vanishes by density. This deals with the common pole distribution before testing with an \(H^1\) function. Let \(C_D\) be any Dirichlet Poincaré constant for the physical upper disk.

For \(b>0\) let \(B=\{w(v)>b|dv|_g\}\). Its contribution can be bounded by the computed weight \(e_B=\|w(v)1_B\|_2\), even if the trial has stationary points. The elementary normalized-vector inequality with denominator \(|dv|\), the bound \(|w'|\le1/2\), and the trivial bound two for the difference of two unit directions give
\[
\|A(u)-A(v)\|_2\le (C_D/2+2b)\delta+2e_B=:\varepsilon.
\]
No speed lower bound for the **unknown** true Green solution enters this inequality.

For every \(\chi\in H^1(\Omega)\) with constant equator trace, \(\int_\Omega\langle *d\chi,d\phi\rangle=0\) for every \(\phi\in H^1(\Omega)\). Consequently
\[
 \max\left(0,\frac{|\int_\Omega\langle A(v),d\phi\rangle|}{\|d\phi\|_2}-\varepsilon\right)
 \ \le\sqrt{J_{\mathrm S}}\le\
 \|A(v)-*d\chi\|_2+\varepsilon .
\]
This upper enclosure only needs an integrated error and a divergence-free comparison. For exact physical values the infimum of the upper first term over such stream functions equals the norm of the gradient projection of \(A(v)\), by the disk Hodge decomposition. A fast feasible choice uses \(\chi=\int_0^v h(t)\,dt\) with a bounded trial profile. Its first-term square is the integral of \((w(v)-h(v)|dv|)^2\). Coarea gives its minimizing measurable level profile \(h(t)=w(t)\operatorname{length}\{v=t\}/\int_{v=t}|dv|\,ds\) for regular nonempty levels. Any bounded piecewise-constant approximation defines an admissible continuous stream via its primitive. Its upper bound is independent of a potential Neumann-solver stopping error.

All quantities are for one true physical metric and consistent orientation. In the exact normalized chart, \(C_D\le M/\sqrt2\) if \(P\le M\), by odd reflection across the waist and the first round eigenvalue two. A rigorously bounded alternative chart metric can also supply a numerical Poincaré constant. Approximate Green tests on polyhedral meshes require comparison with the curved surface and upper quadrature/flux enclosures. A small numerical dual residual alone supplies neither this comparison nor a bound for the exact continuous \(J_{\rm S}\). The [three-mark compactness result](R940-a-uniform-physical-normal-tube-and-three-separated-marks-bound-the-normalized-sphere-density-and-the-real-seat-clock.md) distinguishes the uniform existence of these budgets from an explicit certificate for an individual surface.
