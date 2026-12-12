# R2268. A strict reduction of the true worst shoulder metric over an entire positive time interval

On the closed interval $I=[.015225383132953851,5/256]$, the two finest saved secant refinements satisfy
$$
 \sup_{I\times M_{\rm shoulder}}\|g_3-g_*\|_{g_*}<4.49825\ {\rm ppb}
 <4.59217\ {\rm ppb}<\sup_{I\times M_{\rm shoulder}}\|g_2-g_*\|_{g_*}.
$$
Here $g_*=F_0^*e$ is the same exactly repaired R2151 initial metric at every level. The supremum includes every nonzero material tangent direction, the entire waist, the seam and both interval endpoints. The readings bracket the maximum itself.

| Feedback position level | Radial controls | Azimuthal order | Complete-interval maximum (ppb) |
|---|---:|---:|---:|
| 0 | 43 | 13 | [3.59965, 6.34381] |
| 1 | 67 | 19 | [6.53389, 11.19549] |
| 2 | 97 | 26 | [4.59217, 7.85591] |
| 3 | 135 | 35 | [2.57733, 4.49825] |

Level 0 to level 1 strictly increases the true maximum. Level 3 splits $I$ at $t=.017783923749965985$. Its second closed subinterval has maximum in [2.46141, 4.30843] ppb. These four whole-shoulder comparisons establish the single stated decrease. A refinement tending to solver tolerance on the whole closed sphere and the whole time range remains open.

## Physical position law and enclosure

Use the saved feedback coefficients from run 48946298906. On each successive time interval inside $I$, freeze seven physical R2151 poses at the binary64 clocks constructed by `freeze_time_words.py`, with the endpoint clocks retained exactly. At each pose add the linearly blended feedback cubic spline and the instantaneous waist correction. For the latter take the material mirror components through frequency 72, with horizontal position and vertical transverse derivative. Interpolate these **positions** at the seven equally spaced parameter labels with the degree-six Lagrange polynomial. This prescribes a single-valued material displacement on the whole shoulder. The original tangent is reconstructed from the old body and all three spectral corrections, including the fine initial coefficients.

On each original material spline cell use a time-independent degree-16 symmetric longitude frame $W$ fitted to the original metric. The matrix $W(g-g_*)W$ has degrees at most 118 in radius, 176 in longitude and 12 in the temporal interpolation coordinate. The evaluator carries directed absolute errors from the exact repaired coefficients, trigonometric functions, matrix products, and the seven-point interpolation. Radial polynomial surrogates of degrees 7, 14 and 28 bound the residual with the full-degree cosine norming factor. The remaining angular and time factors are $\sec(176\pi/(4\cdot224))$ and $\sec(12\pi/(2\cdot28))$. A separate bound on $\|Wg_*W-I\|$ converts the two extremal matrix readings back to the fixed physical metric. The code uses 144 radial Lobatto intervals, 224 angular intervals per quadrant and 28 temporal Lobatto intervals. The four levels contain 377, 392, 410 and 434 material radial cells.

[Exact program at 711c9b4](https://github.com/Rogerhu12/math-research-public/blob/711c9b4db2541b3f79e4cdba00cf970598ef310f/.github/workflows/larger-6b811939-osc-frozen-metric.yml) · [Public run 48956906126](https://github.com/Rogerhu12/math-research-public/actions/runs/48956906126) · [Original position controls](https://github.com/Rogerhu12/math-research-public/actions/runs/48946298906)

| Level | Job | SHA-256 of true-early-time-{level}.json |
|---|---:|---|
| 0 | 150576925749 | 17a9c9787844086923e04d2341ac5ce322b5f9ad05dc042698004fa9e0c3f628 |
| 1 | 150576925967 | cd4f0771ae0ce9ef7a670b25bdf7c87a25ce6887af9828bc8d6926515d2ada02 |
| 2 | 150576925911 | 9d8aee28742d3dbc45fed591cf6e625d1995a82567d9f772632210792bb8f075 |
| 3 | 150576925948 | 0abd40bb5fccf0551eb807c6a174a27c57e6b8bdc7be5edbae9f574ebef12722 |
