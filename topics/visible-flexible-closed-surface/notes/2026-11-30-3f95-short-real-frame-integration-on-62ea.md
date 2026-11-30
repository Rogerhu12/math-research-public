# Integrating exact tangent frames on the 96-span torus

The physical 96-span field in run `46386169025`, job `141736931050`, is `0f85cb34f401b396c9322db52e4006ef47459e8be40091dc283eedcfdd11e0a0`. Its coefficients are `b9276130840044f3dbdfdd961ae3909611fc6d6c618c7269ceadcf0ebf927733`, its complete frozen metric is `62eabbfcd016381b674b153533fcc02f152a2925734613baa148cad80261edc5`, and its complete reference archive is `47288f91a8b1eff60e6d494eb6cb38f351eef6f3e3f82f590d0ec8d15d4dd8a9`. Both constructions preserve the exact physical endpoint two-jets. The inlet uses R358's actual `5db6aaf1…` Fourier field.

On $352\times128$ genuine material sites set $C=(X_s/\sqrt{E_0},X_u/\sqrt{G_0})$. Compute its nearest orthonormal two-frame by the positive two-by-two inverse square root. The global step integrates the resulting two columns as the derivatives of one clamped position using 175 radial controls and 278 angular channels. A positive radial weight, fixed throughout, increases by a factor up to six at the worst latitudes. With the actual trigonometric midpoint transform and rotating cylindrical frame the two horizontal combinations use frequency $3j+1$ and $3j-1$. The vertical combination uses $3j$. Each radial normal matrix is banded of half-width five. This solves the full weighted position least-squares problem with the two endpoint jets clamped. The relaxed reflected iteration uses the same two projection operators.

The independent mixed-mode fixture reconstructed every original position coefficient to $6.94\,10^{-18}$, and the polar-frame error was $2.23\,10^{-16}$. On the genuine physical field the initial training-grid spectral peak was $0.0010590728515756426$. Each method performed 96 updates.

| Method | First unscaled peak | Last unscaled peak | First weighted mean squared distance | Last weighted mean squared distance |
|---|---:|---:|---:|---:|
| Orthogonal then integrable | .00238190839474 | .00291011938741 | 1.51682726e−7 | 1.35903015e−7 |
| Relaxed reflected | .00450707831802 | .00377619503306 | 1.72764287e−7 | 1.11167127e−7 |

No tested scaled iterate improved the training maximum. Consequently no nonzero proposal entered the seven-grid final comparison. The parent was remeasured on all seven grids, whose largest peak was $0.0010764017113933078$ at $(t,u)=(0.07091724137931034,0.9391404365220859)$. The returned position and error certificate remain those of the original field. The observed decrease in weighted average squared frame error alone gives no decrease in the requested maximum.

The frozen scientific source is commit `6193f8d4447e964bc6cd978c36853c23c8072087`, workflow `514e3f8434371e278da5255fa0ae377bf9a0c99a`, trigger `4c3dc5ee19fc24b5981bcee9a6cd42e5480f23ef`. The streamed final receipt has SHA256 `a9032a2a723f1f006fb88c516162466b452b17f3c3a02752431d0ca5c54933b4`. The independent next experiment projects only frames whose true singular values exceed a prescribed two-sided tolerance.
