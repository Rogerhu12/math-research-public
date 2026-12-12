# R2311. Shared reference-wave energies coupled to actual three-dimensional fields across time

**Finite-dimensional experiment.** At each material label the same initial nonnegative wave energies serve all clocks. On an independent $(99+71)\times89$ material grid, the peaks in ppb over eight training and five interleaved additional times are

| Directions, budget (ppb) | Physical only | Prolonged energy | Energy fit to eight clocks at fresh labels | Energy fit jointly to all 13 |
|---|---:|---:|---:|---:|
| 12, 3000 | 2.4983287 | 3.6610702 | 2.8615509 | 2.4832015 |
| 24, 3000 | 2.5022480 | 3.8768116 | 2.9343758 | 2.4769437 |
| 24, 300000 | 2.5022480 | 3.8768116 | 2.9343758 | 2.4769437 |
| 24 (one active), 300000 | 2.5017158 | 3.3762598 | 2.9421355 | 2.4764733 |

The 24-direction multiwave solution uses maximum total reference trace $181.638$ ppb. The two budgets produce the same solution. Conservatively suppress all directions that lose the transverse-sign and ratio checks at any of the 13 clocks. For the prolonged eight-clock energies this excludes at most $1.823$ ppb of initial trace at a label. Each table entry uses the same per-label energies across its 13 evaluations. The energy-refit columns are pointwise diagnostics. The physical-only column includes the actual fitted Cartesian deformation.

**Construction.** In one fixed material frame take trace-one covector squares $C_i$ and their kernel directions $v_i$. On a retained direction set $r_{it}=II_0(v_i,v_i)/II_t(v_i,v_i)$. Given actual world coefficients $c_t$, fit the joint residual
$$R_t(c_t)+\sum_i y_i(r_{it}(c_t)^2-1)C_i,\qquad y_i\ge0,\quad\sum_i y_i\le B.$$
A scalar convex minimax search solves the one-active-direction case. The multiwave fit starts from this solution and applies four weighted projected least-squares solves with an exact nonnegative simplex projection. Alternate these local solves with bounded three-dimensional Gauss--Newton steps, retaining the complete quadratic physical Gram. The 148 ambient columns at each positive time comprise 84 Fourier fields, 32 normal jets and 32 tangent strains. The new normal and second form include the true ambient Hessian. At additional times interpolate the stored Cartesian coefficients, evaluate on moving anchors and reapply the derivative cap. The 13-clock shared-energy improvement over the physical-only peak is small and the prolonged fields degrade. A physical common wave changes the actual initial surface; here only the Cartesian fields are applied to positions.

[Immutable program](https://github.com/Rogerhu12/math-research-public/blob/8ce6d59de5f28fb528ab9dc05555ea289d7c6915/.github/workflows/larger-6b811939-shared-wave-energies-and-actual-world-fields.yml) · [Run 48917334824](https://github.com/Rogerhu12/math-research-public/actions/runs/48917334824). Uncompressed JSON and coefficient NPZ SHA-256, in table order:

```
0145bdb3ef626256589e8d0ed3454aa2e28204dd0eb26a65c2cfd6a134cc7c36 feceb4579200948de0fd0ad523577be3740178d5f36ad399cdf5e528ded7d4cb
ae0661055c837f8c0376b0dcb07c326dc376efd6d15d0809db97ac9edfa7587a ed4a9c0282f6eb6fd20bc14041d4842dd9fb06492197b1cd4e138156247be69b
3de371b3e5910285dc86d294b6326e118f2cbc8fa9c20374c4aaa472ef30e99b ed4a9c0282f6eb6fd20bc14041d4842dd9fb06492197b1cd4e138156247be69b
08f0186a8b732fb7a35b2b89cf1c3ffbfff68fc6c30c58e18cac2c261bb9d20a a98bd317b80a8c6c1e66859fa0f17ad59c1ce056c20a016d427b457da79a751d
```
