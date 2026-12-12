# R2252. Two-sided metric certificates on the entire physical R2200 shoulder at four clocks

The complete shoulder of the fourth R2200 position fit, including the waist circle and the polar seam, has the following relative spectral Gram discrepancies from the same R2151 initial metric. The lower and upper bounds apply to the supremum over the whole shoulder and all tangent directions. The two late-clock upper bounds are below one part per billion.

| Physical time | Original R2151 shoulder upper (ppb) | Fourth R2200 shoulder lower (ppb) | Fourth R2200 shoulder upper (ppb) |
|---|---:|---:|---:|
| .015225383132953851 | 4.107506 | 1.41 | 2.277893 |
| 5/256 | 3.876686 | 1.36 | 2.200804 |
| 1/2 | 1.054806 | .35 | .610967 |
| 1 | 1.350838 | .53 | .892138 |

The first and last numerical columns report independent upper certificates for the original and modified surfaces. The four clocks and the shoulder domain are fixed in this result. The two independent dense grids for subsequent local physical fits test further changes in position.

## Complete finite shape

Use the archived 449 radial splines, 64 pairs of longitude orders, actual waist Fourier data and the same three-component position controls of [R2200](R2200-physical-position-refinements-move-two-strict-all-direction-wave-witnesses-to-the-outer-shoulder.md). Retain the exact R2151 repair at the cap seam. Split the shoulder at the union of the native quintic and fourth-fit cubic knots and the two taper endpoints. There are 625 subcells. The program builds the native quintic coefficients and radial derivatives at 240-bit precision. It evaluates the full corrected Chebyshev geometry and the physical cubic fields, including their taper derivatives. The three real waist Fourier corrections have their archived binary64 values. Terms beyond angular order 128 or outside the exact coordinate parity are bounded by the absolute coefficient sum, with the corresponding angular derivative weights and radial cutoff derivatives.

At every material subcell the frozen symmetric frame $W(q)$ has degree 16 and coefficients rounded to multiples of $2^{-34}$. Use the frame to form $K=Wg_0W-I$ and the defect $B=W(g-g_0)W$. The radial degree of the truncated defect is at most 118, and its angular degree is at most 288. The radial grid has 224 Lobatto intervals and the full quadrant has 768 longitude intervals. The product of the two cosine norming factors is below 1.544168. The exact native coefficients and trigonometric tables are converted with checked error. Absolute coefficient contractions bound the error of both tangent evaluations and the two Gram products.

Write $k$ for the continuous upper bound on $\|K\|$, $v$ for the largest sampled norm of the truncated defect in a cell, $e$ for its evaluation allowance and $z$ for the contribution from the untruncated physical waist. The upper price is $(1.544168(v+e)+z+10^{-15})/(1-k)$. The same cell supplies the lower price $(v-e-z-10^{-15})/(1+k)$, using its maximizing sampled node. For the four lower bounds in the table, the relevant radial cells are respectively $[0,.003818461814002536]$ twice and $[.003818461814002536,.006868351943845466]$ twice. The frozen centered defects $k$ there are below .008683 and .006541 respectively. For example the first clock has $v=1.44667978643$ ppb, $e<.015120$ ppb and $z<.000851$ ppb. The inequality bounds the actual partly nonpolynomial archived waist tail as well as the complete finite shoulder.

## Reproduction

Use the immutable public program below, its supplied four-clock array in order and the exact fourth-level artifacts from run 48925013981. The native JSON reports store both surfaces, each subcell's frame check, the maximum at its sampling nodes, the evaluation allowance and the full angular tail. All four jobs succeeded. [Program, native_fourth.py heredoc](https://github.com/Rogerhu12/math-research-public/blob/8a55ab1bf66227b18c6238426f34c2f05e323e3f/.github/workflows/larger-6b811939-osc-frozen-metric.yml) · [Public run 48948483285](https://github.com/Rogerhu12/math-research-public/actions/runs/48948483285)

| Clock index | Job | Native JSON SHA-256 |
|---|---:|---|
| 0 | 150549846056 | 622c2bcb670b6a23996c15edb808bd2c0bb76029f8093ef9d4d5d73357a82835 |
| 1 | 150549846100 | 5bcf68b9a71bfc00294c2dfa707e093f237207a25ec84417245b8512168ca978 |
| 2 | 150549846102 | c8738f4ca1e3f9903543824362228b8bbb95f224acd8b6ccc7d0a2205e47edcd |
| 3 | 150549845872 | 412df64532a26f1c359cf5715fece8b928f19ae462c1cb5906d9f2a1250c598b |
