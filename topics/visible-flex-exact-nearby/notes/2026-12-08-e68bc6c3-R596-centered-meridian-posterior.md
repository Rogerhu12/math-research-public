# A continuous Newton correction at the Cauchy-matched rotation lock

The R596 physical root satisfies
\[
  \|(z,16\delta\eta,\delta\kappa)-(h_0+\xi_*h_1)\|<3.263534\,10^{-12},\quad
  \|(z,16\delta\eta,\delta\kappa)\|<2.230184\,10^{-11},
\]
\[
 |\xi_*|<1.8463060\,10^{-7},\qquad |\delta\eta|<1.030581\,10^{-12},
 \qquad |\kappa_{\rm total}|<3.307167\,10^{-12}.
\]
The two original cap seams, the gauges, the first 47 full material equations and the physical rotation all hold at this root. The first radius measures the displacement from the original two signed quintics, so existing source observers can use it directly.

### Selection and validation

Run 47997931151, job 147246810939, used the complete R497 augmented physical matrix to select a new correction at each of \(\xi=-s,0,s\), with \(s\) the binary64 value of \(2.171\,10^{-7}\). The right-hand sides include the nonlinear increments of \(XC-M^2-KW\), of \(w^2W^{-3/2}\), and of the unchanged exterior column; the two polar fluxes and gauges enter the boundary rows. The three signed outputs are stored in artifact 16139877506. The [selection source](r508_physical_material_integral/r596_actual_centered_newton.py) gives the individual load terms. Define \(c(\xi)\) by quadratic interpolation of those three independently reconstructed, globally \(C^2\) quintics and their parameters. Its Bernstein coefficients are \(c_-,2c_0-(c_-+c_+)/2,c_+\).

Run 48000102749, jobs 147252869107, 147252868631 and 147252869105 in coefficient order, [validates](2026-12-08-e68bc6c3-R596-centered-meridian-posterior.py) the complete signed reference residual of \(t=h_0+\xi h_1+c(\xi)\) on the common clock of the inputs, all 19,601 meridional elements, the 11,906 physical coefficient cells and both cap graphs. It evaluates the already frozen quintic derivatives of each summand before taking linear combinations. It uses the [signed northern constant](2026-12-08-e68bc6c3-R596-signed-north-scale.md); the endpoint degree-six clock bounds the difference in \(g_N\) from its binary center by \(10^{-7}\). The scaled border, gauges, nonconstant cap errors and true zero-node energy are retained. In left, middle, right Bernstein order the verified quantities are

| Quantity | Left | Middle | Right |
|---|---:|---:|---:|
| Nodal dual residual | 9.35216e−18 | 7.93623e−18 | 1.001194e−17 |
| Weighted zero-node residual | 7.20559e−19 | 3.77416e−19 | 7.20777e−19 |
| Zero-node lift norm | 2.05499e−15 | 1.15716e−15 | 2.05588e−15 |
| Correction norm | 7.70379e−16 | 7.44750e−16 | 7.28502e−16 |

The positive source/model radius in the nodal calculation still reaches \(6.964\,10^{-18}\). Interpolating the three unsigned load norms as if they were signed data would lose the continuous identity; here the signed Bernstein coefficients of the combined residual are evaluated before taking norms.

### Continuation at the original output

Keep the full [R590 continuation](../results/R590-forty-seven-complete-material-meridians-at-the-physical-rotation-lock.md), with \(\mathcal N_\xi(z_a)=(1-a)\mathcal N_\xi(h_\xi)\), \(h_\xi=h_0+\xi h_1\), and let \(B_a=D\mathcal N_\xi(z_a)\), \(B_0^{\rm ref}\) the R497 physical reference. Then
\[
 z_1-h_\xi-c(\xi)=-\int_0^1 B_a^{-1}
 [\mathcal N_\xi(h_\xi)+B_a c(\xi)]\,da.
\]
The three signed measurements price the reference load plus \(B_0^{\rm ref}t+\xi g_0\), with the R581 type-to-physical conversion restored on the gradient and metric columns. The field conversion costs at most \(1.02\,10^{-8}\) per unit field, since the annular \(10^{-8}\) and the two cut fees \(1.1820\,10^{-10},2.5511\,10^{-12}\) fit this allowance. The scaled metric cost is below \(1.60320\,10^{-7}\); the original independent zero-node metric leakage \(1.000461(4.283\,10^{-8})|16\eta|\) is retained. The R590 bounded differential comparison costs at most \(.000128\) on the zero-node lift and on the new correction. For the latter allow \(.000130\), also covering the compact operator change when replacing \(h_\xi\) by \(t\) below. The R590 explicit Taylor residual for \(h_\xi\) remains \(<9.491\,10^{-19}\).

Along the *bare* compact shell \(\chi=\xi'\) the support computation in R580 gives \(|F_\chi J_\chi|\le .815(1.885\,10^{-9})+.00494|\chi|\). Hence the difference from the original \(FJ\) costs at most \(2(.815)(1.885\,10^{-9})+.00494|\chi|\). In the R588 three-component estimate for the change of the physical control column substitute this bound into its variable \(N\). Integrating from zero to \(|\xi|\) over 512 equal intervals, using the monotone upper coefficient at the right endpoint, gives \(\|\mathcal N_\xi(0)-\mathcal N_0(0)-\xi g_0\|_*<6.491\,10^{-19}\). The original probability-kernel bounds on \(\|d_1\|_2,\|d'_1\|_2\) are used. For \((L_\xi-L_0)t\), the three actual restricted \(L^2\) norms \((v,p,a)=(\|t\|,\|t_\tau\|,\|t_\theta\|)\) are measured on a radial interval containing the support. The field price is the Euclidean norm of \((d_Dp+d_Sa,d_Sp+d_Ga,d_Vv)\). Add the R588 scaled metric charge. This uses the same coefficients as R588 before its global finite-mode estimate.

For each coefficient write \(r,b,W,H,P,C\) for nodal residual, weighted zero-node residual, lift norm, full trial norm, absolute scaled metric component and correction norm. The model converters above apply also to \(W\); this field lift has zero scalar coordinates. Denote the compact field-plus-metric price by \(G\). For the corrected center the bound is
\[
 V=W+4.954\,10^{-14}+209199\left[
 1.000461r+b+1.000461(4.283\,10^{-8})P+
 1.02\,10^{-8}(H+W)+1.60320\,10^{-7}P+
 .000128W+.000130C+G+6.491\,10^{-19}+9.491\,10^{-19}\right].
\]
The external \(4.954\,10^{-14}\) is the R596 transfer to the matched root at the same control. All operators act on the full 47-mode meridional space, both actual cap derivatives and the original two scalar coordinates. Each component estimate is convex under the common Bernstein weights. The [directed assembly](2026-12-08-e68bc6c3-R596-centered-meridian-rotation.mjs) uses the unrounded shell integral. The original trial remainder is bounded by the Bernstein convex combination of \(V+C\); the actual energy by that of \(V+H\). Both quadratic upper polynomials are convex in the Bernstein parameter, so their maxima on any narrower interval occur at its two endpoints. Starting with the independently known \(|\xi_*|<2.170102097\,10^{-7}\), reapply the R588 phase inequality eight times, including both endpoints at every step. The bounds at the head of this note follow. The prescribed root and its gauges have been kept throughout.


Replacing just \((E,Y,|\xi_*|)\) by the upper bounds in this note in [the existing angular source calculation](2026-12-08-e68bc6c3-R596-nested-signed-source.mjs) gives a complete physical weak residual below \(3.611637\,10^{-12}\). On \(j\ge129,257\) the upper bounds are \(1.030797\,10^{-12},1.013445\,10^{-12}\). No inverse or summation over angular frequencies is needed in this substitution. In [the signed eight-wave calculation](2026-12-08-e68bc6c3-R596-directional-meridian-sources.md), test indices 1 and 3 have normalized unknown-field charges bounded by \(.000807062Y,.00200244Y\). The old charges computed with \(Y=8.093\,10^{-12}\) exceeded \(6.531\,10^{-15},1.6205\,10^{-14}\), respectively, as numerical majorants. Keeping every other charge gives the new complete upper bounds \(6.563\,10^{-15},1.0671\,10^{-14}\) on these two normalized tests.
