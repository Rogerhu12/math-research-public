# R449 actual six-jet Cauchy continuation and complete first exterior trial

The source `390606845804d5731e0b0fe249744157f1b2211c` integrates the actual R449 reflected frame and positions, applies the proper rotation about the shared mirror axis, evaluates the variable ruling slope and curvature and their first and second angular derivatives, and implicitly inverts the ruling material coordinates. The returned position, first derivatives and second derivatives refer to that one spatial map. The independent three-phase collar fixture compares centered radial and angular position derivatives across both types of reflection axis. Its largest difference was (6.684\times10^{-9}); the fixed marked full Gram and native Cauchy two-jet differences were below (1.572\times10^{-15}) and (2.221\times10^{-16}). The three numerical chords were 1.7493692865542965, 1.7493670403004027, 1.7493640926725285.

In run 46590086754/job 142445510215, the actual spectral Gauss–Codazzi continuation used 72 angular frequencies, 304 collocation angles, 60 radial Hermite cells, radii (1.02\le r\le1.035), and five phase nodes. Every node reached the requested final radius. The physical position uses its complete incoming analytic Cauchy jets plus the saved clamped Fourier-Hermite correction. Between the five temporal nodes the run evaluated their whole-field polynomial interpolant.

| f at time node | Archive SHA-256 |
| ---: | --- |
| 0.1 | `aee3ea2915634b1c0252e39af6735c656474f94c73e053e43ae510daf1552e91` |
| 0.125 | `106ba51ded32ae1dc9c1799ab99a5f5735aa4fbb8cde5930d2185741f566c75d` |
| 0.15 | `c81cafa457da7786b5186ffef1e62e38025a93800a66ceb0059ee6eb9c1110c7` |
| 0.175 | `1bf91a4fef5058274337aff808982cf6e1839e72dab028b10f4b88031d7f9f65` |
| 0.2 | `086bd49f8ba19763665990a47ad65194e363496021bef7b2ec19451edd3cb50c` |

At 9 phases, the independent full-radius shoulder observation returned the following actual bounds on its finite sample. Its first two eigenvalues were both checked in the material positive-curvature region.

| Normalized phase | Gram peak | Maximum absolute curvature | Minimum signed principal curvature in the selected domain |
| ---: | ---: | ---: | ---: |
| 0 | 0.000021494266764898414 | 14.59398174118071 | -1.1016061571940128 |
| 0.125 | 0.000015713204086408374 | 4.786010697938003 | -0.3953343213764531 |
| 0.25 | 0.0000011173274879207775 | 1.0090827908494813 | -0.09217197092674916 |
| 0.375 | 0.0000038126115997006114 | 0.38287388358786767 | -0.012776317783110454 |
| 0.5 | 5.139484919484722e-7 | 0.4059836637888827 | -0.011520953841186541 |
| 0.625 | 0.0000026301964777795605 | 0.5693533632658487 | -0.014542587929855522 |
| 0.75 | 4.0838432350763676e-7 | 0.28376468664147453 | -0.0000780375922770412 |
| 0.875 | 0.0000046411690669417346 | 0.2557770418546974 | -0.23939603312948127 |
| 1 | 4.368758550684038e-7 | 0.23460882857662105 | -0.00007233608630862094 |

The first endpoint already exhibits curvature (14.59) on this particular shoulder. Feeding that field into a quintic exterior connector gives a large error at its active endpoint. The fully assembled position before the exterior fit, `e5e6629e4fc9c6bacbe860dcbbf34d5bec3a9c0d96f79347661882bfe4a6a4ef`, had a 9-phase observed Gram peak 0.7563929068040598 and curvature 36.87931699253416. The complete subsequent physical exterior fit, source `9795c6ff8203e106513d1435b33b3398796b29a4`, yielded `fe4cdd42152930e01e842a52c9df4da7f31e0c5b423dfe204e5e7622b812b8e0`, exterior archive `b7a66f426050800e902fb8d3c309d6f4641cac018dc59ff1b0f6b0e9e3379e3f`. The independent 13-phase whole-field Gram peak was 0.7865704343344118, maximum curvature 36.641421812422394, and minimum signed principal curvature -6.78390708426776 on the selected positive target domain. Other phases were substantially milder. The fit at the middle and last phase on their fourth exterior grid observed peak .01725221 and maximum curvature below 2.621. This physical trial misses the complete problem requirements.

The smaller exact branch (7/40\le f\le1/5) has a strictly changing marked chord. A separate order-four directed evaluation of the true integral at the two endpoint closures gives a decrease in ([1.53860903,1.57866676]\times10^{-6}). This allows a new outer-wing trial with a much smaller incoming maximum absolute curvature. The experiment and the exact theorem concern different levels of the construction. [R449 bounded-annulus theorem](../results/R449-positive-variable-curvature-exact-moving-marked-annulus.md) · [Directed subinterval consumer](../scripts/3f95_strong_waist_positive_terminal_subinterval.cjs) · [Actual whole-field run](https://github.com/Rogerhu12/math-research-public/actions/runs/46590086754)
