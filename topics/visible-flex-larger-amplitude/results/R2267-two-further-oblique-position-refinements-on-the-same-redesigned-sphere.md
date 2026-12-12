# R2267. Two further oblique position refinements on the same redesigned sphere

**Independent-grid numerical result.** Retain the physical initial sphere and all three previous updates of R2243. At 88 times, on the separate $(241+171)\times173$ material grid, the largest relative spectral errors in ppb are

| Cumulative spatial updates | R2243 | $h=.075$ | $h=.045$ | $h=.029$ |
|---|---:|---:|---:|---:|
| Expanded derivative allowance | 1.565512427 | 1.432177531 | 1.405799387 | 1.409895273 |
| Derivative capped at $5.7$ ppb | 1.565512427 | 1.558823900 | 1.558315509 | 1.558728150 |

All tabulated maxima occur at $t=5/256$. The last grid loses a small part of the gain. The lowest measured error is above the target $0.01$ ppb.

**Actual displacements.** In successive coordinate planes $(1,2),(1,3),(2,3)$ use the pair of maps with respective two-dimensional blocks $(cI\pm sJ)/(c+s)$, $J$ a quarter-turn, $(c,s)=(12,5),(15,8),(4,3)$. Each averaged Cartesian cardinal cubic field respects the original mirrors. Differentiate the physical composed positions exactly on both fitting grids, including their quadratic Gram term. The separate audit uses the Cholesky frame of the same actual deformed initial sphere. Each transformation has operator norm at most one, so composition and averaging preserve the old physical value, derivative and Hessian envelopes. The positive-word bounds $(160,150,2500)10^{-9}$ apply against the R2195 field. The restricted variant scales only the accumulated new oblique displacement to enforce a total derivative bound $5.7\cdot10^{-9}$. The two variants keep the R2243 fade at the initial time.

**Continuous geometric estimates.** The R2194 initial diameter and R2243 initial displacement bound give $D_*<3.30656$. Apply the ambient reach estimate $r(1-d)^2/(1+d+rh)$ to $r=.330796$, $d=150\cdot10^{-9}$, $h=2500\cdot10^{-9}$. Both variants retain reach $>.33079>D_*/10$ throughout. For the restricted variant the R2171 bound $.869$ ppm, R2195 Fourier derivative bound $55$ ppb, and the R2243 initial derivative bound $4$ ppb give a full-domain relative error below $.999$ ppm. For example, the upper Gram factor is $(1+.869\cdot10^{-6})(1+55\cdot10^{-9})^2(1+5.7\cdot10^{-9})^2/(1-4\cdot10^{-9})^2$; the reciprocal-sign lower estimate gives the same stated allowance.

[Immutable calculation](https://github.com/Rogerhu12/math-research-public/blob/58c1d0f1e94b077d146137581214cc8247ec9332/.github/workflows/larger-6b811939-oblique-cubic-updates-on-redesigned-sphere.yml) · [Public run 48909417232](https://github.com/Rogerhu12/math-research-public/actions/runs/48909417232). Fixed initial NPZ SHA-256 `98f6fe1d4ce1840294f170416443c57e5d495f914e6acf78f20becff0ea682ec`. Uncompressed audit JSON hashes, parts 0 through 9:

```
f21433fcbf46b294488d08467464d8497fabe34c454a8594296d9867379d9cee
a005c1a5faf3ecdbacc614b099628c3de84b2ad4cc146b099b79f72ef8545dcf
1f9790dccd14ae3f948521894ae7483d75ebd42e55537a0ff7eec6d4394d8d3d
c38961846558a9547570a66573f5da118c0f30b6d387874b5eb31f49037eb36b
b5e157a7ae28d9562079e738618cee66c3cf95ba998669a9b8c9b9ceac1768fc
160b31e559fd50ea3432323f7087defe34ba909de9d474eff5ab16f31882d0bb
49f44860ca482f459cc196c403d51ecfd40a55daf4b830b48051717f630e89f2
4d448593298dd515b63a3a679814cb159f4d5a4da761614e02a3af3bf9683128
6aeb05e8f2dfc877251824bc54df83457e83f8cdcac7b66f324085b9ea9b9eed
24d3548ce4af547acb591b219c3bd3e860397672701f29172d86d9e407b00f33
```
