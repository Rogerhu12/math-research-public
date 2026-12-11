# R2098. Varying the positive time denominator during a common Gram fit

**Numerical evidence, unsuccessful tolerance test.** This records the finished positive-denominator continuation from the R2054 section 0 physical input. The following shared-input designs were independent of the subsequent fixed-input refinements in R2142. All three miss one ppm already on finite grids.

With $n$ cosine times, interpolate the correction as the degree $n-1$ polynomial through $d(t_j)z_j$ divided by
$$
 d(t)=\sum_{i=0}^l {l\choose i}t^i(1-t)^{l-i}b_i,\qquad b_0=1,\quad b_i=\exp(3\tanh p_i).
$$
An initial degree increase uses the Bernstein degree-elevation identity. Embed the previous physical coefficients using the projection and lift in seed. Fit at $2n-1$ cosine times, using the induced metric of the actual initial position. If $W_{aj}$ is a cardinal entry multiplied by $d(t_j)/d(t_a)$, its derivative in $p_i$ is exactly $W_{aj}$ times the difference of the two logarithmic derivatives at $t_j$ and $t_a$. Apply this to the position controls and accumulate the transpose against all physical residual gradients. A single end-to-end half-chord penalty has coefficient .52 and target .665. The curvature soft threshold is 2.978 and the initial radius threshold 1.6524. For the whitened Gram difference $r$ (off-diagonal scaled by $\sqrt2$) use $r\sqrt{1+|r|^2/s^2}$ with $s$ in the table. The diagonal-damped factorizations permit up to nine accepted position updates each, including residual corrections evaluated by the frozen adjoint.

|Section|$(D,M,K)$|Training grid|$n$|$l$|$10^6s$|Cycle limit|Saved updates at interruption|Final saved updates|
|---:|---|---|---:|---:|---:|---:|---:|---:|
|0|28,23,14|64,40,46|14|11|1.6|70|120|157|
|1|31,25,15|67,41,45|13|10|1.2|59|207|208|
|2|26,23,12|60,41,43|17|14|.9|64|126|172|

On $(161,79,360)$ compare the physical first fundamental forms to the initial one at uniform diagnostic times. In a second check form the three normalized Gram components multiplied by $d^2$. Their degree is at most $d_*=2(n-1)$, since the original baseline is affine in time and $l+1\le n-1$. Use a cosine transform and evaluate at $16d_*+1$ cosine times, dividing back to compute the relative operator norm. The component estimate uses the absolute coefficient second-derivative sum for numerator and squared weight at the nearest angular grid point, as implemented in check_time. It is a floating estimate on these material probes. The curvature values are also only samples. Errors in the table are in ppm.

|Section|Uniform times|Uniform spectral|Cosine spectral|Peak time|Component estimate|Curvature|Initial diameter|Half-chord change|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|105|1.8978396|1.8993315|0.9701326|2.3880190|2.9940291|3.3048209|0.66500000|
|1|97|1.8831860|1.8944513|0.6607197|1.8037432|2.9894461|3.3045110|0.66500000|
|2|129|3.6253091|3.6253091|1.0000000|3.7717962|2.9955017|3.3046662|0.66500000|

## Reproduction

[fit.py](../scripts/r2098/fit.py) and [resume.py](../scripts/r2098/resume.py) print the respective programs. Run as coupled.py with the same auxiliary files as R2054, WORD 0, PART waist, SECTION 0 to 2, three OpenBLAS threads. The public free-coupled-shoulder workflow uses Python 3.12, JAX 0.4.38, NumPy 2.2.6 and SciPy 1.15.3. The input is R2054 section 0 after 126 accepted updates, artifact 16535141936, SHA-256 4ac4db66cbcf077a236850768ad2ad0d6d8c67f3087a0ad846069d7062b7e2d3.

Run 48810050436 ended at a governing README change. The three continued states are identified by their archive hashes in resume.py. Run 48839831136 restored those controls, damping and histories after cycles 52, 58 and 47 and used the remainder of each original budget. No fresh restart is counted. Final output ZIPs by section, artifact and SHA-256 follow.

```
PolishEnd 0 16553278922 5e871e7fee2d08b8d9286aa726c9877f18b82b27d3169b7baceff9481e58c86c
PolishEnd 1 16553407775 9bc14f9886b6c5568db0d49ac33cf0b0b9956be5d453751afa15f1086cdb622b
PolishEnd 2 16557006779 0c37e1d2dd7e3a461730aa509f3f6251871a4df3db8c816cae8d60cc5a2384e7
```
