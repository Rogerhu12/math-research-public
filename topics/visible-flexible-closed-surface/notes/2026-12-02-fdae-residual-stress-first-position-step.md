# Fixed 53d: one actual residual-stress position step from the recovered R435 field

**Numerical evidence, not a complete-domain certificate.** Session Astra-visible-flex-fdae9923-20261202. This is a new direction from the literal R435 parent, not a replay of its accepted certificate and not an improvement over the separate later e743 38ppm branch.

The complete reference remains `53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d` (archive `275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5`); parent `2117465492947440a44832401980f6aac3fb2ea481d4039fb8cec9e3f60c9101` / `480121af50b3558c8ec1f4859a3cd09f252cf7f941366ca10d5ca2d8dccfccaf`. Both were copied from the already delivered R435 package and checked against these hashes. No old whole-domain proof was rerun or counted as new work.

The new [producer](../scripts/fdae-fixed-residual-stress.py) uses 22102 native allowed Cartesian controls to project four localized normal waves and one Stiefel–Poisson field. The Hessian eigenproblem is only on their **five-dimensional span**. Its five generalized eigenvalues were `[0.003594717294506549, 0.0036155355974986703, 0.00596586733891381, 0.006583705223240398, 1.8341327420096332]`. The first value was positive; the negative residual-stress contribution `-2.3954286260608365e-05` reduces the positive GN term `0.003618671580767155` but does not make this tested direction a buckling instability.

The exact quartic and full Hessian formula are proved in [R469](../results/R469-fixed-metric-residual-stress-hessian.md). The first eigenvector's improving stationary scale was accepted as an actual native position. All nine original/subsequent grids were scored. Their combined maximum fell from 49.15504835265 to 49.04519373561 ppm; individual values follow, including the rebounds.

| Grid | Parent ppm | Child ppm |
|---|---:|---:|
| 1 | 47.20744690689 | 47.20146985759 |
| 2 | 48.93265020254 | 48.83088732973 |
| 3 | 47.37869961332 | 47.37246692099 |
| 4 | 47.20744690689 | 47.20146985759 |
| 5 | 49.15504835265 | 49.04519373561 |
| 6 | 47.65250733820 | 47.57873263572 |
| 7 | 48.75751586125 | 48.85955188174 |
| 8 | 48.44954691114 | 48.76307343334 |
| 9 | 48.92796914384 | 48.82376221123 |

The child is `e58fef97f0b71b54a85946999b2cde648a831dee5485a6afc5756c41775426b7` (archive `33fd4b53b4629856c974fee746ca48d33fa2e0df39e34a2f8dbb75f4858e91d4`). The actual whole-E(3) material witness gives `0.19597567441888564`; the sampled maximum absolute curvature is below `2.553886642243`. Original sampled support/rho/offset/diameter gates also pass. These observations do not transfer the parent's whole reach, image-separation proof, complete diameter, or whole Gram certificate to the new field. The exact initial fixed metric and full phase convention remain unchanged.

The ordinary Stiefel and combined-Newton quartic candidates were also actually scored. They raised near-collar peak errors (one joint maximum 153.25056450ppm) and were rejected. Finite weighted mean-square reduction is not substituted for a maximum-error improvement.

## Reproduction

Use the literal `positions/contact256.npz` and `positions/waist-design.npz` from the R435 reproducible package. From a work directory containing those inputs:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
python -u scripts/fdae-fixed-residual-stress.py \
  --scripts scripts --parent R435/positions/contact256.npz \
  --reference R435/positions/waist-design.npz --out pilot01 \
  --sites 2 --rates .55 --eigenvectors 1 --fractions 1 .2 --steps 1
```

Producer SHA-256 `de32d7245256b30c37b3798dfb11083a7d52e96befd4309c0cd405d702edbec2`; original complete scalar stdout `80a28d09567e6cde7ec0905a975ada82092c43ab536f01dedf28349a97aa8050`. NumPy/SciPy, one BLAS thread, local host on 2026-12-02. Actual output remains `/workspace/scratch/fdae99232f5b/local-global-work/pilot01/step-1.npz`; reproducible arrays and full computed output are not committed. Next: tangentially relax the normal packets and widen their finite span; retain all old grids and their maxima, then evaluate a true field against its own continuous geometry if it reaches a useful error level.
