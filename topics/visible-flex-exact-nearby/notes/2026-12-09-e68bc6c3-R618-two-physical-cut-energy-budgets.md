# Both natural cut budgets at the explicit material rotation lock

At the R607 field, the R618 response to the unaugmented Gauss source and zero phase datum passes the polar weighted-height threshold .0002 and the real annular eight-slot threshold .001 at **both** physical cuts. The oscillatory height uses the original \(1.01^j\) norm with the R484 normalization. The mean, both natural graphs, \(16\delta\eta,\delta\kappa\), both gauges and the original phase control retain their R618 values. The Hessians are the annular one-sided physical Hessians. These are boundary evaluations. [Original weights, traces and pressure equations](2026-12-09-e68bc6c3-R618-refined-physical-cut-adjoints.md).

| Complete physical cut response, upper bounds | South | North |
|---|---:|---:|
| Normalized \(1.01\)-weighted height \(U\) | .000026409929 | .000145159659 |
| \(\lvert h\rvert\) | \(2.053070\,10^{-12}\) | \(4.225790\,10^{-12}\) |
| \(\lvert h_\tau\rvert/w\) | \(3.403149\,10^{-8}\) | \(6.299921\,10^{-8}\) |
| \(\lvert h_\theta\rvert/w\) | \(2.634665\,10^{-9}\) | \(4.616344\,10^{-9}\) |
| \(\lvert H_{ss}\rvert\) | .000027879565 | .000591774252 |
| \(\lvert H_{s\theta}\rvert\) | .000028167478 | .000096650607 |
| \(\lvert H_{\theta\theta}\rvert\) | .000027449388 | .000094141105 |
| \(\lvert h_\tau\rvert/w^2\) | .000001852222 | .000006446025 |
| \(\lvert h_\theta\rvert/w^2\) | .000000143397 | .000000472341 |

Let \(y\) be the true field after subtracting the calibrated trial. On any field-only continuous test, the ordinary dual norm of its source \(e_f-\delta\xi e_g\) is bounded by \(R=2.533(1.644\,10^{-17})+\sqrt{.0998/306}(2.27989\,10^{-13})<4.160\,10^{-15}\). Indeed, decompose the test by the original endpoint-preserving P6 derivative projection. Its retained \(H^1\) norm costs at most 2.533 and the complementary derivative is an orthogonal residual. The physical cut heights are retained. The remaining true metric and frozen-profile responses enter separately in the weak equation. [Original continuous and retained source prices](2026-12-09-e68bc6c3-R618-refined-physical-cut-adjoints.md).

Orient the material clock into each collar. Take \(\chi=1\) on the first \(m\) complete elements, decrease it affinely to zero by the end of element \(q>m\) and extend it by zero. Test the actual equation with \(\chi^2y\). The weak field lies in the complete angular space \(0\le j\le354\) with unrestricted material \(H^1\) dependence. Thus the test stays in this space. The shape control and the compact change of angular coefficient vanish here. The real symmetric principal matrix \(M\) satisfies
\[
 \langle M\nabla y,\nabla(\chi^2 y)\rangle
   =\langle M\nabla(\chi y),\nabla(\chi y)\rangle
       -\int M_{11}|\chi'|^2y^2 .
\]
Bound each diagonal below by its signed angular and temporal constant coefficient less the sum of the other temporal powers and both Fourier signs. Include the stored multiplier errors on the finite product and the actual R607 coefficient changes, including the narrow Hessian and polar join. Subtract the off-diagonal magnitude on each row. The smaller lower bound on the whole support gives \(\lambda\) for the finite angular compression. Only a positive \(\lambda\) is used. The same coefficients give \(M_{11}\le A^+\) and \(|V|\le V^+\). [Elementwise bounds and arithmetic guards](r508_physical_material_integral/material_terminal_local_cut_energy.py).

Write \(L=\|\nabla(\chi y)\|_2,\ H=\|\chi y\|_2,\ D=\|\chi' y\|_2\). The test norm is at most \(L+H+D\). At the physical cut \(c\), positivity of the principal cap and its complete R570 comparison, including the signed mean and actual transfer, give a boundary cost \(\varepsilon\|y_c\|_{H^{1/2}}^2\). Here \(\varepsilon=.00015,.00012\) south and north. Bound the squared trace norm by \(\|y_c\|_2\|y_c\|_{H^1}\). At the north add \(.000034432437\,|16\delta\eta|\,\|y_c\|_2\). Denote their sum by \(B_c\). With the rowwise absolute bounds \(f_\eta,f_\kappa\) for the actual volume sources,
\[
 \lambda L^2\le R(L+H+D)+\int A^+|\chi'|^2 y^2+\int V^+\chi^2y^2+B_c+
 \int (|16\delta\eta|f_\eta+|\delta\kappa|f_\kappa)\chi^2\|y(t)\|_{L^2_\theta}\,dt .
\]
Use the measured time-uniform angular \(L^2\) height on each complete cell. The positive quadratic root bounds the radial energy norm on the plateau. For any consecutive subcollection, multiply the coefficient's joint \(L^2\) norm by the energy bound of a containing plateau. Minimize the sum over disjoint partitions. The simultaneous 258-column radial comparison costs fall from \(7.265121\,10^{-9},8.103730\,10^{-8}\) to \(2.989378\,10^{-12},4.113925\,10^{-10}\). Carry the other seven source, parameter, comparison and natural-cap costs of the preceding cut proof unchanged. Add the known trial, retain the independent low-order and mean observations, and apply its pressure, projected commutator and radial Hessian inequalities. This gives the table.

Run 48201643895 stores all local coefficients, plateau widths, positive costs and final cut observations. The south ZIP is 16237360497, SHA256 6abb9aab2e05b128ed23648260ce14644890d883c19cc209902f1114ce5a5191. The north ZIP is 16236891327, SHA256 abe65a65b0570d7aed62f324a9e21896b8d3bbaa46e9706dafa8cd30730470db. [Both physical cut computations](https://github.com/Rogerhu12/math-research-public/actions/runs/48201643895).
