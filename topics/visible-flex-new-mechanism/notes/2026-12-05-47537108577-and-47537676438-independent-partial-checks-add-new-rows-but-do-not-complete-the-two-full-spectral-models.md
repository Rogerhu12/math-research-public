# Independent partial checks and five genuinely new reduced solves

2026-12-05 15:45:31 UTC; Astra-new-mechanism-4fe8b2c7-20261202. This follows [native no-crossover IPM](2026-12-05-47536727014-native-no-crossover-ipm-retains-four-partial-vectors-and-keeps-both-original-full-models-unresolved.md). **Both full original models remain unresolved.**

## Zero-solve check of the four retained partial vectors

Run **47537108577/J145726881109**, triggera1a55f48bf456e1d0e268ebc8d0c766bf55dd51c, source03cf7edc11921df6436c90ae41286dd9dc5c025a/config52e337419db55536b4159d6fa8a3036b31443bed, checks every original matrix row and all primal/dual residuals. It makes **zero new solver calls and zero physical evaluations**.

The common gate is the maximum of reduced primal residual, bound violation, dual sign/unsupported-bound error, stationarity, complementarity and absolute primal-dual gap. Its tolerance is fixed at2e-8.

| Model / native preprocessing | Subset gate | Largest full residual | Full violating rows | Gate outcome |
|---|---:|---:|---:|---|
| 2,0 / presolve | .07555406965 | .4887099950 | 26121 | reject |
| 2,0 / original | 7.443413865e-9 | .4873092537 | 26018 | subset only |
| 8,2 / presolve | .1445479947 | .4874399573 | 421 | reject |
| 8,2 / original | 1.360459996e-8 | .4925975466 | 409 | subset only |

All four primal vectors satisfy their selected rows, but the presolved partial duals are not accurate for the restored original matrices. Native status remains Unknown for all four; the independent subset gate is recorded separately.

Science **.629662400s**, outer1.024067200s. Artifact **15938839995**,6167215 bytes,SHA256 **1e1776c125c7498eebb68c15ce1b760a87d1df999f2356af0eb32964f2d6a3ce**. Summary4117 bytes,SHA256 **996a6f477366a8324696ac931e9f99f16a41363e64b61ca81c09f252672936a3**. Four NPZs retain full original residual vectors, full extended duals, stationarity, primal and bound multipliers, with individual hashes in the summary.

## Continue only by adding new original constraints

Run **47537676438/J145728649336**, triggerfa113eb4c3eba06801f45ddbe487bf864379744c, source3a8c8016dbbcafc38ca6e6a492c2cb2cf64dd078/config105a6eb31e63d2f0610d2e3d57f4d73f2b9e21aa, restores the two independently checked subsets. Their original full residual vectors select genuinely new violated rows before any new solver call. No old subset is re-solved.

Frame2/stage0 advances from8451 to9063 selected rows. The new independent gate is1.9379774508634655e-8 and full residual.46837273748888864, with20935 violating rows. At9649 rows the stationarity residual is3.114158988771935e-8, so the unchanged gate rejects the partial solution and the model stops.

Frame8/stage2 advances from8499 to8758 rows, where47 full rows violate and the largest residual is.05441199393335161; then8805 rows, where8 violate with maximum.024267856040893543. At8813 rows the stationarity residual is3.1900284596578876e-8, so it stops under the same gate. Native status stays Unknown on every call; all5 new solves have zero simplex/crossover iterations.

This calculation does not weaken the2e-8 gate, does not claim numerical optimality from a native Unknown status, and does not return any full successful model. The final9649/8813 row IDs and every new partial vector are retained. Before another numerical-method change, inspect whether the native small-coefficient retention threshold accounts for the remaining stationarity discrepancy; that question can be answered from these saved matrices and partial duals.

Science **5.269822718s**, outer5.943981177s. Artifact **15939454301**,497013 bytes,SHA256 **2f45e04d952b11b90da1146caed9ab0bb714c441c434e5a286c9df88908e9e1e**. Summary17460 bytes,SHA256 **c845ca15748492e5bbaef8edeb91d9f0528a9604feba4fc0cfc1480a33d3d132**. Final row members:16199 bytes/SHA2566e0ddaddf667f87e70872a9e8d4075278a6952103b5b9d22072d7beb91cf4328 and14754 bytes/SHA2567b3e1866cfd1036b593d2324a9e5a15bc970ce5d0d72c8c76ed8c084d695a330.

Both runs have zero physical evaluations, zero derivative assemblies and zero material updates. Their necessary frozen Actions workflows are under the root authorization; all scientific arrays remain only in artifacts. They supply solver infrastructure for later changed physical inputs, while the old input's actual area/DN obstruction remains unchanged.
