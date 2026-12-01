# Four actual complete Cartesian time updates and five independent observations on 53d

This calculation fixes the R436 c201 physical parent, the complete 53d metric, all six charts and the interval \(0\le h\le\pi/3\). Its periodic correction has shape \(4\times24\times27\times3\), with **7776** genuine time, meridian, angular and Cartesian unknowns. No shoulder or material neighborhood is held fixed. The material search uses the literal outer-equator triangle, with floor .1851, headroom .00003 and search diameter 3.70. The twelve-point all-O(3) RMS remains separately named.

The three complete fitting grids have 325584, 530640 and 753312 actual points, totaling **1609536**. The full periodic normal matrix retains every time, angle and coordinate coupling. Its first two independent matrix-vector comparisons against the actual Jacobian and adjoint have relative discrepancies 1.6911169786026592e-15 and 9.09567206916018e-16. The first physical factorization used 1620 border and 6156 interior variables, interior bandwidth 1943 and 196515072 bytes of assembled matrix storage. Its measured Schur symmetry error was 8.812845291412032e-16.

The first three damped Newton solves reported complete normal/KKT relative residuals 5.4454483024413775e-15, 6.2725401972632805e-15 and 6.9882812818110185e-15. The solver checks the true full equations and enforces a 2e-9 tolerance. Physical spectral-contact directions subsequently use that complete inverse. An accepted nonlinear contact step is not being identified with a stationary solution of the nonlinear isometry equations.

## Actual saved positions

| Correction coefficient SHA-256 | Actual NPZ SHA-256 |
| --- | --- |
| e187b63d2d0abcad533f5b54f3f44368429297ca2b8bab8d3ed7cc40f28170d6 | ff4db2105a0908d31743584983cdf8cbe1598eb82a37d511f95f5aaac9cd96f1 |
| a5b7d345912b254be4a01d84a48a4291a9da72580ebd514a0e2fe05290dcf75f | 5a9aedf71621715efad1b8fe7fd7151424ea1f7a1d67f4eced2bddfb0cb9981d |
| 293b079c79acd5bf2e15d2daccd5b5f235483a20ebbe0d3bf630c1b9c8cd72bf | 97ba6e74a8ddca6c2730997d157ef600d654c392e0f89ff57603f6731e2ae587 |
| ebee480b847f4d17258d16e4435c1d9afc18e02dbd98778d5f516403d8f14be8 | 04653f06762a3b0d4af0a6bd46408838f4da4afea3146baf47617efd42519731 |
| 4b4e19e4192dc8647cb1e40a76ee86241d92a4e63b5f1403edc11617176cdcb1 | d8b25008ef7000baeb1b8e7932028cca789a969fdbef4f0d8e1b24c0fb4be052 |

The first row is the uncorrected literal parent. Each archive is 68593 bytes. ZIP CRC, every final coefficient digest and every complete archive digest were reread from the actual files. During the first execution the disk filled while saving the second update, leaving a zero-byte field-2. It is not counted as an accepted physical archive. The first archive and its current-field copy remained intact. A separate execution loaded that exact first field and produced the last three rows. Original and resumed logs remain separate.

## Independent complete observations

The independent evaluator uses radial count 48, angular count 184, phase count 18 and offset .317. With the prescribed seam and material nodes its actual grid is **19 by 370 by 199**, or **1398970** points. The physical parent jets are recomputed one literal time slice at a time; every point remains present. All five saved fields use exactly the same independent grid. The largest measured resident set was 144276 KiB.

| Correction | Largest fitting-grid error | Independent spectral peak | Independent maximum absolute principal curvature | Material triangle lower estimate |
| --- | ---: | ---: | ---: | ---: |
| zero e187 | 0.00005668857176865938 | 0.00005668857176865938 | 2.5431857527873953 | .18522127792195264 |
| a5b7 | 0.00005384430576001425 | 0.00005384372133403828 | 2.5432073394794976 | .18520568304619411 |
| 293b | 0.000053026491826485114 | 0.00005444557878718435 | 2.543213859958295 | .18520113368697166 |
| ebee | 0.00005302488261069445 | 0.00005444559553022857 | 2.5432138596525706 | .18520113353405288 |
| 4b4e | 0.000052242193972238125 | 0.000052275677098375865 | 2.5431923561836762 | .18519987982308317 |

The two middle independent peaks increase relative to a5b7, despite their fitting-grid decrease. They are retained as actual observations, not hidden or converted into continuous upper bounds. The final independent support minimum is .40562932269456053, offset comparison .049129648212738804 and sampled diameter 3.686144781808264. These are finite search quantities. A complete Gram or normal-tube certificate for any new corrected field remains unpaid.

The oriented-form monitor still finds opposite endpoint latitude-curvature signs at the original positive-K curved-wall witnesses. Repair of only the R436 flat shoulders did not establish a whole positive-curvature branch. These four updates are genuine complete-coordinate solves on the same problem, but neither an exact-solution convergence claim nor completion of the topic.

## Literal inputs and commands

The native archive is 257f7a85dd4703ed578de58befd22131323b66064c9579db59c2094ff100f77f. The reference archive is 275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5 with metric coefficient digest 53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d. The R436 overlay archive is 7cfb848e29f6de5af71d09096bb043ac3e00c04edaeaf1b963e32f738f4fcb8a, yielding physical parent c201492e12a17540aebe8ea17261ef8c119dc33e19850e9bf5454bbb53ba2085.

Use the actual files from the delivered R436 package; do not substitute a fresh reconstruction without checking those identities. With BLAS and OMP thread counts one, execute 3f95_root_compatible_direct_spacetime.py with --reference REF --parent NATIVE --overlay OVERLAY --spans 24 --modes 13 --time-degree 3 --material-floor .1851 --material-headroom .00003 --radial 26 --angles 137 --phases 9 --steps 1 --iterations 2400 --out FIRST, then the same command with --warm FIRST/field-1.npz --steps 3 --out RESUMED. The executed direct source digest was 5d73d75336f641b0ec643770c1de799221b99147cef9b03e431d7b5c0d0bc74f and full matrix source 7dafb0e901f1bca75299ff680d31ffafeb8dd7e7418373842c2ceb3040f9a601.

The published independent observer is 3f95_root_compatible_complete_observer.py. Supply the same three literal inputs, --radial 48 --angles 184 --phases 18 --offset .317, --out OBSERVER, and --fields followed by the five actual archives above. VISIBLE_COMPLETE_RECOMPUTE_BASE=1 changes parent storage only. Its source digest is 5543708fa6f252eb684baf9aee8aaf98e6455b366527fab6b99f9f6ec80f2979. Actual local directories are root-full-waist/compatible-material128-direct24, root-full-waist/compatible-material128-direct24-resume and the log root-full-waist/compatible-independent24.log. Only the completed run's 372349088-byte reproducible linear cache was removed after all archive checks.
