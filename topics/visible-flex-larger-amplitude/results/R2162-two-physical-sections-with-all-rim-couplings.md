# R2162. Two physical sections with all rim couplings

**Numerical results on a fixed initial surface.** Use all eight radial block diagonals as proved in [R2158](R2158-rim-support-in-the-radial-normal-operator.md). The positions have the same frozen R2151 predictor and initial comparison metric as [R2154](R2154-a-radially-banded-physical-fit-on-the-same-initial-sphere.md), with the same physical knots, waist marker, steps, training and separate measurement conventions. Only the operators used to compute the steps change. All six normal matrices at every resolution also multiply a deterministic test vector, compared with directly applying the derivative followed by its transpose. The largest relative difference over those tests was below $5.82\cdot10^{-16}$. The structural reason for the full bandwidth is the support argument in R2158.

A denotes $t=.015225383132953851$ and B denotes $t=.51953125$. The four error columns show the relative spectral peaks in units of $10^{-12}$ on the held-out grid of each level. The last columns give the measured final curvature modulus and the final spectral maximum's radial parameter and longitude. All peaks in the A rows are on the shoulder (physical $x$), all in the B rows on the disk (normalized $y$).

|Time|$n_x,n_y,L$|Base|Step 1|Step 3|Step 6|Curvature|Radius parameter|Angle|
|---|---|---:|---:|---:|---:|---:|---:|---:|
|A|90,62,35|2612.105|2281.478|1335.629|903.434|3.00031802|1.3902107|0.5190691|
|A|140,96,51|2616.817|714.061|462.635|376.920|3.00045702|1.7376793|0.8203318|
|A|214,144,70|2615.140|734.479|472.246|363.101|3.00050690|1.4908827|0.1697819|
|A|276,180,88|2616.488|675.236|434.984|343.477|3.00053216|1.2992027|0.1141634|
|B|90,62,35|929.276|1069.851|741.346|547.412|2.85073392|0.8242481|0.7826255|
|B|140,96,51|933.260|873.317|604.879|432.396|2.85066337|0.8535401|0.7908333|
|B|214,144,70|935.616|765.231|536.003|387.375|2.85066939|0.8705681|0.7839687|
|B|276,180,88|933.681|762.342|530.696|384.073|2.85071570|0.8713153|0.7929563|

At step six the held-out maximum decreases at every spatial refinement in each time section. The last B reading decreases by less than one percent from the preceding level. The earlier concentration at the waist in the truncated solve is gone. The largest measured displacement from the predictor at either time is below $5.69\cdot10^{-7}$. These two sections do not establish continuous-time convergence. Even the better of their finest peaks exceeds the target scale of $10^{-11}$ by a factor greater than 34.

[full-band.py](../scripts/r2162/full-band.py) prints the complete program. Run as coupled.py with the R2154 environment, SECTION 0 through 7 in row order. [Run 48886032980](https://github.com/Rogerhu12/math-research-public/actions/runs/48886032980) produced these output ZIPs by section, artifact and SHA-256.

```
Seamband 0 16574586686 76973a0ec7c75b5d8396bdc0fe03e64dc44e4b0c5d9b1d184acce5d3aa62fe94
Seamband 1 16573797707 8d91c6f4178fdb55c260a74febe3d68af2db1d9e1203ddd8c5bef3776513faf7
Seamband 2 16573737921 95a1b914386d2edc2b44257bc362d1251afa988a192986bcac197e5c158ac673
Seamband 3 16573894563 e0372392e35e5f04271f006eb1411ea7e27fadcb377cde78c2a4ce67e463299e
Seamband 4 16575041088 ceadf9617d95e0a22bcc34707d05098043aea2904389af33d4fd0ffa128ed261
Seamband 5 16574573999 c28a97d8ab355a190e0d1c95cb14e876bfb19f2c570a6034b6f310c58627ec85
Seamband 6 16573038427 044a742d043c474d1565206a5de5177c4cc76f2775d74cc85e24b624f2e47693
Seamband 7 16574599346 38ef198667e94d0a5043568db1c68f1e26f7fee939944eea8d386615cd929b03
```
