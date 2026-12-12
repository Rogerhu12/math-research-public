# R2124. Physical-increment residuals for the two critical original waist marches

**Numerical evidence.** For the two R2016 clocks the apparent residual near the final latitude falls sharply when evaluated in the smooth physical tensor increments before converting to the characteristic variables of R2120. At 1024 angular nodes the largest sampled characteristic residual is $2.98\cdot10^{-11}$ at clock 30 and $1.05\cdot10^{-11}$ at clock 32. This identifies a prospective trial for the R2120 a posteriori proof. The measurements use discrete derivatives and a linearized propagation estimate, so they give no directed bound for an exact solution.

| Clock | Angular × radial nodes | Largest characteristic residual | Largest propagated characteristic error estimate at the final rim | Two-boundary load error estimate | Polar-zero load error estimate |
| --- | --- | ---: | ---: | ---: | ---: |
| 30 | 384 × 129 | $4.680\cdot10^{-8}$ | $2.100\cdot10^{-9}$ | $5.139\cdot10^{-8}$ | $6.747\cdot10^{-8}$ |
| 30 | 768 × 257 | $9.217\cdot10^{-11}$ | $1.508\cdot10^{-11}$ | $1.400\cdot10^{-10}$ | $1.838\cdot10^{-10}$ |
| 30 | 1024 × 513 | $2.980\cdot10^{-11}$ | $4.885\cdot10^{-12}$ | $4.295\cdot10^{-11}$ | $5.662\cdot10^{-11}$ |
| 32 | 384 × 129 | $3.974\cdot10^{-8}$ | $1.758\cdot10^{-9}$ | $4.649\cdot10^{-8}$ | $5.985\cdot10^{-8}$ |
| 32 | 768 × 257 | $3.141\cdot10^{-11}$ | $7.964\cdot10^{-12}$ | $1.373\cdot10^{-10}$ | $1.762\cdot10^{-10}$ |
| 32 | 1024 × 513 | $1.046\cdot10^{-11}$ | $2.583\cdot10^{-12}$ | $4.393\cdot10^{-11}$ | $5.639\cdot10^{-11}$ |

At each level, start at the actual framed waist, integrate the two R2000 conservative increments to $x=27/16$ and use a nine-point radial derivative and Fourier angular derivative on the stored stations. Subtract the affine endpoint Codazzi equations exactly at the formula level. Obtain the two physical residuals $R_n,R_m$, then form $(R_m-sR_n)/n$ and $(R_m-rR_n)/n$. This removes the differentiated square root from the residual near the first change of type. The real Gaussian determinant and its discrete derivatives are still used in the characteristic transport coefficients.

The error estimate transports the absolute measured residuals along the two approximate opposing characteristic velocities. Its diagonal coefficients are $\partial_i F_i$ and its nonnegative off-diagonal coefficients are $|\partial_jF_i+\partial_q\bar w_i|$, evaluated on the numerical trajectory. It uses periodic interpolation along approximate characteristics. The finest maximum amplification over the strip of a unit initial perturbation in this calculation was 55.47 and 49.01. The sampled integrals of the maximum logarithmic row bound were 5.424 and 5.262. At the terminal rim the smallest characteristic separations after subtracting the estimated errors were .0890875 and .1117251. Convert to angular and mixed tensor errors by the exact inverse identities of R2120 and apply the rigorous R2108 integral weights to obtain the two numerical load columns.

The R2116 certified overloads exceed .05835 and .07518 for the specified frozen boundary. Transferring them to the genuine Cauchy solution still requires a continuous specified trial, directed residual and coefficient bounds across each space cell, verification of a nonlinear error tube, and comparison of the trial's terminal trace to the precise R2016 Fourier input.

[Run 48901245074](https://github.com/Rogerhu12/math-research-public/actions/runs/48901245074) used [workflow 397c2457f6d62f9506d0734c76b7ae7ff8ee5630](https://github.com/Rogerhu12/math-research-public/blob/397c2457f6d62f9506d0734c76b7ae7ff8ee5630/.github/workflows/larger-6b811939-osc-frozen-metric.yml). The two output archive SHA-256 digests are `f3be60cfae8cf0b0707e2c1d65fe2ae2683ec32f38ba2bc9c3811014fa28875a` and `b50bb8d504123ec719af3618697b556f44de8e2f172b590d1374e70ed2026f00` in clock order.
