# The first projected source in both original material tests

For the same continuous R628 response, the first compensated test on the two fixed nine-element patches has complete projected-source bounds, including its jump-repair volume,
\[
 8.960642\,10^{-19}\quad(q_1),\qquad
 8.283519\,10^{-19}\quad(q_3).
\]
These are unnormalized pairings in the original physical convention. Adding the separately proved change from the true inverse Hessian to the smooth test coefficient gives bounds below \(2.341933\,10^{-18}\) and \(2.254595\,10^{-18}\). The response's angular return, the second compensated term, the remaining cutoff and connection terms, and the uniform neighborhood estimate retain their own charges. No smallness assumption on the unknown high angular band is used.

## Same response and complete projected equation

Use \(P=\Pi_{354}\), physical angular frequency \(3j\), and normalized measure \(d\theta/(2\pi)\). The original held response satisfies
\[
 \|h\|_{H^1}<7.158933\,10^{-10},\quad
 |\delta\eta|<6.177084\,10^{-15},\quad
 |\delta\kappa|<1.155323\,10^{-15}.
\]
The last two coordinates are those of this same response; \(\eta\) is unscaled. See the [complete two-patch measurements](2026-12-09-e68bc6c3-R633-bands-of-the-actual-response-and-its-two-material-tests.md) and their original R628 source comparison. The compact held field is supported in 3142–3158 and vanishes on the patches used here.

The patches are cells 3031–3039 and 3076–3084, with exact binary mesh endpoints
\[
 [6.1184490210936815,6.126318935675031],\qquad
 [6.157798594000432,6.165668508581782].
\]
On each, let \(\chi\) rise by \(3s^2-2s^3\) over its first three elements, equal one on its middle three, and fall by the reflected cubic on its last three. Extend it by zero. Both \(\chi\) and \(\chi'\) vanish at the outer endpoints. The distinct original type cutoff is identically one on \((4.54,6.86)\), containing both closed patches. Its only transition intervals are \((4.29,4.54)\) and \((6.86,7.11)\), as recorded by the original r628_actual_raw_type_difference.py.

Keep the true raw matrix \(A=-J_A\operatorname{cof}B_A\), with entries \((a,b;b,c)\), and its true weighted projection \(C_a\) onto \(\operatorname{ran}P\). Set
\[
 N=w_A^2J_AF_A,\quad \gamma=\delta\eta\,g,\quad
 V_A=-w_A^2J_A(2K_A+3F_A/W_A),\quad
 \lambda_h=\frac{h_\theta}{w_A^2C_A}.
\]
The [continuous radial flux equation](2026-12-08-e68bc6c3-R618-continuous-radial-flux-observations.md) gives
\[
 f=P L_Ah
 =P\{(-1+\beta)N+V_Ah+M_\gamma+\delta\kappa\,b_\kappa\}
       -\partial_\theta P(N\lambda_h),                         \tag{1}
\]
where a common reversal of operator and source signs leaves the bounds unchanged. The held field and the polar gauge distributions contribute no interior term on these patches. The curvature-column density obeys \(|b_\kappa|\le66\), and the removed auxiliary is already included once in the comparison field.

The metric terms are exactly the existing [R608 parameter-column identity](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md):
\[
\begin{split}
 \beta={}&\gamma(1-6v_A/W_A)
     +2\gamma(1+1/C_A)-\gamma'p_A/(w_A^2C_A),\\
 M_\gamma={}&\gamma''/\sqrt{W_A}
  +\gamma'J_A[p_A(X_A-C_A)+2M_Az_A]\\
 &-2\gamma w_A^2J_A(X_A+C_A+2K_Av_A).
\end{split}                                                   \tag{2}
\]
Here \(p_A=(v_A)_\tau,z_A=(v_A)_\theta\). In particular the \(N\gamma(1-6v_A/W_A)\) term is kept with the whole weak source, not replaced by a separate strong residual.

The actual 20726-row clock has SHA-256 9853c13e4af2018597cddcc8c2f3003112e8ac9ac4ff19b9be42dcd249002f3e. Its entries eta[0] and eta[1] equal \(g'\) and \(g''\), without a \(w_A^{-2}\) factor. The two complete patch covers use rows 12213–12334 and 12571–12625. They give:

| Patch | \(\|g'\|_\infty\) | \(\|g''\|_\infty\) | \(\|N\|_2\) |
|---|---:|---:|---:|
| First | .747800 | 4.083779 | \(1.138566\,10^{-9}\) |
| Second | .689613 | .139344 | \(1.680900\,10^{-9}\) |

The original \(\|g\|_\infty<1.236\) remains valid. The body bounds use all 251 measured physical pieces, the thin sleeves and the real \(1.885\,10^{-9}\) residual of the reference field.

## A valid first test and its complete norm

For either complete original test \(q=q_1,q_3\), use the [smooth first-test coefficient](2026-12-09-e68bc6c3-R633-a-smooth-first-test-for-the-fixed-raw-material-operator.md)
\[
 V=\alpha\widetilde U\nabla q,\qquad
 w=\chi V\cdot\nabla h,\qquad
 P_h=\chi\alpha(\widetilde U_{11}h_\tau+\widetilde U_{12}h_\theta).
\]
The full original jump functions and repairs in the [first-jump proof](../results/R633-the-jumps-in-the-first-compensated-test.md) give
\[
 \psi=w-P_h\sum_i\chi_iJ_i\in H^1_0,\qquad
 \Phi=C_a\psi\in H^1_0\cap\operatorname{ran}P.                   \tag{3}
\]
Every original interior jump is included. The known coefficient and its derivatives are bounded over the whole allowed R628 path.

Write \(G=J_AF_A/C_A\). On each element the finite angular equation determines \(h_{\tau\tau}\) through the full matrix \(PaP\). With
\[
 A_\tau=\|a_\tau\|_\infty+2(1062)\|b\|_\infty,\qquad
 A_\theta=\|b_\tau\|_\infty+1062(\|c\|_\infty+\|G\|_\infty),
\]
one has
\[
 \|h_{\tau\tau}\|_2\le a_-^{-1}\bigl(
 \|V_A\|_\infty\|h\|_2+A_\tau\|h_\tau\|_2+
 A_\theta\|h_\theta\|_2+\|f_{\rm fixed}\|_2\bigr),              \tag{4}
\]
where \(f_{\rm fixed}=(-1+\beta)N+M_\gamma+\delta\kappa b_\kappa\).
For instance the two \(b\) terms cost
\(\|P(bh_{\tau\theta})\|_2+
\|\partial_\theta P(bh_\tau)\|_2
\le2(1062)\|b\|_\infty\|h_\tau\|_2\).
This keeps the derivative of the coefficient inside the second differentiated projection. The same argument handles \((c+G)h_\theta\). Thus no \(b_\theta\) or \(c_\theta\) term is omitted, no pointwise inverse replaces \(PaP\), and no pure third radial derivative is needed.

Define
\(\|u\|_{H^1_{100}}^2=10000\|u\|_2^2+\|u_\tau\|_2^2+\|u_\theta\|_2^2\).
For the measured absolute components \(v_1,v_2\) of the signed \(V\), and their measured first derivatives, the comparison from \((\|h\|_2,\|h_\tau\|_2,\|h_\theta\|_2)\) to the three components of \(w\)'s broken norm is
\[
 \begin{pmatrix}
 0&100\chi v_1&100\chi v_2\\
 \chi v_1\|V_A\|/a_-&
 \chi v_1A_\tau/a_-+1062\chi v_2+\chi v_{\tau1}+|\chi'|v_1&
 \chi v_1A_\theta/a_-+\chi v_{\tau2}+|\chi'|v_2\\
 0&\chi(1062v_1+v_{\theta1})&\chi(1062v_2+v_{\theta2})
 \end{pmatrix}.                                               \tag{5}
\]
The extra second component is \(\chi v_1\|f_{\rm fixed}\|_2/a_-\). The largest elementwise Frobenius norm, multiplied by the one complete response bound, plus the square sum of these extra sources gives the broken norm on both patches. The repair uses the previous \(R_0,R_1,R_\theta\), with the full two-variable bounds of \(P_h\).

Differentiating the weighted projection equation gives, for \(D=\partial_\tau,\partial_\theta\),
\[
 D(C_a\psi)=C_aD\psi+(PaP)^{-1}P((Da)(I-C_a)\psi).
\]
The weighted least-squares error is at most that of \(Q\psi\). Hence
\[
 \|\Phi\|_{H^1_{100}}\le\sqrt{a_+/a_-}
 \bigl(\|\psi\|_{H^1_{100}}+
       \|\nabla\log a\|_\infty\|Q\psi\|_2\bigr),               \tag{6}
\]
and \(\|\Phi\|_2\le\sqrt{a_+/a_-}\|\psi\|_2\).
The calculation uses \(\|Q\psi\|_2\le\|\psi\|_2\); it does not assume a frequency improvement.

## Pairing with the whole Gauss source

The original bound \(\|N\|_{(H^1)^*}<1.220\,10^{-15}\) uses ordinary flat \(H^1\), with squared norm
\(\int(u^2+u_\tau^2+u_\theta^2)\,d\tau\,d\theta/(2\pi)\).
This is the normalization of the R606 signed source and the [R604 continuous inverse](../results/R604-a-continuous-inverse-on-355-material-meridians-at-the-prescribed-R580-rotation.md). The stronger \(H^1_{100}\) norm above therefore bounds every required ordinary test norm.

Equation (1) tests \(N\) against
\(-\Phi+\beta\Phi+\lambda_h\Phi_\theta\).
This is a whole \(H^1\) test: since \(\Phi\in\operatorname{ran}P\),
\[
 \|\Phi_{\tau\theta}\|_2\le1062\|\Phi_\tau\|_2,\qquad
 \|\Phi_{\theta\theta}\|_2\le1062\|\Phi_\theta\|_2.
\]
Only the first derivatives of \(\lambda_h,\beta\) are required. For
\(T\Phi=\beta\Phi+\lambda_h\Phi_\theta\), their positive comparison matrix is
\[
 \begin{pmatrix}
 \beta_0&0&100\lambda_0\\
 \beta_\tau/100&1062\lambda_0+\beta_0&\lambda_\tau\\
 \beta_\theta/100&0&1062\lambda_0+\lambda_\theta+\beta_0
 \end{pmatrix},
\]
where every entry denotes its full absolute bound. The original eight pointwise jet bounds, enlarged by \(1.00001\), and the parameter/clock bounds give \(\|T\|<.001291558\). The code separately bounds \(C_A^{-1}\) and both its derivatives using the true Codazzi/strip estimates. In particular no strong norm is assigned to the weak Gauss residual.

The remaining body \(V_Ah+M_\gamma+\delta\kappa b_\kappa\) has combined \(L^2\) bound \(1.911879\,10^{-12}\). Thus
\[
 |\langle f,\Phi\rangle|
 \le1.220\,10^{-15}(1+.001291558)\|\Phi\|_{H^1_{100}}
       +1.911879\,10^{-12}\|\Phi\|_2.                          \tag{7}
\]
For the separate repair volume, the same actual equation yields
\[
 \|f\|_2\le(1+\beta_0+1062\lambda_0)\|N\|_2+
               \|V_Ah+M_\gamma+\delta\kappa b_\kappa\|_2.      \tag{8}
\]
Here angular differentiation follows the finite projection. Pair (8) with \(C_a(P_h\sum_i\chi_iJ_i)\), bounded in \(L^2\) by \(\sqrt{a_+/a_-}\) times the original repair norm, and sum over both patches. This uses independently measured \(N\) body integrals and the actual equation, not an \(H^{-1}\)-to-\(L^2\) conversion. The angular return in the projection identity remains separate throughout.

## Numerical enclosure and reproducibility

| Bound on both patches | \(q_1\) | \(q_3\) |
|---|---:|---:|
| Broken \(\|w\|_{H^1_{100}}\) | .000322215476 | .000291141147 |
| Repair \(H^1_{100}\) norm | \(1.248173\,10^{-9}\) | \(1.241866\,10^{-9}\) |
| \(\|\Phi\|_{H^1_{100}}\) | .000494153052 | .000446509873 |
| \(\|\Phi\|_2\) | \(1.527462\,10^{-7}\) | \(1.477723\,10^{-7}\) |
| Equation (7) | \(8.956776\,10^{-19}\) | \(8.279683\,10^{-19}\) |
| Repair volume | \(3.865150\,10^{-22}\) | \(3.835965\,10^{-22}\) |
| Total projected source | \(8.960642\,10^{-19}\) | \(8.283519\,10^{-19}\) |

All entries round upward. The [postprocessor](r508_physical_material_integral/r633_first_projected_material_source.py) has 9940 bytes and SHA-256 32e44a76d46c8c3e08340d688382a1d3f60f78a682f9b2c8c1e7d13c4b05b70a. It uses the exact binary input endpoints and bounds as rational numbers. Square roots are enclosed by integer arithmetic on denominator \(10^{40}\); a reciprocal square root uses the corresponding lower endpoint. Final printed values have a separate outward conversion allowance.

The complete measured input has SHA-256 e67293f1e9434f003f9fa54d621bef7fe3d1c95d783c0d3803f9fa6c17e9a528, from run 48404632807/artifact 16334807046. The clock is full-body/clock.json in run 48184080967/artifact 16228436549. Both identities, both nine-cell covers, complete clock coverage and the constant type-cutoff interval are checked. The [1619-byte output](r508_physical_material_integral/r633-first-projected-source.json) has SHA-256 257051b5c551819b501974e31c644dacd001ba7600191698912632136e1233ec. After the local environment reset, an independent replay on the same two complete inputs reproduced these exact output bytes; the source was then restored byte for byte as well.

The bounds concern the first projected source and its repair on the indicated patches. The original coefficients of the compensated identity and its outer Taylor factor still apply. They provide neither a complete nonlinear remainder nor a uniform strong ball by themselves.
