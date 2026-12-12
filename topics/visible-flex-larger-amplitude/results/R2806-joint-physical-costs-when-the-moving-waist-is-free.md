# R2806. Joint physical costs when the moving waist is free

Keep the R2722 21-clock set, the 129-dimensional initial space, and the full spatial residual on five probes with shift $.5$. In units of $10^{-11}$ these are measured maxima of the **residual alone** (Frobenius RMS) for an initial penalty $10^{-6}$. Each entry uses one shared initial position and independent physical response coefficients. The columns differ by the one moving waist equation. The rows multiply the R2590 moving penalty by the indicated factor.

Multiplier|Marked|Free
---:|---:|---:
1|1.216906|.918844
.025|.816624|.813424
.00025|.812723|.812696
0|.812697|.677669

**Projected solves.** Write $N=J^TJ+\Lambda$ and let $B$ be its inverse with the waist condition imposed by the rank-one subtraction of R2622. Put $Z=\sqrt{\Lambda}Y$ for the full marked response matrix. Start with its residual column and eleven dominant left singular directions. Take four successive products with $\sqrt{\Lambda}B\sqrt{\Lambda}$, twice projecting off previous blocks before orthonormalization. Divide by $\sqrt{\Lambda}$ to obtain up to 48 extra positions. For the free solve append $N^{-1}c$ normalized in the penalty norm, where $c$ is the waist row transposed. Explicitly assemble the full residual Gram and penalty Gram including the new directions. Eliminate only those additions by a diagonally scaled pseudoinverse with relative cutoff $10^{-13}$, then use R2646 with the indicated penalties. The dual gaps for the table are below $8\cdot10^{-6}$ in squared units on the computed models.

**Sensitivity.** At the bottom right the old marked solve on that same initial vector has maximum full cost root $11.62018$ rounded up. Reducing the initial penalty to $10^{-10}$ brings the free residual to $.644909$ but the old full root to $127.53715$. This substantial dependence on the response makes a nonlinear refit essential. The new input to test first is row 33 of W at its stored physical scale. There is no spectral maximum bound here.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/2cca814217d95432d874b7cdc2d542f7233192cf/.github/workflows/larger-6b811939-full-common-reference-prices-after-relaxing-the-actual-moving-penalty.yml) · [Public run 48968997190](https://github.com/Rogerhu12/math-research-public/actions/runs/48968997190) parts 0–4 and [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/956f45e0fb59b9a71429e889f612eb9ea2d26c1e/.github/workflows/larger-6b811939-common-surface-cost-of-weakly-penalized-slow-responses.yml) · [Public run 48976328828](https://github.com/Rogerhu12/math-research-public/actions/runs/48976328828) part 0. The first five lines and final line respectively give part, SHA-256 of coupled-state.npz, artifact ID and zip SHA-256. The joint coupled-report.json SHA-256 follows.

```
0 4ecf9bf247a1bc04296f7fba8121153f0d3c9d4105cd700d8c0fe41fff1ab6d0 16615595946 b30616895785987df9869e8e6ddbd49749ca6d2096a1721a31292384097dc08e
1 6d586306d9a2162034301cb5e0977a7b6e8d317fa6ea80ec6cdfecead4b68c93 16615289336 ee6d8da47c4b6ccdcc0281a4c09b7a08e1977048947829f3d6e725f8fd21bd88
2 6fe5c6e1461f49cea5a20b5ac111a9a772baa9c66ad5eaecfb7b23572c2cc784 16616611784 7dd17733ae74c5cee57a50810e3701ac03cf44b1d4d2a93f27db7d1795076d86
3 0d519137851ebf137e0d29a9b603c2dd21391873cbf1b9b2c8e778438d1c8c1d 16616522533 15c00f6b9428bea462863141a3400908c72a6694245c5747e22f61620c7bdfab
4 68b19dc88b38f540678411577dcc8c473a32af0e5b7abd4d85bb2aa6c58e99a6 16617132186 bcedf2d972d9a1338836af2d9682530f3d7756abc3f0c657379dd4deda3c0b80
0 e7a662207e7817a2fed2c3d67d44f126e27eb9cebcbb7ce2c9a0a0b46d1b7134 16618276414 0a7dc10f0f554b12d67d31aaab653ae4a422637b6bcb335de5dcef40179c81e7
49efc2c7b464fbdc5274c836c9bb1a547749d0a6e5e893c0451136933a16c180
```
