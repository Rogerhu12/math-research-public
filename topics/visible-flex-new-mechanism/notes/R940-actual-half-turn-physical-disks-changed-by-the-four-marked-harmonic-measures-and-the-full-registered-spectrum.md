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

## Actual conjugates and the signed boundary test on the changed disks

In [the Neumann continuation](https://github.com/Rogerhu12/math-research-public/blob/3d5447f744d30506fd8afec19490a5ca6bb321aa/topics/visible-flex-new-mechanism/scripts/r940_release_the_impossible_common_pole_jet_and_solve_an_exactly_compatible_cubic_physical_family.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/3d5447f744d30506fd8afec19490a5ca6bb321aa/topics/visible-flex-new-mechanism/computations/20261211-adjusted-common-pole-curvature-with-an-exact-physical-determinant.json) in run 48786327084 the two conjugates $W$ use the free-boundary half-turn-odd space, with the outer load given by the derivative of the prescribed unit circle, and the harmonic pair $Y$ uses its Dirichlet lift plus a zero-trace correction. The anti-periodic sector excludes constants. We vary all positions and the shared polar jet. The new terms in the cost compare the real Fourier coefficients of the conjugate traces, weighted by square root of frequency. They are differentiated by the free-boundary adjoint. A finite-difference test over the complete list of observables at the largest of the three tested increments returned errors $3.06\cdot10^{-8},3.49\cdot10^{-8},2.50\cdot10^{-6}$ or less for the area, energy and boundary blocks. The total derivative in the shared polar curvature agrees to relative error $2.45\cdot10^{-10}$ at step $10^{-6}$.

For verification, the [boundary inequality](../results/R940-two-harmonic-conjugates-give-a-single-sharp-boundary-test-and-a-uniform-reconstruction-bound-for-arbitrary-marked-disk-metrics.md) uses the integrated squared error in $dW-J\sigma dY$ and the negative signed area of the difference of boundary traces. It is tested in both orders over all pairs. The coarse input and output use five and nine clocks respectively. The refined pairs use only the three clocks 0, 1/2 and 1. The following estimates use the larger Galerkin systems (40 angular degrees of freedom for each scalar sector, 256 angular quadrature sites on the half-turn, and order eight radially). The discrepancy in the normalized area moments includes all the tested indices through degree six. In each row the largest implied tolerance occurs for $(0,1/2)$.

| physical steps | area discrepancy | largest conjugacy error norm | signed area at worst pair | estimated tolerance there | estimated tolerance at endpoints |
|---|---:|---:|---:|---:|---:|
| input | .00309486 | .00294979 | .00004007056 | .000622385 | .000454416 |
| 22 | .00438459 | .00303958 | .00004315263 | .000651308 | .000486985 |
| 54 | .00285176 | .00304381 | .00003608219 | .000498464 | .000361772 |

The final worst pair has $\sqrt{2|\widehat I|}=.008494962$ versus a predicted upper bound of .005999559 at one ppm. On the coarser tests **none** of the final pairs gave a positive implied tolerance, illustrating the need for accurate conjugates. These are numerical quadratures. They give no rigorous exclusion of the actual surfaces without bounding the relevant integrals. The three refined energy discrepancies at output are .00170100, .00168891 and .00168942. The shape change also alters the full registered spectrum.

| updates | shared polar curvature | peak spectrum at 17 times | peak focal at 17 times | initial sampled radius |
|---|---:|---:|---:|---:|
| 22 | −.16944391 | .04966669 | 1.136365 | 1.484652 |
| 54 | −.18593366 | .03214116 | 1.053564 | 1.484991 |

The last spectrum peak is at $(.1875,.302373,3.6279296875)$ and the focal peak at $(0,.40565,.759765625)$. The shared signed determinant remains active but the geometric inequalities fail. In particular it does not suffice to decrease the boundary coefficient discrepancies at fixed quadrature resolution.

Archive 16529095488 SHA-256 b4cb994ee84d2cb7bb3e13380d08599182081b86420fbd426d3f329c14c3ee08. `compatible-pole-0.npz` SHA-256 fa87e96a56a503e2a10667c66703a9613afcfa1347719e27b68c6e610a81b5e6, `compatible-pole-1.npz` SHA-256 d87eaa6c6b8718541cbb0fbcd8ff226079a03bb7b358b09fc2abdfda9486ab6b.

## Curvature margin and rotation of the principal directions on the actual conjugate input

In [the two-sided wall model](https://github.com/Rogerhu12/math-research-public/blob/404108840e94cb2f779f3d56204497e6415014f2/topics/visible-flex-new-mechanism/scripts/r940_release_the_impossible_common_pole_jet_and_solve_an_exactly_compatible_cubic_physical_family.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/404108840e94cb2f779f3d56204497e6415014f2/topics/visible-flex-new-mechanism/computations/20261211-adjusted-common-pole-curvature-with-an-exact-physical-determinant.json) in run 48805463890 the physical fields, the full nonradial tensor and its shared polar curvature are updated together. The harmonic terms now retain the area and conjugate boundary traces. All three energy measures remain in the checks. The first-order response includes the actual rotation of both generalized eigenframes in the local quadratic model. For a scalar potential $\psi$ on an eigenvalue pair $x,y$ of a symmetric matrix, the mixed entry of its symmetric increment enters the second variation of the trace potential with coefficient $2(\psi'(x)-\psi'(y))/(x-y)$. This is used with symmetric whitening for the pencil, and a positive move cost. The gradient of the exact cost is preserved. The resulting trial model does not include every second derivative of the physical fields.

The focal prices use reciprocals of both signed slacks, with the residual extended linearly below the last allowed slack. The centered area and boundary responses have relative errors below $2.81\cdot10^{-8}$ and $3.49\cdot10^{-6}$ at step $10^{-5}$. The complete cost tests have errors below $3.44\cdot10^{-6}$ and $1.25\cdot10^{-8}$ respectively.

| additional steps | peak spectrum at 17 clocks | peak focal | shared pole determinant | initial sampled radius | minimum weighted support |
|---|---:|---:|---:|---:|---:|
| 20 | .02871326 | 1.074367 | −.22616609 | 1.484883 | .135842 |
| 49 | .03312410 | 1.074079 | −.10132614 | 1.485483 | .133836 |

The first stage improves the measured spectrum of the 54-step input but the final stage loses that gain. Both new focal peaks occur at time zero and $y=.990715$. The last spectrum peak is at $(0,.286099,.0185546875)$. The final refined nine-clock boundary test gives an estimated necessary tolerance .000683114 at the pair $(0,1/4)$, and .000301040 at $(0,1)$. The coarse test gives zero for both. The final refined area discrepancy is .003146805. These samples do not prove a continuum bound.

Archive 16539272169 SHA-256 301434d0f1cce3f2527281ce912102e4fe2f73a63efcca8aeef9de43a7fd75c0. `compatible-pole-0.npz` SHA-256 ef912a85854e6f296aae9f2efc3d4e24c04bbbb01d4e9f843d3932d827224e06, `compatible-pole-1.npz` SHA-256 d5a2210bcf2af727c9503871b04f10c478ece91343ef32c8db033577c1025081.
