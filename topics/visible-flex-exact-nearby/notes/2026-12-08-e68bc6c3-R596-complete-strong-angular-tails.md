# Strong angular forcing through the two exact Cauchy transitions

All estimates refer to the actual R596 common zero, with the regular filled caps and the prescribed finite width \(2^{-12}\). Set \(\omega_j=(1+9j^2)^{1/2}\). The full weak residual is \(<1.720266111\,10^{-11}\). The table supplies strong estimates on the complete high angular forcing in material time and angle, including every transition interval. Both cap primitives vanish identically at this state.

| modes \(j\ge J\) | material \(L^2\) forcing | material \(H^1\) dual | two angular derivatives in the material \(H^1\) dual |
|---:|---:|---:|---:|
| 256 | \(4.414\,10^{-9}\) | \(5.748\,10^{-12}\) | \(3.390\,10^{-6}\) |
| 512 | \(8.821\,10^{-11}\) | \(5.743\,10^{-14}\) | \(1.355\,10^{-7}\) |
| 1120 | \(1.672\,10^{-19}\) | \(4.975\,10^{-23}\) | \(5.617\,10^{-16}\) |
| 2049 | \(2.984\,10^{-35}\) | \(4.854\,10^{-39}\) | \(1.835\,10^{-31}\) |

**Real-axis budget.** The [eight posterior updates](2026-12-08-e68bc6c3-R596-locked-parameter-inclusion.mjs) give an error \(V<8.093\,10^{-12}\) beyond the two specified signed trials. Multiply by the R590 complete unsolved-row coefficient \((1.216403^2+.00980507^2+.079217^2)^{1/2}\). The known two reference actions cost \(3.006169\,10^{-12}+2.798161\,10^{-6}|\xi_*|\). Restore the known auxiliary \(3.457\,10^{-15}\), reference body \(8.441\,10^{-13}\), compact metric source \(|\xi_*|(.00494)1.725^2\sqrt{.0142}/\omega_{47}\), integration-segment change \(.0021E_*\), the true unlifted integration endpoints \(1.22\,10^{-13}\), and the final applied lift \(3\,10^{-16}\). The [directed checker](2026-12-08-e68bc6c3-R596-complete-strong-angular-tails.mjs) adds these independent terms. The low rows and gauges vanish.

**Unlifted field.** The R590 [complete angular remainder](2026-12-07-e68bc6c3-R590-remaining-material-equations.mjs) first establishes a material \(L^2\) bound on the entire strong volume including the frozen exterior term, then divides by \(\omega_J\) and adds a nonnegative cap term. Thus multiplying its *computed* weak majorant by \(\omega_J\) bounds the strong volume before the lift. The [common-anchor inclusion](2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md) supplies all of its inputs at R596 except the low first-cell increase \(1.5\,10^{-7}\) in the radial Hessian. That slot changes only \(X\), hence its additional volume cost is controlled by \(w^2|C|W^{-3/2}\), with the unaltered positive lower real part of \(W\). On the widest old strip use \(|C|<37,\ \Re W>.3766,\ w<.0186\) in these two first cells, of total material length \(<.023\). Their extra shifted \(L^2\) bound, including the two angular contour signs, is \(<4.796\,10^{-8}\) times \(e^{-.07158J}\); this includes the factor \(e^{46(.07158)}\) for the low finite field.

**True high lift.** Take \(s=|\Im(3\theta)|\) and \(r_1=\log1.04\). For the normalized high slope \(g_c/c^2\), R596 gives its full Wiener norm \(A_0\) at \(\log1.01\) and its physical derivative norm \(B_0\) at .005. At \(r_1\), the actual normalized derivative is bounded by
\[
 B_w=.002116/c_{\min}^2+r_*\,2.12
 \big[.0431\, (e^{46(r_1-\log1.01)}\Delta T+10^{-13})
       +2.7\,10^{-14}+4\,10^{-12}(.0431)(.00223)\big].
\]
This uses the baseline material and genuine polar derivative estimates and the exact northern scale cancellation in the common-anchor note. All inputs have physical order at least 141, so the undifferentiated bound there is \(B_w/141\). Interpolate these *absolute coefficient sums* logarithmically between their respective two radii; below the smaller radius use monotonicity. Denote the resulting envelopes by \(A,B\), also taking \(A\le B/141\).

Use the six exact R596 physical profile majorants with these \(A,B\), for the function \(h_n=\sigma\ell_n\phi(t/\ell_n)g_{c,n}\), \(\ell_n=1/(64\sqrt{1+n^2})\). The caps have disjoint supports of length \(<1/(64\cdot141)\). The checker takes material strips .005 through .03920 lying inside the R567 .039832 window. In the latter window the actual unlifted cut coefficients satisfy \(|X|<8.27,\ |C|<17.5,\ |M|<1.84,\ |P|<1.542,\ |a|<.895,\ \Re W>.566,\ |K|<5.01,\ |F|<190\). Here the R567 baseline bounds receive the complete R590 finite-field increments multiplied by \(e^{46(.039832)}\), the first-cell increase and the actual constant northern scale; the compact pulse is absent from these cells. Let \(X_h,C_h,M_h,\Delta W\) be the absolute increments caused by \(h\). The determinant difference is bounded by
\[
 17.5X_h+8.27C_h+X_hC_h+3.68M_h+M_h^2+5.01\Delta W .
\]
Use \(J=(.566-\Delta W)^{-3/2}\) and add \(1.5(190)J\Delta W/(.566-\Delta W)\) for the change of the denominator. The resulting volume bound includes \(w^2\). The checker verifies \(.566-\Delta W>.55\) throughout every strip used. Square and integrate on the two finite supports before taking the two-contour \(L^2\) tail. Optimize over \(s\) for each requested cutoff.

For the dual prices with angular losses \(d=0,1,2\), apply \(\sup_{j\ge J}\omega_j^{d-1}e^{-sj}=\omega_J^{d-1}e^{-sJ}\) on every contour used (\(J\ge256\)). This proves the table directly in the strong angular norms. The proof uses the R596 one-sided second radial derivative across the two original cuts. Its first normal derivative and the entire conormal row match there, so no interface distribution supplements the strong volume. No strong bound for the inverse of the unresolved finite matching matrix is asserted by these source estimates.
