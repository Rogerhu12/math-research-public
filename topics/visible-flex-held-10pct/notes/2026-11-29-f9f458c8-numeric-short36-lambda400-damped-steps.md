# Damped complete Newton steps and selected residuals at λ = 0.4

The original line search accepted five nonlinear assignments on the 1,717-node tall window. Their step lengths were 1, 1, 1/16, 1/4 and 1/64. The first three used the first full Jacobian. The fourth and fifth each used a fresh complete Jacobian. The fourth complete operator subsequently returned all 1,715 QR pairs, with matrix infinity norm 565582.6592483871. It has 78,606,304 nonzeros and data SHA-256 `0a3569170178b022e43b10ce6def560ffe2476027532c4a24108b9130b97f7e5`. These assignments remain part of the unaccepted λ = 0.4 BVP.

The original material RHS and all 193 boundary conditions were re-evaluated on the last four of those states. Four intervals were selected in advance. Indices 178 and 244 cover earlier inlet residual concentrations. Indices 456 and 1,357 are among the five largest RMS intervals of the strict source field at λ = 0.3754538333421505. Each entry below uses its exact two endpoint states, original Hermite midpoint, both original off-midpoint samples, and SciPy's five-point Lobatto formula. These four interval values give lower bounds on the maximum over all 1,716 intervals.

| Accepted step | α | RMS 178 | RMS 244 | RMS 456 | RMS 1357 | Max weighted BC, all rows |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 1 | 1.49699e-4 | 1.43509e-4 | 2.17420e-5 | 3.22414e-4 | 1.43019e-4 |
| 3 | 1/16 | 1.41280e-4 | 1.35366e-4 | 2.11026e-5 | 3.71618e-4 | 1.13127e-4 |
| 4 | 1/4 | 1.05957e-4 | 1.01523e-4 | 1.58273e-5 | 2.79057e-4 | 8.49595e-5 |
| 5 | 1/64 | 1.04302e-4 | 9.99364e-5 | 1.55801e-5 | 2.74690e-4 | 8.37565e-5 |

At step 5, interval 1,357 alone exceeds the original 2e-7 RMS tolerance by a factor of 1,373. The full weighted boundary maximum exceeds 1e-7 by a factor of 838, rounded to the nearest integer. The fourth and fifth full fields have SHA-256 `868149d44970db80c83c43f3bf26fa0afce669b16e2f9d7c23340f059e3a2ffe` and `b49b21978b25027f292466c66f68d88f7bab6980f79a1b5da241b9f7ef055c6a`. The files are `original-prefix/unaccepted-nodal-after-newton-call0001-step000{3,4}.npz` in the `f9f458c8-M48-short36-lambda400` stage. `four-selected-cells.json` records the full-precision values.

A separate floating-point SVD used the row- and column-equilibrated 338-dimensional endpoint matrix after elimination. For the third λ = 0.4 Jacobian, it used the saved final lower block and all 193 endpoint rows. Its extreme singular values were approximately 11.032646279 and 9.73933e-5, giving a 2-norm condition number of about 113,279. The accepted λ = 0.3754538333421505 stage's first Jacobian gave approximately 19,527 using its saved scaled endpoint LU. These diagnostics concern the small reduced endpoint systems. They do not bound an inverse of either full discretization or of the continuous BVP.
