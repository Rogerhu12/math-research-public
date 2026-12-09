# The southern natural cut at the explicit material lock

At the R607 lock, apply the actual R618 meridional and original-control inverse to the unaugmented Gauss source with zero phase datum. The southern weighted height input satisfies \(U_S<.000036886043\), its normalized mean is \(<1.027694\,10^{-13}\), and every real annular one-sided physical slot on this cut is \(<.000037631237\). These pass the respective .0002 polar height and .001 real Gauss thresholds at the southern cut. The first refined estimate on the northern cut gives \(U_N<.000792037704\) and a radial Hessian bound \(<.002857829\). All 355 material harmonics, both true polar graphs, the scaled metric, the frozen-profile parameter, both gauges and the original phase enter the source comparison. The bounds apply to the cut itself. [Original cut normalization and projected equation](2026-12-08-e68bc6c3-R618-material-cut-pressure-and-hessian.md).

| R618 response at the physical cut | South | North |
|---|---:|---:|
| \(|h|\) | \(2.086738\,10^{-12}\) | \(4.599533\,10^{-12}\) |
| \(|h_\tau|/w\) | \(4.703054\,10^{-8}\) | \(3.345365\,10^{-7}\) |
| \(|h_\theta|/w\) | \(3.169589\,10^{-9}\) | \(1.579039\,10^{-8}\) |
| \(|H_{ss}|\) | .000037203233 | .002857829 |
| \(|H_{s\theta}|\) | .000037631237 | .000468293951 |
| \(|H_{\theta\theta}|\) | .000036629110 | .000454630282 |
| \(|h_\tau|/w^2\) | .000002559717 | .000034229478 |
| \(|h_\theta|/w^2\) | \(1.725103\,10^{-7}\) | .000001615659 |

### The physical observations and the original continuous space

For \(j=97,\ldots,354\), take the fixed dyadic evaluation of \(1.00000000001\,1.01^j n(n-.9997)\), \(n=3j\), as the weak height load at each original cut. A final factor 1.00691 dominates the ratio \((n+1.003)/(n-.9997)\), including rounding. Solve the 258 columns of the coupled reference natural form on the twelve material elements nearest the cut. Set the height at the inland endpoint to zero and retain its true conormal jump. Use the original signed six-degree meridional shape functions and all five inner functions. The finite matrix only selects a literal test field. All subsequent formulas bound simultaneous arbitrary real signs of the 258 columns, and hence the sum of the absolute tested heights. [Original tests](r508_physical_material_integral/material_terminal_physical_cut_adjoints.py).

On the original mesh the south high-plus-low price was .000417040. Its dominant positive summand before boundary normalization was the continuous radial defect \(2.164771\,10^{-7}\). The north price was .007371772 with radial multiplier and continuous defect costs \(6.859583\,10^{-7}\) and \(2.155541\,10^{-7}\). For the refined tests subdivide the four nearest cells into 16, 8, 4 and 2 children with exact dyadic endpoints. Keep the old height at the interface to the fifth cell and the eight other original fields identically. The slope on either side of this joint is free. [Refined tests](r508_physical_material_integral/material_terminal_refined_cut_adjoints.py).

Let \(\Pi z\) interpolate the two endpoint heights on each **original** element and project the derivative onto Legendre degrees zero through five there. Expand each parent polynomial \(P_m(d+es)\) in the child's Legendre basis using rational arithmetic on the stored times. Integrate the literal child derivative against this expansion, then subtract the same parent polynomial on every child to bound \(\|(1-\Pi)z\|_{\partial_\tau}\). The measured norms are below 66781.043 and 104603.993. The retained ordinary source, or its alternative using the sixteen measured angular-force parts and the true parameter and cut costs, acts on \(\Pi z\). The independent complementary source term is at most \(2.27989\,10^{-13}\sqrt{.0998/306}\,\|(1-\Pi)z\|_{\partial_\tau}\). This follows from the full positive source diagonal, which includes \(306Z^2/.0998\). The additional true source costs are \(2.749617\,10^{-10}\) and \(4.306924\,10^{-10}\). [Complete diagonal source](2026-12-08-e68bc6c3-R618-material-field-height-angle-and-metric-observations.md).

To evaluate the weak adjoint defect, form its signed radial-derivative and value coefficients \(p,v\) on each common overlap of a child and the cubic mother tape. Integrate \(v\) across every child interface. Compute the \(P_5\) residual of \(p-\int v\) on the original element, as well as its signed endpoint and five inner moments. The end value of the primitive contributes to the right endpoint. The neighboring original element is evaluated at the changed interface. The eight unchanged original continuous defects are read from their signed source artifacts. In the field comparison both tested angular factors have order at most 354. Their products see only orders through 708 on the 4096-point grid. The bank's complete multiplication price already includes its grid remainder, FFT arithmetic, continuous alias and stored Fourier discard. The actual R607 coefficient difference is charged separately, including the narrow radial Hessian and both physical parameters. [Continuous defect](r508_physical_material_integral/material_terminal_cut_adjoint_primitives.py) · [Grid estimate](r508_physical_material_integral/material_terminal_slab.py).

| Contributions before division by \(w\rho |d|\) | South | North |
|---|---:|---:|
| Source on the original projection and its complement | \(4.683876\,10^{-10}\) | \(7.409202\,10^{-10}\) |
| Retained reference weak defect | \(1.808919\,10^{-11}\) | \(5.277569\,10^{-12}\) |
| Continuous reference weak defect | \(5.183227\,10^{-14}\) | \(5.138294\,10^{-14}\) |
| Field multiplier against the radial derivative | \(7.265121\,10^{-9}\) | \(8.103730\,10^{-8}\) |
| Remaining derivative and value multiplier fees | \(4.419677\,10^{-10}\) | \(9.285781\,10^{-10}\) |
| Scaled metric and frozen column | \(3.306829\,10^{-12}\) | \(1.143310\,10^{-9}\) |
| Complete physical polar form | \(2.233107\,10^{-9}\) | \(1.651260\,10^{-9}\) |

The continuous reference residual derivative-dual norms themselves are below .003978441 and .003943952. The physical model comparison uses the pointwise or supported Hessian allowance on each original cell. On the northern cells 4107 through 4115 the unconditioned finite-frequency trace is used when one exterior graph is absent. Both true cut graphs are available at each boundary. The lower positive frequencies contribute at most .00002184 and .000106 in the full normalized Wiener input. The two independent means remain in the calculation. [Physical body, ports and cut prices](r508_physical_material_integral/material_terminal_cut_adjoint_prices.py).

### Actual pressures and the radial equation

Let \(D=w\rho |d_0|\), \(m=|H_0|/d_0^2\). Use the twelve previously measured mean-square cut radii on the common low orders through 96 to bound \(\|H^\circ\|_1/D,\ \||D_\theta|H\|_1/D,\ \||D_\theta|^2H\|_1/D,\ \||D_\theta|H\|_{1.01}/D\). Optimize over the original pairwise convex combinations of the twelve squared budgets for each target. For higher orders use the corresponding maximum ratio of the target weight to \(1.01^j n(n-1.003)\). For the real second derivative that ratio is below .382232 on \(j\ge97\). Add the separate known trial. Write \(h_1,h_2,h_{1,w}\) for the resulting last three derivative quantities.

R484 bounds the full oscillatory derivative \(\||D_\theta|(\delta P^\circ-|D_\theta|\delta H^\circ)\|_{1.01}/D\) by \(.0431U+.00027m\). Its mean inequality gives \(u|\delta P_0|/D\le .0141U+1.001m\). The lowest positive frequency is three. The normalized complete exterior slope is consequently bounded by
\[
 p=h_{1,w}+(.0431/3+.0141/.9997)U+
                 (.00027/3+1.001/.9997)m+4.53|\gamma|.
\]
The projected annular slope inherits this whole Wiener bound by the natural multiplier compression on the actual cut. In the real norm its angular derivative costs at most \(h_2+.0431U+.00027m+.024533|\gamma|+.010021p\), including the differentiated projection commutator. Substitute the actual \(h_1,h_2\) into the projected \(A H_{ss}\) equation from the original-cut proof. The full unaugmented R607 determinant vanishes on the cut. The true northern scale, frozen source, original height and multiplier inverse are included. [Polar differential and northern scaling](../results/R484-a-full-scalar-dirichlet-chart-on-both-threefold-positive-polar-caps.md).

The complete values, original-cell fees and modal residual bounds are in run 48199768551. The south result is artifact 16235102841, ZIP SHA256 9544a05c7595a69c3ea958eb55960a968c0825ef29130b68bf34aae7bebbebdf. The north result is artifact 16236615775, ZIP SHA256 3714bb119152d79f16d4b18da4cde208c8e747465852ba592c57c9094d23aee3. [Signed physical cut run](https://github.com/Rogerhu12/math-research-public/actions/runs/48199768551).
