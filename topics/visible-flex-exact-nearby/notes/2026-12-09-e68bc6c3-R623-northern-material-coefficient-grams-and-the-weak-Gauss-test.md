# The true northern coefficients and polar map on all 355 material traces

For each of the four installed material trace weights \(K\), let \(u=K^{1/2}c\), \(\|c\|_2\le1\). The north-turn Dirichlet values are \(\sum_{j=0}^{354}u_j e_j\), where \(e_0=1,\ e_j=\sqrt2\cos(3j\theta)\). Let \(L(u)\) be the corresponding linear combination of the 355 stored P4 extensions from the fixed northern FACE to the original outer cut. Use the actual regular polar extension of the cut value. In the following table, the norm is the dual of the full zero-turn energy at R607. The first three columns split the body by *test-energy slot*. The joint column uses their common quadratic form. The last column also includes the near-turn angular integration, the weak Gauss test, and the constant and oscillatory polar terms.

| \(\rho\) | Ray | Radial | Angular | Value | Joint body | Polar mean | Total true-minus-model |
|---|---:|---:|---:|---:|---:|---:|---:|
| \(4.79154174\,10^{-10}\) | 4 | .006885 | .769504 | 3.098706 | 3.099085 | 4.641882 | 7.741161 |
| \(4.79154174\,10^{-10}\) | 9 | .006877 | .773153 | 3.094967 | 3.095345 | 4.636306 | 7.731845 |
| \(2.43\,10^{-10}\) | 4 | .007184 | .830414 | 3.233623 | 3.234019 | 4.843915 | 8.078140 |
| \(2.43\,10^{-10}\) | 9 | .007177 | .833422 | 3.230284 | 3.230679 | 4.838939 | 8.069824 |

The zero-node radial and full-\(H^1\) complement kernels give totals below .00001074336 each. The pressure pairing still involves the signed residual of the 709-cubic model and the interval between FACE and the true turn. The estimate above covers all differences in the body coefficients on the fixed positive annulus and in the polar map on its far cut. It allows arbitrary angular orders in the true zero-turn test, including its mean. Cauchy–Schwarz pairs it with the energy residual of either high input or a linear combination of those inputs. The original phase, parameters, gauges and remaining matching blocks retain their respective equations.

## Energy slots on common physical intervals

In the radial orientation from the cut toward the true turn write \(d=-D,\ c_0=-S/D\), with the appropriate drift sign in \(E_z=z_x+c_0z_\theta-\zeta z\). The R614 supersolution \(f\) is radial, normalized to one at the cut and greater than .2326. Its logarithmic derivative in the oriented variable has modulus below 3.043. For a zero-turn test, the part of the energy used here simultaneously controls
\[
 \int d|E_z|^2+\ell |z_\theta|^2+.00277\,d|z|^2 .
\]
The zero-turn upper trace estimate in the first \(10^{-5}\) is
\(\|z(t)\|_2\le1.2\sqrt{(t+4\,10^{-12})/.05}\,\|z\|_E\),
where \(t\) is distance from the fixed FACE. All test and trial angle norms use \(d\theta/(2\pi)\). The free polar disk, the original physical conormal and all angular intermediates enter this energy. [R614](../results/R614-complete-positive-cap-coercivity-at-the-explicit-rotation-lock.md) · [R607 true positive-form weights](2026-12-08-e68bc6c3-R607-positive-form-weights.md) · [first northern trace kernel](r508_physical_material_integral/r623_two_physical_turn_trace_prices.py)

On one common interval write \(d_D,d_S,d_G,d_V\) for the four actual-minus-cubic changes, including both angular tails and the native temporal interpolation errors. Let \(A=d_S+|c_0|d_D,\ B=d_G+|c_0|d_S\). In squared physical \(L^2\) norms, bounds for the three test-energy slots are respectively
\[
\begin{split}
 &2(d_D^2\|L_x\|^2+d_S^2\|L_\theta\|^2)/d,\\
 &2(A^2\|L_x\|^2+B^2\|L_\theta\|^2)/\ell,\\
 &3(d_V^2\|L\|^2+\zeta^2 d_D^2\|L_x\|^2+
                 \zeta^2 d_S^2\|L_\theta\|^2)/(.00277d).
\end{split}
\]
These follow by completing the drift square against the actual test before applying Cauchy–Schwarz. Below \(t=10^{-5}\) replace the second expression by integration by parts in physical angle. On the full physical strip .00230 the true and entire native cubic coefficients give
\(d_{j,\theta}\le2.72d_j\log[(2000+200m_j)/d_j]/.00230\),
where \(m_j\) bounds twice the absolute sum of the whole stored cubic. Use \(|(c_0)_\theta|<2\,10^4\). The four resulting factors of
\(\|L_x\|,\|L_\theta\|,\|L_{x\theta}\|,\|L_{\theta\theta}\|\)
are \(d_{S,\theta}+|c_0|d_{D,\theta}+2\,10^4d_D,\ d_{G,\theta}+|c_0|d_{S,\theta}+2\,10^4d_S,\ A,\ B\). The squared integral against the zero-turn height is bounded by integrating the sum of these four squares with common factor \(4(10^{-5}+10^{-14})1.2^2(t_{\max}+4\,10^{-12}+10^{-14})/.05\). The four retained weights all incur less than .000205 in energy norm from this separate near-root term.

The first measurement used the full R614 northern regional geometry and the R623 regular-plus-supported split on the first .06249. Its cut trace bound was improved to 42145.742 by minimizing the ground energy on twelve terminal intervals with one free radial endpoint. Its four total norms lay between 10201.86 and 10658.70. The largest body contribution used an actual potential difference of order .002 throughout long regions. The second measurement uses 6165 overlaps of the 208 P4 elements, 4952 native radial intervals, 4119 original geometry cells and genuine coefficient breakpoints. It brings in the original R608 actual and smooth Hessian comparisons, with the integrated narrow and polar Hessian on each full original cell. The weak angular coefficient uses determinant cancellation in the region \(\chi=1\) and retains the full change throughout the transition and polar regions. [Original six-slot price](r508_physical_material_integral/r623_positive_native_material_source_prices.py) · [R623 supported potential](2026-12-08-e68bc6c3-R623-supported-potential-on-the-two-conormal-columns.md)

For clarity about the dissimilar meshes, let \(I\) have width \(h\), let \(P\) be a Hilbert-valued time polynomial of degree at most four on \(I\), and let \(0\le d_*(t)\le H,\ \int_I d_*\le B\). The rescaled five unit Legendre polynomials have sum of squared point values at most \(25/h\). Thus
\[
 \|d_*P\|_{L^2(I)}
 \le \min\{H,5\sqrt{HB/h}\}\|P\|_{L^2(I)} .
\]
The inherited price used \(7/\sqrt{h_{\rm old}}\) for degree six on its own original element. Its area argument is now \(25h_{\rm old}B/(49h)\), which implements exactly the new P4 bound. The whole original area is allowed on each contained intersection independently, even when they share that area. Temporal differentiation of the P4 trial only lowers its degree. This is an integral bound for the **same polynomial combination**, with no assumption that a narrow Hessian is uniformly smaller in time.

## The complete raw density as a weak measurement

Let \(N=w^2F W^{-3/2}\) at the actual R607 field. The physical potential contains \(-3N/W\). Choose the continuous piecewise-linear \(\eta(t)\) equal to zero through \(t=.02\), rising to one at \(t=.04\), and equal to one thereafter. Evaluate this part against \(3\eta L(u)z/W\), extended by zero through the negative band and the opposite wing. The remaining \((1-\eta)\) part keeps the direct actual geometric and concentrated-Hessian prices. The sign of the weak term is retained until its dual norm is taken. The change in the regular radial coefficient and the native cubic error are also paid. The physical \(N\) agrees with its existing full material weak measurement on tests free at either outer cut, because both true polar fields satisfy their equations and R607 matches their complete Cauchy data. [R607](../results/R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md) · [original weak-density use](2026-12-09-e68bc6c3-R628-actual-raw-to-type-linear-response.md)

On every overlap in the support, the positive lower bound \(\ell>0\) is checked. The local operator bounds from test energy to \(L^2\) height, angular derivative and radial derivative are
\[
 Z=(.00277d)^{-1/2},\qquad Z_a=\ell^{-1/2},\qquad
 Z_t=d^{-1/2}+|c_0|Z_a+3.043 Z.
\]
The physical identities \(W_\tau=-2(pX+v_\theta M)\), \(W_\theta=-2(pM+v_\theta C)\) and the positive-region bounds \(W>1.1245,\ w<1.726,\ |p|/w<1.541,\ |v_\theta|/w<.721,\ |X|<8.218,\ |C|<12.253,\ |M|<1.477\) give both derivatives below 60. For each launch on each P4 cell let \(U,U_t,U_a\) bound the suprema of its height and two material derivatives. Sum the signed element endpoint difference for the derivative before taking its modulus, and retain every basis coefficient and physical angular multiplier. The transformed-test multiplier is bounded on each cell by
\[
 \frac3{1.1245}\left(
   [Z(1+|\eta'|+120/1.1245)+Z_t+Z_a]U+Z(U_t+U_a)\right).
\]
Use \(|\eta'|\le50\), restricted to its actual ramp. The maxima over time for each trial combination multiply the square root of the sum of disjoint test energies. The artifact stores all 208 by 355 coefficient majorants after multiplying by \(\|N\|_{(H^1)'}<1.220\,10^{-15}\). For each \(K\), Cauchy–Schwarz against its actual diagonal and a maximum over the 208 cells give a cost below \(9.45\,10^{-7}\). For either complementary kernel it is below \(6.016\,10^{-12}\). This comparison pays the physical derivative of the angular test, the time cutoff and the conformal coefficient.

## The mean and mean-free outer polar errors

For the fixed northern FACE \(+t_0,\ t_0=10^{-5}\), the near-turn height estimate above bounds \(u(t_0)=z(t_0)/f(t_0)\). Between this face and the actual outer cut apply Minkowski and Cauchy–Schwarz to the full physical \(L^2\) angular norm of \(u_\tau\), using
\(f^2d|u_\tau\pm c_0u_\theta|^2+f^2\ell|u_\theta|^2\).
Since \(f(\mathrm{cut})=1\), on each overlap use
\(f^{-1}\le\min(1/.2326,\exp(3.043|\mathrm{cut}-\tau|))\).
The computed sum of \(h\,\sup(f^{-2})(1/d+c_0^2/\ell)\) is less than 2125.245. Adding the root-face norm gives \(\|z_{\rm cut}\|_2<46.173337\|z\|_E\). The entire disk independently gives \(\|(I-P_0)z_{\rm cut}\|_{H^{1/2}}<\sqrt{8.108405}\|z\|_E\). [Ground-state normalization](../results/R519-the-raw-polar-interface-as-a-relative-perturbation-of-the-complete-positive-cap.md) · [actual old-cut trace bounds](2026-12-08-e68bc6c3-R607-positive-form-weights.md)

Let \(E=\Lambda_{\rm true}-.143429934|D_\theta|\) at this original cut, \(P_0\) the physical mean and \(Q=I-P_0\). R570 at its reference gives \(E_b1=-.000004099098897+\epsilon,\ \|\epsilon\|_{H^{-1/2}}<1.235\,10^{-9}\), with the complete \(Q\)-output included. Transfer to the true cap costs at most \(8.88\,10^{-8}\) in the full trace operator norm. The true cap is self-adjoint in the original physical boundary form. Consequently the same true \(Q E1\) estimate applies to \(P_0 E Q\). Use the conservative .00012 bound for \(Q E Q\). The four terms together are below
\[
 (.000193683\,|h_0|+.000345861\,\|Qh\|_{H^{1/2}})\|z\|_E
\]
for the literal 403-mode cut trace \(h=L(u)|_{\rm cut}\). The source keeps the unrounded two multipliers. Under all four retained weights the oscillatory contribution is less than \(1.68\,10^{-7}\). No identical choice of sign at the two mixed entries, or truncation of the true disk response, is required. [Full constant-input comparison](2026-12-07-e68bc6c3-R570-verified-polar-meridian.md) · [current cut transfer](r508_physical_material_integral/material_terminal_cut_adjoint_prices.py)

## Matrix certification and provenance

The physical Fourier products are exact Parseval pairings after taking the coefficient bounds. Six-point Gauss in each common time interval is exact on the remaining degree-eight products. Every overlapping pair of launch groups is retained. A companion matrix accumulates absolute products, including each interval width times the squared uniform basis bound \(1.1^2\) or \((3.5/h_{\rm element})^2\). The entry radius is \(2\,10^{-11}\) times this companion plus \(10^{-100}\). For binary64 elementary operations, the largest native sum here has 6165 segments, the longest single block contraction has fewer than 561 scalar terms, and the final signed assembly has 208 elements. The quadrature point and polynomial evaluation errors, the native summation errors and the matrix contractions together fit this radius. Subtractions between the two physical times in each overlap are exact by Sterbenz. For the eigenvalue bound use the measured maximum absolute row sum of \(V^TM V\), the orthogonality defect of \(V^TV\), an added \(2\,10^{-8}\|\,|M|\,\|_\infty\), and the maximal row sum of the entry uncertainties. The unit change of basis need not be an exact computed eigenbasis.

The first consumer is at daa4b7a6ec0c8d427bb1d902288397e09b6a2f56, with workflow 0b2a54530147867beb6a6327a396fea2c0795649. Run 48278630140, job 148214942347, artifact 16270977525 stores the four separate native Gram matrices and entry radii. NPZ SHA256 is afda0b12f340150177d0a55b10171431704c1eafbd1d4aec764e2e70deb498b6, ZIP SHA256 4c1e30da257029f2b106b60969f6908ada3a6fb9c301e2a2898e5d7ae9a47e42. The actual pull was 2026-12-09 10:12:09.688093058 UTC at be54f45dd0b18e485d502798e22bfbc317637d7a. [First source](r508_physical_material_integral/r623_north_material_coefficient_grams.py) · [Run](https://github.com/Rogerhu12/math-research-public/actions/runs/48278630140)

The localized consumer is 31fbda3e74d3e42eb6efa5ead812bd188bd206fe, workflow dda9ccfe88afb5770b0eac5ed2e393c1166df3b0. Run 48280787542, job 148222484809, artifact 16272491103 stores the three signed common energy-slot matrices, entry radii, inner-turn angular matrix, weak test envelope, complete cut mean, mean-free cut Gram and all six kernels. NPZ SHA256 is 6102dc97a6dcec79972c400d7785745f2b27d2c28bbc707710271c2a9b4e3f92, ZIP SHA256 510b40d05f68846883123b9b8a9087f1690722eb7b2f442b0e95325737af6bd8. The actual pull was 2026-12-09 10:24:37.213745717 UTC at dda9ccfe88afb5770b0eac5ed2e393c1166df3b0. Both runs read root b9484a599d60e395cafa7258690df32bca330fc2 and topic 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12 unchanged. [Localized source](r508_physical_material_integral/r623_north_weak_gauss_and_polar.py) · [Run](https://github.com/Rogerhu12/math-research-public/actions/runs/48280787542)
