# R2094. Couple Gaussian curvature to the initial metric at all marked times

**Identity and numerical evidence.** The Schur elimination of [R2090](R2090-joint-initial-form-elimination-and-the-signed-time-defect.md) also admits a curvature equation at each node. For the two spatial first derivatives $U,V$ and a unit normal let the fundamental forms have coefficients $(E,F,G)$ and $(h,b,c)$. In the orthonormal frame starting with $U/\sqrt E$ the first row of the shape operator has entries $h/E,(b-Fh/E)/\sqrt{EG-F^2}$. With $H$ half the trace, set
$$
 r^2=(h/E-H)^2+(b-Fh/E)^2/(EG-F^2)+10^{-9}.
$$
Then $K=10^{-9}-(H+r)(r-H)$ by taking the determinant. This removes the artificial curvature smoothing term exactly. Include $\gamma(K_i-K_0)$ in the nodal residual and differentiate both curvatures using all five derivative fields. This tests a necessary equality for exact bending, with no claim that the difference in curvature must be of order the error in the first form.

Use [the expansion](../scripts/r2094/source.py) for run 48804454196 at 91a7ad743d68d853356df315a28c6f4dd5f2b02b, same R2054 section 0 input, fixed denominator, marks and computational environment as R2090. Centered gradient and quadratic-form checks on all three sections have scaled errors below $1.44\cdot10^{-7}$ at $10^{-10}$. All requested iterations were accepted.

| Section | $D,M,K$ of position | Grid | $n$ | $\eta$ ppm | $\gamma$ | Updates |
|---|---|---|---|---|---|---|
| 0 | 25,21,12 | 54,34,34 | 16 | 1.5 | .000030 | 126 |
| 1 | 23,21,12 | 51,35,35 | 18 | 2 | .000200 | 129 |
| 2 | 26,25,14 | 56,40,40 | 18 | 1 | .000005 | 93 |

Use the R2090 validation grids. At the end the largest sampled absolute Gauss differences are .022179, .012575 and .014392, rounded upward. The respective root mean squares are .00217, .00136 and .000898 to the indicated precision. Section 2 has relative operator maxima .712 and .737 ppm or less at times one half and one, both solve nodes. Its largest value on the cosine grid exceeds 11 ppm near time .28869. This still requires a genuine change to the interpolation between the same positions. No whole-motion one ppm result follows.

| Section | Operator ppm, cosine grid | Operator ppm, uniform grid | Initial diameter | First and last half-chord | Largest curvature |
|---|---|---|---|---|---|
| 0 | 39.41349 | 39.39235 | 3.3053030 | 1.37513238, 0.71013242 | 2.993895 |
| 1 | 33.14353 | 33.08800 | 3.3053173 | 1.37513238, 0.71013242 | 3.003246 |
| 2 | 11.83299 | 11.80408 | 3.3051506 | 1.37513239, 0.71013241 | 3.008438 |

Uncommitted output archives in table order. Each line gives the Actions artifact, accepted updates and ZIP SHA256.

- 16536896098  126  d28cf632b85ee570377b709035ba00dac11a1e32e8f0247584283dafa122a8d8
- 16536633484  129  f6c8e502ffafe9d1ba9259eeb22c6a736b74825fc9284dc2f407e7c6b0bb917d
- 16539482507  93  aceb2f8c06d24d0cbc499b9270bb794d076879a56d96d629b548ce633a69d03d
