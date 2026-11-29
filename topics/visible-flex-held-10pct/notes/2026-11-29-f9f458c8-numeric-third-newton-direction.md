# Third Newton direction at the retained M48, λ = 0.512 state

The full direction for the third retained Jacobian has returned. There are 1,717 radial nodes, 145 state components at each node, 48 normalized physical controls, and 249,013 equations. The 248,965 nodal RHS entries matched the original checkpoint exactly in binary64. All 1,716 Hermite midpoint RHS evaluations, both complete sets of off-midpoint RHS domain tests, and the original physical boundary equations returned. Off-midpoint tests use the original SciPy spline and contribute no additional equations.

| Measured quantity | Value |
| --- | ---: |
| Maximum absolute entry of the equation residual | 0.01301648335550806 |
| Maximum absolute entry of the full Newton direction | 230912.55049812683 |
| Original affine-invariant cost, squared direction norm | 79277677551.66035 |
| Complete disk QR pairs reused | 1715 |
| Linear solves / iterative refinement passes | 1 / 2 |
| Maximum normwise backward error observed by the original solve | 1.9424154816037775e-23 |
| Maximum componentwise backward error observed by the original solve | 1.0 |

The componentwise value 1.0 precludes inferring a good componentwise inverse bound from the small normwise result. These are results for the linear equation at an unaccepted nonlinear iterate. Step acceptance still requires the original domain tests and strict cost reduction at the trial point. The highest strictly accepted BVP at this time remains λ = 0.256.

The retained pre-J3 NPZ has SHA-256 `445dc0a1319fc609374c50c6bfd39b36dc15160795a79b758143e4a48623a883`. The float64 residual vector has SHA-256 `f820c8ba28cf04da748802df9ce3977adb1178e74823b58667b2bc5d0650ce30`, and the float64 direction has SHA-256 `9bf47c025148aea6d242760469cc416422fd02fbc023eb027710aa48c7ce7d9c`. The saved direction archive has SHA-256 `4a346b547ec0900fd561bd8310cae4804c7900dd2277c4b259817796cce8af2e`. The report has SHA-256 `32b44b1ec7e32aa415b2386d51e491f12ce71cb301a22c559064a56235eb4b85`.

From the repository root, run `python topics/visible-flex-held-10pct/scripts/resume_f9f458c8_same_state.py CANDIDATE_JSON QR_DIRECTORY ORIGINAL_RHS_NPZ NEW_OUTPUT_DIRECTORY` with the unchanged candidate, all saved pair factors, the original nodal RHS, and an empty output directory. NumPy's original two-thread configuration is required for bitwise comparison of the physical model. One thread produced a maximum nodal difference of 7.105427357601002e-15. SciPy LAPACK uses the QR module's own thread settings.

The owner process that returned this direction later received signal 9 after 133.80947277900123 seconds and 275056 KiB maximum resident size, during the first trial and before writing a trial verdict. The direction record and complete base RHS archives had already been written. That termination provides no trial-domain or merit decision.
