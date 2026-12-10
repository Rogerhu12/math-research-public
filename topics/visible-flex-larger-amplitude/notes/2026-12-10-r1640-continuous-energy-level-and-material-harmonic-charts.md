# Integral validation and physical charts on the corrected quarter family

Use Python 3.12, NumPy 2.2.6 with OPENBLAS_NUM_THREADS=2 and OMP_NUM_THREADS=4. Directed calculations use python-flint 0.8.0 at 128 bits. The finite chart runs also use SciPy 1.15.3. Restore the modules using [restore_original_modules.py](../scripts/r1640/restore_original_modules.py) with a new destination directory. This recreates all original programs and verifies their hashes.

## Continuous speed selection

Provide the original R1632 word 2 trial.json in original.zip as in [the energy proof](2026-12-10-r1632-whole-surface-energy-bounds-from-closed-forms.md). For the two meridian corrections use indices 0 and 2, divided by $2^{26}$ in precisely the original frequency order. The two polynomials are fixed throughout this test. Their coefficients interpolate linearly in $h$. Quarter symmetry allows integration over one material quarter times four.

Run speed.py with TRUE_MODULUS from 0 through 48 inclusive. For the initial anchor 48 use $Q=2688,N=2280$ at zero speed correction, with the R1628 initial bracket. The other words cover the 48 closed time intervals of equal length. Each such interval lies inside a single linear segment of the tight center estimates in [R1628](2026-12-10-r1628-physical-areas-and-directed-variation.md). Enclose the closure root by the hull of the two center values enlarged by $1/400$. The full time cell enters the geometry and the trial gradients as an interval. All trigonometric inputs in the physical motion use the original binary constants. Both wall slopes and intercepts in the theorem are decimal rationals.

Use the whole quarter divided into $Q$ equal angular intervals. On the five normalized segments of each half use counts $3,N/12,N,N/12,3$ as in R1632, with the same prefix and suffix primitive enclosures, the same gradient pullback, and the same second-half velocity reversal. The three computed columns are the energy of the meridian test on the left, the upper estimate of the bare angular energy on the right by convexity, and the upper estimate on the weighted inverse integral. The positive denominator and strict derivative tests are enforced in every cell. Start with $(Q,N)=(640,480)$. If a time cell is unresolved, subdivide it in half and increase to $(1088,864)$ and then $(1536,1248)$ at the last allowed subdivision. Both endpoints of every accepted time interval are included.

Every interval passed at the first order. The initial anchor energy is below $3.683717$, the three interval upper bounds are $3.454974$, $.258665$, $.220494$ and the lower bound on $p$ is $.85999$. In particular the margins used in the proof have strict room. These are rigorous enclosures of integrals, not samples of the minimizer. Run combine.py with access via gh to the 49 original artifacts or supply the corresponding local archives in selector order. Check exact coverage at all 192 subinterval indices, including both ends of each subinterval, and the separate initial anchor.

## Actual material radii

Run points.py with TWO_MARKS=0 and 1. Enclose the initial and final closure roots by a sign check within $\pm1/50000$ of the corresponding tight centers. Both brackets are contained in the previously certified uniqueness intervals. Use 6144 unitary midpoint steps per quarter with the position and quaternion losses of R1607, namely $180/N^2$ and $10L^3/N^2$, augmented by $L^2/(2\cdot50000)$ and $L/(2\cdot50000)$ for the root errors. For quarter action $J$, the centering vector is $(3I+2J+J^2)P(L)/4$ and the transverse projection is $(I-J^2)/2$.

The longitudinal positions are $q=iL/192$, $0\le i<192$. On each half use the same normalized segments with counts $3,96,1152,96,3$. A label uses the first $j$ whole panels in this ordered list for its partial primitive. The label on the other half uses the difference from the complete half integral. Check indices $j$ divisible by 24 and the final index. Take the smallest certified upper radius at the initial time and the largest certified lower radius with a positive radial dot product at the terminal time. Only two individual labels are needed. No sample-extremum inference is used.

The selected initial label is $(i,\text{half},j)=(153,1,720)$ with certified radius below $.318492$. The selected final label is $(62,0,1224)$ with certified radius above $1.726075$ and positive radial dot product.

## Actual harmonic charts at the selected speeds

Run chart.py with HARMONIC_CENTER from 0 through 3. Use $(Q,M,n,f)=(80,120,17,28),(120,192,13,32),(180,288,9,36),(240,384,5,40)$ for the longitudinal and meridian counts, number of uniform time samples and frame substeps. The initial discrete angular energy is fixed within each word. At a moving time, solve for a periodic scalar correction to the angular differential by Fourier differentiation and preconditioned conjugate gradients on the discrete first-form energy. Exclude the two Nyquist lines. Use constant diagonal average coefficients in the preconditioner and warm starts within the speed iteration. Update the speed by Newton with the envelope derivative, requiring an absolute energy residual below $3\cdot10^{-13}$. Recompute the meridian energy and both label maps. The two energies should have product one in the continuum.

For the physical check, solve for the images of all initial labels in the new harmonic coordinates by Newton iteration and periodic degree-five interpolation. This screen uses the zero-mean potential convention with no further translation. It tests the natural marking independently of the deliberate endpoint translation in the proof. Pull the actual first form back by the chart Jacobians and compare it with the initial form by Cholesky normalization. Report the maximal spectral error, the extreme area ratios and the excess of the largest directional squared stretch over the smallest expressed as a ratio minus one. Only the last statistic should vanish merely by matching the conformal class.

The position includes the centerline displacement and the total area scale. The additional second derivative in the longitudinal variable is $u\kappa H$ before scaling. The tube screen uses both the maximum absolute principal curvature and the two directed normal-chord ratios for all sampled pairs at distance below $.70$, with strides $\max(1,\lfloor M/80\rfloor)$ and $\max(1,\lfloor Q/96\rfloor)$. It cannot bound the continuum reach. The initial diameter statistic uses the convex hull of the grid subsampled by two in both directions. The proof uses R1617's bound instead.

The last column gives the change in the pair of cylindrical radius and absolute height at label indices $3M/8,Q/5$. This is a sample statistic. The two labels used in the rigorous comparison are chosen independently. The fine terminal area factors run from about $.599$ to $1.773$. The pointwise scalar therefore needs a separate correction even when the discrete harmonic products have nearly reached one.

|word|h|speed correction|scale|minimum factor|maximum factor|anisotropy|Gram|sampled tube|orbit|
|---|---|---|---|---|---|---|---|---|---|
|0|0|0|1|1|1|3.330669e-15|7.160939e-14|0.3041655|6.661338e-16|
|0|0.0625|0.006764426|1.002002|0.9672318|1.040525|0.0001039146|0.0405269|0.3082698|0.05472533|
|0|0.125|0.01345503|1.003864|0.9352966|1.082311|0.0001989789|0.08232025|0.3114474|0.1072378|
|0|0.1875|0.02007354|1.005585|0.9043234|1.125218|0.0002143339|0.125238|0.313256|0.1575621|
|0|0.25|0.02661286|1.007167|0.8744341|1.169056|0.0002146364|0.1690865|0.3147951|0.2056921|
|0|0.3125|0.0330617|1.008614|0.8457297|1.213726|0.0002138835|0.21373|0.3160498|0.2516192|
|0|0.375|0.03940814|1.009929|0.8182852|1.259818|0.0002126842|0.2598218|0.3169116|0.2953503|
|0|0.4375|0.04564251|1.011117|0.7921469|1.306789|0.0002110393|0.3067926|0.3178293|0.3369188|
|0|0.5|0.05175962|1.012185|0.7673317|1.354598|0.0002092375|0.3546016|0.3188012|0.3763884|
|0|0.5625|0.05776027|1.013137|0.7438287|1.403375|0.0002078175|0.4033777|0.3197878|0.4138546|
|0|0.625|0.06365215|1.01398|0.7216004|1.452945|0.0002070083|0.4529474|0.3203222|0.4494416|
|0|0.6875|0.06944999|1.01472|0.700452|1.503339|0.0002063863|0.5033409|0.3209374|0.4832979|
|0|0.75|0.07517523|1.01536|0.6793948|1.554637|0.0002039018|0.5546389|0.3209848|0.5155908|
|0|0.8125|0.08085511|1.015904|0.658357|1.606975|0.0002038998|0.6069771|0.3202486|0.546499|
|0|0.875|0.08652146|1.016355|0.6379577|1.660546|0.0002015859|0.660549|0.3193876|0.576207|
|0|0.9375|0.0922092|1.016712|0.6181074|1.715603|0.0002019698|0.7156064|0.3184058|0.6048974|
|0|1|0.0979549|1.016977|0.5987163|1.772453|0.0001988422|0.772458|0.3168232|0.6327461|
|1|0|0|1|1|1|3.552714e-15|1.154632e-14|0.303649|9.930137e-16|
|1|0.08333333|0.009004793|1.002638|0.9564363|1.054646|0.00003110548|0.05464743|0.3093942|0.07247709|
|1|0.1666667|0.01788013|1.005026|0.9145241|1.111605|0.00003313562|0.1116092|0.3127008|0.1410383|
|1|0.25|0.02661932|1.007167|0.8745802|1.170567|0.00003314583|0.1705709|0.3146844|0.2057034|
|1|0.3333333|0.03519745|1.009067|0.8368195|1.231108|0.0000329299|0.2311102|0.3163123|0.266454|
|1|0.4166667|0.04358736|1.010735|0.8011495|1.292899|0.00003283447|0.2928994|0.3174918|0.3233178|
|1|0.5|0.05177134|1.012184|0.7673362|1.35548|0.00003266876|0.355481|0.3187648|0.3764099|
|1|0.5833333|0.05974897|1.013429|0.7356424|1.419916|0.00003248553|0.4199186|0.3196638|0.4259434|
|1|0.6666667|0.06754128|1.014484|0.7059638|1.48641|0.00003278006|0.4864127|0.3206723|0.4722224|
|1|0.75|0.07519119|1.015359|0.6781339|1.554403|0.00003296377|0.5544047|0.3207376|0.5156211|
|1|0.8333333|0.08276093|1.016064|0.6514788|1.624552|0.00003277593|0.6245537|0.320001|0.5565588|
|1|0.9166667|0.09032705|1.016603|0.6247149|1.697101|0.00003265524|0.6971016|0.3187721|0.5954712|
|1|1|0.09797441|1.016976|0.5987528|1.772716|0.0000324734|0.772717|0.3167552|0.6327835|
|2|0|0|1|1|1|3.774758e-15|6.883383e-15|0.3029577|4.965068e-16|
|2|0.125|0.01345811|1.003864|0.9352608|1.082819|0.000004278854|0.08281979|0.3114047|0.1072436|
|2|0.25|0.02661875|1.007167|0.8745345|1.170656|0.000004202842|0.1706564|0.314681|0.2057033|
|2|0.375|0.03941657|1.009929|0.8183665|1.262473|0.000004128022|0.2624736|0.3169007|0.2953665|
|2|0.5|0.05177034|1.012184|0.7671702|1.357101|0.000004068325|0.357102|0.31863|0.3764093|
|2|0.625|0.06366494|1.01398|0.7208924|1.453628|0.000004035657|0.4536284|0.3201502|0.4494669|
|2|0.75|0.07518989|1.01536|0.6776767|1.554568|0.000004003896|0.554569|0.3207375|0.5156202|
|2|0.875|0.08653785|1.016354|0.6378491|1.660495|0.000003980665|0.6604954|0.3193837|0.57624|
|2|1|0.0979729|1.016977|0.5987514|1.77272|0.000003969316|0.772721|0.3167559|0.6327822|
|3|0|0|1|1|1|3.996803e-15|3.996803e-15|0.3029047|4.965068e-16|
|3|0.25|0.02661849|1.007167|0.87446|1.170567|0.000006647244|0.1705674|0.3146856|0.2057031|
|3|0.5|0.05176987|1.012184|0.7672835|1.357228|0.000006447282|0.3572287|0.3186092|0.3764088|
|3|0.75|0.07518924|1.01536|0.6777932|1.554589|0.000006297808|0.5545896|0.3207355|0.5156195|
|3|1|0.09797211|1.016977|0.59875|1.772722|0.000006195587|0.7727227|0.3167562|0.6327813|


## Original outputs

Run 48629453198. Selectors in increasing order.

marks.json SHA-256

- 0 0a0356abfcb6f375c35394698299ffa556e2f0ab7f0850a1bdc33fde20d9ff63
- 1 b710f3decfeb4f337cff8e82bfd26e7950ac85988aece194c8819e043a15ac43

Run 48629496973. Selectors in increasing order.

fixed.json SHA-256

- 0 7e2c61a082faa8822348bafdc847494174f3c59322b3833103b592ad350e4b18
- 1 d19b88e3bfad1c5ab47441e13469151eeda90111a564927903afee2d87ff85a7
- 2 95487248aff59c16f783946c604836221da73a31f872a24249fef53b633ca430
- 3 9cd3f896b04da1b9b2dc5a59b6ced9745caae549722f3e629860c35695c70d86


Run 48629439419. The 49 modulus.json SHA-256 values in selector order are

- 0 a08b9f05d30bedb3b31caa66282c385376d83f473d53862570a98942d96dd61c
- 1 8f9bc280c399195b330b483896d8bf232afcc8fe1d9de15fab4cdfda18a5cd9c
- 2 9da2f6ee22a212b557e7bf0902e86ab9e43ca8a18aac2faac98814a8936a532e
- 3 291f1df78f30bf15dd98a1b9e130f223eb96816daeed6f49bf91c253fe8d12af
- 4 4588ed0db88a668034937237562ee7558b693c3b41300e33f507e631a17199d0
- 5 020f21c674777b6ca00f6d054073ae36a713f61baea3f2f607a4e1b57f70424e
- 6 101eda1cdef64c6b5e98b867f123a7bb13699d8a011609c07484684b13441be4
- 7 8f5ee38892fb4c62de758ce996380b2c6790cd195fcb285048dd527777051475
- 8 730518663e780384fda25afd790a4000bdc6bda84ac193dde89656acaf826177
- 9 ac52ab7a28f7c587b70521d1beb0a0661b70827be9cee6f1ce5dc618516ef3f7
- 10 e5609df4c134845b9cb6627139c65baf28c5c0d00643f2ad586922616ca48f29
- 11 e1b7a10cce98693387465d2c3a7b1cbad5a9bb7b40da1ab81d3c812a5b88206a
- 12 a04225fd4edf8116125c37d37f9168f67199b9ff667d8ee3cd4fe92b3f5a5422
- 13 7892508a7b96dcc43ae40131c88c8a807a45a05c1e81e51314b87ddbd1748463
- 14 9228b257382e058a5a313b0a18f78f4540efc85251685afc2cba65e357e5780b
- 15 ec7d42634092f4b0574388e951ccb2cec5cf5fa63333616a32fd2c8ab04a52eb
- 16 e09b4a3a89628b682959ec79924d2d3366a8cb5937e2c2e724c6ad4f032045b5
- 17 5abdc4c5e5277212982e24b19421b01f481f3f8a0861694b59aea8173d69fd19
- 18 5b70d9b428fc76c5df790a5ccabe4329f892fe05f6435e98084d35011deb52d3
- 19 ade7bdca2c0ed47dcec66b85232fefc6904fcbb4307baf461e2980aaec045b40
- 20 8f9908e8a27dd061ef104494832976794d6f18da08415648aaad9d30d840e8b4
- 21 f59e7444d5f398a2a78e33a308b32c6c5cef4567cdf46cc4f9246e1b46458812
- 22 f422631d33234594d31672812c67f7c0a3420da14480fc19958bfb1cb31c84c1
- 23 72549696c29475edf16f6e6c83fcfe4ed3efb2bb02c565261efa7180eb395431
- 24 6635123d2aeb7eb77c4646e9feaece80ef3fcb9fd46384ee4234644b9c6e11cb
- 25 531c2b8ac85c8eb5b5b362b7b0e7c6962889d970757333c4c069c42b88e69da5
- 26 b6fcda78de77834082fc3d5b345c930111e9e7525ff5e8f41c4860096eef2ba3
- 27 092b80e08daeb44b97174e912de3c027dd079e3fbd1c8bfc54f24b04677a6522
- 28 bcf21dc9264a7d78ae0450612c598ad3a9084a6b1950482abe365e18ef652c76
- 29 70bdeb000d2ceaace088c79fe7135c7ffd9ba82a7ba95b670bebf7955623f409
- 30 32558a2f8411a88527d69d328bfa0fc7145f012674f00ad08a47e21cd39bc141
- 31 b6bb0b57444f6a0ffd439d1dc6ed85883aeb2c6d37d477cb55dd52c899b772e7
- 32 45502bfbd362b9826ea4cca1b92ddece3f495fb031dcffa5df1984f095417062
- 33 cf6efcc0bbf621125d93f130b68fe1ec618c2f0a046faf744b5bdbc6fefe2a15
- 34 a1c44432ee743534dc37fff411454c56d4cf1a3f7ecff9148550f0f977d87993
- 35 cb61c9ae6227004408d2392c2784a9da3c990802558a60d71589ff22c0e5c52e
- 36 7b155e61353f47e9882d6d6f586cef237c08fc75c24f3888ab60178b7dbf7ad8
- 37 9ebaf954a5368bd61779b182df422ba145d2295d42b257f1e48a917a1ad7241f
- 38 054aacc8a886ac26f1694fa0839afc947faa0ac2e3193c33f1184d7841b1c137
- 39 cf7b4d5b6b0b994267531f4f87fecb272a79d46b148cd6b53c50357e95f54261
- 40 e64b6118eb51e194cbd6546d0eef117d56bce1b6e6a008bfb752e79a9227ecfc
- 41 575d82b770e308528e8ff5240968644678828d558a47e09dc4899be368616ba6
- 42 c7007e1217a6c146b48208738f9558881e8afe9bcf254891882bc547d3369e13
- 43 34223111a76d5c5ee9b862464cf946cceccd582163a74fb1080a73a79d94d2f0
- 44 559a926fddbe8c7fecf24676623e359a6042b9c5bcd068aae5515a2ed0ec2a2e
- 45 bbda3889f2bd04b0237f06f971e41f340125e849e8dd2210b5ade7a44ea23cd6
- 46 08ed36b19fdebac539d3a1c4391b2ed8c53c15d7fdfa6b97710b17f7547c03aa
- 47 d0067eccc6013765dd6dfe6a9fca9dc4224b7081fdb117a59c4be3cff419c05f
- 48 f642f2697d771d45c549100b559623bc58a7651d9dfe43b351488fbe83604b96

Run 48631879894. Selectors in increasing order.

combined.json SHA-256

- 0 bb85ea1f70a45b4151b7baacf67b047c063efebc43ed7fb8c46bf72017d1d31c
