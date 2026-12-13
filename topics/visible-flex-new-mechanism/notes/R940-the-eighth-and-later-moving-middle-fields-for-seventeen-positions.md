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
