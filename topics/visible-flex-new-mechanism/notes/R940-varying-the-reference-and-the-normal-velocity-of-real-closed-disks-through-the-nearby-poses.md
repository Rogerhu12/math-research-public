

# Full-disk continuations with moving reference and physical velocity


## A moving middle disk linked to its odd velocity and a nonzero physical excursion

**Numerical evidence.** Use [the two parity systems](R940-nonlinear-waist-reconstruction-and-the-original-comparison-on-enlarged-physical-families.md#infinitesimal-and-higher-order-metric-equations-on-the-adjusted-middle-disk) for the initial velocity, and retain the actual other disks at slots 0 and 9 and the adjusted first span in the entire experiment. Normalize velocity by unit variation of the first turn coefficient. For block amplitude $a$, use the true parameter excursion from the center in the direction of the normalized odd coefficients, i.e. reconstruct the arclength oval, reciprocal turn, seam jets and polar exponentials after adding those increments times $a$. Keep the common waist curvature and the polar determinant shared. In particular the shifted position includes nonlinear terms of orders two and higher even though its parameter line is straight.

The objective includes the three components of the normalized metric derivative, the actual two-sided tensor errors of all three noncentral positions and the geometry penalties on the four positions. Its local Jacobian includes the derivative of the velocity field with respect to the moving middle map, specifically the variation of the arclength integrand and the first two angular derivatives of the reciprocal turn times normal. The first-order field from the time recursion and this differentiated field differ by at most 1.2079227e-13 on the first fitting grid. Eliminate each noncentral block independently and solve for a single middle correction. The first harmonic increment and the linearized weight by stage are (0.004, 0.014), (0.008, 0.031), (0.014, 0.051).

Use [script](https://github.com/Rogerhu12/math-research-public/blob/b755111c569b4532e1079906d33bc1a0bdf29262/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b755111c569b4532e1079906d33bc1a0bdf29262/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48920707278. Input annulus/pivot-1.npz SHA-256 735f6a3d2f238b3a062204ec4e6a5f5ac472de3418ef29ed5556bdb2817221ee from archive 16586360028 SHA-256 901d38a1916471c5334e2ed4c0c51e1440e27cf3ed04ba65f0d60a38cb251e65. Output archive 16594416172 SHA-256 31181a3e560703a630d54eb47c5f29383cdd1ca24be4e65ee4eafab9589e79fe. Files bend-i.npz contain the actual position data x, rows, K, the normalized odd coefficients and the amplitude. Their SHA-256 in order are b983373f5d84865631ec6bf28a46a924ee4f188ab23a1cffde8cfcfa7ee90772, b378f077c38a2d32394e2290b9bf12dcd3ab6b718233e0e8f85c9db9abe5d2cd, e005a41dd989ee748b66c45aa2170526e25301ec06d5f5a38982c8437cb537e3.

These are the checks at 175 angles and 17 sites per span including the left boundary. First comes the spectral peak of the normalized metric derivative, its location and rms. The next two columns use the nonzero excursion. The three original positions then give the two complete errors and worst focal ratio among the three. The last two entries use slot zero alone. Use radius 0.29869 in all focal ratios.

|stage|derivative|$v$|angle|rms|excursion error|focus|slot 0|slot 9|three-pose focus|radius|waist witness|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|input|0.025693411|0.030814000|0.61126676|0.0041670229|0.00010374900|1.0843256|0.00055753527|0.00058056406|0.99883001|1.4930749|0.89779558|
|0|0.024999031|0.030814000|0.62034651|0.0039265553|0.00010103068|0.99812215|0.00059385572|0.00065183052|1.0117439|1.4932509|0.89779871|
|1|0.023629932|0.029439000|0.93813768|0.0031623230|0.00019390474|1.0027085|0.00048241847|0.00055730022|1.0011461|1.4930944|0.89779672|
|2|0.022328102|0.029439000|0.63850601|0.0027891678|0.00033050264|0.98737749|0.00044410007|0.00052992912|0.99344437|1.4931246|0.89779235|

For the last coefficient vector the same velocity at other amplitudes gives the following. A failed input test is left blank.

|amplitude|metric|focus|min turn|cylinder margin|height margin|
|---:|---:|---:|---:|---:|---:|
|0.001|0.000022396859|0.98547687|0.087369676|0.19548435|0.091591749|
|0.003|0.000067614766|0.98572396|0.084673592|0.19547864|0.091591377|
|0.005|0.00011351234|0.98598688|0.081977508|0.19547182|0.091590890|
|0.01|0.00023192330|0.98671367|0.075233081|0.19544986|0.091589174|
|0.016|0.00038115188|1.0012251|0.066853363|0.19541427|0.091586174|
|0.025|0.00088968378|1.2531475|0.054083481|0.19534200|0.091579748|
|0.04||||||
|0.06||||||
|0.1||||||

The largest of the best directional cost-gradient discrepancies is 3.3119666e-9. The reference moves in the fit. This is a local direction together with two distant positions. The connecting motions and convergence at a fixed comparison are additional requirements.

## Repairing the actual waist in the moving diagonal reflection family

**Numerical evidence.** Continue [the physical diagonal family](R940-nonlinear-waist-reconstruction-and-the-original-comparison-on-enlarged-physical-families.md#physical-disks-through-a-moving-diagonal-waist-harmonic) with central first sine coefficient .032 and then .046. Preserve both the sine and cosine sections of the turn and the shared curvature. The old interior fit missed a waist focal ratio above 1.053. Now include the signed waist inequalities themselves in the nonlinear solve. In $\theta=2\phi$ take the 768 nodes, $m=767-10=757$, $h=\pi/(m+2)$, and divide harmonic $j$ of both the turn $q$ and waist curvature $K$ by
$$
 \rho_j=\frac{(m+1-j)\cos(jh)+\sin((j+1)h)/\sin h}{m+2}.
$$
This is the normalized autocorrelation at lag $j$ of the sine vector with entries $\sin(ih)$, $1\le i\le m+1$, by the product-to-sum formula. Its nonnegative Fourier power kernel has mean one and degree $m$. Discrete convolution of the corrected nodal values against this kernel divided by 768 recovers every original coefficient without aliasing since $m+10<768$. Write $Q,J$ for the two corrected nodal arrays. Penalize negative parts of $Q-.085,\ .9765 C/R-Q,\ .9765 Q\pm RCJ$, with multiplier 1.1. This is a soft objective. The final comparisons against unity and strict positivity are what matter geometrically.

Use [script](https://github.com/Rogerhu12/math-research-public/blob/ffaf4d1aa3597638f0abdf5b4520341793f2bcb5/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/ffaf4d1aa3597638f0abdf5b4520341793f2bcb5/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48916215953. Input annulus/pivot-1.npz SHA-256 e357cdc2459ad48bcc84dfec14fc761a1506892ac0b8ac09744ac16c73d89696 from archive 16591300605 SHA-256 5d7553df6fea9be76fdbbf311b115b72d5404f8560167b99ade3b0f42b580174. Output archive 16593377136 SHA-256 85d241cdd8c93ad6fc210f229f59dd051e0be9477c9a9600eeb183c1c28bb921. pivot-0.npz SHA-256 ba908b109124c7eca1a1beb4ebdee0c61fe061e3caf84f97ada36e456d534156, pivot-1.npz SHA-256 646ecebdce2623d277bcbcce654ace9b42f6d167c50e099cacf37eefedbd6770. 

The stages below use one reference disk each. The reference and its tensor can move between stages. The first line uses the input. These are independent checks at 315 angles and 16 radial sites per span. Focal checks use 0.29872. The last two columns apply only to position zero.

|stage|worst index|peak relative Gram|$v$|$\phi$|focal index|focal ratio|$v$|$\phi$|radius|half-chord gap|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|input|9|0.00066784797|0.030347286|0.20696371|0|1.052856|5.600000e-7|1.531853|1.493152179|0.8977944971|
|0|9|0.00063715911|0.030347286|0.20696371|0|0.9909034|0.1463587|0.4880008|1.493153513|0.8977928219|
|1|9|0.00064427752|0.030347286|0.20696371|18|0.9921778|0.02091871|1.431482|1.493149417|0.8977880123|

Maximum of the best relative directional gradient discrepancies 3.049305e-9. Final shared data, in the order of the waist coefficients followed by the log square root of the polar determinant, are $(0.276198972,-0.477507184,0.374822984,0.178570347,-0.119460409,0.0301123352,0.0391017982,-0.0387488811,0.0313703642,0.0460624960,-0.0229135596,0.285016845)$. The smallest sampled divided area is 0.35197816. Finite stages give neither an all-time path nor a reach bound.

Taking all three maps in the first and second stages, the extrema of the corrected nodal tests are as follows.

|center sine|min $Q$|max $RQ/C$|max $RC\,\lvert J\rvert/Q$|
|---:|---:|---:|---:|
|.032|.08402556|.97682572|.97842542|
|.046|.08384490|.97706363|.97967939|

These values have ample margin against zero and unit curvature ratio, even though the tighter optimization targets are missed. No rounding enclosure or complete interior tube test was carried out. Keeping the first sine mode nonzero removes the previous two-axis condition at the middle, while the interior error remains above the desired tolerance.

## A two jet preserving normal correction on the outer part of the first span

**Numerical evidence.** Use the [joint metric recursion](../results/R940-the-five-physical-disks-determine-one-analytic-metric-by-minimizing-every-successive-position-coefficient.md) through position order 11 on the five adjusted disks, retaining the same time samples. Set $u=v/.008$, $\ell=.008L$. Keep the truncated series up to $u=w$. On $[w,1]$ start with the quintic Hermite correction returning to the former cap and add
$$
 \frac{\ell^2(1-w)^2}{15\cdot 14}\,n_i(\phi)
 \sum_{j=3}^{12}\sum_{k=0}^{18} c_{ijk}
 B^{15}_j((u-w)/(1-w))\cos(2k\phi).
$$
Here $n_i$ is the horizontal unit normal of the original waist. All added terms and both derivatives vanish at each join. Odd $k$ are suppressed at the middle pose, whose *new* differential supplies the comparison at every material label. Use symmetry for the other two positions. Precondition the radial columns by the discrete second derivative Gram matrix with a diagonal addition. Penalize the positive parts of both signed principal curvature and relative tensor violations. The numerical work grid has 129 angles and 65 radial sites. The evaluation has 385 angles, including the axes, with 131 radial evaluations inside and 251 in the return. Use $R=0.29869$.

|$w$|core metric|core focal|old join focal|new join focal|new join metric|steps|
|---:|---:|---:|---:|---:|---:|---:|
|0.0625|1.1290968e-13|0.97612830|1.0690830|0.98975125|0.00051518284|28+0|
|0.03125|1.1324275e-14|0.97544266|1.0097003|0.99043409|0.00051518284|9+0|
|0.078125|1.2946311e-12|0.98497430|1.1040573|0.98986845|0.00051518284|101+0|
|0.09375|9.4362296e-12|0.99331523|1.1431413|1.0040721|0.00051518284|101+132|
|0.109375|5.0500604e-11|1.0008113|1.1862420|1.0330278|0.00051518284|101+132|

At $w=5/64$ the new peak occurs at position 9, $u=.1555625$, $\phi=1.23127525$. The outer metric peak is at the unchanged join $u=1$ for every width. At $5/64$ the divided vertical speed stays above .6485, the cylinder margin above .2236 and the sampled initial radius below 1.42 in the return. Wider strips expose two distinct issues. At $6/64$ the return still fails the focal test. At $7/64$ the inner series itself also fails. The best relative directional gradient discrepancy on each pass is at most 4.5113562e-9. Several line searches stopped abnormally in the flat part of the cost (the last pass at each of the three narrowest widths took zero steps). The reported independent checks use the last actual coefficients. No optimality or continuum estimate is inferred. This solves the observed focal overshoot at a finite width for the five poses on the stated grid. Continuation through the missing times and through the cap is still required.

Use [script](https://github.com/Rogerhu12/math-research-public/blob/dad835be033d9f043a049332e0178649c28c012a/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/dad835be033d9f043a049332e0178649c28c012a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48922278214. Input annulus/pivot-1.npz SHA-256 735f6a3d2f238b3a062204ec4e6a5f5ac472de3418ef29ed5556bdb2817221ee, archive 16586360028 SHA-256 901d38a1916471c5334e2ed4c0c51e1440e27cf3ed04ba65f0d60a38cb251e65. Output archive 16594038474 SHA-256 e212711217a615af376d87003eda25306f0b182f20ef49ce6e4f39eb9e028beb. joint-0.npz SHA-256 1c789611eeca96940a84d10af293546a60e33846e6b56bde18d2ec0e88ff2126, joint-1.npz SHA-256 4f151bdb3af7bb04a5c8c032020c1d18d7f73dba3bf5158d272a0cb7dbacf5fb, joint-2.npz SHA-256 8f85d34c3f96269c939d0c9a4e1d3d3c148947909465e4be88641d7df94b68cd, joint-3.npz SHA-256 76afea712738b1d63013518aa1025baa1e989c98e6b984698158631a39f3d0e3, joint-4.npz SHA-256 5dfe1544285648594ac1ee937fdf85345ec226288f88d9196fe38921dbcd5f8a.

## Extra waves supported on ten radial controls of the five real disks

**Numerical evidence.** Insert seven radial knots below .05, increase the turn expansion from 12 to 16 harmonics and the common initial curvature from 8 to 11 coefficients. Use the horizontal odd frequencies up to 87 on the first ten body rows only, with the corresponding even vertical frequencies. The extra B-splines are supported in $[0,.0623]$. Pad the angular series with zeros and insert the knots exactly in the body. On the common test grid, the largest observed discrepancy in any Cartesian body jet through order two is below $5.19\cdot 10^{-13}$, and the seam arrays agree to working precision. The dimension changes from 8653 to 11336. In stage 0 all 2277 parameters of the reference remain fixed. In stage 1 these move by up to .171625.

Use [script](https://github.com/Rogerhu12/math-research-public/blob/06805d08932f13dd42957ff3024712710bcb543b/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/06805d08932f13dd42957ff3024712710bcb543b/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48915200125. Input annulus/pivot-1.npz SHA-256 6ebe3cdcfa7e8220de7d129c98285f0291a9f98ad93318ba449b001d2e20b427 from archive 16585753769 SHA-256 65a1ea8357e8bb1d5be41e62be8f2a6f83c0385cb58d6e4ee44c67c51fc80579. Output archive 16594680973 SHA-256 019f069806911bab1f5e422bbb2d4891ac8c1296d39ab2baf29117827062b1f6. pivot-0.npz SHA-256 28fc421c3c63731634461e101ee3effc8b6b32cb3de8e3d8cdf6a41a3abf0a42, pivot-1.npz SHA-256 c983c4601bd00431245025d679a04441aeac05c5c989a7d7f60da00e119b08ee. 

The stages below use one reference disk each. The reference and its tensor can move between stages. The first line uses the input. These are independent checks at 290 angles and 16 radial sites per span. Focal checks use 0.29872. The last two columns apply only to position zero.

|stage|worst index|peak relative Gram|$v$|$\phi$|focal index|focal ratio|$v$|$\phi$|radius|half-chord gap|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|input|9|0.00039129704|0.030604341|0.22702370|9|1.008201|0.00005484375|1.570796|1.493063575|0.8977953351|
|0|0|0.00043085324|0.042971988|1.5196582|0|0.9998071|0.004517656|1.503296|1.493096081|0.8977956371|
|1|9|0.00029362636|0.042971988|0.10157816|0|0.9914797|0.006298906|0.5597271|1.493050160|0.8977958210|

Maximum of the best relative directional gradient discrepancies 1.809592e-8. Final shared data, in the order of the waist coefficients followed by the log square root of the polar determinant, are $(0.129009104,-0.128970839,0.0197690770,0.544100330,-0.528172766,0.268825039,0.00403828706,0.0366094369,-0.0976043995,0.148551848,-0.127925676,0.260519126)$. The smallest sampled divided area is 0.31933688. Finite stages give neither an all-time path nor a reach bound.

The independent radial offsets start at .016875 of a span. At the actual edge the first disk has
$$
 R C |J|/q \simeq 1.0582894186
$$
at $\phi=0.80888156848$, from $J=-1.2478014709$, $q=0.36901352484$. These numbers use the displayed shared coefficients with all available digits and the turn coefficients in PIVOT_END at step 1, evaluating the two cosine sums at $10299\pi/40000$. Thus even the low interior focal values leave an exposed failure on the seam of this candidate. Include zero explicitly and use a freely scaled common disk as in the nonlinear correction.

## Keeping the actual waist in the common scale correction

**Numerical evidence.** Retain the 8654 controls and restart at the saved second output of the [nonlinear correction](#nonlinear-correction-of-the-three-relative-metric-entries-with-a-common-spatial-scale). Include the zero offset of every span on both work grids, and offsets 0 and .0001 on the finer check. Use the shared exponential on all three Cartesian coordinates of all maps. For the waist turning law include the resulting scale in the planar curvature limit. Correct the three metric entries, reusing the same simultaneous factorization at each step. Retain 22 nonlinear corrections among 44 accepted steps in the first stage and 40 among 60 in the second.

Use [script](https://github.com/Rogerhu12/math-research-public/blob/b6ba519f3c889186da92ebb8d1e518cc339ed017/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b6ba519f3c889186da92ebb8d1e518cc339ed017/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48920801742. Input annulus/pivot-1.npz SHA-256 2d959f06f44fd4ee110635af8f6cd930e263221be313b131e4134fcf837cfb5a from archive 16591609886 SHA-256 40b4a963cd5182d52fc14dfba24f97036227018878e629c438dff154e222258a. Output archive 16593348102 SHA-256 938cbfa22588e1da84eaf00f0fabbae519f0f3ce92e03f538530816aa1f28509. pivot-0.npz SHA-256 a656a5756ecc0c63fca15cc333eb86ae5100259d32a4e648e2dce55687ee8822, pivot-1.npz SHA-256 8559010450def5b7131a7cc39d0963eb1c315e3675a1effb920adb5bdf9761cb. 

The stages below use one reference disk each. The reference and its tensor can move between stages. The first line uses the input. These are independent checks at 263 angles and 23 radial sites per span. Focal checks use 0.29872. The last two columns apply only to position zero.

|stage|worst index|peak relative Gram|$v$|$\phi$|focal index|focal ratio|$v$|$\phi$|radius|orbit bound|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|input|9|0.00022707618|0.030000000|0.18017097|18|1.068297|0.000000|0.000000|1.492844532|0.8978000683|
|0|9|0.00020582360|0.031047619|0.18653047|9|0.9906746|0.000000|1.274005|1.492856501|0.8977998135|
|1|9|0.00010359176|0.010357143|0.052980989|9|0.9823761|0.2037700|0.6507739|1.492781013|0.8977999040|

Maximum of the best relative directional gradient discrepancies 1.991922e-8. Final shared data, in the order of the common log scale, the waist coefficients followed by the log square root of the polar determinant, are $(-0.0338781159,-0.0457066775,0.188776695,-0.129157267,0.316863319,-0.0132897691,-0.239385179,0.0594899439,0.0285651405,-0.874477212)$. The smallest sampled divided area is 0.44090009. Finite stages give neither an all-time path nor a reach bound.

On the last independent grid the two noncentral peak errors separately are .000094350 and .000103592. The actual waist half-chord gap at the end is .8977528959 and the better orbit uses $(v,\phi)=(.0059047619,0)$. Both use the common scale .966689321496. With $q$ the turning rate and $s$ this scale, direct evaluation on $\phi=i\pi/40000$ for $0\le i\le20000$ gives

|index|largest $RC\lvert J\rvert/(sq)$|angle|largest $Rq/(sC)$|angle|
|---|---:|---:|---:|---:|
|18|0.737082388|1.43146669|0.976001160|0.785398163|
|0|0.981919424|1.28161272|0.976006911|0.105400434|
|9|0.874399835|1.28302644|0.976036781|0.406365010|

The large waist excess at the previous output is removed on this grid. This is a change of the physical maps, including the comparison. The 116 ppm interval computation uses those unrounded controls with the common physical scale divided out of both length thresholds. The more permissive target is used for cell enclosures.

## Releasing the spare radius and turn bounds at the scaled five positions

**Numerical evidence.** Use the second saved field of the preceding full-waist solve. Hold the first harmonic at the inner pose. Set the radius target to 1.493018, the marked target to .896436, and the working tube to .298654. Decrease the radius and focal smoothing and release the minimum turning rate to .047. The first saved output had 20 accepted steps including 4 corrected ones.

Use [script](https://github.com/Rogerhu12/math-research-public/blob/ad175a467f58a0527dfb89452fd45a26e8a623c3/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/ad175a467f58a0527dfb89452fd45a26e8a623c3/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48923214268. Input annulus/pivot-1.npz SHA-256 8559010450def5b7131a7cc39d0963eb1c315e3675a1effb920adb5bdf9761cb from archive 16593348102 SHA-256 938cbfa22588e1da84eaf00f0fabbae519f0f3ce92e03f538530816aa1f28509. Output archive 16594689709 SHA-256 a49099a84de99c2d705d8c909104ac6bd9f2fe33ec99577334f80e2e812e251b. pivot-0.npz SHA-256 3280b8a0f529c31af6c141fcc121c8592d22137414169dee6eceda155f13c1da. 

The stages below use one reference disk each. The reference and its tensor can move between stages. The first line uses the input. These are independent checks at 310 angles and 23 radial sites per span. Focal checks use 0.298654. The last two columns apply only to position zero.

|stage|worst index|peak relative Gram|$v$|$\phi$|focal index|focal ratio|$v$|$\phi$|radius|orbit bound|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|input|9|0.00010354422|0.010435714|0.057643951|9|0.9822600|0.2039410|0.6506997|1.492781416|0.8977999297|
|0|9|0.000099755969|0.031204762|0.095043863|18|0.9845750|0.01619762|1.452126|1.492940467|0.8974918395|

Maximum of the best relative directional gradient discrepancies 2.856483e-9. Final shared data, in the order of the common log scale, the waist coefficients followed by the log square root of the polar determinant, are $(-0.0338608113,-0.0888577359,0.149182860,-0.129659496,0.337283671,0.00655311096,-0.237426426,0.0514506440,0.0414413143,-0.876986413)$. The smallest sampled divided area is 0.44082302. Finite stages give neither an all-time path nor a reach bound.

The waist was also checked on the 20001-angle grid as above. The maximum transverse ratio there was 0.98388059 and the planar ratio 0.98021954. The slot-zero minimum work turn on the fixed guard grid came to .047000000373854545. At the next stage a centered directional test crossed the .047 domain threshold and terminated the run. The turn penalty also started at precisely .047, so the code was rejecting the whole penalized side. Restart at the achieved disk with a smaller hard positivity threshold and unchanged penalty. Only pivot-0.npz from this run is used.

## Coupling even acceleration to the physical odd velocity of the middle disk

**Numerical evidence.** Write the middle coefficient vector at first turn harmonic $\alpha$ as $x_M+\alpha v+\alpha^2 w$. Under the quarter-shift conjugacy $v$ is odd and $w$ even. In particular the logarithmic pole anisotropy is odd and the pole height correction even. Recompute the actual angles, waist positions and second derivatives and pole curvatures at each argument. The metric objective includes the first variation, the physical positions at the full and half step, and the two far positions with their quarter-shift partners. Optimize the middle disk simultaneously. Scale the stored coefficients back to unit powers of $\alpha$ after each solve. A change of the requested step preserves both physical coefficient functions before solving again.

[script](https://github.com/Rogerhu12/math-research-public/blob/b64d5ad1a00633e48b3b16a140665375c12fba21/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b64d5ad1a00633e48b3b16a140665375c12fba21/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48922289595. Input annulus/bend-2.npz SHA-256 e005a41dd989ee748b66c45aa2170526e25301ec06d5f5a38982c8437cb537e3 from archive 16594416172 SHA-256 31181a3e560703a630d54eb47c5f29383cdd1ca24be4e65ee4eafab9589e79fe. Output archive 16594704561 SHA-256 f863ab3edfab0df0036c4b9e375372a236a29f17e199fe517ecbc0a9096d6c5f. accelerated-0.npz SHA-256 523bee7d24e0d40c457972aee26b9c05d07a8bd52b4d5225a170a4957ce06a43, accelerated-1.npz SHA-256 d65b62ed16a108f17807519b8839b0fdf894ece71e87ff0586eb9e411339ba09, accelerated-2.npz SHA-256 f646536b407735c055090e29eaaecda7467b1a562802d045bf8d83fb7cccc3f1. 

The common tensor in each line is induced by the corresponding middle position. Use the checking offsets, 175 angular sites and radius 0.29869. The final two columns check the entire sampled excursion including its last point.

|requested|achieved|checked steps|largest remote metric|largest focal on original three|normalized linear|metric over steps|focal over steps|
|---:|---:|---:|---:|---:|---:|---:|---:|
|0.020000000|0.020000000|41|0.00067872124|1.0098618|0.024891269|0.00049266431|1.0260665|
|0.035000000|0.027500000|46|0.00068967849|1.0081508|0.019887336|0.00053929197|1.0197554|
|0.060000000|0.038875000|46|0.00059109408|1.0167561|0.011994655|0.00043665414|1.0177623|

Individual reports.

- audits-0.json SHA-256 e9e2b59b209d9629373d8f758010176a603cd71833994e4afcc5729aa7d8eb58, invalid checked amplitudes 0.
- audits-1.json SHA-256 9045f9425a0f37ba625df4f0aeb4e919669fcc4c17b2ef18488fadcce23185ce, invalid checked amplitudes 0.
- audits-2.json SHA-256 91ee2caceca73077297a8f4b31ba58d83d1d949ffbad7765920dbeb25ae3e7d2, invalid checked amplitudes 0.

Worst of the minimum relative directional discrepancies 3.1409027e-8. The final full step has focal ratio .99902333, but the middle position itself reaches 1.01675614 and the excursion reaches 1.01776228 at $\alpha=.014578125$, $v=.0159695$, $\phi=.139119892$. This is three eighths of the realized excursion. The opposite waist pair is separated by a half-chord change .8977957 and the sampled initial radius is 1.493114. Retain both parity fields, include that intermediate amplitude and another at .72, and introduce the missed spatial sites. A decrease in the linear residual alone does not suffice for the tube.

## A symmetric comparison moving all nineteen physical controls

**Numerical evidence.** [script](https://github.com/Rogerhu12/math-research-public/blob/8476e7f24e96aa84e99c369c94c4b52d523ab498/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8476e7f24e96aa84e99c369c94c4b52d523ab498/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48920809610. Start from the actual nineteen Cartesian control positions of the degree-eighteen path. Previously each center row was fixed. Here vary every physical control, including the middle one. In the center project the physical increment onto its quarter-symmetric subspace. If $s_l=(-1)^l$ replace the horizontal pair at frequency index $l$ by $(u,s_l u)$ with $u=(X_l+s_lY_l)/2$, delete the odd-index vertical entries, and delete the odd-index turns and logarithmic anisotropy increment. This is a self-adjoint projection in these coefficient coordinates, so apply it also before mapping the adjoint through the transposed triangular preconditioner. Reconstruct the other half by the material quarter shift and the opposite spatial rotation. The temporal interpolant acts on the actual positions.

For fitted physical controls $P_0,\ldots,P_{18}$ set $G_i=P_i^*e$. At each stage use the single comparison
$$
 g=(1-\rho)G_9+\frac{\rho}{18}\left(\tfrac12G_0+\sum_{j=1}^{17}G_j+\tfrac12G_{18}\right).
$$
The stage weights are $.25,.3$. No material sampling enters this definition. In fact if the derivative of the movie in a fixed material frame is $\sum_{l=0}^{18}A_lT_l(1-2t)$, the second tensor in this mixture before multiplying by $\rho$ is
$$
 A_0^T A_0+\tfrac12\sum_{l=1}^{17}A_l^T A_l+A_{18}^T A_{18}
$$
by discrete cosine orthogonality. In particular the last weight differs from that of the continuous arcsine mean. For a simple eigenvalue $\lambda$ of $(G(t),g)$ with vector $u$ of unit $g$ length, differentiate as $u^T(dG(t)-\lambda\,dg)u$. Accumulate the second term over all sampled times before distributing it to the contributing physical positions with their fixed weights. In the mirror contribution reverse the angular index and change the sign of the mixed metric entry. The optimization changes the metric as well as the positions. At verification the metric of each saved movie is held fixed for all times.

Input annulus/half-0.npz SHA-256 cfaec9eb745fab83e8235c5968d469f4013e6a941ac4bf03dbea0b625c0bc89c from archive 16587564723 SHA-256 c4c2c45b0ce1954768a1cfad3ce4f6ac37fec9dbef9da679c8b2bd8142b0ee81. archive 16596120587 SHA-256 138e35a1b0a1548a5aac4790e68ff0c4844bc5384325d1a6a51aa47351f7b0c1. half-0.npz SHA-256 5cb84b8fc3abd28e11c5b16122ab0d2e13d49b595ab665622962ad1bd54420c9, half-1.npz SHA-256 4f31c7ca366914fb6c0b71edda684302ec00936b03aee2e17c423fd1d5452e20. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|240|0.00265049051|0.973662840|0.128656044|1.49386064|
|2|302|0.00218628467|0.971823955|0.124119417|1.49371169|
|3|300|0.00248279056|0.978085863|0.120321126|1.49385288|
|4|370|0.00201222814|0.975057333|0.119115974|1.49365115|
|5|380|0.00181387926|0.974079480|0.119351703|1.49354763|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|325|0.00218226672|0.00000000, 0.299143114, 0.112632926|1.00890706|1.49374052|0.897996201|0.886107134|
|1|325|0.00181334903|0.00000000, 0.305037114, 0.112632926|0.986422244|1.49354272|0.898091197|0.886829839|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.153461200, 0.426792192, 0.916666667)$. The minimum divided vertical speed is 0.0339378955, the minimum divided area is 0.474831770 and the minimum sampled cylinder margin is 0.0772287139. 
The maximum over the local best relative directional differences is 2.51019e-8. The last finite free-comparison window is 0.00175074045 to 0.00175076045, with active pair sampled at 0.000000 and 0.1296296. 
The two changes of central coefficients have norms .03663481 and .02826582. Comparing to the new middle disk alone on each independent grid gives .0022228904 and .0020395863 respectively. Thus for the final physical object the free comparison sample above leaves relatively little room for further improvement by changing only the comparison. With the prescribed .30 mixture, the separate degree-eighteen check on 64296 sites with subdivision parameter 648 saw .00181365742 near $t=1$, $v=.302337662$, $\phi=1.45934358$, and focal ratio .98556971 near $t=.05210102$. The motion and reference both changed from the input. No continuum or fixed-input convergence assertion is made. Next compute physical chords for the moved fields with the same .30 metric.

## Radial extension through twenty nine clocks of the scaled physical family

**Numerical evidence.** Use the actual [116 ppm five poses](../results/R940-five-scaled-closed-spheres-with-a-single-full-metric-at-116-ppm.md) with the same shared scale. Apply the [joint metric recursion](../results/R940-the-five-physical-disks-determine-one-analytic-metric-by-minimizing-every-successive-position-coefficient.md) to the five first spans through order thirteen in $u=v/.008$. Hold this new order-thirteen middle metric fixed in the comparison. At the turns interpolated linearly from 0 to 9 and 9 to 18, in fourteen steps each, start the new position from only its waist two-jet and use the single prescribed metric recursion. The other half is given by conjugacy. These are 29 first-half clocks. We did not adjust the comparison to match the truncation order of the moving maps. In particular this is a different reference inside the collar from the unmodified middle disk used for the 116 ppm whole disks.

Use [script](https://github.com/Rogerhu12/math-research-public/blob/f944f7424b4de1899ae70a609a7922f85286574f/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f944f7424b4de1899ae70a609a7922f85286574f/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48923314987. Input annulus/pivot-1.npz SHA-256 8559010450def5b7131a7cc39d0963eb1c315e3675a1effb920adb5bdf9761cb from archive 16593348102 SHA-256 938cbfa22588e1da84eaf00f0fabbae519f0f3ce92e03f538530816aa1f28509. Output archive 16594933361 SHA-256 edbe25e99a3e4b844779acb06f5bbcd1e962d1c56a541c13161895623d2ed044, clocks.json SHA-256 2c1b1d211f8dad2c8e74d2ad0d461cf84d57307260c9b5b58904d4f7cdeb49b1. For each width the relative spectral peaks below use 385 angles including both axes and 75 radial points up to that width. The angular Taylor order for the recurrence is 35 at precision 225, with double precision evaluation of the output series. The last column uses order 13.

|width|5|7|9|11|13|focal ratio|
|---:|---:|---:|---:|---:|---:|---:|
|0.03125|1.20947e-9|1.36932e-11|1.49881e-13|2.44249e-15|2.44249e-15|0.981425|
|0.0625|3.67092e-8|1.66238e-9|7.27831e-11|3.46170e-12|2.12387e-13|0.981425|
|0.09375|2.65273e-7|2.70490e-8|2.66570e-9|2.88244e-10|3.89050e-11|0.981425|
|0.125|0.00000106700|1.93832e-7|3.40753e-8|6.63252e-9|1.55842e-9|0.981425|
|0.1875|0.00000747120|0.00000309583|0.00000124549|5.55008e-7|2.77375e-7|0.981425|

At width $3/16$ the worst metric sample at order thirteen is at the original inner position on the right edge at $\phi=.07772169$. The divided vertical speed exceeds .9609, the unscaled cylinder margin .19504 and the focal ratio peaks on the waist. The ratio between successive truncations need not stay below one at higher orders or larger widths. This verifies the observed improvement through the missing intermediate waists on a fixed positive strip. The new cap data and the return have yet to be solved.

## Adding fifteen knots without changing either boundary basis

**Numerical evidence.** [script](https://github.com/Rogerhu12/math-research-public/blob/1ec5c225704fa8c75d0f98e2905786e4f7b2ce20/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/1ec5c225704fa8c75d0f98e2905786e4f7b2ce20/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48913230701. Transfer the degree-eighteen Cartesian family to 44 body rows and angular index 26. Keep the old endpoint B-splines for the second derivative terms at both ends so the change of the new first and last interior knots does not itself alter these terms. Insert the new knots into the body exactly, pad harmonics by zero, and keep reading the old central metric directly. The rows grow from 2273 to 4235 coefficients. Independent transfer discrepancies for the six spatial jets in order are bounded by $6.67\cdot10^{-16},4.33\cdot10^{-15},1.34\cdot10^{-15},2.39\cdot10^{-13},5.69\cdot10^{-14},1.14\cdot10^{-13}$.

Input annulus/half-0.npz SHA-256 cfaec9eb745fab83e8235c5968d469f4013e6a941ac4bf03dbea0b625c0bc89c from archive 16587564723 SHA-256 c4c2c45b0ce1954768a1cfad3ce4f6ac37fec9dbef9da679c8b2bd8142b0ee81. archive 16594768904 SHA-256 ff9a33fa854551057c64367a76e8fd4e04d58b9aff56b3d4deb5e54a0cfa06e8. half-0.npz SHA-256 e122563819afa409bb2628ea0c98611081238742f6e21153f380af9f40afa564. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|405|0.00261116822|0.972384064|0.120728822|1.49378963|
|2|491|0.00209899088|0.973331461|0.120201016|1.49358688|
|3|424|0.00192265849|0.973364068|0.119455602|1.49354118|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|289|0.00193262755|0.00000000, 0.229306069, 0.177395265|1.04322962|1.49353507|0.898076270|0.884534205|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.00123605600, 0.0843110384, 0.420138889)$. The minimum divided vertical speed is 0.0540218159, the minimum divided area is 0.473079287 and the minimum sampled cylinder margin is 0.117689537. 
The maximum over the local best relative directional differences is 6.76394e-8. The last finite free-comparison window is 0.00176490066 to 0.00176492066, with active pair sampled at 0.8680556 and 1.000000. 
On the second grid of 96114 sites with time subdivision parameter 558 the degree-eighteen check found peak .001933861 and focal ratio 1.04120 at $(t,v,\phi)=(.58127414,.001356432,1.490970355)$. This is an actual interior first-span problem for the candidate. The two grids both expose it even though the optimizer saw a focal margin. Rescue requires the narrow angular and radial contact together.

## The actual interior focal contacts and the accelerated motion

**Numerical evidence.** Use the previous amplitude .038875 and its actual first and second variations, then vary them again in conjunction with the physical middle and the two remote positions. Include actual fields at fractions .375 and .72 in the equations, rebuilding the waist jets rather than interpolating their first derivatives. The focal maximum of the preceding object at .375 of the old step was above one. These are reoptimized objects.

[script](https://github.com/Rogerhu12/math-research-public/blob/f68fee098aa11f08c7675a7ed6eee81517ca42a0/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f68fee098aa11f08c7675a7ed6eee81517ca42a0/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48924608076. Input annulus/accelerated-2.npz SHA-256 f646536b407735c055090e29eaaecda7467b1a562802d045bf8d83fb7cccc3f1 from archive 16594704561 SHA-256 f863ab3edfab0df0036c4b9e375372a236a29f17e199fe517ecbc0a9096d6c5f. Output archive 16596520430 SHA-256 517f54a40b92b63793b8052d5e5223855a209eefbce64bf132b828c3968bd987. accelerated-0.npz SHA-256 cc92b2bccc117ed2656260771d3eaf928dfcd4c55e62da1f9f9f0aa7538982d4, accelerated-1.npz SHA-256 d034b81b0b627541c08c1d15139870517d8e43eab5323d1098b95c0f9f0e972f. 

The common tensor in each line is induced by the corresponding middle position. Use the checking offsets, 259 angular sites and radius 0.29869. The final two columns check the entire sampled excursion including its last point.

|requested|achieved|checked steps|largest remote metric|largest focal on original three|normalized linear|metric over steps|focal over steps|
|---:|---:|---:|---:|---:|---:|---:|---:|
|0.038875000|0.038875000|46|0.00073944801|0.98437409|0.014405829|0.00054786797|0.98247828|
|0.043000000|0.043000000|47|0.00078148511|0.98207891|0.013125431|0.00055337734|0.98139568|

Individual reports.

- audits-0.json SHA-256 0845ec6933dba3a6bf365f92c1791f7e099d1f302f8b471c364df421ad26ea7c, invalid checked amplitudes 0.
- audits-1.json SHA-256 190f8eae6b03c0911716092b7ac9b9f68a5dfd07143224fef35d036a4ae69ef7, invalid checked amplitudes 0.

Worst of the minimum relative directional discrepancies 1.2361151e-8. For the second output the largest sampled focal ratio along the new central motion occurs at $(v,\phi)=(.023334,1.53744415)$, and the largest metric discrepancy along it at $(.02980459,.63984625)$. The end disks give a marked half-chord difference .89778909 and initial radius sample 1.49311248. The original sampled interior focal excess is gone on the audit, with some increase in the relative metric error. The unmeasured portions of the time continuum include the large gaps between this central portion and the remote disks. Check an actual polygonal interpolation of the physical positions of the central portion separately, retaining the new tensor.

## Whole sphere computation with a moving curvature trace

**Numerical evidence.** Use the [two-potential inversion](../results/R940-two-scalar-fields-and-one-polynomial-gauss-equation-on-the-whole-material-sphere.md) with $f=C^2+z^2U$ and $H=1/C+V$. The scalar harmonics for $U$ have even degrees through $d-2$ and azimuthal order divisible by four. The seven fields $V$ at equally spaced half-clock nodes have even degrees through $e$ and even azimuthal order with the two mirror symmetries, and the middle field also has diagonal symmetry. Use linear interpolation between the fields, and reflect the remaining half-clock. Prescribe the actual turns of the hyperbolic belt as targets at the equator. Report the magnitude of $E_f=f(\det S-K_g)$, the absolute discrepancy of transverse curvature on the rim, the quarter-turn integral discrepancy and $R$ times the greatest absolute principal curvature of the proposed form. The independent check uses 79 half-clock nodes and a higher spatial quadrature.

[script](https://github.com/Rogerhu12/math-research-public/blob/6260d6551655fc5e266be00694ce827dcd358f9c/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/6260d6551655fc5e266be00694ce827dcd358f9c/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48926691683. Output archive 16596058097 SHA-256 52d875e55159e57754b44209473f0cb531fb7cd2c1c5eed870810efddb5db140. scalar-0.npz SHA-256 b74f3d8efd207404262a3224caae13ab9afba787c9a8cf8443d43b759835f88d, scalar-1.npz SHA-256 ac62e5db00ae42e59f64b76d97f50b252d3dbad292705110f4a77e5de6a9ef16, scalar-2.npz SHA-256 baa4555fa6e24998180dba4da2205914e42b9d21b63a6f65324149aac4fbe90f. 

|degrees $(f,H)$|variables|max $\mathopen{}E_f\mathclose{}$|rms|max rim error|max period defect|minimum turn|focal ratio|range of $f$|
|---|---:|---:|---:|---:|---:|---:|---:|---|
|8, 10|144|0.46881368|0.091111766|0.36140865|0.0011209001|-0.28700801|1.0321824|1.0976753 to 10.517807|
|12, 16|307|0.26301979|0.051506867|0.0045376715|0.00039614142|0.088395938|0.97370622|1.0976753 to 11.305759|
|16, 20|452|0.22410107|0.039061349|0.0048249330|0.00050922722|0.088463388|0.97361465|1.0976753 to 12.399299|

The largest best relative derivative difference over both directions and all stages was 3.2048859e-8. The first basis cannot represent the full turn law. The last peak occurs near $(t,z,\phi)=(.474359,.726553,.770854)$ and the RMS remains appreciable. The equatorial turn still fails the quarter-period test, even for the best result. No closed-surface metric estimate follows from these values at the requested tolerance. Next eliminate the dominant equatorial modes and adapt the transition in time.

## Solving the equatorial period before fitting Gauss

**Numerical evidence.** Return to the actual last mean curvature fields from the first spherical solve. For the current metric the equatorial trace matrix $M$ is affine in its coefficients, since $f=C^2$ along that curve. Compute its cosine coefficients from zero through the full mean-curvature cutoff. For proposed rows $V$ replace them by $V+WM$, with $W=(Q-VM^t)(MM^t)^{-1}$ for the requested rows $Q$ after removing the constant offset. This update uses linear solves. It includes the derivative of the changing metric in the optimization. Interpolate the corrected fields on each quarter by cubic splines, preserving the prescribed piecewise linear lower trace coefficients. The higher trace coefficients are still charged. Check 103 half-clock samples on a finer spatial grid.

[script](https://github.com/Rogerhu12/math-research-public/blob/328c9a439f0345616197c1ccc919e369e444bf57/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/328c9a439f0345616197c1ccc919e369e444bf57/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48927686256. Input annulus/scalar-2.npz SHA-256 baa4555fa6e24998180dba4da2205914e42b9d21b63a6f65324149aac4fbe90f, archive 16596058097 SHA-256 52d875e55159e57754b44209473f0cb531fb7cd2c1c5eed870810efddb5db140. Output archive 16597115478 SHA-256 e8c57b1adf582037241981b9de5366385310af6c6bf79d83d39959d6cd2c8af1. scalar-0.npz SHA-256 ec184141d0e44022e29ab224043c6b16305128423a22e936bb238aacce76d5eb, scalar-1.npz SHA-256 d216c4f104f2026f1320d149e500a9d0414006c03e0ffcd57a45cf5c0e55c78b, scalar-2.npz SHA-256 793f9303fdd3a5a2083aac1920f114e16a2630fd3be4ac0104403a3f55d0b749. 

|degrees of $f,H$|area|maximum absolute $f E$|RMS $f E$|maximum absolute $E$|maximum turn period discrepancy|maximum rim curvature error|focal ratio|
|---|---:|---:|---:|---:|---:|---:|---:|
|16, 20|36.515506|0.21104845|0.036549658|0.12726966|8.6597396e-15|0.0000081785816|0.97505516|
|20, 26|37.164981|0.16392225|0.028199130|0.10989957|4.6629367e-15|0.0000013391217|0.97505565|
|24, 32|37.675724|0.18456381|0.023100638|0.096580352|6.8833828e-15|0.0000016570550|0.97505562|

Here $E=\det S-K_g$. The worst best relative directional derivative discrepancy is 3.013e−8. The largest last $|E|$ occurs at $t=.25$ on the equator at longitude zero. The weighted peak near $(.485294,.794784,.774785)$ remains large and rose on the last refinement. The small rim discrepancy is only a condition on a curvature trace. These runs change the metric, so they cannot establish fixed-metric convergence. The increasing total area also needs testing against the available initial diameter and reach before using these fields for a reconstruction.

## Two separately optimized physical disks on opposite sides of disk nine

**Numerical evidence.** Start from the [five scaled physical spheres](../results/R940-five-scaled-closed-spheres-with-a-single-full-metric-at-116-ppm.md). Introduce two extra copies of the inner disk in separate position blocks, supplying their first turn coefficients as new unknowns. Price the complete fields with distinct target first turns, changing their separation at each stage. Free the other pose fields and the common scale, pole determinant and waist Gaussian curvature in the same joint solve. Each output uses one full tensor induced by that output's actual middle surface. The packed length is 15570. The two reflected copies of the new disks give nine positions in total. They do not supply the interpolating motions automatically.

[script](https://github.com/Rogerhu12/math-research-public/blob/a046a9aa1dfd3c1018f20656a0311591f7bb85b5/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a046a9aa1dfd3c1018f20656a0311591f7bb85b5/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48923701320. Input annulus/pivot-1.npz SHA-256 8559010450def5b7131a7cc39d0963eb1c315e3675a1effb920adb5bdf9761cb, archive 16593348102 SHA-256 938cbfa22588e1da84eaf00f0fabbae519f0f3ce92e03f538530816aa1f28509. Output archive 16597482992 SHA-256 ba7284d771701f643829c8dfe27190f310b0ea989d9562824705db894afaba87. pivot-0.npz SHA-256 a66d32b2df352665305a4ef4d1f12639efac0e403176e1042c4116c913b4479a, pivot-1.npz SHA-256 469d730cdfe506b243afb25ad1173087aec99053f16b55fa4f7dda951a072e72, pivot-2.npz SHA-256 b49dccd927f5e3b64eafb1277590270c47b0978ccb9463fbeea7a1e12f49eb73, pivot-3.npz SHA-256 aa29e34ca32b6e2b19851818390ee48db5504eb0cee137742ba3e32bc528fffb, pivot-4.npz SHA-256 0c6abc4ad551e2c1bd25681901cd5465aa415f6798281731481a9661becf136c, pivot-5.npz SHA-256 1f5382fba640b4a80c59955efec905ee288f44d7e016827b37665f4d37d28388. 

Use the separate angular check with azimuth parameter 247 and the 23 offsets per radial interval. Report the achieved first turns, the greatest directional error and greatest focal ratio across all disks and the initial radius and opposite-pair difference on the initial waist.

|output|lower turn|upper turn|max relative error|max focal|initial radius|waist difference|
|---:|---:|---:|---:|---:|---:|---:|
|0|0.887390624|0.907857373|0.000195195207|0.993829197|1.49295954|0.897359220|
|1|0.863645266|0.924383828|0.000363745186|0.995710232|1.49301121|0.897901355|
|2|0.821837441|0.958217769|0.000459924448|1.07076278|1.49305074|0.898266778|
|3|0.745883331|1.01116476|0.000454893844|1.12228445|1.49308247|0.896824812|
|4|0.614593704|1.06490683|0.000451198011|0.992262553|1.49307979|0.896834269|
|5|0.463447421|1.12154842|0.000460649604|1.00365548|1.49308413|0.896832603|

Worst best relative derivative discrepancy 6.65220228e-8. The fourth and fifth columns select output 4 as a wider successful sample after two focal excursions. Its scale is .952793394541. The waist differences at first turns .61459370 and 1.06490683 are .34473228 and .64767470, straddling .52855267 at the original inner turn. Check this object in intervals. Output 5 has a further useful separation but the outer additional disk violates the focal test on the audit. Retain that object for a joint repair with more intermediate physical fields.

## Reconstructing both actual planar traces in the whole sphere fit

**Numerical evidence.** Return to the degree $(24,32)$ output of the hard turn fit. On a geodesic fixed by either material mirror the transverse connection and mixed normal entry vanish. Use increasing latitude $v$, density $b=\sqrt f$, radial curvature $l=H+B_{11}/f$ in the round orthonormal convention and $\theta(v)=\int_0^v b l$. The two position coordinates are
$$
       x=x_0-\int_0^v b\sin\theta,\qquad z=\int_0^v b\cos\theta.
$$
Compute the two $x_0$ from the actual waist turn. The end $x$ must vanish, the two heights must agree and the angle should be $\pi/2$ on the increasing branch. The tangent ball budget at the initial position is the maximum of $R+|(x-R\cos\theta,z-R\sin\theta)|$. Charge these quantities, $\cos\theta$, $x-R\cos\theta$ and an area target simultaneously with the old terms. The last area targets 30 and 29.5 are steering choices. They are not necessary cutoffs. Differentiate the angular and radial integrals in the same objective.

[script](https://github.com/Rogerhu12/math-research-public/blob/be5541fc9a922a8e36e6a07803a5ac3966c580ac/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/be5541fc9a922a8e36e6a07803a5ac3966c580ac/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48928693394. Input annulus/scalar-2.npz SHA-256 793f9303fdd3a5a2083aac1920f114e16a2630fd3be4ac0104403a3f55d0b749 from archive 16597115478 SHA-256 e8c57b1adf582037241981b9de5366385310af6c6bf79d83d39959d6cd2c8af1. Output archive 16597802284 SHA-256 0cdf275fae92f765cceb3e87421e940d415a50d05a33f9e8e4784deb0f01655d. scalar-0.npz SHA-256 06d7b932e5bf31406abb7a4e939b5528c65dd4a04497340f97a8e7dd1563a0f1, scalar-1.npz SHA-256 78395f105ddcd293924d2a937ecc4b0781a8fb1ef69e1948411f0ae513aae97e. 

The original proposed meridian length was 3.2724560. At time zero its two integrations give heights 2.3816495 and 2.3802701. This misses the initial radius budget badly despite the small rim errors. Here are the independent values for 79 half-clock samples (and the listed time-zero ball test) after changing the metric and the fields.

|degrees|area|meridian length|ball budget|pole horizontal error|height mismatch|turn error|peak absolute Gauss error|focal ratio|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|24, 32|25.704041|2.2656010|1.5295951|0.030771437|0.017546295|0.030170505|0.59028972|1.0353776|
|28, 36|26.374769|2.2767423|1.5031814|0.027409120|0.012306471|0.033665835|0.58948033|1.0258988|

The worst best relative derivative discrepancy is 1.407e−7. The last waist trace error is below 7.969e−7 but the initial ball still exceeds 1.49345 and the proposed form exceeds the focal threshold. The minimum cosine was about −.0335914 and the sampled signed cylinder margin reached −.017010. The spatial $|E|$ peak is at time zero near latitude coordinate $z=.0879491$ and longitude zero. Reducing the radius excess here substantially worsened Gauss. These are two actual transported plane curves per time. No intervening surface or pole closure is inferred from them. Continue with the integral position defects for the full range of longitudes.

## Separating the turn domain in the scaled physical solve

**Numerical evidence.** Continue the previous five disks after opening the domain for transient turn trials. Keep the lower turn penalty at .047, requiring .022 for trial evaluation. Fit the actual five positions and their common scale and use the metric of the new middle position. The derivative checks use the full objective before curvature corrections.

[script](https://github.com/Rogerhu12/math-research-public/blob/f1519b64f508e3e3afaa2184675f8a6c90ae713e/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f1519b64f508e3e3afaa2184675f8a6c90ae713e/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48924537590. Input annulus/pivot-0.npz SHA-256 3280b8a0f529c31af6c141fcc121c8592d22137414169dee6eceda155f13c1da from archive 16594689709 SHA-256 a49099a84de99c2d705d8c909104ac6bd9f2fe33ec99577334f80e2e812e251b. Output archive 16597598153 SHA-256 a3ebb4fb0a46a86af667f82e0815cf944d053fb2e5a916adfabdd909cf167c8d. pivot-0.npz SHA-256 09739b4db0a7b45cf57c40aee798e5d34f68b3c753e806f7bfb98d72c7d01129, pivot-1.npz SHA-256 7442f440f3364199756dea97867fc3c75685aedf8080d0a3b83676fd350e55ac. 

|output|scale|max directional discrepancy|max focal|initial radius|waist difference|
|---:|---:|---:|---:|---:|---:|
|0|0.9649516477|0.00006767253138|0.9864655566|1.492949717|0.8964362298|
|1|0.9634653049|0.00004303274227|0.9891750440|1.492944585|0.8964345790|

Independent check with angular parameter 294 and 23 offsets per span. Worst best derivative discrepancy below 1.627e−7. The peak in both rows is on the inner disk near $(v,\phi)=(.03120476,.09504386)$. In the second row the initial disk has maximum .00003599123 and its best sampled orbit has lower estimate .8964360177. The first turn profile has minimum sample .04697490. The full interval calculation uses this second output. The decreased discrepancy applies to five positions with changed metric. It does not bound the time gaps or imply convergence at fixed parameters.

## Moving all turn laws with the common scale and nineteen actual positions

**Numerical evidence.** Use the same input as the 66-chord physical construction but return to the nineteen physical controls. Fit the common scale, pole curvature parameter, the shared angular waist acceleration law and the individual turn laws as well as the heights, pole anisotropies and complete body controls. Use the Cholesky factorization at the controls as preconditioner, then price actual position interpolation at intermediate times as well. The 17475 unknowns include the middle surface. At each evaluation use the tensor induced by that same new middle. The position of the interpolant is the degree-eighteen polynomial at the cosine-spaced nodes. Clock and space derivatives are not substituted for the metric at any time.

[script](https://github.com/Rogerhu12/math-research-public/blob/85388fdf2d33349af0dad64de1f9f13469abf15e/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/85388fdf2d33349af0dad64de1f9f13469abf15e/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48922065840. Input annulus/half-0.npz SHA-256 cfaec9eb745fab83e8235c5968d469f4013e6a941ac4bf03dbea0b625c0bc89c, archive 16587564723 SHA-256 c4c2c45b0ce1954768a1cfad3ce4f6ac37fec9dbef9da679c8b2bd8142b0ee81. Output archive 16597358741 SHA-256 4e03847040e1dafb10e12476b5b2f5bf006406f782acb86ef4031ab3cee4fb50. arrow-0.npz SHA-256 b3a3f8f606dc4bd6ad3b39da82978c3feff87a270d210ffe30f0daf12a2b9efb, arrow-1.npz SHA-256 4fd589b749721cd9946b02ea73830fa95011a58011364a0a6be2f33c584fe8f4. 

An independent grid uses 181 half-clock values, 175 angular values and 420 radii.

|object|maximum relative error|focal ratio|initial radius|marked sample|scale|
|---|---:|---:|---:|---:|---:|
|input|0.00195143580|0.989235250|1.49354231|0.898091732|1.00000000|
|0|0.00143301350|0.998531709|1.49361974|0.898049396|0.987508892|
|1|0.00133759710|0.985632216|1.49359723|0.898078776|0.984072370|

The last peak is near $(t,v,\phi)=(.22768048,.15094305,.50242616)$ and the largest focal ratio near $(.18874268,.98,.59190190)$. Minimum divided vertical speed and cylinder margin were .07683065 and .14816033. The best relative derivative check at each stage differed by at most 8.40295e−8. This improves on the actual input trajectory on the same audit. It changes the metric and maps, and neither the full time and spatial cover nor fixed-metric convergence follows. Use the second field to select a new affine chain with the same middle reference.

## Physical chords after the turn and scale fit

**Numerical evidence.** Take the 19 physical positions with free turns above. Fit a discrete clock on denominator 4320 by forming all Cartesian first derivatives in the same central orthonormal frame. At each trial step use the five interior Bernstein controls of the lower matrix test on five equal time subintervals. Retain 94.5 percent of the successful jump rounded down, except for the final step to the middle. This is a schedule selection, so it requires no monotonicity theorem for unsuccessful jumps.

[script](https://github.com/Rogerhu12/math-research-public/blob/5af9d910e426149b060eded966408bfbf2ac05b0/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/5af9d910e426149b060eded966408bfbf2ac05b0/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48932806414. Source annulus/arrow-1.npz SHA-256 4fd589b749721cd9946b02ea73830fa95011a58011364a0a6be2f33c584fe8f4, archive 16597358741 SHA-256 4e03847040e1dafb10e12476b5b2f5bf006406f782acb86ef4031ab3cee4fb50. Output archive 16599965565 SHA-256 37f78bcbff7d1f3bdfa8c15d395932b11f14f705b632f7bf4cdc2a239ac73797, limits.json SHA-256 21ff9a586f50751e01265b1e5323cb451f7c9bb5ab0cb2650af0e3863cc829b3. The separate evaluation on 95340 sites per independent disk used seven physical times per chord including the ends, plus all five interior controls.

|selection target|full chords|peak Gram|peak mixed loss|peak focal|
|---:|---:|---:|---:|---:|
|0.0014|90|0.00143541140|0.00144045281|0.985258493|
|0.00145|84|0.00145807616|0.00146424696|0.988266197|
|0.0015|80|0.00148605235|0.00149324240|0.985033984|
|0.00157|74|0.00154243769|0.00155888077|0.991062324|

Take the second row. Its largest mixed loss occurs around $(t,v,\phi)=(.22476852,.15329211,.50750933)$. Its initial radius sample is 1.49360357 rounded up and its least divided vertical and cylinder margins exceed .06681 and .14738. The first-half grid is $(0,26,119,202,270,342,403,455,513,565,618,678,739,794,849,900,949,993,1034,1075,1116,1155,1192,1229,1270,1312,1355,1398,1444,1493,1543,1591,1637,1684,1726,1770,1820,1871,1925,1981,2039,2105,2160)/4320$. The ensuing enclosure uses this grid unchanged, the central disk as the metric, physical scale included and tube radius .29885. No claim on whole cells follows from this table.

## Seventeen whole maps after the waist repair

**Numerical evidence.** Apply the [degree fourteen repair](../results/R940-all-nine-turns-admit-a-single-degree-fourteen-waist-repair-through-the-full-clock.md) to output 5 of the previous nine-position calculation. Release the shared waist curvature again in the fit. Add four new physical maps, initially at the positions 4,9,14,18. Give these independent parameters including their first turn harmonics and separate them by continuation. Penalize the second principal curvature at 401 points of the equator including the ends, as well as the focal constraints on both caps.

[script](https://github.com/Rogerhu12/math-research-public/blob/eb0f8d5d9d1c2079766b7ba762477e2dd6704178/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/eb0f8d5d9d1c2079766b7ba762477e2dd6704178/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48932042987. Input annulus/pivot-5.npz SHA-256 1f5382fba640b4a80c59955efec905ee288f44d7e016827b37665f4d37d28388, archive 16597482992 SHA-256 ba7284d771701f643829c8dfe27190f310b0ea989d9562824705db894afaba87. Output archive 16600086573 SHA-256 fad7e5d01e0619bb986432f6276e5362b39d607fcd2115370d8d4a848a382ea7. pivot-0.npz SHA-256 5352de18a8e5981cb7695ca0aac72372bfe3682e594ccdc8418ecf61192cdd37, pivot-1.npz SHA-256 1d7aec3ae76015ad6b416694e9e05d175a41e206af492d07471ebe2d42379023, pivot-2.npz SHA-256 1388323d76e3cb3203f8f2855ca7c27efa2916aa1fb7f794fbce820b4aa6940b, pivot-3.npz SHA-256 3ad625aa350f0408b60da92c38245fff10f91a4bc0d835a37107c69ffc2c0f6a. 

On the separate spatial check use angular parameter 247 with extra witnesses, 23 offsets in each of the 42 spans and $R=.298648$. Every row uses its own moving central disk metric.

|output|scale|peak relative Gram|max focal|initial radius|waist change|least turn|
|---:|---:|---:|---:|---:|---:|---:|
|0|0.9422192182|0.0005863642570|0.9866213599|1.493098784|0.8968332138|0.06377864300|
|1|0.9392463634|0.0006476910781|1.000674510|1.493099991|0.8968331363|0.06380962475|
|2|0.9369198191|0.0007512514899|0.9833209860|1.493096953|0.8968323772|0.06371763874|
|3|0.9323334139|0.0006399808500|0.9878004224|1.493079664|0.8968304699|0.06365641228|

Final first harmonics in order $(0,2,4,6,9,11,14,16,18)$ are approximately $(1.38825819,1.23825200,1.12113460,1.01039932,.89914488,.68126983,.46354220,.23167771,0)$. Maximum of the best directional gradient discrepancies below $5.06\cdot10^{-8}$. The small peak at the nodes leaves a substantial interpolation problem.

On a separate symmetric angular grid with nine offsets per span, take time intervals proportional to the root mean square change in the two first derivatives in the divided coordinates, followed by the reflected sequence. Check the straight position chords and a natural cubic spline of **positions**, at fractions .167,.37,.5,.683,.849 in each interval. For the last output the half-clock knots are approximately
$$
 (0,0.0722366414,0.124250117,0.169910283,0.212555651,0.288732469,0.35926477,0.431685755,0.5).
$$

|output|peak chord error|peak cubic error|peak cubic focal|
|---:|---:|---:|---:|
|0|0.0493202989|0.0269789508|2.40912500|
|1|0.0320951421|0.0204044751|1.26747547|
|2|0.0183954580|0.0130429293|1.12903212|
|3|0.0171426464|0.0118022349|1.17667164|

The last cubic has its largest sampled error between positions 0 and 2, at fraction .37 near $(v,\phi)=(.050006,.105187)$. Its worst focal value is between 9 and 11 at the equator and the second mirror. These are failures of the tested interpolations. The spatial enclosure is being run separately for the actual seventeen maps with no assumption about a connecting spline.

## Nested spatial correction with the entire middle disk frozen

**Numerical evidence.** Use exactly $g=F_{18}^*e$ of the [49.5 ppm five-position theorem](../results/R940-five-full-thick-spheres-with-one-center-metric-at-49-5-ppm.md), from the input to [script](https://github.com/Rogerhu12/math-research-public/blob/b43b1af88ee7ebb43908f59ac070ed910453f7e3/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b43b1af88ee7ebb43908f59ac070ed910453f7e3/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48932260532 generated by [script](https://github.com/Rogerhu12/math-research-public/blob/f1519b64f508e3e3afaa2184675f8a6c90ae713e/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f1519b64f508e3e3afaa2184675f8a6c90ae713e/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48924537590, pivot-1.npz SHA-256 7442f440f3364199756dea97867fc3c75685aedf8080d0a3b83676fd350e55ac. Keep all five times, the whole middle disk, every raw coefficient, length, scale, waist and polar data. On each of indices $i=0,9$ add a position correction to the original formula. Reflect the two corrections to the other half by the same quarter action as for the input.

Use degree five clamped splines on the enlarged knot sequence, omitting the first and last three functions. In the three coordinates use respectively $\cos((2j+1)\phi),\sin((2j+1)\phi),\cos(2j\phi)$ (trigonometric functions of the entire indicated product), $0\le j<n$. Hence both two-jets are unchanged. In polar coordinates the new term is $O(r^3)$ with its angular derivatives, and its Cartesian derivatives up to order two tend to zero. Insert new knots in the **corrections only**, pad with zero frequencies and solve by local assembly of the symmetric banded normal equations with damped steps. The common verification grid uses all 79 final spans with 20 radial offsets and 332 longitudes, including the two mirror axes. Before continuing, insertion reproduced the prior validation peaks to the printed precision. Twelve directional gradient tests had minimum relative discrepancies below $3.2\,10^{-8}$ over the tested step sizes.

|knots, waves|unknowns each|0 peak / RMS, ppm|9 peak / RMS, ppm|max sampled $R\lvert\kappa\rvert$ over corrections|
|---|---:|---:|---:|---:|
|raw|0|36.100 / 10.783|43.187 / 9.793|.989052|
|50, 34|4896|26.772 / 7.434|35.111 / 5.817|.990295|
|63, 43|7869|28.024 / 5.761|25.659 / 3.927|.989670|
|80, 52|12168|27.222 / 4.642|24.455 / 3.142|.996751|

Here $R=.298654$ and RMS is of the larger absolute relative principal error on this grid. The high final curvature on disk 9 is at $(v,\phi)\simeq(.0206413,.1030114)$ close to the large metric errors. The final peak on disk 0 occurs much farther out at $(.509148,.828759)$. The largest error over both disks declined on all three passes, though disk 0 by itself regressed on the second. The last improvement in the maximum is small. This tests one fixed metric at five positions only. Neither the continuum reach of the corrected maps nor convergence to solver tolerance follows. Continue with a second solve against the quadratic Gram remainder and extra knots in both regions.

Reproduce with [script](https://github.com/Rogerhu12/math-research-public/blob/3e213d262feff2ccff6122feaae61918b189045f/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/3e213d262feff2ccff6122feaae61918b189045f/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48935916616. archive 16600409257 SHA-256 09cea52d35cff3a1637b8fd378d0e103251106e3fd783e1d40af977f7a2642be. fixed-0.npz SHA-256 46d1b6cb9153b477e234c2e19ac5d9a38867a255b913c1b01c247d246ebe79af, fixed-1.npz SHA-256 8d4abce30d1675ba38dc6f62f06db0f1846f45d0f4a9f4788ebb95d856562afc, fixed-2.npz SHA-256 4406707e8baa2b1459b8ad45fd2cbe17a1b1ccb42b614726d437396e77970364.

## Hard radial projection on the nineteen real controls

**Numerical evidence.** Start from [script](https://github.com/Rogerhu12/math-research-public/blob/85388fdf2d33349af0dad64de1f9f13469abf15e/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/85388fdf2d33349af0dad64de1f9f13469abf15e/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48922065840 with arrow-1.npz SHA-256 4fd589b749721cd9946b02ea73830fa95011a58011364a0a6be2f33c584fe8f4. Use the full physical position interpolant, then [project the meridian speed](../results/R940-an-exact-radial-metric-projection-for-the-cartesian-disks-preserving-both-jets.md) at every sampled time and longitude. With $U=X_r$, $a=|(F_{18})_r|$, $W=U+\eta c$, $q=W/|W|$, $\eta=16v^2(1-v)^2$, solve $\int(aq-U)\,dr=0$ for three numbers $c$. Apply the derivative also to the common reference. In reverse mode the multiplier solves with the transpose of $\int\eta(a/|W|)(I-qq^T)\,dr$. Integrate the change by local Legendre interpolation and differentiate it in longitude with mirror parity. Use the exact derivatives of the input field for the uncorrected part. For the two solves use 6 and 8 Gauss points per span and respectively 34 and 44 times in the first half. Independent checks use 70 clocks, 149 angles and 360 radial nodes. A gradient direction test at the start of each of the four objective passes found a step with relative mismatch below $8.1\,10^{-6}$.

|pass|raw peak|projected peak|$R$ times max absolute curvature|largest position correction|max inverse norm|
|---|---:|---:|---:|---:|---:|
|input|.001328|.009511|.99415|.0004551|7.594|
|first|.003557|.002575|1.06436|.0003470|7.214|
|second|.004152|.002189|1.07583|.0002976|7.106|

On the last check the maximum radial squared-speed discrepancy was below $2.7\,10^{-15}$ and each closure component below $5\,10^{-14}$ for the discrete integrals. The maximum spectral error is on disk zero around $(v,\phi)=(.03646,.20166)$. The sampled marked gap is .897109, the initial enclosing radius estimate 1.493906. At $R=.29884$ the coarse focus maximum .98224 missed a violation near $(t,v,\phi)=(.21166,.00007376,0)$. Thus this output fails the working curvature test and is substantially worse than the unprojected input in the full metric. Recheck the waist itself, use a one-sided quadrature including it and continue solving for both angular components. Small closure at quadrature nodes alone gives no uniform geometric conclusion.

Reproduce with [script](https://github.com/Rogerhu12/math-research-public/blob/92cec2342f38714362d65ff4f92243701ec9d282/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/92cec2342f38714362d65ff4f92243701ec9d282/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48935350480. archive 16601751096 SHA-256 5777975ee0a1d5714991bd8c0e49d47713bc744673b2b8d736a2c0ff3d30f234. arrow-0.npz SHA-256 985ccb9f01ff4144303e908ac8f199e66e8df08d4693d3e1653a7566432499b4, arrow-1.npz SHA-256 d3bc35854590c5de7e166ab647ce9115ac0d13af8c930969b3d581d7d5828798.

## Releasing the low turns on the actual five-position sphere

**Numerical evidence.** Start at the real [49.5 ppm input](../results/R940-five-full-thick-spheres-with-one-center-metric-at-49-5-ppm.md) generated by [script](https://github.com/Rogerhu12/math-research-public/blob/f1519b64f508e3e3afaa2184675f8a6c90ae713e/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f1519b64f508e3e3afaa2184675f8a6c90ae713e/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48924537590, pivot-1.npz SHA-256 7442f440f3364199756dea97867fc3c75685aedf8080d0a3b83676fd350e55ac. The following calculation changes the central metric along with every position. The dimensions stay at 8654. Lower the soft target on $q=\partial_\phi\alpha$ from .047 to .028. Price the actual transverse focal quantity
$$
        (R C/\sigma) |J(\phi)|/q(\phi)
$$
at 401 waist longitudes, where $\sigma$ is the shared physical scale. Keep the opposite quarter action, $R=.298654$ and the first harmonic of position 9 fixed. On the independent grid use 28 offsets in each of 42 spans and 373 longitudes. The two passes accepted 47 of 116 and 67 of 131 steps respectively with a nonlinear Gram correction. Worst among the four best directional derivative discrepancies was below $1.57\,10^{-7}$.

|pass|0 peak in ppm|9 peak in ppm|0 initial radial maximum|peak focal ratio|
|---|---:|---:|---:|---:|
|input|35.974|43.158| | |
|first|22.637|26.829|1.492913|.987714|
|second|21.882|26.475|1.492949|.988018|

At the last fit the 0 and 9 error peaks are near $(v,\phi)=(.03494,.50300)$ and $(.02902,.08060)$. The two sampled RMS errors are 5.673 and 4.749 ppm. The minimum turn in these two positions is .0279755 and .0279741. The sampled minimum on the center is .0420362. The separate 401-site waist transverse maxima on 18, 0, 9 are .61471, .98602, .73420. The second independent sample has divided vertical and cylindrical margins above .04183 and .09337 across the five positions. The measured end gap .89643597 already comes from the waist. The full-domain check can therefore take the waist as a witness without requiring a strictly larger interior gap. An earlier seventeen-pose check in [script](https://github.com/Rogerhu12/math-research-public/blob/c84f7ff187fbb553de0b16c57fb7ace9bfed0c83/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c84f7ff187fbb553de0b16c57fb7ace9bfed0c83/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48937228270 stopped at that extra assertion before domain verification. This is not evidence against its surface.

Run [script](https://github.com/Rogerhu12/math-research-public/blob/2ac58327bc0dd54c89395d16cd9f9274f0bb8e60/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/2ac58327bc0dd54c89395d16cd9f9274f0bb8e60/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48933405177. archive 16602995023 SHA-256 9c3c7c1691024be582eb9a39143ac84eeab883ac36e9ce1fde05c12c5165da55. pivot-0.npz SHA-256 658140c69be06e9f15b14071562884cf2e4a88759b1959de3981ffe847777c38, pivot-1.npz SHA-256 5942790f92722618220befc2fcbd3d9fac09b523be2e8bd3d369476e1827768a.  The whole-domain enclosure, the intervening time intervals and fixed-reference refinement of this new tuple are separate tests.

## Which scale goes into the cubic bridge derivative

**Numerical diagnostic.** For the [odd and even bridge equations](../results/R940-quadratic-and-cubic-position-bridges-for-the-seventeen-real-waists.md) the positions at the two ends and the fixed part at the middle are already in physical coordinates. In the new unknown increment $\Delta c$ the free body field uses $B\Delta c W$ in the same physical units. Consequently its local Jacobian uses $W$ and not $\sigma W$. The shared physical scale $\sigma=\exp(-.07006478803071543)$ is already built into the fixed part at the middle and the prescribed odd term.

Both [script](https://github.com/Rogerhu12/math-research-public/blob/c1a178cbd77cc8bd6855aa4515abefd7959ee673/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c1a178cbd77cc8bd6855aa4515abefd7959ee673/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48938250708 and [script](https://github.com/Rogerhu12/math-research-public/blob/d0fc018744f0f4ea08d6b014f03de6168c0311a3/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/d0fc018744f0f4ea08d6b014f03de6168c0311a3/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48940287829 halted on the gradient check at the first edge $0,2$, before any accepted step. The directional mismatch for the last five difference steps was between .072570 and .072572. The second edit touched only the unused damping expression. The unchanged factor in the local derivative agrees with a mismatch of the order of $1/\sigma-1$. In [script](https://github.com/Rogerhu12/math-research-public/blob/8a273495b4db4680cf7354eee367386470a67550/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8a273495b4db4680cf7354eee367386470a67550/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48941933483 the derivative itself was changed and the gradient test retained. These aborted trials did not give any fitted curves.
