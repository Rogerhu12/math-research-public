# Corrected physical loads on two selected left meridians

Take the nodes and both scalar gauge reactions from the two transpose candidates in run 48003031572, artifact 16141059166. Both are piecewise linear meridional tests with 47 material modes. Fix the incoming high tests \(q=P_{47..354}q_i,\ i=1,3\), in their original unnormalized units. For each of the three signed Bernstein coefficients of the polynomial \(t(\xi)=h_0+\xi h_1+c(\xi)\) of the [centered physical posterior](2026-12-08-e68bc6c3-R596-centered-meridian-posterior.md), run 48005424485, jobs 147270386745, 147270386951 and 147270387073, evaluates the complete reference load on the selected pair. The [observer](2026-12-08-e68bc6c3-R596-source-at-two-left-meridians.py) preserves the actual signs of the two original cut load vectors and the two tested gauge errors.

| Bernstein coefficient | Center for test 1 | Radius for test 1 | Center for test 3 | Radius for test 3 |
|---|---:|---:|---:|---:|
| Left | \(2.26668\,10^{-23}\) | \(4.45155\,10^{-20}\) | \(2.37900\,10^{-23}\) | \(1.94806\,10^{-19}\) |
| Middle | \(2.11337\,10^{-23}\) | \(5.32169\,10^{-20}\) | \(2.61010\,10^{-23}\) | \(2.32839\,10^{-19}\) |
| Right | \(1.95956\,10^{-23}\) | \(6.19808\,10^{-20}\) | \(2.84025\,10^{-23}\) | \(2.71146\,10^{-19}\) |

Displayed centers are rounded. The upper bounds include both signs and that rounding. Convex Bernstein evaluation gives respective absolute loads below \(6.201\,10^{-20},2.712\,10^{-19}\) on the whole control interval, for the represented reference residual. No positive load norm is interpolated as signed information.

For reproducibility, on each common refined cell integrate the signed flux polynomial against \(w'\) and the signed value polynomial against the affine \(w\). The integral of the product is obtained from its zeroth and first moment. Multiply the two model radii by \(|w'|\) and \(\max(|w(l)|,|w(r)|)\) on that cell before summation. Add the angular trace error from the two complete cap maps using the actual \(H^{1/2}\) norms of the selected test and the established smaller mean-column charge. The original independent zero-node metric-column leakage remains in this pairing. The source conversion from the represented field to the physical Jacobian, and the true nonlinear change of the operator, are still needed when using this table to estimate the unknown field. The estimates above are for the explicitly identified reference evaluation.
