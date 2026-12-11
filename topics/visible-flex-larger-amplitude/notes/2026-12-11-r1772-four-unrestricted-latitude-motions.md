# Unrestricted latitude directions on the four frozen common metrics

Each row covers sixteen continuous-material position evaluations. The worst Gram column is a maximum of the three independent sampled components and of all sixteen phases. The initial and final poses use the same respective physical meridian. The median Hessian is normalized by mean speed before comparing latitudes.

|Word|Raw third-mode tilt|Worst Gram|Largest sampled C|Lowest sampled weighted support|Largest median norm|Minimum median Hessian eigenvalue|Half-time RMS best plane|
|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0.090000000|0.0097759785|3.1080331|0.66800064|0.0036732543|0.28394142|0.000037801246|
|1|0.17000000|0.0098730192|3.1062779|0.66800064|0.0069211422|0.28394142|0.000070935926|
|2|0.12000000|0.0089805461|2.7105350|0.66800064|0.0090505065|0.28394142|0.000033482813|
|3|0.19000000|0.0090970246|2.8329406|0.66800064|0.014142643|0.28394142|0.000057093039|

## Reproduction

Original run `48710792833`, trigger `4072073b20cd3bdd081cce222e7aa27164ef5b29`, workflow `389689cd16d24c67692e5de5756d5865d6a5e528`. The incremental source package `7f134a55432eaf54cb3dca5c91c5f25c84d6509b` contains `median_motion.py` and imports the archived R1768, R1764 and R1760 programs. Native workers independently pulled and compared all three rules at main `14a32cf99eae9676421cdb56ba92f847f57a54ad`. Inputs are the four original R1768 archives whose complete identities and SHA-256 values are checked by the pinned workflow. Python 3.12, NumPy 2.2.6, SciPy 1.15.3, one BLAS thread. Every output retains its true physical profile and both original and median trajectory coefficients.

|Word|Job|Original output archive|Bytes|ZIP SHA-256|
|---:|---:|---:|---:|---|
|0|149733281426|16486305741|13100|`fe5ba92315887ab92de0627c763fce02bd101620983d76e7fd92ebf3197ee438`|
|1|149733282034|16486190841|20373|`09c2c33ecb10d4ca607f884968025d8465ef6cd1ddec7190b05163b138f4efd1`|
|2|149733281766|16485885724|17453|`e5b477a23413fa8bc1c0bf48bec18d83eda68d878a49b7c6893f5f7de9600eb9`|
|3|149733281700|16486650144|27714|`8a6c29e300ea9ebe98172b84452a35a982f74249490396f30fb8609eb16ba044`|
