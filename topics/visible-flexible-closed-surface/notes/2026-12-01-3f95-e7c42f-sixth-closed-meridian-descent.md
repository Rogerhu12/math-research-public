# Sixth strict decrease on the complete canonical D2 waist

For the whole material torus and all phases on the fixed R395 metric, the six-step position has generalized Gram error at most **0.08460**. At one true point of its direct predecessor the error exceeds **0.08464286512186115**. Thus the sixth improvement holds over the continuous domain.

The retained band, native position, material diffeomorphism and first four physical displacements are identical to the inputs in [the fifth-step certificate](2026-12-01-3f95-rim-meridian-repair-and-fifth-global-descent.md). Its fifth Cartesian group was replaced from `06cfaff2b4b9ab92cc126ab493b2e04b14272cc6d4162ac81976be8a8b243e78` by `e7c42f27594cbe0fc8d1beafb577294f9b66c03ff2e12ae2d9c9ad9a4ff97ce7`. Both positions use the same free inner-equator parity and the same outer two-jet.

## Localizing the four stationary marks

Write $q$ for native meridional arclength. The physical mark has support only on chart 4, within the closed radial band from 7/120 to 13/120. In the prescribed metric the mark is evaluated after the fixed material shift $q'=q+d(q,u)$. The cardinal radial spline weights are nonnegative and sum to at most one. Taking the maximum over radial control rows of the sum of absolute radial-shift Fourier coefficients, then multiplying by the upper ratio of physical to fitted meridian length, gives $|d|\le 0.002572685846081484$. This bound is uniform in angle and phase. Monotonicity of native arclength and directed evaluation at the two support radii enclose the entire target band in [1.517744568519204, 1.523745363496448].

For each closed radial interval, the source test checks the physical chart and radius. The target test expands its full directed arclength interval by the shift bound and checks intersection with the target band. If both supports are excluded, the full residual equals the unmarked residual on that cell. All other cells include the complete uniform stationary-mark allowance. The inner bare threshold of 0.08424262329138381 is stored as binary64 and rounded down until its upward sum with that allowance is bounded by the final goal. On both categories the signed Rayleigh test is recalculated using the corresponding threshold. Degree-160 angular norming, 1,536 angular nodes and 2,048 reference panels per regime apply throughout. The retained equatorial band has its original independent upper bound below 0.000000598751.

| Exact subdivision level | Tested | Paid | Paid with mark allowance | Unpaid |
|---|---:|---:|---:|---:|
| 0 | 176 | 16 | 0 | 160 |
| 1 | 320 | 122 | 10 | 198 |
| 2 | 396 | 41 | 0 | 355 |
| 3 | 710 | 321 | 0 | 389 |
| 4 | 778 | 742 | 0 | 36 |
| 5 | 72 | 72 | 0 | 0 |

The 1,314 paid leaves have total width 13273736040497248972947137341947904/2^112. Both complementary sheets and the complete phase interval follow by the analytic symmetry and uniform mark support bounds. On chart 5 at phase zero, radius 0.20469652109548486, angle 4433 times 2π/16384, the material Rayleigh vector (1,−0.375) supplies the strict direct-parent lower bound above. The translated point is outside all four marks.

The whole-domain receipt has SHA-256 `c34f56a3da501ae2a4c361cd83c0b380d39fff73d02b0280dcdef61eb5e88eec`. Replay the physical fitting and the signed-domain certificate separately.

```sh
node scripts/3f95_short_waist_d2_curvature_knot_price.cjs INPUT INPUT/cubic-knots-rim.json
node scripts/3f95_short_waist_d2_localized_mark_certificate.cjs INPUT e7c-gram.json
```

For the same position the full initial diameter is below 3.831754215558463. The common equatorial material chord gives a displacement above 0.19300000000663. The four distinguished centers have vertical transversality above 0.11713059811 and centers 2 and 3 have endpoint chord difference above 0.13905592924. These size and chord calculations have receipt SHA-256 `c213449959b57191d2aeef4bb449149c08707c7d41f890ae46e63f15127e9e21`. Identifying the chords on embedded images and proving the reach ratio require the complete normal-tube proof for these same coefficients.
