# Physical boundary and interior fits on the selected endpoint metrics

The run used one original archived physical field for each mother. The training variables include the first sine waist clock, higher cosine clocks, the polar Dirichlet trace and a two-ended projected annular shape control. Three phases and both meridional developments were taken for every word. Errors below are independent spatial diagnostics in dimensionless relative Gram units, with the mixed entry divided by the geometric mean of the diagonal reference entries. The last two columns record maximum absolute true curvatures on the two sampled developments.

|Word|Phase|Waist max Gram|Polar max Gram|Position gap|Normal gap|Waist C|Polar C|
|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0.1|0.0085266830|0.0060467541|0.0034950250|0.0056079055|3.0206615|2.5520265|
|0|0.27|0.012770454|0.0096655615|0.0037844957|0.0076004903|3.0199012|2.4957152|
|0|0.5|0.016736167|0.0081986491|0.0047834860|0.0057999065|3.0740453|2.4540361|
|1|0.1|0.0086990356|0.0060403250|0.0034799447|0.0055474092|3.0198904|2.5521370|
|1|0.27|0.013034793|0.0095305950|0.0038233703|0.0076612543|3.0439498|2.4878188|
|1|0.5|0.017519898|0.0090114263|0.0056084281|0.0072009891|3.1454655|2.4729492|
|2|0.1|0.034992065|0.011956206|0.0037970540|0.015665871|3.0835076|2.6189089|
|2|0.27|0.015204417|0.0081004811|0.0026774268|0.010028601|3.0675009|2.5179502|
|2|0.5|0.0039764358|0.0025298477|0.0012835903|0.0027753072|2.4181624|2.3286603|
|3|0.1|0.039373669|0.012617331|0.0037533010|0.014634514|3.0841325|2.7479727|
|3|0.27|0.014823495|0.0064827927|0.0026157892|0.0087401292|3.0687052|2.5110812|
|3|0.5|0.0071538416|0.0047391078|0.0023072492|0.0050970929|3.0064134|2.3349398|

The largest left full-shape seam by phase is independent of the projected right constraints. A nonzero seam or normal gap prevents interpreting the stitched output as one closed embedding. The known actual endpoint restoration is documented in R1752. The reported approximations are finite spatial checks. The finest word uses a different physical waist collar width and scale from the coarse word.

## Reproduction

Original run `48705331604`, triggering commit `bfe061ccef5359fa962eca718553af86f032794f`, workflow Git blob `058af38251cb2d87d806e0d97820e97a3086c9bf`. Each job compared the three repository rules on its ordinary partial pull against the stored read. The native stdout recorded the same actual main head `af1f44220265494583606e7e439db9a05fd43c70`. Python 3.12, NumPy 2.2.6 and SciPy 1.15.3 used one BLAS thread. The source under `scripts/r1756` is the original literal package `9def46456720d0239c3845f5b75c89d1a6f7f07d`. The seven parent packages are unchanged in R1680, R1720, R1724, R1732, R1744, R1748 and R1752. The complete workflow fixes all paths, immutable source identities and original input ZIP SHA-256 values.

The original R1732 physical mother 2 field was archive 16480317491, SHA-256 `968cbc136ef36ea38b26ca06502aa875437790620acaa1ed29c7c2c128614d3b`. The original mother 3 field was archive 16480128118, SHA-256 `2db59e8bc591ee38c7fc51bf75d71563c59842788f176ad6480af37acf3d38b6`. Both were consumed directly by the native job without recalculating their search. Each result ZIP contains the scalar JSON and `free-material-edge-fields.npz`, including the twelve actual retained edge/interior controls and developed frames distributed over the four archives.

|Word|Job|Original output archive|Bytes|ZIP SHA-256|
|---:|---:|---:|---:|---|
|0|149714930447|16484070618|1358134|`3189f58690e0d1181a94158c9dab3513aa03b5d94bdf3c7d241bd8cd1890d967`|
|1|149714930575|16483048379|1340817|`22270814a8de3b9063fed154e3b5f69ce3ede8559724749a23157fb5407d2a49`|
|2|149714930514|16484121397|3050692|`f3b0625eb8a82a08239e523ccbf58859e92de911b11ef58a402e58ec8d4f4409`|
|3|149714930076|16484186538|3044675|`dd151ccedc11c37db01426e2479bc0841bd87d10170532765a987aec0312bf79`|
