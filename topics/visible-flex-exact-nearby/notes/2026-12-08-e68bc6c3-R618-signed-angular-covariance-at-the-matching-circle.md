# Angular observations on the complete matching circle

At the [R607 rotation lock](../results/R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md), the complete response of the [original R618 phase system](2026-12-08-e68bc6c3-R618-material-field-height-angle-and-metric-observations.md) has the following uniform angular bounds at the matching node. The rows include every material mode through 354, both polar maps, both parameters, both gauges and the original control response.

| Physical strip \(|\mathrm{Im}\,\theta|\le b\) | \(|u|\) | \(|u_\theta|\) | \(|u_{\theta\theta}|\) |
|---|---:|---:|---:|
| real | \(8.526424\,10^{-12}\) | \(1.697671\,10^{-9}\) | \(1.330916\,10^{-6}\) |
| .0009 | \(8.542534\,10^{-12}\) | \(2.186820\,10^{-9}\) | \(1.796116\,10^{-6}\) |
| .00225 | \(9.650052\,10^{-12}\) | \(5.919885\,10^{-9}\) | \(5.390710\,10^{-6}\) |
| .005 | \(8.220126\,10^{-11}\) | \(7.909669\,10^{-8}\) | \(7.741122\,10^{-5}\) |

At \(t_*=5.244888502563817\) write \(Yh=\partial_\theta^kP_{0:354}h(t_*,\theta)\). This is retained node 2032, so \(Y\) vanishes on the continuous radial complement of the degree-six projection. The complementary coupling to all retained fields remains in both comparisons.

Use the two R606 scalar comparisons with the supported changes, both polar maps and the exceptional allowance of R608. Split the crossing lower segment \([1988,2073]\) and upper segment \([1965,2050]\) at the matching node. On each side join the original endpoint traces, add the exterior cap and its signed height-mean gauge, then pivot the exterior height. Add the two incident rows at the matching node. The original Möbius amplitude gauge enters once on its right element. Append \(\epsilon I_{355}\), \(\epsilon=2^{-16}\), to that nodal height before eliminating it. Keep all five interior shapes, both parameters, both gauges and both supported directions. Set unused source coordinates to zero.

In the doubled signed terminal write \(P\) for the six physical and exceptional coordinates, \(Y_0\) for their coupling to the new columns and \(R\) for the source block. Both the physical \(4\times4\) block and \(P\) have one negative direction, so the exceptional Schur block is positive. The two scalar negative counts are 50,588 and 50,585. The full count \(8773825+50588-50585+1-2=8773827\) agrees with the opposite endpoint. The field row charges are below \(1.169164\,10^{-11}\) and \(6.065548\,10^{-12}\). The common reserve \(\rho=4.79154174\,10^{-10}\) leaves \(\sigma>9.43845\,10^{-12}\).

Charge each congruence error to the original node, port or source coordinate. Debit terminal rounding by symmetric absolute row sums before taking the exact rational inverse of \(P\). For each orientation the computed matrix \(C\) dominates
\[
 (Y_0^\top P^{-1}Y_0-R)/(2\epsilon^2).
\]
The final matrix multiplication error is an added diagonal. The denominator includes the sum/difference rotation. For an increasing terminal form of fixed pivot inertia, differentiating the quadratic form on its stationary extension shows that the Schur complement increases. The verified counts preserve this order.

Put \(T=\left(\begin{smallmatrix}0&B\\B^*&0\end{smallmatrix}\right)\). For a pure field observation \(y\) with angular coefficient vector \(c\), the signed calculation bounds \(\langle y,(T-\sigma I)^{-1}y\rangle\) by \(D_y=c^*Cc\). Sum its real and imaginary parts. Append the zero-centered field residual \(r\) with its original common-weight budget \(\Gamma_r<2.27989\,10^{-13}\) to the same comparison. Varying the relative sign and magnitude as in the R618 source inequality gives \(|yB^{-1}r|\le\Gamma_r\sqrt{D_y}\). The independent scalar ports of norm \(c_r<2.241009\,10^{-20}\) cost at most \(c_r\sqrt{D_y/\sigma}\), because a pure field covector satisfies
\[
 \langle y,(T-\sigma I)^{-1}y\rangle
 =\sigma\langle y,(T^2-\sigma^2 I)^{-1}y\rangle\ge\sigma\|T^{-1}y\|^2.
\]
Add the actual trial of norm below \(1.66906\,10^{-13}\) at the ordinary trace price. Its squared value per mode is at most \(\coth(T_0\omega_j)/(m_j\omega_j)\), where \(T_0>10\) is the material interval length and \(\omega_j=\sqrt{1+9j^2}\).

On each translate \(c^*Cc\) is a nonnegative trigonometric polynomial of degree at most 708 in \(X=3\operatorname{Re}\theta\). Sum the signed \(j-k\) and \(j+k\) diagonals with weights \(e^{\pm3jb}\) at physical strip width \(b\). A maximum lies within \(\pi/8192\) of a grid angle. Bernstein's second derivative inequality bounds it by the sampled maximum divided by \(1-(708\pi/8192)^2/2\). Also take the absolute coefficient sum. Both evaluations charge the entrywise absolute products before cancellation. Reality and the maximum principle extend the resulting bound across the strip. The four second-derivative diagonal roots are below \(5.329092\,10^6,7.198659\,10^6,2.164099\,10^7,3.110898\,10^8\). The radial coverage here is one matching circle.

[Directed evaluator](r508_physical_material_integral/material_terminal_selected_interface_gram.py) · [Four split segments](https://github.com/Rogerhu12/math-research-public/actions/runs/48150744730) · [Angular covariance](https://github.com/Rogerhu12/math-research-public/actions/runs/48155100582). Source f8f88d5f85d84976557fe6c9ee4bbf80b92b0e59. Lower artifacts 16211397041/16210937398, upper 16211257661/16210642038. Job 147795616073, artifact 16213490526, SHA-256 `81876bdbc7c86ae5e63b3571631336f725d469f0fea64293e7eb2a84f4ecef1a`.


## Exterior comparisons on every original radial segment

Keep the cut height and all port coordinates when sweeping the original signed segment graphs inward from either pole. Add both incident endpoint charges before eliminating a shared height. For a fixed segment attach its two exterior graphs and eliminate its two endpoints. This leaves its full six-coordinate lower terminal or four-coordinate upper terminal, including the polar centering and Möbius amplitude gauges. Intersecting the two physical partitions gives 100 intervals from 52 lower and 50 upper segments. Together they cover the 4119 elements.

Every overlap gives the full negative count \(8773827\), one negative physical pivot, and a positive exceptional two-dimensional Schur block of determinant greater than \(1.3935262\,10^{-13}\). The two original-coordinate field charges are below \(1.1690755\,10^{-11}\) and \(6.065548\,10^{-12}\). The common source reserve leaves a shift greater than \(9.4388849\,10^{-12}\) throughout. The archive preserves both exterior matrices, port charges and exact small terminals for each segment. [Evaluator](r508_physical_material_integral/material_terminal_selected_segment_exteriors.py) · [Job 147807823779, artifact 16213113811](https://github.com/Rogerhu12/math-research-public/actions/runs/48159484829).

### The full element adjacent to the matching circle

On element 2032, of width less than .000874435, the lower and upper exterior graphs were attached to the seven original radial shapes before eliminating either endpoint. For the derivative-orthogonal projection \(\Pi\), each \(\partial_\theta^k\Pi h\) has degree at most six in radial position. Interpolate the seven certified full-circle observations at normalized positions \((0,1,4,8,12,15,16)/16\). The evaluator bounds the absolute cardinal products on 256 rational subintervals. It then adds the continuous complementary observation separately, using \(R(d)<.027993005\), the actual element width, and both original scalar residual ports.

| Physical strip | Height | First angular derivative | Second angular derivative |
|---:|---:|---:|---:|
| 0 | 2.172776e-11 | 5.256119e-9 | 3.895098e-6 |
| .0009 | 2.209813e-11 | 6.614198e-9 | 5.237213e-6 |
| .00225 | 2.695476e-11 | 1.703209e-8 | 1.541697e-5 |
| .005 | 2.358351e-10 | 2.273488e-7 | .000223227 |

All rows bound the original R618 response throughout this element. The two signed files retain the uncondensed seven-shape forms and the complete exterior traces for pressure observations. [Evaluator](r508_physical_material_integral/material_terminal_complete_element_observations.py) · [Run 48163461863, jobs 147821866407, 147821865827 and 147827152037, artifacts 16219962569, 16218842412 and 16219122937](https://github.com/Rogerhu12/math-research-public/actions/runs/48163461863).
