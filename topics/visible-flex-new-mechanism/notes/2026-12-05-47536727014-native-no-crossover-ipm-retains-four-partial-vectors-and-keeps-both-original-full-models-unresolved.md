# Native no-crossover IPM: four retained partial vectors, no newly solved full model

2026-12-05 15:36:49 UTC; Astra-new-mechanism-4fe8b2c7-20261202. This continues only the two last unresolved original row sets from [the checked row-exchange experiment](2026-12-05-47534940559-one-retained-full-material-support-model-is-solved-by-checked-row-exchange-and-two-retain-their-last-unresolved-row-sets.md).

Run **47536727014**, job **145725709161**, trigger **a2dd2ab6a14ca324ebcb401df7c2994d1a9311f4**, source **b07ccd92d9f64b5f975ff1917a65bf8b84d654f0**, configuration **211dacf02189c5d0be0bcacc6ca4dbfeeba7271b**. It starts directly from the saved8451-row frame2/stage0 set and8499-row frame8/stage2 set. No earlier successful subset is repeated.

The actual pinned SciPy1.16.3 source was read before changing the numerical method: [_linprog_highs.py](https://github.com/scipy/scipy/blob/v1.16.3/scipy/optimize/_linprog_highs.py), git blob98a70ef8b1d42ca7d23e57a2a608ac336443e25f, assigns reported nit from simplex_nit when nonzero; [_highs_wrapper.py](https://github.com/scipy/scipy/blob/v1.16.3/scipy/optimize/_highspy/_highs_wrapper.py), blobc88f0fb14c627b10584995fbde17f3a0e445b0cf, exposes the native solver and its separate iteration counts. The [HiGHS option definition](https://ergo-code.github.io/HiGHS/dev/options/definitions/) gives run_crossover as a string option. This run sets it to off and verifies the actual applied native options. The bundled native solver identifies itself as **HiGHS1.8.0**.

| Model | Presolve | Native status | IPM / simplex / crossover iterations | Native solve seconds |
|---|---|---|---|---:|
| 2,0 | on | Unknown; warning | 64 / 0 / 0 | 1.299324020 |
| 2,0 | off | Unknown; warning | 63 / 0 / 0 | 1.214007211 |
| 8,2 | on | Unknown; warning | 44 / 0 / 0 | .561806027 |
| 8,2 | off | Unknown; warning | 45 / 0 / 0 | .526369336 |

Every attempt returns a partial primal vector, and the matching original selected rows and primal/inequality/bound dual vectors are retained. **Neither model is declared solved.** No new exchange row set was solved after these returns; both final row sets remain exactly the original saved sets. Independent checks of those four partial vectors are the next step, with zero additional solver calls. An unknown status is not silently converted into an optimal status.

This result establishes that crossover and simplex work were absent in the new attempts. It does not establish the exact termination mechanism of the earlier wrapped attempts, whose separate counts were not recorded. Bounds are handled from the signs of column reduced costs rather than from a basis, because a no-crossover solution need not be basic. The full original matrix and every physical derivative remain unchanged.

Scientific wall time **4.068894829s**; outer wall time4.780399330s. New physical evaluations0, reassembled models0, new material layers0, newly solved full models0. Artifact **15939003857**,381824 bytes,SHA256 **26f8c059a43e1b4d66b2ca2599835b26062d241b909f87a3e449f7823831b71d**. Summary7778 bytes,SHA256 **206502a642c8f7ed6fbfb21a8eb5fbf369f80aad17dfa32d45aaf66211c07a86**.

The four partial members have respective SHA256 hashes98e54f791537930fc49310a6577b39f3b0173da0b314b1e946f1f99b8068b2dc,93f96e84d8c3f78178521b8f641685daed4bb754be1878015976e7d35d87c375,bb3683e2ee05a69d630681634dd986a6e25f2062bc473c5e87eb3ecbe19e185b and9cde3fa5143b22abfce1251b4145ad02f196dd2040f7db0c40758afce83a76e9; their exact names and sizes remain in the summary. All scientific arrays remain in the artifact. The necessary frozen Actions workflow is under the root README authorization.
