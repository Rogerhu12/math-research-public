# Eight and more full physical corrections on the seventeen positions

## Add 746918 free coefficients over 160 angular intervals

**Numerical evidence.** Use [the eighth coupled physical correction](https://github.com/Rogerhu12/math-research-public/blob/f5d0644be65da22f3b8eed74ebe391aa49b4ba84/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f5d0644be65da22f3b8eed74ebe391aa49b4ba84/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49056140173, archive 16659617444 SHA-256 9e9bee972287c60731d8e7c94a526f8ffdbd78b5b03e3ce1186d48e86c4da00b, local-0.npz SHA-256 4b8bb2ac014e5caa0019bccaa40c7c76fe58de144c1cf622fda9bb3b6d782468. The physical input is the [seventh moving-middle field](./R940-physical-middle-corrections-and-cubic-paths-on-the-refined-disks.md#angular-knots-and-the-physical-seventh-correction-for-seventeen-positions). Again all seventeen maps can change. The comparison tensor is chosen pointwise with material exchange symmetry, independently of the physical middle pose.

The grid has 708032 sites, including all the angular knots from the physical levels, and eight radial sites per interval. Fifteen proposals changed the maps, with steps 9,11,15 rejected counting from zero. On **this same grid** the pair lower test for the incoming positions gives 50.64903 ppm. The outgoing positions give 40.6484075 ppm by the pair test and 40.7026884 ppm as a sampled upper estimate using 65 steps of the pointwise center construction. This last value includes the denominator for changing from the whitening tensor to the chosen comparison. Using the arithmetic mean instead gives 73.00312 ppm. The line search score of 44.60802 ppm is a mixed objective with only five center iterations and is not the measured peak. The reported outgoing pair is at labels $0,4$ in units of $1/36$, $v=.00277392$, $\phi=.3108867730114899$.

The largest sampled scaled absolute principal curvature is below .994801, at label $2/36$ with $v=.225$ and $\phi=.9850201965942996$. The initial sampled radius is below 1.493210, the waist chord half-difference exceeds .896497, and the least normalized height derivative and cylindrical position margins are above .02991 and .06551. This is a simultaneous change of the geometric positions. A continuous peak enclosure, normal tests away from the sampled feet and whole time links on the same comparison tensor are still needed.

## Three fifth integrals before a failed positivity check

**Numerical evidence from an incomplete calculation.** On the separate seven-level physical middle with the area and three complete mirror lengths in the fit, [the geometric integration](https://github.com/Rogerhu12/math-research-public/blob/c21d726b0f2c5f42c387b1456624acfcd113f59b/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c21d726b0f2c5f42c387b1456624acfcd113f59b/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49062004296. This run reached the final accumulation of all four sections, but stopped in the positivity check on independent representative four, label $4/36$. There is no quadrature archive in that failed run. The check only tested the final quantities, so it does not locate an individual bad panel or prove a negative mass. In particular one cannot infer that the failed component was the fifth one.

The first three logged fractional discrepancies of total mean curvature, in the convention $(M_{18}-M_i)/M_i$ and in ppm, were $-.376571,4.9967,1.070558$ for $i=0,9,14$. The widths shown there were below .00018 ppm. Solving all five rows by the minimum Euclidean coefficient vector on the six spatial changes gave first trial maximum coefficients of about $13.92,162.05,35.40$ ppm. The fifth condition can cost much more than the four other ones on this basis. None of these trial coefficients is a certified nonlinear correction. A new calculation retains the separate tables before inversions, uses angular order 21 and 256-bit ball precision, and takes componentwise upper absolute values in error norms.

## Joint repair of both coefficient fields on each of the 56 central short cubics

Numerical experiment. [Physical position script](https://github.com/Rogerhu12/math-research-public/blob/b557603f5e2971a56b026585b11a1d2163fd389f/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b557603f5e2971a56b026585b11a1d2163fd389f/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49064134791, archive 16660233192 SHA-256 00aa407a24e8d76139fe3762680d1df513c4dae3c8ff5fb9799b292af3dbd3aa. Keep the endpoints and all quarter stations fixed, also the coarse controls and the earlier changes of origin. Change the last two position fields by
$$
            4t(1-t)((1-t)A+tB).
$$
The two new vector unknowns are solved together by the reflected projection iteration in the script with spectral and focal constraints at eleven interior times and 240 angular subdivisions. The 30 accepted steps over 28 independent segments reduced the following dense-grid errors for the same common tensor and tube radius. The other half follows by exchange. This test omits the first gap with its separate construction and its exchanged copy.

Use 480 angular subdivisions for both comparisons. Before, at 25 equally spaced times per segment including the ends, the spectral maximum was between 139.1517 and 139.1519 ppm, and 15 segments exceeded the focal limit with worst ratio 1.05765764 to 1.05765765. After, at 37 equally spaced times per segment including the ends, the spectral maximum is between 91.5593 and 91.5595 ppm. Six segments exceed the focal limit, worst ratio 1.01055102 to 1.01055103. In the notation (gap, quarter index, test time numerator over 36, angular index in units of $\pi/960$, focal ratio), the six maxima are

- 1, 1, 13, 185, 1.00437881
- 2, 1, 17, 19, 1.00399137
- 2, 2, 18, 21, 1.00123263
- 3, 0, 19, 43, 1.00430717
- 3, 1, 5, 41, 1.01020425
- 3, 2, 17, 13, 1.01055102

All six maxima lie halfway between training angles. These are actual evaluated violations, not uncertainty in an interval enclosure. The next system includes these columns and checks the interleaved ones again. No uniform reach bound follows from this experiment.

SHA-256 for the seven paired-j.npz files in increasing j:

- 1 843ec9d29bcf96b3fb945cd5c6e9efddbd212079427d20111642d9dc3d5d4fee
- 2 002c62089640a71236eefbcd911288d528df9ce8a5c40d59e881b1430b61902c
- 3 03a8ccc60524034c546bb08cec7fd270b46141b1de632d7c75fbfbc9ea474cd3
- 4 7d39121fb3f753cdcefc5b2466ed454e0cbf0cf316266a46a9e94bb4cccdd835
- 5 359a537f7263707315f2370fa352b0a1f67e9544745aca521783825536b54a54
- 6 efdf89556c270fe0ff5876ab4edb52c11b040c06f7a05087a2cbd962820fc726
- 7 456c0cea35a78a8b0551109f39db49cdf6dabe3a5daf89eec78af58fe1ecb687

## Eighth physical level with reflected derivative coefficients

Numerical evidence. [Physical positions and pointwise common centers](https://github.com/Rogerhu12/math-research-public/blob/4f5d6f221c9ca467251f25d17d79c0c31d070e26/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/4f5d6f221c9ca467251f25d17d79c0c31d070e26/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49062886824, archive 16659999733 SHA-256 a94cb272b1f6525ca45a7fb00f431acb7aed361053222409be4d4eb6375fd2fa. File local-0.npz SHA-256 d49334e13657a16d52481af53c673f65d2dce29f1f09031d466fa5e3111db0f6.

Go back to the same seven levels as for the preceding 160-angle test. Add 80 angular intervals and 91 radial knot entries in the configuration. The reference is again physically variable. There are 269779 free coefficients. Include a second reflected projection on the differentiated spline coefficients, taking first derivatives and all three second derivatives, with the inverse radius frozen at clipped Greville sites. This acts only as a penalty on the linear step. The maximum measured ratio to a step limit was above 1.32, so it cannot provide a hard curvature certificate.

Test all 17 poses on 600288 sites. Incoming sampled pair lower estimate 50.64851 ppm. Outgoing pair lower estimate 40.41024 ppm, active at entries 0,4 in zero-based order of the evaluation list, $v=.046325$, $\phi=.08181230868723419$. The 65-step comparison gives an upper estimate 40.46193 ppm and the arithmetic mean 73.87506 ppm. Peak scaled absolute curvature below .994510, initial radius below 1.493209, initial waist half-chord difference above .896497, normalized height and cylinder margins above .03198 and .06944. These tests use one time-independent comparison at every sampled foot, with the sign exchange applied to form the other eight positions. The peak differs little from the previous 160-angle run on a slightly different test grid. In particular this does not compare the two between nodes.

## Forty coupled integral differences on the actual 17 poses

Numerical evidence. [Eight moving positions and their physical middle](https://github.com/Rogerhu12/math-research-public/blob/e397130090e466b092a612132b8c02e3f3fa5740/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/e397130090e466b092a612132b8c02e3f3fa5740/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49061688828, archive 16660796672 SHA-256 bdd0cf515eb99050d2404786587c3817a409a1d4ff89258741b42658a5f0487c. File local-0.npz SHA-256 94da10bfc5a8c9b7aebebd4cee3f312a05cb8a58645863a4219aa7ed31cba6b8. This branch starts from the seventh layer with area and three mirror conditions. Its eighth layer has 60 angular intervals and 102594 unknowns. It differs from the branch that fits a pointwise center.

For each of eight independent noncentral positions match the area, the periods of all three mirror sections and the total mean curvature to the variable central surface. With $U,V$ the scaled material derivatives and $B,C,D$ the scaled second derivatives, define $a=U^2,b=U\cdot V,c=V^2$. Use the curvature integrand in normalized coordinates
$$
           -\frac{(V\times U)\cdot(cB-2bC+aD)}{2(ac-b^2)} .
$$
The code differentiates this quotient in all five vector fields, solves the 40 dense equations by eliminating the sparse physical solve, and includes the quadratic terms in the lift before the line search.

Two accepted steps. At 156648 training sites maximum relative differences in area, the periods and total mean curvature are respectively below $3.12\,10^{-13},1.34\,10^{-12},1.79\,10^{-13}$. On the separate 465366-site check those bounds become $1.50\,10^{-9},2.93\,10^{-8},1.10\,10^{-7}$. In particular the checked maximum relative total mean curvature discrepancy fell from 5.82504 to .10964 ppm (rounded), with the active label changing from 6 to 0 in 36ths. No exact conservation claim follows from either quadrature.

On the same check, relative to the first form of the physical middle, sampled spectral maximum between 65.16160 and 65.16161 ppm, scaled curvature below .995550 at radius .298745, initial radius below 1.493342 and waist half-chord difference above .896198. The minimum normalized height and cylindrical margins exceed .01924 and .04185. The next comparison uses section integrals with rigorous remainders on these actual fields.

## A full-grid second derivative penalty at the eighth moving level

Numerical evidence. [Kronecker penalty on the physical fields](https://github.com/Rogerhu12/math-research-public/blob/d10919bda2f8644949a2f8518bd6a8794007d3e2/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/d10919bda2f8644949a2f8518bd6a8794007d3e2/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49061517016, archive 16661837100 SHA-256 8407ebd946522bf13892e7b65f7a838318dc64aef2532a60eb180173342b93b7. Output local-0.npz SHA-256 3b888d17f7f652155f40aea722888f4eefe482b896ee5cbdd5c577a8fa90c181. Starting with the same seven layers as the other two moving middle tests in this note, add 120 angular intervals and 124 inserted radial entries. All 505356 coefficients, including the central surface, participate. The 638768-site penalty uses $P^T(U^TU\otimes V^TV)P$ for each Cartesian coordinate and scaled derivative, with $P$ the reflection and elimination map. The weights for the value, the two first derivatives, and the radial, mixed and angular second derivatives are $.005,1.1,1.1,.00042,.00084,.00042$. Use the full-step excursion sites also when the step was not accepted.

Fifteen accepted changes and three refusals. Sampled pair lower estimate 50.64799 to 43.54652 ppm, last pair at zero-based entries 1 and 6, $v=.07534908,\phi=.5759586531581287$. At 65 center iterations the sampled upper estimate is 43.55087 ppm, arithmetic mean 73.66275 ppm. The largest scaled curvature is below .996152, initial radius below 1.493210 and half-chord difference above .896498, height and cylindrical margins above .03051 and .06624. This branch has not improved upon the preceding two tests in their respective sampled peak values. A common grid repricing or continuous enclosure would be needed for a true comparison.

## One physical reference shared by eight separate solves

**Numerical evidence.** The seven-level input supplies eight noncentral positions and one central position before symmetry. Keep a physical displacement of the central position as a variable, so no independent metric tensor has to be realized later. The split iteration applies the proximal operation to each difference from this same moving reference, then solves for the common reference. A second implementation adapts the generalized spectral Hessian of visible-flex-larger-amplitude R3127 with simultaneous one-sided geometric constraints. Its search direction comes from three truncations of a preconditioned solve. The tabulated number is the physical relative spectral peak STAR_CHECK.bound on 569504 test sites. COUPLED_END.peak contains extra penalties.

| update | ppm | max focal product at .298745 | sampled mark / sampled initial diameter | sampled radius ratio |
| --- | --- | --- | --- | --- |
| input | 65.619611 | .99391766 | .30006865 | 0.10002569 |
| split | 44.612250 | .99364891 | .30007248 | .10002537 |
| spectral Hessian | 62.109945 | .99581594 | .30005782 | .10002475 |

- [Eight-block splitting](https://github.com/Rogerhu12/math-research-public/blob/b5032194fa54515ccb81a85ac4c0955ba0b707af/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b5032194fa54515ccb81a85ac4c0955ba0b707af/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49069395979, archive 16661739862 SHA-256 37dae337a979e3f8f6d9a510649da6f7f8fa704ff31e0c8496aba587d9a6d58c, local-0.npz SHA-256 73f75b0a22ef4fd7c9f41c6819658461593d0cc1b19e7445089365346e6a2352.
- [Spectral Hessian](https://github.com/Rogerhu12/math-research-public/blob/23c3654aa26611d3f525c915d5e73f7428088012/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/23c3654aa26611d3f525c915d5e73f7428088012/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49069909056, archive 16661972911 SHA-256 21e4ee92d290535bd6ce86a1dca7c348963f8d205627f1191ee05ad64f52367e, local-0.npz SHA-256 1fcc6b115d17e3c6f47a534e2b4a7626952dfd5a4ef775b0dd809e1fd0793dbb.

Neither improves the other eighth-layer samples near 40.4 ppm. The split update kept the better sampled curvature margin of these two. Compare at the actual inter-knot angles before seeking a continuous certificate.

## Releasing the two reflecting planes in a bivariate expansion

**Numerical evidence.** [Bivariate waist prescription](https://github.com/Rogerhu12/math-research-public/blob/773d2a191a5a3541ace12b1484378d66c1b31397/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/773d2a191a5a3541ace12b1484378d66c1b31397/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49070172030, archive 16662428733 SHA-256 87ab3d1fe9aec59b7239cd0e563830224160355a04d6671113f4204d67fd8f62. The sixth central position is fixed. The free physical fields use four parity choices, axial coefficient of unit axial waist change and diagonal coefficient of unit diagonal waist change. Reflection can now reverse the diagonal coefficient, and an angle-dependent quadratic term is admitted at the pole. At total degree $n$ solve against the sum of known products of strictly lower positive degrees. Store all 14 nonconstant coefficients of total degrees one through four.

With the last regularization at each resolution, check 450216 sites in the chart and use the larger value over material signs. The baseline focal product at radius .298732 is .9921211. The first coefficient columns below are maximum absolute normalized Gram derivatives for unit mark, with no time scaling.

| layer | axial | diagonal | ppm at diagonal .0005 | focal product | bivariate-*-2.npz SHA-256 |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.003598580 | 0.088149379 | 44.175740 | 1.0186748 | 1e2b26e49bc8aa75cffebc828424d71f2f90435f5a52794e31d87f9f770ac324 |
| 1 | 0.002316501 | 0.051069620 | 26.176036 | 1.0995840 | 7f36f53e39973f0f88f125ab48b9fb5c1c16b4f54780b4cd473f53924e5fb824 |
| 2 | 0.002002609 | 0.033790428 | 16.873192 | 1.1908696 | 522e4cb6f0243adec3a02e3e1eaa6b5d3a7fe6b65c87bdb5f61efd5a0d63aaef |

The mixed step (.0004,.0003) in the last row gives 10.17962 ppm and 1.2113711 focal product. The smaller first-order residual is bought by a much larger bending cost. At diagonal .0025 the last row already gives 555.20 ppm and product 1.72006. A continuation in these directions needs the curvature inequality during the fit. The terms are least-error coefficients, without an exact jet assertion.

## Moving the physical base in the quadratic expansion

**Numerical evidence.** [Coupled Cartesian coefficients with the polarized Gram operator](https://github.com/Rogerhu12/math-research-public/blob/e73fb8ec15ded94b6e700067f867a6e40bf312a7/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/e73fb8ec15ded94b6e700067f867a6e40bf312a7/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49074309220, archive 16663127502 SHA-256 10d373fe1d96f539e4276707cdcd8a565b672398b1edb6592f23f8a672176dc7. The physical family $X+t(T+tA)$ is assessed against the Gram of $X$ itself. Solve for changes of all three fields at each step, keeping the exchanged sign and an actual axial waist derivative. The initial input for the next span comes from the preceding solve. Radius in the curvature check is .298732. The error column is the observed maximum over 33 test times and the dense spatial check, with time measured from the physical center.

| field grid | prescribed derivative | ppm | focal product | turn-level-index.npz SHA-256 |
| --- | --- | --- | --- | --- |
| 40 | 0.001 | 4.047633 | 0.99356265 | 64bb2be2ed21d829e9b8a6a5573cdbfaa8c5a6a3e02f310d7891dcede0b9a7ca |
| 40 | 0.003 | 12.760091 | 0.99484609 | eb746a03f2359ed356d169e133804ded81e5f57ef073ea957da8b0c9f272e634 |
| 40 | 0.008 | 38.680931 | 0.99407779 | cb107b5b04d1d43020fe5d447544596489895ecab5f1ff472b719a18ddb1a611 |
| 40 | 0.02 | 143.036601 | 0.99895655 | 6afae739a3beb92f0f305d6acde4f711be097464e4362d66f2dc87cd35c04583 |
| 80 | 0.001 | 3.410989 | 0.99371311 | d35522198db7bad2bab86175198c852447441cf7e45a50c235fe6d4bac7343a5 |
| 80 | 0.003 | 10.133449 | 0.99371162 | 7a755857e57d2cce99d2505ee2c4450e051a033b6b182755d8ab03674ad882d5 |
| 80 | 0.008 | 27.287529 | 0.99301965 | ad53e912147c43674ef3ca6796714311c04b3412b5029b6501df84797fc3dc31 |
| 80 | 0.02 | 112.432844 | 1.00316739 | 3ab1b43df94ebd04d8280faac4ed250f838d1d2418f690b3f70ddba5cfe2eeff |

The finer fit reduced the sampled peaks at all four sizes, but for .020 the absolute principal curvature already exceeds the tested limit at the temporal endpoint. Even the .001 derivative costs more than 3.4 ppm in this particular fit. The physical reference differs across fitted spans. These values do not constitute fixed-input refinement.
