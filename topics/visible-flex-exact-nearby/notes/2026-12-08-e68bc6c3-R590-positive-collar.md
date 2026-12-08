# Third material derivative and coefficient rates on the positive collars of the 47-mode lock

This calculation uses the scalar, metric, and frozen auxiliary column of [R590](../results/R590-forty-seven-complete-material-meridians-at-the-physical-rotation-lock.md). Each row covers every material angle and the whole positive collar from the current turning circle through the stated distance. The two time derivatives in the last four columns use the positive time direction and the material angular drift of R546. Here \(a,d\) are the radial and angular coefficients normalized by their values on the turning circle.

| Side | Distance | \(|z_{\tau\tau\tau}|\) | \(|a'/a|\) | \(|a''/a|\) | \(|d'/d|\) | \(|d''/d|\) |
|---|---:|---:|---:|---:|---:|---:|
| South | .001 | 17.097969 | .100072 | 199.252 | .115818 | 195.535 |
| South | .003 | 17.394166 | .261384 | 203.236 | .250094 | 199.443 |
| South | .006 | 17.694093 | .555910 | 206.501 | .533363 | 202.634 |
| North | .001 | 18.411775 | .399641 | 60.081 | .429447 | 66.759 |
| North | .003 | 103.728186 | .452509 | 295.516 | .490373 | 312.005 |
| North | .006 | 103.728186 | .479446 | 295.516 | .526352 | 312.005 |

The southern input is the full R590 six-jet row on R539 group 33, \([4.634581119672095,4.702598729359129]\), and the northern input is its row on group 56, \([6.198986142473858,6.267003752160892]\). Both contain their requested collars after the [actual root changes](2026-12-07-e68bc6c3-R590-physical-turning-symbols.md). The explicit \(d_1 A_3\) is identically zero there. The total scalar on these sets is \(v_b+z\). The original frozen metric and its enclosure for \(|\delta\eta|\le1.335\,10^{-10}\) contain the present \(|\delta\eta|<1.387516\,10^{-12}\). Its earlier root location pads \(3\,10^{-11}\) south, \(5\,10^{-10}\) north also contain the present locations. Only this metric input is carried across. The projected mass, differentiated forcing, and drift-rate ranges were evaluated on the current field.

Apply the [positive-collar equation](2026-12-07-e68bc6c3-R556-positive-collar.md) in the original \(d\tau,d\theta/(2\pi)\) normalization with orthogonal projection onto the 47 cosines. Differentiation in \(\tau\) of the projected Gauss numerator leaves the highest unknown multiplied by \(P_{46}(-CW^{-3/2})P_{46}\). The scalar is \(z\) above its frozen R497 reference, so every further angular derivative of a \(z\) component costs 138 in real supremum norm. Recover ordinary time derivatives from the six unit-frame components with the local \(w,u\). Restore the scalar supremum from projected \(L^2\) at cost \(\sqrt{93}\). The nonlinear coefficient changes and the original \(F_\tau\) are evaluated by paired interval products on each whole radial-angular box. The auxiliary contribution uses \(|\kappa|<8.699\,10^{-12}\), the fixed baseline exterior profile and original cut-off; the two derivative bounds are \(2.114493,3.117808\). The modulus of the signed radial-degree coefficient is bounded below by .82701692 south and .36744219 north on the full .006 collars.

Insert the actual meridional third-derivative bounds in the differentiated angular-drift equations. Each second-rate bound is for \(\dot L+L^2\), with \(L=a'/a\) or \(d'/d\), calculated on each cell before maximization. The two full meshes had 623 and 663 radial cells, each with 1024 closed angular arcs. The interval expressions retain the full 97 frozen Möbius modes, the angular chain rule to third order, and the complete northern double-integration correction.

Run 47958367624, southern job 147114023835 and northern job 147114024772. Inputs were the previously verified meta.json and jets.bin with SHA-256 ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b and 55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5. [Current specialization](2026-12-08-e68bc6c3-R590-positive-collar.py) · [Ground states and complete cut maps](2026-12-08-e68bc6c3-R590-complete-positive-graphs.md)
