# R2198. Reproject nonlinear corrections on three physical predictors

**New initial metrics, discrete calibration.** Freeze the physical [R2186](R2186-fitting-common-initial-directions-by-their-normal-content.md) positions of sections 3, 4 or 5. Form a predictor exactly as in [R2190](R2190-redistributed-rim-knots-on-two-frozen-normal-designs.md). On top of it introduce one more initial correction in a new R2186 normal space and independent moving corrections with their own knot fraction $c$. All changes are position fields in physical coordinates. Use seven positive clocks $.015225383132953851,5/256,.51953125,1,.106,.3164,.644$ and $n-7$ interior cosine nodes in $[0,1]$. Include zero separately.

For a current step write $J$ for the derivative of the difference between the moving and initial Gram matrices, whitened in the predictor's initial metric. Write $Q$ for its homogeneous quadratic part. Let $D$ denote the damped weighted correction operator from R2186, including the negative sign for the residual. Store the moving band factors and initial Schur factor. For residual $r$ take $d_1=hDr$ and iterate
$$
 d_{j+1}=d_1 + DQ(d_j).
$$
This uses one common initial correction in every evaluation of $Q$. Use up to six terms before refactoring, with actual residual checks, damping and step selection as in the script. No smallness assumption on $DQ$ enters the acceptance test. All sections paid six factorizations. Evaluate the induced metric of the new initial map after the matrix repair on a separate grid (seven probes per new cell, offset .169, plus end lines). The table gives the largest relative operator error in parts per billion over all calibration times on that grid, and the largest absolute principal curvature.

|Section|Predictor|New moving space|New initial space|$c$|$n$|Peak|Time at peak|Curvature|
|---:|---:|---|---|---:|---:|---:|---:|---:|
|0|3|109,76,44|17,15,9|.67|17|.766971|.0793732|3.073293|
|1|4|131,88,48|21,19,11|.66|16|.957536|.106|3.083527|
|2|5|140,94,51|20,17,11|.68|16|19.299630|.7938926|3.034023|
|3|3|144,99,53|21,19,12|.73|18|.308245|1|3.029768|
|4|4|138,92,50|18,17,10|.61|22|.494744|.106|3.255327|
|5|5|152,106,54|22,21,12|.74|16|3.820147|.7938926|3.059388|

Every curvature maximum occurs at $t=1$. Even the smallest exceeds the 3.0234 sufficient ceiling in R2194. This fails that transfer test without excluding a different proof. In particular a well fitted position at a clock in the interior does not address the endpoint. The six new initial metrics make these separate experiments. No interpolation or refinement on a fixed new metric is claimed here.

[reproject.py](../scripts/r2198/reproject.py) prints the source for SECTION 0 through 5 in the R2162 environment. [Run 48896647446](https://github.com/Rogerhu12/math-research-public/actions/runs/48896647446) ZIPs and SHA-256.

```
Tighter 0 16581888926 6a1ec7b399a6b95ef9e19c90669a795589a2258e724e6d35eba189e6a408f151
Tighter 1 16580649232 9b45a60a33573e1bea1851680e45f2b7a1a59b3c90091474d30b167d2235019e
Tighter 2 16582415666 3f069815de2a93c6a5f8f0af8ff60643e88ca8dfd1a57be549c05b94af6eafcd
Tighter 3 16583336146 61f7374a9ba6919acc809435437380e16d04be95b2f2e78ac0f8d7a1591adf81
Tighter 4 16581043606 f9f5d84c3d93139fdf5f3a154c4d8aa87984023b1a057b8fb1366fdadb4e5774
Tighter 5 16583180177 0e1b901e6006ab65b46ec3c9c9ebe0993302c8a5a86648d2539a7aec28fc0333
```
