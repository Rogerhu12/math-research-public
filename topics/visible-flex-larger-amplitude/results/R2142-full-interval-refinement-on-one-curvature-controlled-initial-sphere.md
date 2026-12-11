# R2142. Full interval refinement on one curvature-controlled initial sphere

**Numerical evidence of full-interval refinement at one reference.** Freeze the actual physical first map from section 0 of [R2138](R2138-curvature-control-in-the-joint-initial-and-moving-positions.md). Its induced metric $g_*$ is the sole comparison at every resolution in this experiment. The independent measured peak relative operator errors on three full-time position reconstructions are .737379353, .005937812 and .002607810 ppm after five updates. The fine value is about $2.61\cdot10^{-9}$. Continuous-space bounds, the whole tube, and convergence to the original solver tolerance are separate requirements.

## Fixed movie and correction

Let $P_t$ be R2118. On the 17 times of R2138 section 0 let $\ell_i(t)$ denote the degree-16 cardinal polynomials for the cosine nodes. Write $Z_0=B_0z_0$ for the designed initial correction and $Z_i=Bz_i$ for the remaining sixteen, with the two original position spaces. Use
$$
 A_t=P_t+\sum_{i=0}^{16}\ell_i(t)Z_i,\qquad
 g_*=(P_0+Z_0)^*e .
$$
Only the correction to this predictor changes between resolutions. The large ambient motions, the time domain, all material labels, and the two design spaces are unchanged. The predictor alone has errors above 14 ppm on the first training grid at some intermediate times. In particular, small errors at the 17 original phases do not establish an all-time result.

Use the same constrained normal solve, pure second-order residual solve and marked waist row as in [R2130](R2130-whole-time-polynomial-refinement-at-the-unchanged-initial-metric.md), starting each time from $A_t$ and whitening by $g_*$. In the weight formula replace the additive denominator floor by $10^{-19}$. The triples $(p,h,\mu)$ are
$$
 (2,1,8\cdot10^{-10}),\ (2,1,2\cdot10^{-11}),\
 (2,1,1.6\cdot10^{-12}),\ (3,.65,10^{-12}),\ (4,.36,8\cdot10^{-13}).
$$
Store corrections at steps 1, 3 and 5. At time zero store zero identically in all cases. The corrected map is $A_t+B_jY_j(t)$ where $Y_j$ is the single cosine-node interpolant of the saved vectors at level $j$.

| Level | Shoulder degree | Angular order | Disk count | Training grid | Time degree |
|---:|---:|---:|---:|---|---:|
|1|36|33|18|94,68,71|32|
|2|47|45|25|114,81,83|64|
|3|59|57|32|133,94,98|96|

## Full-time computations and independent checks

For the ideal cosine interpolants the polynomial numerator argument in R2130 still uses degree $2(n+25)$ because $n\ge16$. The first spatial grid is $(157,103,111)$. The last spatial grid is $(227,151,163)$ at 83 uniform times plus the three computed peak times of the first test. The first two error columns are the oversampled value and the all-time estimate on the **first grid**. Curvature readings are sampled on that grid at the R2130 diagnostic nodes. The last column measures the largest second-derivative change from $A_t$, not from $P_t$.

| Level | Steps | Sample ppm | Time formula ppm | Independent peak time | Independent ppm | Curvature | Second change |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 0.583133995 | 0.589447970 | 0.2443006 | 0.584392577 | 3.010084 | 0.001251 |
| 1 | 3 | 0.583233357 | 0.589548408 | 0.2443006 | 0.584243729 | 3.010084 | 0.001253 |
| 1 | 5 | 0.738557663 | 0.757757285 | 0.4270169 | 0.737379353 | 3.010082 | 0.001266 |
| 2 | 1 | 0.009782159 | 0.009873180 | 0.0140107 | 0.009811963 | 3.010099 | 0.001233 |
| 2 | 3 | 0.009801883 | 0.009893127 | 0.0140954 | 0.009832628 | 3.010099 | 0.001233 |
| 2 | 5 | 0.005940007 | 0.005995139 | 0.0135076 | 0.005937812 | 3.010107 | 0.001235 |
| 3 | 1 | 0.004282877 | 0.004322931 | 0.0150319 | 0.004328507 | 3.010122 | 0.003303 |
| 3 | 3 | 0.004288998 | 0.004329122 | 0.0150963 | 0.004338074 | 3.010122 | 0.003278 |
| 3 | 5 | 0.002591017 | 0.002615271 | 0.0152254 | 0.002607810 | 3.010123 | 0.003291 |

The worst independent fine reading occurs near shoulder coordinate $1.3562973$, angle $.5139025$, at $t=.01522538$. The maxima at the actual training nodes for the five-step choices are .1904071, .0059725, .0025550 ppm. In the first level the off-node peak is several times larger. The analytic envelope is evaluated in floating point. The estimates do not include interval rounding, the spatial interpolation error, or the small deviations from ideal interpolation described below.

## Finite representative for subsequent rigorous tests

There is a distinction between ideal polynomial interpolation, the floating evaluations above and the finite function to be enclosed. For the latter use the saved binary64 values as exact dyadics, including the three arrays of spatial projection matrices. Use the exact real products of the projection matrices and the corresponding coefficient vectors. On each interval of interpolation use the saved times $t_i$ and the actual signed endpoint-halved weights $w_i=(-1)^i$ in the interior, $w_i=(-1)^i/2$ at both ends. Use the quotient
$$
 \frac{\sum_i w_i Z_i\prod_{j\ne i}(t-t_j)}
 {\sum_i w_i\prod_{j\ne i}(t-t_j)}
$$
and likewise for the finer corrections. This quotient interpolates the saved values at their distinct times. For the old and fine sums the two denominators must be checked nonzero. After multiplication by the R2118 time weight the common denominator has degree at most $25+16+96=137$ on each of the three original slabs. Hence the squared Gram numerator can require degree 274 in a rigorous check.

The spatial regularization is fixed once across levels. For each correction mode keep the disk polynomial and both its radial derivatives exactly. Add the unique degree-at-most-five polynomial on the shoulder that sets the three rim jets equal to the disk jets converted with the R2118 transition derivatives, and at the waist cancels the forbidden reflection jets, leaving the other waist jets unchanged. These six endpoint data specify the added polynomial uniquely since the homogeneous difference has two triple zeros. This operation is linear in each mode and commutes with time interpolation. Horizontal waist positions are left unchanged. Keep the R2118 base with its already enforced matching rules. This defines a spatial $C^2$ map whenever the two time denominators are nonzero, by polar parity and the same gluing as R2118. Since the new correction is identically zero at the first node, this prescription still uses exactly one initial physical map and its induced metric. The measured columns above use ordinary binary64 basis evaluation without the final exact Hermite correction. They do not certify this representative.

## Reproduction

Use R2130's environment, three OpenBLAS threads. The input is section 0 of R2138, ZIP 16564940522 with SHA-256 ab395f43f0c05a1210978cef80a6fe489c8d6cc6222e0410332debf0d23b5023, inner state 3481625ace55e283319d6ddd88aa5f737786778534b96a25651c35ea9533b9b1, and the unchanged physical R2118 input. [fit.py](../scripts/r2142/fit.py) and [audit.py](../scripts/r2142/audit.py) each print a complete program. Run as coupled.py, SECTION 0 through 6 for the fit (one, two and four interleaved time subsets by level), then 0 through 8 for the audit (level varying fastest in blocks for steps 5, 1 and 3). The latter verifies all input state hashes. Target run 48864039167 at d03b45ecf9051527f43461629e59f277ed639f5a and Audit run 48866342656 at c74e87f9b5b149a427f9612ccdfdf5bdd66fc638. The final five-step fine interpolant is the output state of Audit section 2, SHA-256 49345ebbbfde43787fb829a5b826d60bd598e0c3d6b17297b9d8c816c88a93a4. The following are uncommitted output ZIPs by run label, section, artifact and SHA-256.

```
Target 0 16563787693 40c410f7bb29fd0a511536ec12236c8bbf104a21ae923a666af838c29ea901c4
Target 1 16563003743 cb915cd0c70fa42e5a127461305409d8f8c95e0f0128971c0c3c9391e39d0dc2
Target 2 16565161998 0a8d70224c515de34ca9bc801a7baebd9febd07441475d3d6c2593d21f358fb2
Target 3 16563214444 04a1d3b85f03c547199ed520892a2bddd4a00fc39942046c6f3e5b76929969d4
Target 4 16563644206 b99540248fbeab9b3f7409ffb2b2e3f049f5347d38b4028527c06d4a23d608a5
Target 5 16562994676 7fd2313fce6036d2171b963d81addcaff025dd272ae3502e9b5b195b361a639a
Target 6 16563709349 712fdd2a1b0edb332dbbabc3dbc3aac281ecfc8926200708b803d996422418a6
Audit 0 16565313985 b073d0dc40b840995a73c579f625edeafabf5c080f94ee4cc43add838de6078c
Audit 1 16565279252 6e871f5fede7739c15fe95000f7642ae86ca522269ada92c3793587f04c4b113
Audit 2 16564689306 a47856ee74ce7b3d821fb64fd51acd26f9f6844bb4baee0ed6b137afd264fd9a
Audit 3 16564614129 cc9e660734d0381cd89c071235867187fd0a4db581065f8c873018bf266020dd
Audit 4 16563644694 b114cc8c63d220d53abbfd357f8bc85a6292d702ef5eeff450fc949113630e11
Audit 5 16565259334 5f59e4d1947d09c9005bb10fbb155530216fc84801d02f45d684104ac613e4d1
Audit 6 16564159259 7273ee0a315133b0f7df693141475a36069621703ee9de871113e32dc3270280
Audit 7 16564323553 ce3494229373daa5ba1f6e0a6289b1ccfd7edb4b9a2b64495d3440dd0bbfd091
Audit 8 16565244317 0f428e8a311f3120fb467e79aea2e437b2719fd58c0c3c9ecbdb57bd18835aa5
```
