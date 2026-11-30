# First registered and spatial steps on the R940 shell

Public run [46397166024](https://github.com/Rogerhu12/math-research-public/actions/runs/46397166024), job 141774000116, ran to completion on 30 November 2026 at commit `1f9a3d0188743075daac3d1837ea3ddc2463ffba`. The frozen marked material is `R940-centered-superellipse-6-height-1.05-two-marked-open-ports-v1`. The job accepted one radial registration with angular shear (ridge 0.16, full step), then one physical deformation in 198 Cartesian coefficients (ridge 0.16, step 1/64). The remaining three proposal rounds produced no accepted step.

| Material grid | Initial relative Gram error | Final relative Gram error |
| --- | ---: | ---: |
| 1,952 sites, 32 angles | 2.6536124691 | 1.3543683979 |
| 3,504 sites, 48 angles | 2.6557643579 | 1.4278022911 |
| 6,351 sites, 73 angles | 2.6543829364 | 1.5182281325 |

On the last grid the two generalized eigenvalues at the worst site were 0.7440678342 and 2.5182281325. Its marked coordinates were `(0.44171764705882355, 0.053364039595223886)`. The accepted registration mapped these to raw coordinates `(0.4722387652923695, 0.05478103373901429)`. The all-phase inequalities verified reach at least one tenth of the diameter, the fixed grip, and the required displacement. The fixed metric error remains unresolved and exceeds the requested tolerance on all three grids.

The job recorded 34,374,276,335 exclusive scientific nanoseconds. Artifact 15368790449 (35,983 bytes, SHA-256 `5fa60ac4368c40bc4f305b021dcc116cb810d98023cc1a773a01d08a69508857`) contains the shape, the full registration, and the scientific ledger.
