# R2497. A certified common amplitude for the thirty material position fields

The three families of ten saved Cartesian spline increments admit a common all-time perturbation of the interpolated twelve-direction baseline. Interpolate each family's ten fields on its own stored time nodes, with the zero field inserted at the initial time. At each time take any convex combination of the three interpolated increments and zero. With the common amplitude at most **0.005983402174619785**, the relative Gram error stays below one part per million on both shoulders and both caps, including their seams and the poles. This is an admissible amplitude for adding previously measured directions. A smaller actual Gram error requires choosing a direction and measuring the resulting positions.

| Chart | Native radial/slab/angular cells | Cells passing at unit amplitude | Unit-amplitude upper bound (ppm) | Smallest amplitude allowance |
|---|---:|---:|---:|---:|
| Shoulder | 12,672 | 4,910 | 5.765844 | 0.010269201999588475 |
| Polar disk | 8,064 | 5,007 | 13.487245 | 0.005983402174619786 |

For each native cell the six signed jet files enclose the two physical first derivatives of every new field. The Gram price includes the linear term, the quadratic term, and the cross term with the existing Cartesian correction. If the common amplitude is between zero and one, the quadratic term is bounded by the same amplitude times its unit upper bound. For sums of increments, the positive quadratic form in any fixed tangent direction satisfies the convexity inequality. The spectral norm also bounds its negative contribution through the triangle inequality. The baseline and incremental majorants are piecewise affine in time on the union of both sets of time nodes. At each such node and each of four time quarters the code saves the minimum of `(1-prior-0.000001)/inc` over levels. The global minimum lies on disk radial cell 170, slab 1, angular cell 5. Rounding that value toward zero gives the stated amplitude. The largest unit price, on disk cell (114,1,3), occurs elsewhere.

An independent bound using only the saved maxima of base and full unit price in each time quarter gives 0.992370 ppm at half the certified amplitude. The value at zero is 0.986073 ppm. The common-node enclosure retains the time correlation lost on taking those two maxima independently.

Public run [48909393287](https://github.com/Rogerhu12/math-research-public/actions/runs/48909393287), commit `0d6391e7b171a9d98a2f8e7fc09d17ab618859af`, built six signed jet bundles and 24 native-cell bundles. Public reduction [48943309980](https://github.com/Rogerhu12/math-research-public/actions/runs/48943309980), job `150533171476`, commit `b5d29c7491acceb5d66390c71c585618e47de497`, rejects duplicate or missing cells and verifies all 20,736 allowances against the reported amplitude. Its verified archive `16604931570` has SHA-256 `67fc439d92462fc97b70f7724a72d994d4a61dfbc726147ba1f31e62137db63e`. It contains `fresh-accepted.json`, SHA-256 `1cff660eb40d70d6a2aba0fa246f7ffd34df28075ffd7ccc876a175ce1613e5c`, with each of the 24 input JSON digests. The six signed-jet archive digests, in (level,chart) order, are

* `fresh-signed-0-0` `71741c4ab30a0f067b1dfd6a4143bbff7d5e0e71c88e468dc3e40df42a17696e`
* `fresh-signed-0-1` `402b098a1729700b201fa7816e2df2b5dbe9b400d52445412e311fed1098512b`
* `fresh-signed-1-0` `87bcdd2f2b51843b2bc72b1edd3f08f189d4f5eb54df543825c1e65fe3188a2f`
* `fresh-signed-1-1` `ea8624f80a083cea7f4183e528f14038c68856aa7faa7e95936a1634d35168a9`
* `fresh-signed-2-0` `d7b0b4b5150ab00208c7601629191cfcd31a4f6b53fdfb04f1ffa13b4ca77363`
* `fresh-signed-2-1` `9f0c2dbfbecc79122e985b9ac1018f4d03db35174a8d6a348a268cd51dddcde6`
