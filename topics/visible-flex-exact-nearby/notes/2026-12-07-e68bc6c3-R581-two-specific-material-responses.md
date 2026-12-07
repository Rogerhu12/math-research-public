# Two signed particular responses of the complete 47-mode meridional linearization

The reference is the exact Hermite/double-moment R497 field, state SHA256 27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203, with both raw polar graphs, the exterior multiplier, the scaled radius parameter and both gauges as in R581. The first right-hand side is the negative physical residual. The second is the physical \(d_1\) interior metric perturbation with the held \(A_3\) field. The data vector uses the material modes \(0,\ldots,46\). Every mode retains its full meridional dependence.

Run 47925084955, job 146998144660, selected both trial vectors with an unshifted block elimination on the original 19,602 nodes. The two directed meridional residuals use 59,392 and 65,431 complete common-clock subintervals. The actual mass, both signed end sources, both non-diagonal cap derivative errors, the frozen exterior column and the corotational gauges enter the estimate. The sign convention is fixed by measuring the equation for the negative of the stored vector against the positive physical load. The integral norm is the R581 complete material \(H^1\) energy with Euclidean coordinates \((16\delta\eta,\delta\kappa)\).

| Right-hand side | Trial energy | Nodal dual residual | Zero-node dual residual | Verified norm of exact response |
|---|---:|---:|---:|---:|
| Negative physical residual | \(1.684835\,10^{-11}\) | \(1.377491\,10^{-16}\) | \(5.762483\,10^{-16}\) | \(1.515511\,10^{-10}\) |
| Interior control | \(1.236635\,10^{-5}\) | \(1.507273\,10^{-9}\) | \(4.632320\,10^{-9}\) | \(1.180675\,10^{-3}\) |

All table entries are upper bounds. The six full pointwise quantities for the first **trial**, in order \((|z|,|z_\tau|/w,|z_\theta|/w,|H_{ss}|,|H_{s\theta}|,|H_{\theta\theta}|)\), are bounded by \((2.545\,10^{-12},1.773\,10^{-11},7.209\,10^{-13},6.779\,10^{-10},1.210\,10^{-11},2.217\,10^{-11})\). Their use in a nonlinear argument requires a separately enclosed correction. The two signed coordinates of this trial are \((-1.159031645\,10^{-11},3.547465\,10^{-19})\) up to the displayed rounding. The corresponding control trial has \((-8.861050659\,10^{-6},6.807353\,10^{-14})\).

The two binary trial SHA256 digests are 95634f4d66090509b6331afda2e9d9a615f22ddc1eced5ca901fa0b103a96bcc and f8528f8f667847a5ebc3d0909e3ae0159f6a6c9dd086d076667a8d72adbef375. Artifact 16107353409 had ZIP SHA256 0cb54d510a4adf0bd60b3a832d2735fb4e9ff1394a349c473601b51e73342d17. The physical body integrates the four original exact-centre low source shards and the four high shards retained by runs 47911320573 and 47906426038. The read-only entry dfc8b86ec0848236071b08ecaaec5bb9c5e050e3 fixes the two original cap inputs, the signed stream, and the source and validation programs. The earlier default-Python attempt stopped during SciPy installation, before solving. The original whole-inertia certificate is reused.

## The corrected signed action

The unshifted nodal correction uses the signed center of the first response and the same exact R497 field. With the seven cellwise zero-node weights, completed run 47926965414 gives the following outward upper bounds. The columns give the represented norm, zero-node lift, remaining weighted zero-node source, and the total norm of the true response.

| right side | trial | lift | remaining | true norm |
| --- | ---: | ---: | ---: | ---: |
| original negative Newton load | 1.684775e-11 | 1.350027e-15 | 1.769231e-17 | 4.834333e-11 |
| unit interior metric/material column | 1.236587e-5 | 9.459393e-9 | 2.071376e-11 | .000330240 |

The corrected trial SHA-256 hashes are `08193f119493fd303f34ecfcc782d15b2bf322eb04533a072f69203ea4661d10` and `ca70cbdbcbc4b5e7af1316376722883ed4d2620ef5b42c47a541432b3bcc28e0`. Run 47929269081 splits the negative-trial nodal price on the same input. The signed center is below 2.451e-20, while the positive gradient-coefficient enclosure contributes 1.126e-16 and the two genuine boundary sources together cost less than 9.246e-18. The total true errors of the trial fields are below 3.149558e-11 and .000317874, respectively. These estimates concern the two linear responses.

## Nonlinear weak load of the represented correction

Use the particular quintic $h$ and its two scalar coordinates with SHA-256 `08193f119493fd303f34ecfcc782d15b2bf322eb04533a072f69203ea4661d10`. Take the line through the original R497 data in precisely this direction. The R539 weak Taylor identity, including both physical conormal primitives and their endpoint flux, gives a remainder below **4.113e-19** in the complete material dual. The finite output uses the original center and amplitude gauges and the same fixed exterior column. The auxiliary multiplier has no second derivative in this frozen formulation.

Let $J=W^{-3/2}$, $X,M,C$ be the physical orthonormal Hessian-minus-metric entries and $N=-w^2FJ$. On each of the original 96 middle and $2\times240$ polar cells, write $dX,dM,dC,dW,dK$ for bounds on changes divided by line parameter $t$. The six signed-trial jet bounds come from 59,392 closed common pieces. Changes of normalized Hessian include the two conformal-scale factors and the connection change. In the radial and angular diagonal entries use $23,35$ to bound the corresponding unscaled entries plus one, and $5$ for the mixed entry. These follow from the R539 cell bounds for $JX,JC,JM$, $W\le4.425$ and the outer collar table. The cellwise bound
$$
 |N_t-N_0|/t\le1.0002w^2[ |JC|dX+|JX|dC+2|JM|dM
 +J(dX dC+dM^2+4.425dK+|K|dW)]
 +10^{-5}(2.001|g|+1.5002dW/W)
$$
uses $g=\delta\log w$. Multiply the resulting radial $L^2$ sum by $[3(1.588)\|h\|_\infty+\|g\|_\infty(1+6(2.214)(1.588))]/2$. This bounds the density part by $2.989\cdot10^{-19}$. The three other main volume terms cost $1.420,7.163,1.915$ in units of $10^{-20}$, respectively. The remaining base-density term is below $3\cdot10^{-24}$.

The two nonconstant cut $H^{1/2}$ norms are below $4.125\cdot10^{-18},1.023\cdot10^{-18}$ on these same represented traces. Consequently $Y=\|h_{\theta\theta}\|_2/w^2\le138^{3/2}\|h^\circ\|_{H^{1/2}}/w^2$ is below $1.994\cdot10^{-11},1.752\cdot10^{-11}$. The Wiener factor for $j=1,\ldots,46$ is at most $1.287\sqrt{92}$ by weighted Cauchy–Schwarz. On the complex line of radius $10^6$ the two R484 aperture parameters remain below .001350 and .000326 and the scaled mean is below .000017. The full analytic polar derivative, with its principal term retained, then gives the two Cauchy errors $3.981\cdot10^{-21},1.163\cdot10^{-21}$. The old-boundary deviation, drift, and traces of the weak flux are included separately. All real estimates apply on the prescribed line for either sign of its parameter. This is a Taylor price on the explicit trial and applies prior to any continuation argument for the nonlinear equations.

The numerical checker is `2026-12-07-e68bc6c3-R581-represented-trial-taylor.mjs`. It substitutes the displayed inputs in the R539 directed decimal kernel and uses its original R539 coefficient receipt.

### Sixth-order prices on the two signed responses

The two corrected quintics and the reference material clock have the hashes above. For each of the 11,906 closed time elements the six-order coefficient observer uses the signed source models from the four earlier partitions and all 93 angular moments. A Taylor model of degree five, with the sixth derivative bounded on the whole element, encloses each element flux and value integral. The seven common angular envelopes are the R487 Ritz coefficient envelopes \(18,3,20,45,1.33,850,210\); the numerical repairs in that observer are retained. The zero-node residual is reconstructed in the seven existing energy bands, including the two material borders, gauges, physical cut traces and nonconstant polar responses.

| Response | Trial norm | Nodal residual | Weighted zero-node residual | Zero-node lift | Complete response norm |
|---|---:|---:|---:|---:|---:|
| Negative material load | \(1.684775\,10^{-11}\) | \(1.963938\,10^{-17}\) | \(3.774255\,10^{-19}\) | \(1.157172\,10^{-15}\) | \(2.170728\,10^{-11}\) |
| Unit interior physical control | \(1.236587\,10^{-5}\) | \(1.473344\,10^{-11}\) | \(2.827149\,10^{-12}\) | \(7.824341\,10^{-9}\) | \(1.654320\,10^{-5}\) |

For the second row the prescribed scalar displacement is \(d_1 A_3\). The source observer forms the signed coefficients of \(d'_1\) and \(d_1\) before enclosure in both the flux and value. The smooth probability density defining \(d_1''\) is integrated using its linear interpolant on \(2^{19}\) subintervals. Normalization and \(\|\beta''\|_\infty<416\), \(\int\beta>.2\) give normalized \(L^1\) error below \(520/2^{38}\). On the four disjoint transition windows the analytic derivative bounds are \(|d_1'''|<21000,\ |d_1''''|<6.72\,10^8\). Constant density mass and first moment are preserved on completed windows by symmetry. The quadratic local expansion of \(d'_1\) and its interval remainder are multiplied by the sixth-order material coefficient model, including the lower-end and upper-end clock uncertainty. With the continuous reconstruction and complete R581 inverse, the corrections to the two represented trials are less than \(4.859531\,10^{-12}\) and \(4.177330\,10^{-6}\). These two norm conclusions concern the original reference derivative with both physical caps. The nonlinear shooting condition uses the additional bounds in R588.

The observers are `R581-sixth-order-material-coefficients.py`, `R581-sixth-order-signed-residual.py` and `R581-signed-interior-physical-column.py`, all with prefix `2026-12-07-e68bc6c3-`. Runs 47935483154 (job 147040563060) and 47940138295 (job 147051178741) give respectively the first and second rows. The original signed inertia and both represented trials are inputs to these measurements.
