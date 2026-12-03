# A single transported cylinder patch on the frozen radius sphere

[Actions run 47163271624, attempt 1](https://github.com/Rogerhu12/math-research-public/actions/runs/47163271624), job 144456311762. The calculation restored the complete radius and Green fields selected in entry 14. It evaluated six new choices of the latitude and longitude maps while retaining the true cylindrical patch swept by a quarter-period of material motion. It used zero Green solves, zero repeated forced systems, zero donor solves and zero shape fits.

On the held grid the third choice (ID 3) gave maximum absolute principal curvature 3.415343635, minimum radial support 0.311773995 and maximum origin radius 1.463267349. Its worst curvature occurred at material coordinates $t=0.759912388$, $u=3.633765433$, outside the fixed patch. The curvature reciprocal and one fifth of the measured maximum origin radius differ by only 0.00014284. No continuous curvature or whole diameter upper certificate follows from those two sampled extrema. The all-phase comparison still requires a relative tolerance of at least 0.519837886 on the sampled pairs for any common metric in these particular material coordinates.

## All choices and both grids

Both layouts include the joins and nearby independent radial stations. The first used 65 base radial and 112 angular stations. The held layout used 111 base radial and 208 angular stations, with separate shifts. Its 52 positive phases span the quarter turn. The input material clock and exact position function used in a row are the same at every phase. The bare frozen sphere in this table includes the explicit mirror projection of the scalar and chart.

| Layout and choice | Peak absolute curvature | Minimum support | Maximum radius | Relative error against prescribed metric | Worst change relative to initial metric | Necessary tolerance for any common metric |
|---|---:|---:|---:|---:|---:|---:|
| Coarse bare | 3.08487134 | 0.30636580 | 1.46327305 | 1.07722177 | 2.80003264 | 0.58333617 |
| Coarse 1 | 7.17964674 | 0.03383421 | 1.46327305 | 1.07722177 | 2.80003264 | 0.58333617 |
| Coarse 2 | 4.99549777 | 0.24517558 | 1.46327305 | 1.06914987 | 2.63618775 | 0.56861109 |
| Coarse 3 | 3.38882298 | 0.31183353 | 1.46327305 | 1.08024459 | 2.15803500 | 0.51900357 |
| Coarse 4 | 3.42540504 | 0.32620222 | 1.46327305 | 1.06956974 | 2.57107756 | 0.56246640 |
| Coarse 5 | 4.55209121 | 0.28530158 | 1.46327305 | 1.06895851 | 2.64655080 | 0.56957320 |
| Held bare | 3.34010840 | 0.30531324 | 1.46326735 | 1.07768185 | 2.79863562 | 0.58321486 |
| Held 3 | 3.41534363 | 0.31177400 | 1.46326735 | 1.08147632 | 2.16525990 | 0.51983789 |
| Held 4 | 3.49192042 | 0.32624866 | 1.46326735 | 1.07017227 | 2.57023417 | 0.56238566 |
| Held 5 | 4.60976620 | 0.26286931 | 1.46326735 | 1.07003083 | 2.64536452 | 0.56946328 |

Choice 0 had minimum anchor angular derivative −0.477854683 and did not produce a position field. The three held charts had minimum measured spherical Jacobians 0.37261128, 0.38478722 and 0.19150015, respectively. The mirror-projected Cartesian pole had radius and support 1.26, with principal curvatures 0.21780224 and 2.01716402. In the bare field the largest original-waist error among the half-squared-radius jets was 0.10469420 in the second angular derivative.

## Physical patch and material witnesses

The two waist radii were 1.3634512553811 and 0.412845623119454; their difference was 0.950605632261646. The coarse material points at the four axes agreed with those positions within 1.67e−16. The circle radius was 9.93437761094. The swept interval lies inside the protected material sector with length margin 0.02920367321. All 636 held patch samples agreed with the registered cylinder in position and the five first and second derivatives with respective maximum Euclidean discrepancies 4.71e−16, 6.74e−16, 6.94e−16, 2.84e−15, 7.18e−16 and 1.89e−15. On that same material patch, the bare sphere's discrepancies were 0.100471, 0.207395, 0.207449, 0.900343, 0.548876 and 0.900132. Those are comparisons at matching material points. The run did not place regularity marks.

The physical maps provide finite candidates for a whole closed surface. The held curvature changed materially from the bare coarse reading as well. Whole reach, the requested precision for a common metric, and a family satisfying all the conditions together remain open. A continuation can reuse held choice 3 to test the effect of changing material longitude on its fixed image; every comparison must use its differentiated physical map.

## Reproducible states and accounting

| NPZ | Bytes | SHA-256 |
|---|---:|---|
| map-0-1.npz | 2163442 | `97610393fef175e432bada71028a190b0205407e0a020f3500edc3fc091dedb5` |
| map-0-2.npz | 2159693 | `f444aca3456fa2363cc99f2ecaf6c63e9a201af4cc36a088ee25bd5d7e7f2cfe` |
| map-0-3.npz | 2159049 | `e5746c40cc7284526b774e7fd362bf1be643c24b6c0f4911377546309bf0c9e5` |
| map-0-4.npz | 2150822 | `8594d6d116c26c01dba4bac258d4c402db194e6a7deb6a1735f502caf267b5ac` |
| map-0-5.npz | 2160944 | `bf03be4d35edf06513de5059bf6882cf00bcca4b36c29932322c6db1cc59965a` |
| map-1-3.npz | 7334744 | `dc71f41a519e5ab1c7ed3445354bb05b04d20e955c06218eca0c0a376b43baff` |
| map-1-4.npz | 7330671 | `ba71dc55241b122c2fa328fa2e524f8a8ff175ffdcfd7faedd3ab04a457fe802` |
| map-1-5.npz | 7347414 | `a853d21b4698a3b652635ff072be4ff3252fdaf93b2b8921764b69137e21fe2a` |

The source Git blob was `3b324e1c4044fb6ed04726ae90c89aee159b5b2c`, configuration `1bfcde3edd4510a87c4846f6c39fdd8dc8407e2f`, workflow `03a08b66763d43b1a7bfac8a2c9ce2a1896e5bd7`, triggering commit `a61fe8a9f64e19bbd7d8b875a1e959c1d040f863` and executed source SHA-256 `84c55d617c9e7913d2930f791f75e0faf50cd6b3f8f7ac4a1feb439e8ce0a836`. Summary 23797 bytes, SHA-256 `00bdb066702ef02bab10efc9ead76e0cd63dfb244631f4994eaf6b53f2a4f09c`. Artifact 15755610180, 32130174 bytes, ZIP SHA-256 `c1de3606aea6e9aa469d2e6f7eccca2d34fce666ff720a9df6353097e38b3696`. Entry cost 3005435739 ns including the 2455123252 ns science interval.
