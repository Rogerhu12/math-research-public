# R2086. Reuse the full space and time adjoint for nonlinear corrections

**Numerical evidence.** Increase temporal or spatial resolution independently on the projected, moving-reference motion of [R2054](R2054-full-relative-form-after-bernstein-elevation.md). Build the three new inputs from R2042 section 3 update 118 by the same exact elevation. This tests whether the cost of a large shared normal matrix can be amortized over several real, nonlinear updates.

For residual $r(z)$ save the spatial jet derivatives, both relative-frame derivatives, the interpolation matrix, its denominator derivatives and the two end chord derivatives at the start of each cycle. Applying these in reverse order gives $J^Ty$ for an arbitrary residual-space vector. In particular the first-time block receives all the initial-reference derivatives, even for an off-node residual. Reuse the Cholesky factor of $J^TJ+\mu D$, with $D$ its undamped diagonal floored at $10^{-9}$. After the initial trial $x=-a(J^TJ+\mu D)^{-1}J^Tr$ try up to three corrections to $x$ using this same matrix and right hand side
$$
 -J^T r(z+x)-\mu D x+(1-a)J^T r(z).
$$
This cancels the damped linear prediction of the excess beyond a fraction $a$ of the original step. At every acceptance the full nonlinear residual is recomputed and its squared norm decreases. A factorization may be reused at most nine times for accepted steps. The starting gradient comparison against the assembled gradient is below $4.62\cdot10^{-16}$ relative, and the directional adjoint checks against the final centered differences have scaled error below $2.19\cdot10^{-7}$.

Run 48791568128 at a0d61bf75e19939a2caff301d65420df590a8248. Use [the producer](../scripts/r2086/source.py) with R2054 dependencies, WORD 0 and PART waist. The target difference of half-chords remains .665.

| Section | $D,M,K$ | Shoulder, disk, quarter | $n,k$ | $\eta$ ppm | Starting damping | Cycles |
|---|---|---|---|---|---|---|
| 0 | 22,19,10 | 49,30,31 | 14,12 | 3 | 5e-9 | 98 |
| 1 | 21,19,10 | 49,32,31 | 17,15 | 1.8 | 2e-9 | 85 |
| 2 | 25,23,11 | 55,33,36 | 13,10 | 3 | 1e-8 | 68 |

All cycles completed. Use the two validation grids of R2054. Each cosine-time maximum is on the final disk at relative radius .994044. Section 2 gives the smallest of these peaks, with individual maxima 6.539, 3.269 and 5.631 ppm. More accepted steps in sections 0 and 1 do not imply a smaller error on this test. The outputs do not approach the target on one fixed initial metric.

| Section | Operator ppm, cosine grid | Operator ppm, uniform grid | Initial diameter | First and last half-chord | Largest curvature |
|---|---|---|---|---|---|
| 0 | 10.06208 | 10.06208 | 3.3058657 | 1.37929887, 0.71429890 | 2.991574 |
| 1 | 10.49795 | 10.49795 | 3.3059313 | 1.37832499, 0.71332507 | 2.993912 |
| 2 | 6.90292 | 6.90292 | 3.3060087 | 1.37106008, 0.70606008 | 3.002119 |

Uncommitted output archives in table order. Each line gives the Actions artifact, accepted updates and ZIP SHA256.

- 16530646429  346  0f5dd4cb125057b95bb7f8f0177902916ab5b08801ec0eae7290eb8b56594b35
- 16530384557  305  2097575ac9046545ec4b775532d7d3e76edc4f26f87d71e1e6c7548a7952b144
- 16531140365  221  d34b1a5250fe3d69b6e8f4bdfa0a8bf50d75f69a4388a3c63542471d18e4da1d
