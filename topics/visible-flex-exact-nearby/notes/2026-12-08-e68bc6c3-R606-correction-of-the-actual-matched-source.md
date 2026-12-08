# Full matched 355-mode Gauss correction at the actual R596 field

Let \(J_A\) be the compact type-fixed fixed-high material derivative in [R606](../results/R606-a-continuous-355-mode-inverse-at-the-cauchy-matched-material-lock.md). Let \(G_A\) contain the complete positive-shooting Gauss and polar weak rows on physical orders \(0,\ldots,354\), both parameter contributions and both gauge residuals at the actual Cauchy-matched state. The first linear correction is well defined and satisfies
\[
 \|J_A^{-1}G_A\|_{H^1\oplus\mathbb R^2}<3.613272\,10^{-5}.
\]
The Newton sign is negative for this convention. This is an upper enclosure on the *actual* correction. The small explicit reference trial alone represents a different linear solve. A nonlinear existence estimate requires stronger control of the complete image, including its angular and radial derivatives and the independent rotation row.

To see the cancellation of the unresolved low field, let \(t\) be the known meridian center with all three interpolated Newton coefficients, \(H\) the actual fixed high polar lift, and \(y\) the remaining low meridian displacement measured in the complete product coordinates. Let \(g\) be the continuous signed reference functional built from the same control value. On the actual frozen output the raw and type-fixed values agree. Reverse Taylor expansion at \(A=t+H+y\) gives
\[
 J_A^{-1}G_A
 = y+J_A^{-1}g+J_A^{-1}
   \{R_t+D_t+E_H-R_y+(J_A^{\rm raw}-J_A)y\}.
\]
The signs of \(R_t,D_t,E_H\) here follow their definitions as the known-center Taylor residual, raw-to-reference differential difference and finite lift change. The orientation of the reverse remainder is fixed by
\(G(t+H)=G(A)-J_A^{\rm raw}y+R_y\).
The two linear gauge rows cancel exactly in the applicable differences. This equality retains the unknown's complete radial contribution. It does not replace the polar charts by homogeneous boundary data.

| Additional functional | Upper bound in the full material dual |
| --- | ---: |
| Known-center raw quadratic remainder \(R_t\) | \(2.440630\,10^{-15}+7\,10^{-25}\) |
| Complete difference \(D_t\), including the signed control and scale | \(2.516927\,10^{-18}\) |
| Actual fixed high extension \(E_H\) | \(1.995410\,10^{-17}\) |
| Unknown's complete reverse remainder \(R_y\) | \(1.437162\,10^{-14}\) |
| Type-fixed versus raw differential on \(y\) | \(1.230041\,10^{-17}\) |

The first and third prices include the two true cuts. The second allows for the full raw primitive and the reference normalization of the metric column. The fourth uses the actual matched polar input variation, and the last uses integration by parts in the physical angle on the full compact support. [Known state and high lift](2026-12-08-e68bc6c3-R596-first-angular-jet-weak-gauss.md) · [Signed differential conversion](2026-12-08-e68bc6c3-R596-three-bernstein-loads-on-the-physical-meridians.md) · [Unknown reverse Taylor remainder](2026-12-08-e68bc6c3-R596-unresolved-meridian-weak-taylor.md) · [Typed differential on the unknown](2026-12-08-e68bc6c3-R596-type-difference-on-the-unknown-low-correction.md)

The true control lies within the interval of the three Bernstein loads. Their positive partition of unity allows their maximum response uncertainty \(2.552314\,10^{-7}\) to be used. The retained unshifted-trial norm is below \(1.346\,10^{-13}\) and \(\|y\|<3.265\,10^{-12}\). Multiplying only the five additional functionals by \(10^{15}/469571\) and adding the preceding three terms gives the displayed bound. [Measured continuous reference responses](2026-12-08-e68bc6c3-R606-refined-continuous-source.md)

For the exact low Schur form take \(L=(0,\ldots,46,16\delta\eta,\delta\kappa)\), including the two original gauge rows, and \(H=(47,\ldots,354)\). The actual \(G_{A,L}\) is zero. Thus the high correction solves \(Sx_H=G_{A,H}\), where \(S=J_{HH}-J_{HL}J_{LL}^{-1}J_{LH}\), and \(x_L=-J_{LL}^{-1}J_{LH}x_H\). In a known-center representation \(G_H=g_H+J_{HL}y+e_H\), the low equation gives \(J_{LL}y=-(g_L+e_L)\). A measured uncertainty in the known-center low load therefore enters the high Schur load through \(-J_{HL}J_{LL}^{-1}\). Equivalently the exact low test is \(-J_{LL}^{-*}J_{HL}^*\phi_H\). The theorem above is valid with its stated estimates even before this last correlated functional is priced for every high test. The two distinguished tests already have individual posterior source estimates. [Actual low adjoints](2026-12-08-e68bc6c3-R596-two-continuous-adjoint-source-prices.md)
