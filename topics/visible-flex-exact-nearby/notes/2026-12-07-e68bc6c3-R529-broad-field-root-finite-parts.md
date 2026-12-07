# The two turning-circle finite parts of the low radial field response

Consider the full unit broad-column responses for the two separate R528 systems at the physical point of R516. Write \(z\) for the scalar component and normalize the two scalar coefficients by \(16\,\delta\eta,\delta\kappa\) as in R528. Let \(r_S,r_N\) be the exact roots. Integrate on the negative side of each root up to the fixed binary64 material time in the checker, within \(1.98\,10^{-5}<|\tau-r_i|<2\,10^{-5}\). The following are upper bounds for the absolute value of **the field part** of \(D b\) over these half-neighborhoods, including their Hadamard finite parts.

| highest cosine index | south | north |
|---|---:|---:|
| 3 | 2109 | 2130 |
| 7 | 4053 | 5165 |

The inputs are the R528 complete radial norm bounds \(0.000781874,0.000615376\). The complete angular field in the background has its 96 Möbius harmonics. The variation belongs to the corresponding projected material space of dimension four or eight. Direct changes of the metric, including the displacement of its roots under \(\delta\eta\), are distinct terms.

## Reduction to three time derivatives

Set \(t=|\tau-r_i|\), \(\epsilon=d\tau/dt\), \(K=-k/t\), \(R=\epsilon(1+tK_t/K)/2\), \(T=R+tg\), where \(g=2p\det B/(WC)-u\). For a fixed metric the exact integrand multiplied by \(t^{5/2}\) is
\[
D={QT^2\over8\sqrt K}-{t^2w^3WV\over2\sqrt K}
  -{t^3\sqrt K\over8Q}(\partial_\theta\log W)^2 .
\]
Collect the first five components of \(D_vD\) in the order \(z,z_\theta,z_{\theta\theta},z_\tau,z_{\tau\theta}\). Its sixth component, the coefficient of \(z_{\tau\tau}\), is exactly \(tJ\) with
\[
 J={QTp\over 2\sqrt K\,w^2 W}-{3tw C\over2\sqrt K\,W^{3/2}} .
\]
Use the actual determinant in these differentials, even at a reference with nonzero physical residual. The five coefficients and \(J\), with their first two \(t\)-derivatives, are enclosed directly by interval jets on sixteen real subintervals and 512 closed angular cells. Each field component costs its normalized material \(L^2_\theta\) norm times the corresponding coefficient supremum. Material angular differentiation on the actual \(m\)-system costs at most \(3m\). Mean normalization is \(1/(3\pi)\) outside the radial integral.

For the sum \(A(t)\) of the first five terms use
\[
\operatorname{FP}\int_0^L A(t)t^{-5/2}dt=
 -{2A(0)\over3L^{3/2}}-{2A'(0)\over\sqrt L}
 +\int_0^L A''(s)\left({4\over3\sqrt s}-{2\over\sqrt L}
                         +{2s\over3L^{3/2}}\right)ds .
\]
For \(B(t)=Jz_{\tau\tau}\), the other term equals
\[
 -2B(0)/\sqrt L+
 2\int_0^L B'(s)(s^{-1/2}-L^{-1/2})ds .
\]
These formulas follow by subtracting the actual Taylor terms at the root and integrating twice or once. They require only a weighted first integral of \(z_{\tau\tau\tau}\).

## The local solution estimates

Let \(D=-C/W^{3/2},\,S_1=M/W^{3/2},\,G=(-B_{ss}+F/C)/W^{3/2}\), and \(V_b=(2k+3w^2F/W)/W^{3/2}\). Write the actual R517 divergence equation in the projected material space. Its mass is \(P_mDP_m\ge d I\). With \(n=3m\), its second derivative is bounded by
\[
 d\|z''\|\le(\|S_1'\|n+\|G\|n^2+\|V_b\|)\|z\|
       +(\|D'\|+2n\|S_1\|)\|z'\|+\|f\|.
\]
A further time differentiation gives coefficients \(2\|D'\|+2n\|S_1\|\) on \(z''\), \(\|D''\|+3n\|S_1'\|+n^2\|G\|+\|V_b\|\) on \(z'\), and \(n\|S_1''\|+n^2\|G'\|+\|V_b'\|\) on \(z\). This uses the projected equation before multiplying by the inverse mass. Projection has norm one. No time interface or evaluation gauge lies in these collars.

Area-normalized \(H^1\) controls \(\|z(\tau)\|\) with factor \(1.415\) by using a one-sided interval of length one. To bound \(\|z'(\tau)\|\) start at a point in the collar with \(\|z'\|\le \|z\|_{H^1}/\sqrt L\), then integrate the displayed equation and use the global time \(L^2\) bound for \(z'\). The forcing consists of the exact R527 metric column for \(d_B\), the same column for \(\delta\eta\), and the frozen R517 \(\delta\kappa\) column. Bounds on the latter two parameters use the R528 weak residual times the respective inverse norms after removing the trial with zero scalar parameters. For the compact profile the north collar contains only the first positive unit jump in its second derivative, convolved with a nonnegative probability density. Thus \(\int_0^L t^{-1/2}|d_B'''|dt\le(ha)^{-1/2}\). At the turning point itself all three lower compact-profile jets are zero. The southern collar is disjoint from the profile.

The metric oracle uses the exact Hermite data with the actual scalar clock. The unit-amplitude minus zero-amplitude oracle difference gives intervals for \(c_1,c_1',c_1''\) over both root windows, with zero flat-switch fees there. The checked bound \(|\int c_1|<1.235\) supplies its primitive. The profile derivative in the frozen auxiliary column uses the full 24-mode piecewise linear harmonic input. Its smoothing kernel is positive of unit integral, so the global bound on its angular-summed material slopes passes to that convolution. The smooth cutoff equals one on both root collars. The remaining factor \(2A/A_{\rm ref}\) is less than 2.001.

[Field checker](r508_physical_material_integral/broad_root_field.py) · [Root metric and control jets](r508_physical_material_integral/broad_root_metric.mjs) · [Numerical receipt](2026-12-07-e68bc6c3-R529-broad-field-root-receipt.json) · [Compact field trial and direct broad metric variation](2026-12-07-e68bc6c3-R529-broad-physical-mean.md)
