# Physical changes under the four marked harmonic measures

**Numerical evidence.** The [physical computation](https://github.com/Rogerhu12/math-research-public/blob/93347ddb7bc7a4b5532bd4c60d4f34e9504c7b05/topics/visible-flex-new-mechanism/scripts/r940_release_the_impossible_common_pole_jet_and_solve_an_exactly_compatible_cubic_physical_family.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/93347ddb7bc7a4b5532bd4c60d4f34e9504c7b05/topics/visible-flex-new-mechanism/computations/20261211-adjusted-common-pole-curvature-with-an-exact-physical-determinant.json) in run 48779696452 starts at the [free Gaussian polar determinant return](./R940-the-nine-mode-compatible-pole-and-the-actual-period-eight-free-angle-continuation.md#one-free-signed-gaussian-curvature-for-the-physical-and-common-polar-jets). It fits the actual Cartesian cubic in time and the full common material Fourier tensor with the [four marked measures](../results/R940-a-waist-variation-detects-one-common-unrestricted-metric-on-the-entire-moving-closed-sphere.md). The physical family has half-turn symmetry. The tests allow the marked mixed entry and all the real and imaginary parts of even disk harmonics. No radial coordinate or profile is inferred from the boundary energies.

## Computation

Take $x\in[0,8)$ the fixed material parameter, $\psi=\pi x/4$ and $y$ from waist to pole. In the normalization $E=X_x/J$, $F=X_y/D$ the metric is $G$ with entries $a=|E|^2,b=E\cdot F,c=|F|^2$. For quadrature weight $w$, contract the two scaled derivatives $(\partial_x/J,\partial_y/D)$ with
$$
 wJD\frac1{\sqrt{ac-b^2}}
 \begin{pmatrix}c&-b\\-b&a\end{pmatrix}.
$$
Use the lift $(1-y)(\cos\psi,\sin\psi)$ and homogeneous tensor quintics on the union of the two physical knot sets with antiperiodicity over $x\mapsto x+4$. The homogeneous trial basis vanishes at waist and pole. The cell weights include the opposite half. The measured observables are Zernike moments of the area divided by 12 and of the three physical energy densities divided by $\pi$. The signed cross entry is taken once. The scale 12 is constant throughout.

Each observable needs the derivative of its polynomial in $U$. An energy entry also has one weak load for each differentiated harmonic component, both contributions included for a diagonal entry. Solve the two adjoints with the same stiffness factors. Subtract the two conductivity variations against the adjoints, then pull the remaining derivative through $G$ to all Cartesian coordinates and to the common Gaussian determinant. The latter enters all four time blocks. At step $10^{-5}$ the relative centered difference errors of the area, 11, 12 and 22 blocks were respectively below $4.14,3.70,.28,8.51$ times $10^{-8}$.

The first 19 steps use moments through degree four measured against the current initial shape. The subsequent 31 use degree six measured against the fitted clocks' mean. The initial shape can move in both. These finite prices do not include the singular variation tests of the theoretical local-minimum result.

## Comparison with the actual initial shape

Every entry below is the peak absolute difference from the initial measure of the **same** field, through degree six. The main grid uses seven radial Gauss nodes per interval, 128 angular quadrature nodes per half period and 24 angular basis functions. The repeat uses eight, 256 and 32 with a different angular offset. It checks only times $0,1/2,1$.

| updates | check times | area | 11 | 12 | 22 |
|---|---:|---:|---:|---:|---:|
| input | 5 | .00563906 | .00215602 | .00214859 | .00215038 |
| input, repeat | 3 | .00563861 | .00215604 | .00214833 | .00215008 |
| 19 | 9 | .00494269 | .00258460 | .00257303 | .00256613 |
| 19, repeat | 3 | .00494239 | .00197169 | .00195595 | .00195703 |
| 50 | 9 | .00309459 | .00217715 | .00216976 | .00217097 |
| 50, repeat | 3 | .00309456 | .00180056 | .00178632 | .00178783 |

For the final field the maximum absolute differences between quadrature rules over **matching** times and moments are below $(2.880,2.934,.887,2.347)10^{-6}$. The energy peak of the nine-time check is at $3/8$, outside the three-time grid. The final largest area discrepancy is the sine component of $(m,n)=(2,6)$ at half time. The minimum sampled harmonic Jacobian on the nine-time grid is .0783438. Neither this grid nor the weak Galerkin equations prove invertibility or continuum accuracy.

| updates | shared $K$ | registered peak, 17 clocks | focal | initial radius | maximum mirror ratio |
|---|---:|---:|---:|---:|---:|
| 19 | −.14968932 | .04735017 | 1.085585 | 1.484680 | .891112 |
| 50 | −.13935395 | .03414096 | 1.071040 | 1.484716 | .920409 |

The final registered peak occurs at $(t,y,x)=(.1875,.070404,.0126953125)$ and the focal peak at $(.8125,.97972,2.3798828125)$. The best sampled material spectrum of the preceding input was better. The decrease in the low area moments has not paid for the actual spatial and spectral deficits.

Archive 16522244911 SHA-256 e6b9f1181f34be3316336797e66a579e33a86e9d253c0bac68178d3156e0c0e8. `compatible-pole-0.npz` and `compatible-pole-1.npz` SHA-256 f8990799508c4cc36749e02f8e93e7b687996492801bf80343282acd37c70757 and db0b49aae3f77f683d902ad74559e5e9ac50713c276c8c2be1ec11002ac52e52.
