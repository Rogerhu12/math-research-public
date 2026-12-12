# R2294. Two interacting finite waves on ten real shoulder patches

**Numerical experiment on the frozen R2151 sphere.** Two finite interacting waves lower the actual spectral error at the center of every selected material patch. Three centers go below $.01$ ppb. Across the patch the error can increase substantially, even with a small observed absolute principal curvature. The best center error among the full-amplitude tests is $.000496$ ppb at $t=.703125$, patch 1. Its largest observed patch error increases from $.438988$ to $.836535$ ppb.

Use the inverse of the two physically unit null columns at a candidate shoulder point for the constant phase matrix $L$. Choose the powers by R2287 in the fixed reference metric, undoing the trace normalizations. The first site maximizes the ideal spectral decrease over the permitted sample. The second multiplies this score by the square root of the ratio of the smaller to the larger power. The search requires each absolute normal principal curvature in $(.08,2.75)$ with opposite signs, and distance to a native radial cell edge above $.002$.

In the patch use the explicit R2238 coupled cell, freezing the mixed coefficient $b$ at the center. Let $a,d$ be the square roots of the powers. In normalized rectangular coordinates $r,s$ set $w=((1-r^2)(1-s^2))^4$. The phases are $L(p-p_*)/h$, and the cell amplitudes are $w(a,d)/h$. The correction is $h^2 W n+h^3(Z_1 P^1+Z_2 P^2)$ with the unit normal and the two dual vectors reconstructed by degree-ten tensor Chebyshev interpolation. This gives a concrete position with a zero two-jet on the patch boundary. Use nine scalar Newton steps for the common phase offset and differentiate that same finite expression twice in the material coordinates, including derivatives of the taper and frame. The maximum absolute sampled frame discrepancy was below $2.6\cdot10^{-15}$.

The actual target throughout the table is the unchanged initial Gram. The remainder measures the new Gram minus the incoming Gram and the ideal addition $w^2 L^T\operatorname{diag}(a^2,d^2)L$. Use the initial Gram to measure all six errors in ppb. The last column is the largest absolute principal curvature from the same position. The independent $159\times175$ audit includes the center. Use $h=\max(10^{-5},\sqrt2(a+d)/(.85|b|))$.

|Time|Site|$10^6 h$|Center in|Center out|Center remainder|Patch in|Patch out|Patch remainder|Curvature|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|5/256|0|110.5592|2.341476|0.027333|0.002279|2.343175|5.405449|5.340124|1.42000|
|5/256|1|129.1748|1.301614|0.044260|0.002296|1.622112|4.410776|3.510211|1.92012|
|.015225383132953851|0|113.5044|2.495977|0.075516|0.002431|2.497743|3.208741|3.113854|1.36586|
|.015225383132953851|1|125.1635|1.290936|0.022926|0.002082|1.651032|4.112890|3.186160|1.92449|
|.31640625|0|83.6251|0.676427|0.004684|0.000810|0.677851|2.545243|2.303305|1.42950|
|.31640625|1|83.5394|0.719015|0.175826|0.001880|0.745630|1.909947|1.707631|1.61865|
|.703125|0|51.4604|0.559563|0.032351|0.000154|0.565217|0.626555|0.546412|1.36914|
|.703125|1|104.0829|0.384703|0.000496|0.000211|0.438988|0.836535|0.646000|0.91595|
|1|0|59.6410|0.814888|0.384176|0.000262|0.826658|0.826658|0.376990|1.78666|
|1|1|109.9922|0.420521|0.005572|0.001622|0.421347|2.426945|2.297114|0.94376|

The full run also tests twice and four times this wavelength parameter, and five smaller power fractions with the corresponding square-root scaling down to the same floor. A large patch remainder includes errors from the varying second form as well as cutoff derivatives. The calculation does not isolate these two contributions. The samples resolve neither all fast angles nor the continuous movie.

[physical-pair.py](../scripts/r2294/physical-pair.py) prints the SECTION 0–4 calculation in the R2162 environment with JAX 0.4.38 on CPU in binary64. [Run 48914039895](https://github.com/Rogerhu12/math-research-public/actions/runs/48914039895), ZIP identifiers and SHA-256 in time order:

~~~text
TwoWave 0 16591744214 6c727f7047e6307046a9db4b72aeacf99feacc0c5451ee591df688734fa2a64e
TwoWave 1 16591993751 fc9afc9873636ff9fa6c3a5e198356f249336c7630ec5aa427fd283dee733935
TwoWave 2 16592782845 b5205fbdc7bf0ec9715d20ea204f1c4a1fe3e9c99ed631e5061db43143525231
TwoWave 3 16593042243 84b901f18e3aa88ff92232b86dcf0fd63d0eeadee49af34d20266220fe4ccc23
TwoWave 4 16591664006 a66d67690fe14df06c100327f77c71333c72ea1d2b698e5680c0fd65da68d8d0
~~~
