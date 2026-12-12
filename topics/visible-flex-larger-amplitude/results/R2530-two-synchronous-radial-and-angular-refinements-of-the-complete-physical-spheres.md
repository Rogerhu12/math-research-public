# R2530. Two nested whole-sphere resolutions reduce all thirteen measured peaks on each of two fixed inputs

Hold each of two initial embeddings fixed through both resolutions, always using its own induced metric. Take R2246 section 3, R2354 section 1 and either **A** = R2434 section 2 or **B** = R2426 section 2. Evaluate the R2151 original and all three layers with all saved time nodes, by the R2482 cubic predictor rule. Add moving physical controls only. In particular the large predictor errors at intermediate times cannot be taken as evidence for the accuracy of the solved sections.

For each chart start from the moving radial knots of its third layer. Split by the following counts in order of priority (cell midpoint test).
 
Region|Lower|Higher
---|---:|---:
Outer 4 percent by radius|4|8
Remaining outer 11.5 percent|2|4
Shoulder $.87<x<1.91$ elsewhere|2|2
Other cells|1|2

The new spaces have cells and angular order $(259,176,69),(462,352,83)$ on A, $(244,142,69),(434,284,83)$ on B. Keep the new knots separate from the native Hermite grids during **every** call. In particular the earlier exploratory run 48941849814 with a knot-name collision is excluded. Use R2366's ten steps and five radial probes at .5, then seven at .184 with independent angular grids as in R2482. The entries are sampled relative spectral peaks in ppb. For B the last column is the higher-grid Frobenius RMS.

Time|A lower|A higher|B lower|B higher|B RMS
---:|---:|---:|---:|---:|---:
.015225383132953851|.08185|.02805|.01649|.010435|.004003
.31640625|.06592|.01419|.09884|.043189|.003062
.51953125|.1812|.09761|.09890|.028769|.002713
.622|.09135|.03656|.08153|.079494|.004347
.697|.1697|.06991|.08647|.051038|.004678
.703125|.09395|.05103|.09455|.039468|.005258
.735|.08666|.06055|.1170|.032563|.004164
.776|.1243|.05034|.2347|.028233|.004881
.856|.09630|.07286|.1384|.030884|.003484
.916|.1038|.08402|.2036|.032983|.006517
.951|.1072|.08389|.2356|.034055|.003458
.972|.1374|.1117|.08738|.034583|.012150
1|.1182|.06517|.2568|.035740|.009914

The peak drops in all 13 rows on both references. On B the higher-grid worst value moves to the waist at $x=q=0$ for .622. At .776, .856, .916, .951, .972 and 1 the largest values on this grid are instead on the disk at normalized radii near .74901 or .75769. The old extreme rim contact is no longer dominant. At .735 the physical predictor started at 1.910851 ppm. At .972 even the final RMS exceeds .01 ppb. The measured principal-curvature norm in B higher stays below 3.01971. R2506 separately addresses embedding of the predictors. No uniform time, reach or final convergence claim follows here.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/4d75bb51e222bd17da5daa9794fbdacd0087a2d3/.github/workflows/larger-6b811939-free-coupled-shoulder.yml) · [Public run 48943802191](https://github.com/Rogerhu12/math-research-public/actions/runs/48943802191). Groups of three parts in column order, with the program's three time lists. The columns give part, position NPZ SHA-256, artifact and ZIP SHA-256.

~~~text
0 9e0b45b494934a70732d2c8c6cbb0cf7e4494d1ed43f1460f37c973536dac65f 16604528470 b3576e22e4423f559ae148ca8668993174b7d644f060c7d636347ec0286654da
1 f37520d6d560ca4bd83af7498ca3b2f5c25c3b6a534eb458b90e710f47ed0cc3 16604354543 fe7b91889844010f50d21e84a12f2dddfea0d9afc27892df0622eab382ad4567
2 5b5482a463d1fb16d1480c0f11f847e0b9d8a12a50fb71538999e2207532554d 16604800058 66dbb51bbb26dd05af400b3d1610bb6e301f7ff49d9920a41dd633074d80c088
3 4f8df336344910be77c42e072b8a90c33920813fcba52df5685ac23e0809b628 16605936161 070d059fd8e76ac2f8c8df89e44ce133a751481d279792473d4c3f0ba94613f4
4 2ab543abf44b9f36495b5c3595ab3cd1ad01a5510728a7ad43ba48c0313f7823 16604598714 c4eb0395e8ad9ddd986a440bcd39710e6637e23a01cd0c6d2d541ac8a9861a74
5 60f87b27ecce8abf0aa0f7af17a6cee76f224dbbde4db1dfe369a05e2790de73 16605018554 b1c091d9bcf779789bdbaa58f9f23bd22e5852b9172e514ad4ef8fee25f59224
6 07e3da5a1f6a82f12ab4262984f83cbb0e3a73df413b0f9bea892ee90d80322f 16604633254 a1b9c58fc65fea8d0a0ca45fd61bfe8695b99486981659a7315b2c654c4a34c6
7 fbd29caea89a2a95b787a2ea3c1b17d87dd51e972aa910e508ba5c61fe9e1f48 16603499034 cf8ef3bc8751ca8252453e1308d4e4ce8fc00e4e0e62a64d13f53b8663707c61
8 e3922aae906d60ac576681ec4f15ed87043f2d4a93df778ec1f3e7abfd41ee58 16604606300 9bb412bdc793ed5d4118f99153b7b9385871269920c70ff28eb4f1778544801e
9 afb00d7b79a1775b988ad82582f1d114272100bf6fe587c616eeb130a9c78c6b 16604669077 cc6fd63b4ed6b021b66da622df0a4c341d067f23705e2d3a7605cbc857f4237c
10 e84c3e30296c67cbae0f942382dc24da4d80d4215f4ced91d5766661bd66c7df 16605490831 20f0bba69a724acbe88c73c766fd68259e0bb2745b82535b41b9f24141b928c5
11 661e3c77a4e71d3f339a7abc0cae2275f75a71cd54c6c7f6209a746f95b4c436 16605196770 cd50f82ad341f3b03ce32d79e1ef65f747ad30ccf03416486c275dfe38579855
~~~
