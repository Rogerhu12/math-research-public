# Both turning symbols of the exact 47-meridian rotation lock

Use the actual R590 \((v_b+\xi_*d_1 A_3+z,w_b\exp(\xi_*d_1+\delta\eta\,g))\), with its eight-step upper bound \(|\delta\eta|<1.387516\,10^{-12}\). The compact pulse and held scalar are identically zero in neighborhoods of both roots. The six respective value/first-gradient/Hessian bounds are the R590 full negative-band row at the southern root and its tighter local group 56 row at the northern root. The added field has material frequencies \(0,3,\ldots,138\). These data give the following strict outward enclosures.

| Quantity | South | North |
|---|---:|---:|
| Material time | (4.671418214845472, 4.671418214845775) | (6.230920331075250, 6.230920331080706) |
| Metric radius | (1.001970958224092, 1.001970958227543) | (1.592792518346025, 1.592792518354876) |
| Physical density mean \(q_0\) | (1.007003645901896, 1.007004839443066) | (.919527167170416, .919527625129401) |
| \(\|V\|_\infty,\ \|\partial_\phi V\|_\infty\) | 2.520008, 8.837384 | 1.295852, 4.658808 |
| Positive lower bounds on \(W,-B_{\theta\theta}\) at the root | .651463, .568398 | 1.153447, .500122 |

For the root position, subtract the perturbation in \(k\) at the old root and divide by the directed derivative enclosure across its capture interval. Evaluate \(u,w\) on the entire resulting interval; for \(q_0\) include the tensor change, time displacement, and original R549 reference offset. Retain the correct physical normal orientation at both ends. In the scalar slices use the two closed dyadic Hermite panels 741 and 3688 of the original R497 state and its two exact balancing moments; each slice contains the entire new root interval. Reconstruct \(\partial_\tau z,\partial_\theta z,\partial_\tau^2 z,\partial_\theta^2z,\partial_{\tau\theta} z\) from the six new real bounds and \(w,u\). Repeated material angular differentiation is bounded by \(138^k\) times each available jet. The interval checker evaluates both root tensors \(A_1,D_1\) on 1024 angular half-cells, applies the actual curvature-angle derivative \(q_0\sqrt W\,\partial_\theta/[w(-B_{\theta\theta})]\) at every order, and encloses the Liouville potential and its derivative on 2048 half-cells. All powers, curvature-coordinate derivatives and trigonometric cell interpolation errors enter the signed enclosures before absolute bounds are taken.

The labels below use the R546 definitions. The two combinations are calculated directly on each angular interval; “mean” is \((3A_1+2D_1)/10\) in the recorded orientation, and “difference” is the separate coefficient in that same root calculation. The entries are upper bounds on the respective sup norms.

| Symbol | Derivative order | South | North |
|---|---:|---:|---:|
| a | 0 | 0.045627 | 0.389670 |
| a | 1 | 0.059678 | 0.091850 |
| a | 2 | 1.147224 | 0.735311 |
| a | 3 | 176.919569 | 26.395107 |
| a | 4 | 34478.748435 | 3782.047134 |
| d | 0 | 0.055748 | 0.412950 |
| d | 1 | 0.059697 | 0.091848 |
| d | 2 | 1.147085 | 0.735376 |
| d | 3 | 176.836485 | 26.387432 |
| d | 4 | 34479.146721 | 3782.042012 |
| mean | 0 | 0.023573 | 0.195040 |
| mean | 1 | 0.019075 | 0.013753 |
| mean | 2 | 0.546906 | 0.143966 |
| mean | 3 | 88.381822 | 11.597686 |
| mean | 4 | 17238.488061 | 1879.229000 |
| difference | 0 | 0.018897 | 0.045584 |
| difference | 1 | 0.081977 | 0.169610 |
| difference | 2 | 0.892072 | 1.317590 |
| difference | 3 | 121.228134 | 26.423807 |
| difference | 4 | 23587.714832 | 3137.153302 |

The physical state and clock SHA256 identities start with 27cddcefea and 86e3. The source reads the same verified material scalar jets (55b0b023…) and clocks/endpoint moments (ebe7a8d8…) used in R591. The two complete signed Q128 root tables and exact Q160 endpoint brackets are in run 47950964397, job 147088618938, output line `P46_TWO_ROOTS`. The input function emits only the two local scalar slices. The relative root position, radius and angular tensors are then computed for this parameter and degree.

[Actual field](../results/R590-forty-seven-complete-material-meridians-at-the-physical-rotation-lock.md) · [New checker](2026-12-07-e68bc6c3-R590-physical-turning-symbols.mjs) · [Original directed root operations](2026-12-07-e68bc6c3-R579-physical-root-symbols.mjs)

## Radial parameter inclusion and both complex root circles

The three existing scalar radial implementations ([averaged Riccati](2026-12-07-e68bc6c3-R557-averaged-radial-envelope.mjs), [finite Riccati](2026-12-07-e68bc6c3-R557-direct-finite-riccati.mjs), [weighted Langer](2026-12-07-e68bc6c3-R557-weighted-langer-continuation.mjs)) all read the same [moving-root input](2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json), blob 1400105955789abd94344ba9a11318b0a1d5501e. Its two Q160 intervals print as [4.671418214831186,4.671418214860061] and [6.230920330815686,6.230920331340270]. Both new intervals in the first table are strictly inside, more than \(1.42\,10^{-11}\) and \(2.59\,10^{-10}\) from the respective old boundaries. The old input takes \(\eta_0\pm1.336\,10^{-10}\) with the same fixed \(\lambda_{\rm metric}\); R590 has \(|\eta-\eta_0|<1.387516\,10^{-12}\), and its \(d_1\) is zero on the two positive wings and near the roots. The respective new \(q_0\) intervals fit [1.0070,1.008] and [.9195,.921]. This includes all inputs of the previous **scalar radial** comparison.

Use the new [R592 material-domain estimate](../results/R592-analytic-characteristic-coordinates-at-the-forty-seven-mode-rotation-root.md), \(\Re W>.647640182,\ \Re b>.457019264\) for \(b=-C\), including both whole root circles on \(|\Im y|\le .030\). For either \(f=W,b\) the holomorphic function \((f(z)-f(x))/(f(z)+f(x))\) maps \(|z-x|<.030\) into the unit disk and vanishes for \(z=x\) real. Schwarz's lemma gives \(|f(x+it)|\le(19/11)f(x)\) when \(|t|\le.008\). The middle-region [R562 baseline coefficients](2026-12-07-e68bc6c3-R562-whole-material-body-transfer.mjs) use \(W_b<4.426,\ |C_b|<7.525\); the [R590 coefficient change](2026-12-08-e68bc6c3-R590-polar-crossing.md) is \(<4.607\,10^{-6},.000025\), respectively. Thus the real bounds 4.427 and 7.61 give the complex upper bounds 7.648 and 13.145. Independently the [group-33/56 rows](2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json) give \(|C_b|W_b^{-3/2}<1.870,.565\); this alone yields the alternative whole complex bound \(|b|<30.2\). These estimates imply all four old complex potential inputs \(.64<|W|<52,\ .45<|b|<114\) on the required material strip. Both real \(|V_\phi|\) are below 9 by the first table. The angular Sturm coordinates, labels and Liouville derivatives are taken at the actual new root.
