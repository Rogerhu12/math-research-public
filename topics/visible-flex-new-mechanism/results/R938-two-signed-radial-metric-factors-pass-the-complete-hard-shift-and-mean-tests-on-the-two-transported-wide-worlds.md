# Two signed radial metric factors on the transported wide annuli

**Verified on 2026-12-05.** Run [47451439162, job 145453940282](https://github.com/Rogerhu12/math-research-public/actions/runs/47451439162/job/145453940282) produced a distinct radial reference and Cartesian surface for each of the two previously transported nonround polar caps. Both new metrics pass the directed Gaussian curvature bound and the comparison at all 256 hard angular offsets. Five bidirectional passes leave nonempty intervals for the two signed latitude means. Both surfaces still have shorter sampled chains than their reference lengths, excessive bending and penetration of the normal balls tested at one tenth of the sampled diameter.

Let $x$ be the original normalized material length and $g=\lambda^2 dx^2+P^2du^2$. Two signed cubic splines, zero in open neighborhoods of both ends, give $\widetilde P=e^\sigma P$ and $\widetilde\lambda=e^{\sigma+\nu}\lambda$. The radial and circumferential changes may have different signs. The fixed material correspondence uses the stored boundary-locked annular harmonic trial. The reference coefficients in the new Gram computation are evaluated at that correspondence. With $\alpha=\lambda^{-2}$ and $\mu=PK$, the numerator of the new Gaussian curvature is
$$
\widetilde P\widetilde K=e^{-\sigma-2\nu}
[\mu-\alpha P\sigma''-(\alpha P'+\alpha'P/2)\sigma'+\alpha\nu'(P'+P\sigma')].
$$
The reference checker uses true dyadic spline coefficients and Bernstein hulls for the derivatives on each original radial interval. Every accepted change has separately passed the previously specified 256 directed comparisons against its own hard pose and the whole 160-cell mean test.

The physical step places 22 compactly supported $C^2$ functions in world coordinates at actual diameter witnesses, short-chain points and curvature peaks. Each function allows displacement in three Cartesian directions. A material collar cutoff preserves the two open donor neighborhoods. A single joint solve per body uses 66 Cartesian coefficients and ten signed radial coefficients. The training set has 7,637 residual rows drawn from the full Gram tensor, actual generalized principal curvatures, the two moving normal balls, the selected direct chord chain and the sampled diameter. The eight metric amplitudes and ten nonzero physical amplitudes used across the two bodies are new. Two unchanged physical controls were measured for comparison at their respective new metrics.

| Quantity | $h=.82$ | $h=.66$ |
|---|---:|---:|
| Initial reference length | 1.609 | 1.408 |
| Accepted metric amplitude | .018 | .16 |
| Length by 24-point quadrature on each spline interval | 1.60723361 | 1.39025553 |
| Directed length enclosure | $[1.6072\pm0.0000655]$ | $[1.390\pm0.000468]$ |
| Directed upper bound on $|K|$ | 1.089245 | 1.095482 |
| Smallest passing angular comparison margin | .000893855 | .016621970 |
| Accepted physical amplitude | .20 | .20 |
| Independent maximum relative Gram error | .731632 | .901646 |
| Independent principal stretches squared | [.375613, 1.731632] | [.360764, 1.901646] |
| Independent maximum absolute curvature | 5.368009 | 6.168686 |
| Separate lower and upper collar curvature peaks | 4.402725, 5.194456 | 4.437506, 4.500557 |
| Sampled diameter | 3.109873 | 3.152751 |
| Penetration fractions for the two signs at $D_{\rm sampled}/10$ | .065043, .002400 | .062876, .019289 |
| Independent shortest finite chain under the hard pole-height reach hypothesis | 1.397424 | .958673 |

All six endpoint updates of both sampled physical fields are exactly zero. The prior finite donor seams, including their recorded roundoff, are inherited. A failed hard comparison at a larger amplitude only means the directed screening method did not establish that comparison. The finite geometry and chain reads have their original sampling scope. The earlier directed two-energy bounds for the separately defined polyhedral annuli require an additional marked quasiconformal comparison before application to a smooth body.

The receipt identifies exact input and output arrays for both full layouts and two independent collars. Its summary is 30446 bytes, SHA-256 `d12c22d15ef13b0f010819b3b8c9eac47d35f36b2d31a6a5536625b4a2355c32`. The complete artifact is 5210511 bytes, SHA-256 `60ac65e637ef0ce6caf5aea1a01a679ce239cb524165171729e5fbf6dbd82fef`, artifact 15901683389. Scientific runtime was 4.836716 seconds. The Cartesian/metric kernel is `be973a3dd88f91b9b6d90bc4211b77df161cb68f`, the directed reference checker is `848697a0a24e7d4716c98504b329638e8a0bc61d`, and the entry is `8074f50441b1ef7a06a969b78db0e3eac9ecf200`. [Configuration](../computations/change-the-two-signed-radial-metric-factors-and-the-world-supports-of-the-transported-marked-polar-annuli-20261205.json) and [source](../scripts/r938_fit_two_signed_registered_radial_metric_factors_and_world_space_bends_after_the_two_true_polar_donor_transports.py).
