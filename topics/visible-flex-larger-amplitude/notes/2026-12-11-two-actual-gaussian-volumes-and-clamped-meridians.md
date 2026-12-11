# The two fitted Gaussian parents, their signed volume coefficients and their original clamped longitudinal motion budgets

The two inputs are the original words 0 and 2 from the angular fit in R1824. Each has its own matrix and meridian. All entries of the finite controls and matrices below are the indicated binary64 numbers, treated as real inputs. The differential of the analytic profile is taken before evaluation. The polynomial mother with shear $.004$ is in R1808/R1820/R1828.

## Longitudinal fitting

Native run 48742543911, trigger `7f5752e4fcd46047cf6f18e5c04d40116054e6e8`, original workflow Git blob `0b21f3593020c11f815af56549607510981eae9a`, complete producing source package `6239ca40555b28c546821fa5520cd54071830751`. The workflow file is `.github/workflows/larger-6b811939-osc-frozen-metric.yml` on the immutable trigger. The setup expands each committed source at its pinned path or verifies the full Git hash of the primitive source package. Python 3.12 was used. The exact package versions, parent commits, imported source blobs, ZIP verification and per-word controls are specified in that immutable workflow. Both original jobs completed.

- Word 2, job 149838063742. Output clamped-true-longitudinal-metric-2, artifact 16499569246, 149247 ZIP bytes, sha256:3a1cf3d9d98a66709b30144f0bf58f90ec4fae0fd43deb027df5ec2222b7249c.
- Word 0, job 149838063955. Output clamped-true-longitudinal-metric-0, artifact 16499731687, 65520 ZIP bytes, sha256:e0b222179c5d9d3a26f67f9b63a4a89fc723b5b53976fc74316aa1eda863d225.

## Initial diameter and marked points

Native run 48744539206, trigger `e8e2ed19684749ab15c2f0e4e9e4e943ed2c2c0b`, original workflow Git blob `f84e0b3cb178985350bfed5f135bef796928f7be`, complete producing source package `6bd85ee1464290bb25ee46eba9c17e20c3d0a8ff`. The workflow file is `.github/workflows/larger-6b811939-osc-frozen-metric.yml` on the immutable trigger. The setup expands each committed source at its pinned path or verifies the full Git hash of the primitive source package. Python 3.12 was used. The exact package versions, parent commits, imported source blobs, ZIP verification and per-word controls are specified in that immutable workflow. Both original jobs completed.

- Word 0, job 149844758238. Output directed-actual-gaussian-diameter-0, artifact 16499119535, 1004 ZIP bytes, sha256:20a9ccdda6721f203cb40020082b7378aa7c72c6fa04cd7f51da5a6604021931.
- Word 2, job 149844758638. Output directed-actual-gaussian-diameter-2, artifact 16500906661, 1013 ZIP bytes, sha256:43c48b980b19cf085145c99df64c9f1495242936bd6204e8a841865059aa2c80.

## Exact signed volume coefficient

Native run 48745006013, trigger `79e86dd1c30e9c33993a444d1fe9a42f9fd07388`, original workflow Git blob `5554aba0480d13e92c42b930da6be317c74fc4fa`, complete producing source package `5cf3836a5441686258eb77bb859f41f74e92ec00`. The workflow file is `.github/workflows/larger-6b811939-osc-frozen-metric.yml` on the immutable trigger. The setup expands each committed source at its pinned path or verifies the full Git hash of the primitive source package. Python 3.12 was used. The exact package versions, parent commits, imported source blobs, ZIP verification and per-word controls are specified in that immutable workflow. Both original jobs completed.

- Word 0, job 149846322447. Output exact-gaussian-volume-coefficient-0, artifact 16500158510, 659 ZIP bytes, sha256:b0f1048097e3ebd2d777deaf55f7d64a3df1e98c315c009faad8737ac889e036.
- Word 2, job 149846322759. Output exact-gaussian-volume-coefficient-2, artifact 16500307720, 686 ZIP bytes, sha256:5a56dd75573d4e7e0fdc75d9dfd38662198addea680b430e7ab78427b870d2ef.

## Physical word 0

The generating eliminated-center NPZ has SHA-256 `25cf6b0ed54b580419dd9b5433895fb665587904aecab2a60e2e1dd5da968690`. The original completed angular NPZ has SHA-256 `bc5b4e9a3f77654aa101cc937c201c2445e00e359de6e9a3692aa8e44566df63`. The three physical parameter blocks and finite matrix are

```json
{"eta":[0.07722667699331551,0.007543079814245286,-0.007543079814245286,0.3781493045412341],"ab":[0,0],"mu":[0.342780040602439,0.04415558279851826,-0.04421762109544221,-0.030807391346501907,-0.011136596405378719,0.01097868194208319,0.3318940653929532],"S":[[0.0015863322090805849,0,0.0004000000000009522],[0,0.0015863036171469545,0],[8.728036424331791e-10,0,0.0027510188048325904]]}
```

The actual strict interval coefficient is [-5.7086818422e-8 +/- 5.65e-19]. The directed lower material witness is [0.6629475298289318983183450894267547746135298 +/- 3.68e-45], the upper initial diameter is [3.312801232988458512773706584373909711420776 +/- 4.31e-43], and the lower absolute surplus is [0.0003872832312401957636037725519728323293746756 +/- 8.56e-48]. The scalar return records all three finite meridian regions and the separate Riccati tail. The square-root coefficient calibration tests the exact diagonal and vertical-shear identities on the same code path.

The longitudinal position fit used the original training times [0,0.16666666666666666,0.3333333333333333,0.5,0.6666666666666666,0.8333333333333333,1], independent inspection times [0,0.047125,0.172125,0.297125,0.422125,0.5,0.547125,0.672125,0.797125,0.922125,1] and both grids [[96,41],[160,83]]. At every trained interior time it used 7 steps on each half. After implicit three-coordinate end displacement clamping, the angular and mixed rows remained measurable. Independent maxima across all inspection times were

| Signed half | Longitudinal row | Mixed row | Angular row | Largest absolute curvature | End displacement clamp |
|---:|---:|---:|---:|---:|---:|
| -1 | 8.881784197e-16 | 1.776842292e-2 | 2.089002553e-2 | 3.368515916e+0 | 1.073313501e-13 |
| 1 | 8.881784197e-16 | 1.713857593e-2 | 2.078404594e-2 | 3.364332817e+0 | 6.732549695e-14 |

## Physical word 2

The generating eliminated-center NPZ has SHA-256 `f1c795970c6bb7c1a79ca1c498d7721fc48e032fc57663d02a0848f3ad63c225`. The original completed angular NPZ has SHA-256 `3853773d20b313c75724eaaed5f9af8d776952b1f42a6314ba932e6d3a377ec8`. The three physical parameter blocks and finite matrix are

```json
{"eta":[0.07722667699331551,0.007543079814245286,-0.007543079814245286,0.3781493045412341],"ab":[0,-0.044],"mu":[0.014960651815206711,0.005618357053479467,-0.0029655539963145037,-0.0030036223807111805,-0.0018154275346148236,0.00039928293401634185,0.43],"S":[[0.001035708349351427,0,0.0004000000000000726],[0,0.0010356799457086052,0],[2.4118119850011104e-10,-2.2996714437364517e-19,0.0011643305471909253]]}
```

The actual strict interval coefficient is [-5.670753440723e-8 +/- 4.18e-21]. The directed lower material witness is [0.6633126646300933722601017058823179605765458 +/- 3.73e-44], the upper initial diameter is [3.315060515056803493234181281128926295682206 +/- 1.87e-44], and the lower absolute surplus is [0.0003005616187326736132654496565327014401046409 +/- 3.51e-47]. The scalar return records all three finite meridian regions and the separate Riccati tail. The square-root coefficient calibration tests the exact diagonal and vertical-shear identities on the same code path.

The longitudinal position fit used the original training times [0,0.125,0.25,0.375,0.5,0.625,0.75,0.875,1], independent inspection times [0,0.0377,0.1377,0.23769999999999997,0.3377,0.4377,0.5,0.5377,0.6376999999999999,0.7377,0.8377000000000001,0.9377000000000001,1] and both grids [[96,53],[160,107]]. At every trained interior time it used 10 steps on each half. After implicit three-coordinate end displacement clamping, the angular and mixed rows remained measurable. Independent maxima across all inspection times were

| Signed half | Longitudinal row | Mixed row | Angular row | Largest absolute curvature | End displacement clamp |
|---:|---:|---:|---:|---:|---:|
| -1 | 9.992007222e-16 | 1.780697820e-2 | 2.264562318e-2 | 3.555014883e+0 | 1.680967489e-13 |
| 1 | 8.881784197e-16 | 1.684099053e-2 | 2.261336032e-2 | 3.570105979e+0 | 8.728599438e-14 |

These are discrete diagnostics of the actual reconstructed positions. Spatial quadrature and differentiation enter the numerical clamping, and the two intermediate Gram defects exceed one part per million. The signed endpoint bounds of R1832 use direct evaluation of the generating surfaces. Independent signed 24-meridian-tail quadrature in run 48744531685 gave $V_--V_+\approx1.2711567721\,10^{-7}$ and $1.2671792740\,10^{-7}$, with terminal total mean-curvature differences below $8\,10^{-16}$ at its finest quadrature. The sign is consistent with the exact formula. The finite total-mean-curvature check is a numerical observation.
