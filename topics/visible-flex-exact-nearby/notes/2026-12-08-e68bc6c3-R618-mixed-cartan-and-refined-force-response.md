# Mixed Gauss terms and the refined reference force at the explicit lock

At the actual R607 point write the field, before the final zero-height polar correction, as the original reference plus \(T-S\). Here \(T\) includes the five-quintic physical center, the held \(d_1 A_3\), and its actual log-metric change. \(S\) is the C² narrow-collar response with its own metric coordinate. In the affine coordinates consisting of the material field and log metric, the unidentified mixed and self terms left after the complete first-jet quadratic for \(T\) are the body functional
\[
 F(b+T-S)-F(b+T)+DF_b S
 =-\int_0^1D^2F(b+uT)[T,S]\,du
 +\int_0^1(1-u)D^2F(b+T-uS)[S,S]\,du.
\]
The multiplier column is affine. Both exterior caps use their R607 weak rows. These estimates use \(|\xi|<1.699863\,10^{-7}\) at the selected rotation lock.

## Computation on the two physical paths

Use the first-angular-jet physical Cartan densities \((P,A,V)\) for the covector tested against \((\phi_\tau,\phi_\theta,\phi)\) with normalized cosine mass. On every common element, the low-mode contribution uses the actual five-quintic absolute derivative bounds on all intervening original intervals, their intersection lengths and the explicit \(d_1A_3\) direction. The narrow response uses its actual C² bounds and two energy entries. These bound the gradient and value energies by order. Parseval gives \(\|S_{\tau\theta}\|_2^2=\sum_j(3j)^2\|(S_\tau)_j\|_2^2\) and \(\|S_{\theta\theta}\|_2^2=\sum_j(3j)^4\|S_j\|_2^2\), with the original cosine masses already counted. For the mixed derivative the evaluator also compares the resulting norm with 1062 times the independently known total radial-derivative norm. Fold \(|u_{\rm metric}|\le1.003\), the lower \(w\), and the actual metric changes into the mixed and angular covariant Hessians. The weak form uses the mixed and angular Hessian components.

For the normalized slopes the product with \(e^{-\gamma}\) has mixed bound \(|\gamma_T|\|S_i\|_2+|\gamma_S|\|T_i\|_2+|\gamma_T\gamma_S|\,|p_b|\sqrt h\) using a bound for the entire intermediate slope. For the normalized Hessians the analogous \(e^{-2\gamma}\) has factors \(2\) and \(4\). Differentiating \(u_{\rm metric}\) in the physical Hessians adds the two terms \(|\gamma'_T|\|S_j/w\|_2+|\gamma'_S|\|T_j/w\|_2\). The shell metric and the two signed scaled amplitude coordinates are bounded separately on their actual supports. In each second derivative of a product take the smaller of \(\|T_i\|_\infty\|S_j\|_2\) and \(\|T_i\|_2\|S_j\|_\infty\). Apply the same rule to the independent term with \(T,S\) interchanged. The one-direction coefficients in the second integral use the Taylor factor \(1/2\). Inverses, square roots and inverse square roots use the positive real minimum of the determinant on the complete physical path. Positive bounds on all 4,119 elements are summed only after calculating the three individual components. The retained comparison uses exactly \(W_i/34+\rho I\), where \(\rho=4.79154174\,10^{-10}\), common to both R608 envelopes. On the complementary test take the smaller of \(1.533\|(P,A,V)_i\|_2\) and \(P_i+h_i(1062 A_i+V_i)/11\) per cell, then sum squares. 

| Mixed and self contributions together | Upper bound |
|---|---:|
| Radial flux, angular flux, value \(L^2\) | \(6.048983\,10^{-21},\ 4.324480\,10^{-21},\ 2.168726\,10^{-20}\) |
| Ordinary body \(H^1\) dual | \(2.292659\,10^{-20}\) |
| Retained common weighted dual | \(3.372955\,10^{-16}\) |
| Complementary \(\partial_\tau\) dual | \(6.375223\,10^{-21}\) |

The artifact's \(\texttt{mixedLinear}\) and \(\texttt{halfSquare}\) each have 4,119 rows and three columns. The combined \(\texttt{slotL2}\) entries are norms, before squaring. Member \(\texttt{mixed-cartan-rows.npz}\) has SHA-256 <code>3cd8fa95dec70598b96d730c8721edb09dcb6ed2665ceb4242f4109e09292a56</code>.

As a source on its own, this mixed body has \(\sqrt{\Gamma}<3.372957\,10^{-16}\) at the R618 reserve. At \(\rho'=2.49\,10^{-10}\) the retained cost increases by at most \(\sqrt{\rho/\rho'}\). Dividing its joint retained and complementary cost by \(\sqrt{\sigma_{\rho'}}\) gives \(\|B^{-1}F_{\rm mix}\|<4.232382\,10^{-11}\). Its two gauge source coordinates vanish. With the actual adjoint trial and zero eta residual from R618,
\[
 |\ell B^{-1}F_{\rm mix}|\le900.455035\sqrt\Gamma+
 (6.754583+.029194207\cdot532.702421)\|F_{\rm mix}\|
 +1.012397\,10^{-7}\|B^{-1}F_{\rm mix}\|<3.037245\,10^{-13}.
\]
Consequently the original phase-control coordinate costs \(<1.139037\,10^{-10}\), and the complete augmented \(H^1\) response to this part alone costs \(<1.464498\,10^{-10}\).

## The measured signed reference force

Let \(q_{ij}^2=\int_{I_i}r_j(\tau)^2\,d\tau\) be the stored squared radius of the true value Fourier moment for order \(j\). Use the refined signed reference center and its **matching** radius for \(0,\ldots,24\) (sixteen refinements, SHA-256 <code>b1c7861d2b64cb99dd494f644f249a59fdf0b586add2b5468befeebb0fc18d90</code>), the separate \(25,\ldots,46\) pack, and the refined \(47,\ldots,354\) pack. These are the weak cosine moments, with \(m_0=1,\ m_{j>0}=1/2\). The positive one-dimensional comparison for each \(j\) has radial coefficient \(m_jW_{\tau,i}\) and potential \(m_j\nu_{ij}\), \(\nu_{ij}=W_{0,i}+9j^2 W_{\theta,i}\). For the exact positive harmonic shapes the two endpoint source loads are each at most \(\sqrt{h_i q_{ij}^2/3}\). The zero-trace contribution is bounded by \(q_{ij}^2/(m_j[\nu_{ij}+9W_{\tau,i}/h_i^2])\). Use the positive grounded-chain elimination with a componentwise checked supersolution. For this order compare the summed result with the direct bound \(\sum_i q_{ij}^2/(m_j\nu_{ij})\), and then sum over orders in quadrature. The cell ranking uses each interval’s own positive endpoint source multiplied by the same checked supersolution, plus its own zero-trace contribution. 

The complete refined force radius has common weighted dual below \(2.164361\,10^{-13}\). The independent angular groups give the following bounds, before their quadrature sum.

| Orders | Weighted dual |
|---:|---:|
| 0 | \(4.164708\,10^{-15}\) |
| \(1\ldots7\) | \(3.795955\,10^{-15}\) |
| \(8\ldots24\) | \(1.456346\,10^{-15}\) |
| \(25\ldots46\) | \(2.135738\,10^{-15}\) |
| \(47\ldots128\) | \(1.854222\,10^{-13}\) |
| \(129\ldots256\) | \(9.860611\,10^{-14}\) |
| \(257\ldots354\) | \(5.197679\,10^{-14}\) |

For all fifty leading time cells the largest individual contribution is order 47. As a diagnostic, discarding the measured radii on the thirty leading cells and re-solving the positive comparison would still leave an upper estimate \(2.055654\,10^{-13}\). The certified full-field budget includes every cell. The complete row-by-order table has SHA-256 <code>6acac87e47af3e78a77ecb29e1cf9171762abd2c516c398735532cb71231e023</code>. [Run 48116647788, job 147655751554](https://github.com/Rogerhu12/math-research-public/actions/runs/48116647788), artifact 16192202836, ZIP SHA-256 <code>6bac923b0f67a5f748792e9a47fc8eb52ba320eaa8082eaa5ba4f3470dc44a3b</code>.

[Mixed physical calculation](r508_physical_material_integral/material_terminal_mixed_cartan_fields.py) · [Positive reference force calculation](r508_physical_material_integral/material_terminal_refined_force_sensitivity.py). These bounds concern the physical body and the stated signed reference-force error. Contributions from the signed center, its exact gauges, the polar maps and lift, and exterior angular feedback enter the respective equations separately.
