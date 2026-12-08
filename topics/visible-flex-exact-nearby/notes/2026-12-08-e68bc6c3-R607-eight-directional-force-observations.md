# Eight physical transpose trials tested against the complete force error

For each of the original R618 transpose fields, the table bounds the error made by using the retained R497 signed force center in its pairing. The angular variable is \(X=3\theta\), the boundary measure is \(d\theta/(2\pi)\), and the cap, Jacobian, border and continuous radial-complement errors keep their separate prices. The entries use the original trial normalization. Multiply each by the indicated factor to express the error in the corresponding unscaled observable.

| Observable | Original factor | Orders 0–46 | Orders 47–354 | Complete |
|---|---:|---:|---:|---:|
| Frozen scalar | 1 | \(3.895753\,10^{-19}\) | \(1.064362\,10^{-25}\) | \(3.895755\,10^{-19}\) |
| Mean height | 1 | \(8.630780\,10^{-19}\) | \(4.907831\,10^{-22}\) | \(8.635687\,10^{-19}\) |
| Curvature at zero | \(2^{20}\) | \(9.917674\,10^{-20}\) | \(2.032213\,10^{-17}\) | \(2.042131\,10^{-17}\) |
| Curvature at \(\pi/3\) | \(2^{20}\) | \(5.350488\,10^{-21}\) | \(2.928749\,10^{-17}\) | \(2.929284\,10^{-17}\) |
| Low curvature at zero | \(2^{16}\) | \(2.034739\,10^{-19}\) | \(8.360217\,10^{-19}\) | \(1.039496\,10^{-18}\) |
| Height at order 354 | 1 | \(1.090921\,10^{-21}\) | \(1.782089\,10^{-18}\) | \(1.783180\,10^{-18}\) |
| Curvature on strip .0009 at zero | \(2^{20}\) | \(1.069571\,10^{-19}\) | \(3.036188\,10^{-17}\) | \(3.046884\,10^{-17}\) |
| Curvature on strip .005 at zero | \(2^{27}\) | \(5.170774\,10^{-21}\) | \(1.540435\,10^{-17}\) | \(1.540952\,10^{-17}\) |

On physical P6 element \(I\), the actual two endpoint heights and five polynomial interior coefficients give \(Z_{Ij}=\int_I m_j |q_j|^2\), with \(m_0=1,m_j=1/2\) otherwise. For any positive \(\lambda_j\) and retained band \(B\), weighted Cauchy–Schwarz bounds \(|\sum_{j\in B}\int_I e_j q_j|\) by
\[
 \left(\int_I\sum_{j\in B}\lambda_j |e_j|^2/m_j\right)^{1/2}
 \left(\sum_{j\in B}Z_{Ij}/\lambda_j\right)^{1/2}.
\]
Evaluate the first factor on every intersection of the complete 33043-leaf retained physical source clock with \(I\). Use the [certified common angular observer](2026-12-08-e68bc6c3-R607-complete-angular-force-measurement.md). Its joint error on \(B\) gains at most \(\sqrt{\max_B\lambda_j}\); its separate coefficient errors use their own \(\lambda_j\). The angular-time candidate retains its true intercept and \(c_9|x|^9\), integrating their squared sum with both exact rational time moments. Keep the least of this price, the common real-node price and the independent coefficient price on the overlap. Positive errors and weights have the directed allowances of the source and the consumer. Sum the squared integrals before applying the second factor on the entire P6 element.

The five valid choices of \(\lambda\) are the flat sequence, the two installed inverse angular weights, and two positive profiles selected using the local trial energy and independent force errors. Choose the best per test and element, either on the entire high band or separately on 47–128, 129–256 and 257–354. The old measured independent orders, including 0–46, remain available. Each stage uses actual time coverage and the complete cosine mass.

The [consumer](r508_physical_material_integral/r607_eight_force_tests.py) at a033c91e ran as 48149587581, with the two transpose mass inputs from 48148344636 and all sixteen force rows from 48135495290. Both installed physical norms passed independent regression. Final job 147774031147 produced artifact 16211425683, ZIP SHA256 ec8d64e7441195622e5a0da4ccf47a3074d78f90eb70102c061265a1619ccc3c. The eight totals and both 4119-by-8 subrange tables are in eight-test-prices.npz, SHA256 15d520d93793a633f85829780d953ad3a8557c01a60daeae0dc5ba4cbb9b0d36.
