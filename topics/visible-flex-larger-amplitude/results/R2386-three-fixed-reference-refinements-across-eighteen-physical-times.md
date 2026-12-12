# R2386. Three fixed-reference refinements across eighteen physical times

Keep **one** initial material embedding throughout the first three columns. Use the R2354 second row (zero-based section 1, R2246-3 plus the second shared field) and use its own first fundamental form. The control column at the right uses the R2354 first row, **another metric**. The zero-time adjustment from R2151 in the former already measures over 80 microunits, just outside the R2194 transfer screen.

The following are independently sampled physical relative spectral errors in ppb, including the entire shoulder, two chart endpoints and mirrors. Compare the same eighteen positive times at all three resolutions. The maximum falls from 1.961798 at .951 to .575235 at .622 and then .257695 at .856. This movement matters. The formerly bad .703125 is far below the remaining .776, .856 and .916 errors. At .856 even the RMS residual is .160188 ppb in column three. Increasing resolution only in a tiny neighborhood of the old maximum misses this broad residual.

|Time|1 coarse|1 medium|1 fine|0 fine|
|---:|---:|---:|---:|---:|
|0.015225383132953851|0.090405|0.035551|0.021450|0.044867|
|0.11|0.221860|0.038895|0.025497|0.073395|
|0.31640625|0.913656|0.072889|0.030549|0.039058|
|0.51953125|0.127939|0.106960|0.040571|0.049151|
|0.573|0.403045|0.297980|0.068348|0.065043|
|0.622|0.576005|0.575235|0.061644|0.070569|
|0.697|0.187227|0.154036|0.067581|0.076661|
|0.703125|0.190710|0.155775|0.066846|0.076069|
|0.735|0.364569|0.165715|0.108218|0.060275|
|0.776|0.476396|0.236426|0.214040|0.130919|
|0.814|0.230700|0.231791|0.067990|0.072510|
|0.856|0.750869|0.270632|0.257695|0.172054|
|0.8809|0.362029|0.206273|0.120539|0.131957|
|0.916|1.031026|0.238762|0.228694|0.123132|
|0.951|1.961798|0.349287|0.081097|0.080332|
|0.989|0.296200|0.227783|0.084644|0.083940|
|0.995|0.300944|0.258420|0.085442|0.084653|
|1|0.301021|0.286196|0.085838|0.085141|

The radial cell counts in the two coordinate patches, angular order and radial knot parameter are $(165,114,54,.605)$, $(211,147,66,.713)$, $(252,189,79,.831)$. For **each** of the two prior layers, use a cubic spline in time with the initial displacement at zero, and positive-time fields in saved array order with zero-based indices even, then all except residue three modulo four, then all. Always include the last index. Only the predictors use these subsamples. Evaluate the true original baseline at the requested time. Then run the ten nonlinear R2366 steps at that time, from zero extra correction. Train at five radial probes per cell with shift .5 and $3L+5$ interior angular probes. Re-evaluate the entire physical map against the initial embedding at seven with shift .232 and $4L+9$ angles, including endpoints in both grids. The largest measured absolute principal curvature in the positive tests is below 3.0141. The same construction defines a solve at other times. There is no bound here on unsampled times, and these numbers do not reach .01 ppb or establish uniform convergence.

The [complete source at the run commit](https://github.com/Rogerhu12/math-research-public/blob/a72d4af3a87ab5ba673f7ed65744ec07a63b47b1/.github/workflows/larger-6b811939-free-coupled-shoulder.yml) includes parameters and input identities, with R2246 and R2354 for regeneration. Use SECTION 0 through 11 in the recorded environment. Each consecutive triple covers successive groups of six times. The last triple is the control. [Run](https://github.com/Rogerhu12/math-research-public/actions/runs/48928357260), section, artifact ID and ZIP SHA-256 follow.

~~~text
Stack 0 16598342950 87ad53fb44e6c4bebe6742cf1c4414935e1daf53325f4b3a4b7b2fd35be0832c
Stack 1 16597638346 41fad24a8c90323b7408957c75f27b00b749e361c7bb3978b3d06acaa72bb227
Stack 2 16599205557 70fde8a3e397e040947c4ab3845088278fd4060b87909ca8afe85edc73375852
Stack 3 16597989826 aba678827743f6e71a875c267756d45117f394c3a1f7c75eeb937099458eafef
Stack 4 16599705217 c7680a71c569e89188f8d7c8483e40c2ffc642cda7f501c56202a1edefb73602
Stack 5 16598088949 3581556e9679245d8d9d8503557d970cff326c23ca61363e29906855424c6868
Stack 6 16599790198 1e780437eb62039d907ea6edf42ba8e5fec71539238e14c76dc741dee7598859
Stack 7 16598574258 6a4a844232d5d2acd4fb82a0ff4a570fc565cc4aabec4064a74de3170e88b6ea
Stack 8 16598672418 45deedb29b2106ed8cd8d00962bf49f9f21996b08cca765d212d5ca9882cc48b
Stack 9 16599820628 ec65b01cd4fc777ab3de551504075fef1a23ac7b6ceff5ce02f05049db8cbcaf
Stack 10 16598957833 43efa310fb9fb41d338606cabcb9a43b23dc380d9be63e7a6fe3c105807a057c
Stack 11 16599140869 b8ecfd7b714a4448c7b97c135c2720f03aaddea4088b7936278234ed9958732e
~~~
