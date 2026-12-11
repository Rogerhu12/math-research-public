# Shared physical profiles and the remaining whole-surface Gram error

Eleven times use the same physical meridian. On the independent mesh each column takes a maximum over the two-dimensional material parameter grid at that time. The final tables and all retained clock coefficients are in the original archives; this note lists each selected physical profile and its extrema. The sampled endpoint ratios use the actual four marks and the sampled diameter and curvature/support. They have no directed global status.

|Word|Selected physical knobs in source order|Sample endpoint material ratio|Sample endpoint tube ratio|Largest EF among 16 tested times|Half xx|Half xq|
|---:|---|---:|---:|---:|---:|---:|
|0|0.34278004, 0.044155583, -0.044217621, -0.030807391, -0.011136596, 0.010978682, 0.33189407|0.20088690|0.10598864|0.0093910553|0.0036727422|0.0026997483|
|1|0.34285681, 0.065647928, -0.023183057, -0.019856734, -0.0072979476, 0.0083122344, 0.31400800|0.20087707|0.10624698|0.0094260420|0.0036211267|0.0027199761|
|2|0.014960652, 0.0056183571, -0.0029655540, -0.0030036224, -0.0018154275, 0.00039928293, 0.43000000|0.20055586|0.11477555|0.0089632615|0.0028931252|0.0027827935|
|3|0.28912236, 0.044241233, -0.028946304, -0.034150151, -0.025384348, 0.020991883, 0.31509874|0.20080410|0.10594881|0.0090365179|0.0033184173|0.0027434532|

The original R1736 physical coefficients and the two R1760 base perturbations were also checked in an exact rational truncated-series calculation, under separately specified decimal-rational and binary64 interpretations. All reported determinant coefficients through degree five vanish in both conventions. The seven numerical profile changes above are separate inputs.

## Reproduction

Original run `48709433447`, trigger `a67b44b560a569e69765e2bab3ec3e0781b87170`, workflow `ff202a3d2f81a07b0903f0d08e92c6a832da4b25`. The newly introduced program and rational-jet checker are the package `60444edf7bc35267d8f03a03afd3da09d65188cb`, stored under `scripts/r1768`. It imports the preceding literal R1760 and R1764 programs. Each original R1764 input ZIP identity is checked in the loader and recorded in the R1764 note. The native run used Python 3.12 with NumPy 2.2.6, SciPy 1.15.3 and one BLAS thread. Each output stores the original and accepted coefficients of the physical seven-variable solve, the final fixed-meridian clock and its true input.

|Word|Job|Original output archive|Bytes|ZIP SHA-256|
|---:|---:|---:|---:|---|
|0|149728700193|16484768049|14488|`d549ab174049a613d13068eff4a483d2020838c93b5232d371bf64cdef57d04b`|
|1|149728700046|16485565630|36716|`2f88778ebd426fc3789de855b8fb4c01be3ad7d72687cc0093046e3f464be195`|
|2|149728699955|16485163770|17561|`f86d46389ce03f1f1e6a04b7cd8a5f7c723e84d7eb5f1ce4915c3adaf2e0369d`|
|3|149728699899|16485086756|51405|`bdd36bd050b943a2fb983e36d32c995c851880c6fb5aeca361485b4c485a5613`|
