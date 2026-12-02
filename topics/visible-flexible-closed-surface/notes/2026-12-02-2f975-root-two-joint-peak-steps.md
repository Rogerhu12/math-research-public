# Two physical steps minimizing the union of all six fixed-53d grids

**Finite numerical evidence.** The immutable complete target is the original
53d metric; the actual parent is e7439399692cfd0c1e889647db0764c3d881a7010143736f385fc18682000165.
The native representation remains 512 radial spans and angular degree 97.
All six grids from the enriched solve remain in both the priced row pool
and actual nonlinear acceptance. This is further nonlinear solution at the
same discretization, not another radial/angular refinement.

The LP uses one common normalization, the maximum over the six incoming
grid peaks. The accepted objective is likewise the maximum over their
union. No grid is omitted. A lower individual grid peak can rise while the
union peak falls; the full table makes that visible. The sampled curvature,
support, radial distance, offset and size gates are unchanged. The material
triangle is checked on the actual candidate before acceptance.

| Step | Grid 1 ppm | Grid 2 | Grid 3 | Grid 4 | Grid 5 | Grid 6 | Material absolute lower bound | Coefficient SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Parent | 37.53607491 | 37.95084157 | 37.53488024 | 38.13294877 | 37.85530553 | 38.06888219 | .19600892910 | `e7439399692cfd0c1e889647db0764c3d881a7010143736f385fc18682000165` |
| 1 | 37.81630418 | 37.80837432 | 37.80773489 | 37.81319140 | 37.87861262 | 37.87621960 | 0.196007847349 | `7edd59a694bcf25bcff9bab85cc3049ea67b40becde2bbefea737cf1d9168d2d` |
| 2 | 37.74512245 | 37.72153719 | 37.73937187 | 37.74696614 | 37.74521315 | 37.74574589 | 0.196007637808 | `1c6f6f972ffb0e389b65be80af86f6c6c9d46eb18caa4401d51ffe10c69cad74` |

The union peak decreases from 38.13294877 to 37.87861262 and then 37.74696614 ppm. The first mesh rises in the first step, from 37.53607491 to 37.81630418 ppm; this is retained explicitly.

Step 1: archive `04d3c95a436ab6ad4f3fcfb4a4445762470183842ffc6f8c431799ef931cfe2c`, trust 0.25, line factor 1.0, largest sampled curvature 2.591839685428, minimum sampled support 0.427838078105, RSS 289332 KiB.

Step 2: archive `820291b0f512692c12e9d007a3439a22d679b7870374bbf74367ccb54357d80c`, trust 0.25, line factor 0.2, largest sampled curvature 2.597831312938, minimum sampled support 0.427840338617, RSS 292748 KiB.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -u scripts/2026-12-02-2f975-root-joint-peak.py R435/positions/contact256.npz R435/positions/waist-design.npz proj256 local54 joint --warm green512-6/step-6.npz --steps 2
```

The run used a 580000 KiB address-space cap. The older six-step and eight-step
history archives are reconstructed by their published commands; they define
the 42 localized history directions in the priced search. All new physical
arrays were written only after actual nonlinear acceptance.

This computation supplies no full-domain Gram upper bound, no new continuous
normal tube, and no repair of the positive-curvature branch obstruction later
proved for e743. The separately restored branch starting at a925 has a larger
Gram residual and must be kept as a separate physical continuation. A small
finite Gram peak is not a substitute for C² convergence to an exact isometry.

Producer SHA-256 `8cd920b740082862c2e048a4bbebbafaa9d6bda56cefba20a6083a1485f67f56`; stdout SHA-256 `caa1db5efffc229fd9a70dbe5972ce00c170739d6e1f84b09ee4f14df390120d`.
