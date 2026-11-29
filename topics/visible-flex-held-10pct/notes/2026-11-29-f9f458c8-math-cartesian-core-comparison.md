# The older 22-mode mother on the slow36 positive ramp

状态：**有限数值证据；未通过原完整BVP或全时间度量门。**

At the same physical `delta=.0645`, compare the complete R116 22-mode core with the R119 B 24-mode core. Both use R120's slow36 metric. The support sums are .142959706 and .1422 respectively. Each input is the full published vector. All reported stationary geometry comes from a freshly constructed full-angular Cartesian Cauchy field with the method of `2026-11-29-f9f458c8-math-cartesian-first-ramp.md`. The comparison changes the extrinsic core; it does not continue a previously returned BVP or verify the remainder of either prefix.

| Core | Material cells | Cartesian Gram at s=.04 | Frenet velocity difference at .04 | Margin at .04 |
| --- | ---: | ---: | ---: | ---: |
| R116 | 1024 | 2.23383e−8 | 5.67531e−6 | .90476756 |
| R116 | 2048 | 2.04915e−10 | 6.03506e−8 | .90476814 |
| R116 | 4096 | 1.13295e−12 | 3.43286e−10 | .90476814 |
| R119 B | 1024 | 3.31278e−6 | 2.85941e−3 | .92744323 |
| R119 B | 2048 | 2.18172e−7 | 3.96844e−4 | .92847865 |
| R119 B | 4096 | 9.55524e−9 | 1.28526e−5 | .92867206 |

The R116 six-station finite form-curvature maximum at 4096 is 9.5621091 at .03. The value at .04 is 9.51233434. R119 B attains its six-station maximum of 9.5287951 at the inlet. The higher maximum radius of curvature of the R116 inlet reduces its Frenet margin during the rise. Both remained in the physical velocity domain at every reported material sample.

## Which improvement survives projection?

The next test projects the same 4096-cell Cartesian curve into the physical cylindrical Fourier subspace of the original code. The 3072-point projection uses the original radial mean, radial cosine, azimuthal sine, and vertical cosine components. A separately recovered vertical mean does not enter the first and second angular derivatives. For early stations the original exact lift, modulo a retained mode, is the known vector
```
a [exp(i theta_s) + Gamma(theta_0) − exp(i theta_0)].
```
Here `theta_s` denotes the chart at station s, not differentiation in s. The reconstructed slice equals this vector plus the projection of Cartesian position minus this vector. All retained Fourier jets and both angular derivatives of the known lift are evaluated analytically. In particular the program divides the computed squared angular speed by `a² (dtheta/dpsi)²` before measuring its difference from one. The independent check uses 3072 angles offset by 0.31 of their spacing from the projection grid.

Two genuine fixed coordinate maps are compared. `frozen_original_inlet` keeps the original inlet single sinusoid at its inlet coefficient .096 over this segment. `frozen_physical_normal` uses the reference core's exact support-normal angle ψ with material angle `theta(psi)=integral_0^psi rho(phi) dphi`. Each map is a strictly monotone period-equivariant reparameterization. In particular the normal-angle initial curve is exactly `exp(i psi)(h+i h')` in the original radius/tangent basis and carries only the material core's given modes. This table does not substitute the constant .096 for the original varying 65-node computation. The same comparison program accepts a genuine regenerated chart report and the actual geometric flow end as optional input to test that particular chart, with the original cubic spline and cutoff.

| Frozen chart and station | R116 M24 | R119 B M24 | R116 M48 | R119 B M48 | R116 M96 | R119 B M96 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Inlet sinusoid, .02 | 3.41379e−4 | 3.88953e−4 | 6.57057e−5 | 4.03496e−4 | 5.68072e−5 | 1.96770e−4 |
| Inlet sinusoid, .04 | 1.44736e−3 | 1.42307e−3 | 3.08937e−4 | 1.16326e−3 | 1.70935e−4 | 5.28376e−4 |
| Normal angle, .02 | 1.33730e−6 | 4.68230e−5 | 2.21503e−8 | 2.65355e−6 | 3.64566e−10 | 1.47499e−7 |
| Normal angle, .04 | 1.00764e−4 | 1.28940e−3 | 2.76144e−7 | 7.94618e−5 | 3.08739e−10 | 1.17040e−6 |

R116's local Cauchy field is materially easier to resolve. The two M24 results for the frozen inlet sinusoid at .04 are comparable. The larger gain appears with mode refinement in the normal coordinate. At M48 the older core's relative angular error is below 1e−6 at both stations. This measures one metric component at two sampled cross-sections. Its other metric components, true native collocation, outer DN, full reach and all-time errors remain open.

## The full metric and the actual 65-node adaptive chart

The original native result supplies its regenerated 65 chart samples, prescribed endpoint derivatives, physical end 1.5024539658400866 and prefix end .5717616959064328. The clamped cubic gives the physical `(e,e')` values (.09542236157868154, −.06210652287630387) at .02 and (.09341095755765914, −.13775550485408855) at .04. These data came from workflow run 46279038895, job 141396779929.

The radial derivative comes from the same angular primitive as the position. At fixed ψ, project the derivative of the entire field, adding its physical angular derivative times `∂_s theta` and subtracting the stated lift's derivative before projection. Restore the lift derivative, then subtract `(∂_s theta)/(∂_psi theta)` times the projected angular tangent to return to fixed physical material angle. The Hermite derivative in the advection term is the analytic derivative of the same position interpolant used for the point queries. The vertical mean derivative is that of the Cartesian projection being tested. This produces all three entries of the metric. The velocity residual compares the physical radial vector against the full Frenet vector of the projected latitude. The calculation uses independently shifted finite samples and does not assert between-station enclosures or replace the native model's mean recovery.

| Core and chart | s | Full relative Gram, M24 | M48 | M96 | M96 physical Frenet velocity residual |
| --- | ---: | ---: | ---: | ---: | ---: |
| R116, actual 65-node | .02 | 3.70919e−4 | 6.43182e−5 | 5.84385e−5 | 2.76418e−3 |
| R116, actual 65-node | .04 | 1.57743e−3 | 2.64797e−4 | 1.79596e−4 | 1.94978e−2 |
| R119 B, actual 65-node | .02 | 5.80789e−4 | 4.10037e−4 | 1.96593e−4 | 8.33714e−3 |
| R119 B, actual 65-node | .04 | 2.07393e−3 | 1.16359e−3 | 5.63946e−4 | 4.42504e−2 |
| R116, normal angle | .02 | 2.47500e−5 | 3.42014e−8 | 3.64805e−10 | 2.21935e−9 |
| R116, normal angle | .04 | 4.56654e−4 | 3.23852e−6 | 5.65798e−10 | 1.44744e−7 |
| R119 B, normal angle | .02 | 2.35222e−4 | 3.16312e−6 | 1.47591e−7 | 1.98236e−6 |
| R119 B, normal angle | .04 | 3.02527e−3 | 2.99700e−4 | 3.31938e−6 | 2.52253e−3 |

For R116's normal chart at .04, the M48 mixed component is 2.78378e−6. Its complete metric thus exceeds 1e−6 despite its smaller angular entry in the preceding table. For M96 both reported R116 stations pass that local sampled metric level. The real original chart keeps the R116 geometry more difficult to represent at these resolutions. None of these calculations assess the whole native BVP or the closed-surface metric.

From the topic directory:
```sh
node scripts/geometry_f9f458c8_cartesian_core_comparison.mjs \
  notes/2026-11-29-f9f458c8-math-cap-held-q1235.json \
  notes/2026-11-29-f9f458c8-math-compact-gap-cores.json
```
The complete small numerical receipt is `2026-11-29-f9f458c8-math-cartesian-core-comparison.json`. All shape arrays remain regenerable. To reproduce the complete receipt, append the original generated `chart.json` from run 46279038895 and `1.5024539658400866` to this command. Omitting the two arguments reproduces the two frozen-chart sets.
