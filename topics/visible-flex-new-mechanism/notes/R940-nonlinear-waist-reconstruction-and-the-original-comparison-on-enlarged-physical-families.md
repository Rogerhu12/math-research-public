

# Nonlinear reconstruction of the waist and the shared tensor on physical disks

## A free common curvature function and five physical positions

**Numerical evidence.** Use a new shared seam field
$$
 K_0(\phi)=\sum_{j=0}^5 k_j \cos(4j\phi)
$$
in the physical position of [the straight-chord family](../results/R940-a-single-fixed-full-tensor-on-an-entire-thick-motion-by-physical-chords.md), with no sign constraint. Differentiate the product with $\rho n$ through both angular derivatives. The transverse waist acceleration yields this common Gauss curvature exactly because the normal curvature of the waist is $-1/\rho$ and its torsion is zero. Use one shared log polar scale $u$, so each map has polar curvatures of magnitudes $\exp(u\pm b_j)$ in the chosen frame with $b_{18}=0$. Move every independent coordinate of the middle physical disk including all symmetric Cartesian entries. Use positions 18, 0 and 9 of the frozen linked family, fixing only the first waist harmonic at position 9. Quarter shifts supply the two mates. The limits on gap, radius, speed and focus use penalties. The three independent disks have 4613 unknowns together. In the exact block elimination of each damped Gauss–Newton system, eliminate each noncentral disk against the entire symmetric disk and the seven common scalars. The reference is the actual central first form including its variation in this linearization.

Use [script](https://github.com/Rogerhu12/math-research-public/blob/2e91bd47dd1a35df9fba28f260177120a4bfc5cc/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/2e91bd47dd1a35df9fba28f260177120a4bfc5cc/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48902299135. Input annulus/half-1.npz SHA-256 a433bb77041ca313834fc5ceb8d53c0d099c0a3fa6a27c45c46683f60c797ebf from archive 16580679748 SHA-256 adb69c4367dbaa7eaa31469b1451b80722b5d97c7fbe331212299050db0937a7. Output archive 16584638237 SHA-256 3b5d11c227974e6ff21d2323211dc9a992efd2077a3af93fe950f200fbca822d. pivot-0.npz SHA-256 95c2656ef5b856a9a720db561df389d06585343f5bda67133d26e8fd53dff124, pivot-1.npz SHA-256 44a892cef976002bfc20f7b3703ad868f39079c40e94ab7b7ae7d0f6c6a901b0. 

The stages below use one reference disk each. The reference and its tensor can move between stages. The first line uses the input. These are independent checks at 195 angles and 15 radial sites per span. Focal checks use 0.29866. The last two columns apply only to position zero.

|stage|worst index|peak relative Gram|$v$|$\phi$|focal index|focal ratio|$v$|$\phi$|radius|half-chord gap|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|input|0|0.0027217498|0.26941496|0.20987629|18|0.9912318|0.01498720|0.000000|1.492836303|0.8981650114|
|0|0|0.0020466989|0.14902944|0.21801514|9|1.097936|0.002948267|0.7795952|1.493492886|0.8974275698|
|1|9|0.0014363771|0.15150944|0.23429282|9|1.004281|0.009853867|0.000000|1.493276959|0.8974139625|

Maximum of the best relative directional gradient discrepancies 2.381834e-9. Final shared data, in the order of the waist coefficients followed by the log square root of the polar determinant, are $(0.204099757,-0.283339046,0.314262894,0.149194189,-0.0741471947,-0.0179884364,0.0775117093)$. The smallest sampled divided area is 0.53170690. Finite stages give neither an all-time path nor a reach bound.

The new waist curvature changes sign. The largest focal sample on the last test is still greater than one despite training peaks below one. Continue directly from the last saved state with smoothed activation of the constraints and extra shoulder samples.

## A smooth activation on the five shared disks

**Numerical evidence.** Resume the final five positions of the preceding calculation. Extend the radial grid at the missed focal sites and use $\frac12(x+\sqrt{x^2+h^2})$ on the two focal sides and principal strain excesses. Retain the first harmonic at position 9. The reference and the seven shared quantities move in all blocks.

Use [script](https://github.com/Rogerhu12/math-research-public/blob/e00865c870442c850c60ad517aefaffe3323ab84/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/e00865c870442c850c60ad517aefaffe3323ab84/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48903501550. Input annulus/pivot-1.npz SHA-256 44a892cef976002bfc20f7b3703ad868f39079c40e94ab7b7ae7d0f6c6a901b0 from archive 16584638237 SHA-256 3b5d11c227974e6ff21d2323211dc9a992efd2077a3af93fe950f200fbca822d. Output archive 16586360028 SHA-256 901d38a1916471c5334e2ed4c0c51e1440e27cf3ed04ba65f0d60a38cb251e65. pivot-0.npz SHA-256 20ae7c805ee5b0e38e755d569b0259f3eda72f534e42dc67694951c4581578fd, pivot-1.npz SHA-256 735f6a3d2f238b3a062204ec4e6a5f5ac472de3418ef29ed5556bdb2817221ee. 

The stages below use one reference disk each. The reference and its tensor can move between stages. The first line uses the input. These are independent checks at 243 angles and 21 radial sites per span. Focal checks use 0.29872. The last two columns apply only to position zero.

|stage|worst index|peak relative Gram|$v$|$\phi$|focal index|focal ratio|$v$|$\phi$|radius|half-chord gap|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|input|9|0.0014361896|0.15337440|0.23575632|9|1.005711|0.009986286|0.000000|1.493288626|0.8974139625|
|0|9|0.00062977559|0.029258286|0.19013153|18|1.001782|0.02087733|0.03370368|1.493099202|0.8977967569|
|1|9|0.00058104432|0.029258286|0.19013153|0|0.9888067|0.09268860|0.3335237|1.493081611|0.8977955788|

Maximum of the best relative directional gradient discrepancies 8.446273e-9. Final shared data, in the order of the waist coefficients followed by the log square root of the polar determinant, are $(0.357296772,-0.530891646,0.411549619,0.166644779,-0.151706375,0.0276197068,0.351906300)$. The smallest sampled divided area is 0.31884932. Finite stages give neither an all-time path nor a reach bound.

On the final audit the minimum divided vertical speed is above .08173, the minimum cylindrical margin above .17372, the focal maximum below .989 and the ratio of the sampled half-chord change to twice the initial sampled radius above .3006. The first step here is still missing a focal check between sites, with an independent peak over one. The second has no such sampled excess. The initial maximum of distance to the origin lies near $(.412626,.659415)$, while the worst tensor site for position 9 is close to the seam at $(.029258,.190132)$. The largest error on the five disks is about 581 ppm. This is a different comparison tensor from the 37-disk chord test. For a continuum one must price the true maps between the poses. For spatial resolution insert interior knots with the physical spline unchanged and enlarge the angle spaces as well.

## Holding the degree eighteen center and training at the interior peak times

[script](https://github.com/Rogerhu12/math-research-public/blob/5ceb26437a83a1e0fd92ef140e90c8512365be63/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/5ceb26437a83a1e0fd92ef140e90c8512365be63/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48899468674. Keep the central controls and the full comparison tensor reached by [the free angle degree eighteen path](./R940-the-frozen-physical-center-on-enlarged-real-disks-and-full-spatial-time-tests.md#a-degree-eighteen-physical-path-with-no-prescribed-angle-law). Add the nine interior time sites in the parameter file including $.29166666666$ and $.2930946377474305$ to the training set. The same degree eighteen interpolation of the actual positions is used for every check. Focal tests use .29885.

Input annulus/half-1.npz SHA-256 a86880ecc855d9a032487f72357a33100614f5ef10fef9b11861ad9ca0062d2d from archive 16581607448 SHA-256 1a2efe54f220b65601d49be38cf92ee745a04ad85f8239076d11271f0f9f15d5. archive 16585313106 SHA-256 bf0813f665e4d74e4439cbac96be123d7178a9f51e805f2df076095b995e497c. half-0.npz SHA-256 dc6ad07b9a48451d4f3923ba12dfe0569e757722b62a33497d9fa3ad63f0f273. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|391|0.00324845298|0.979632440|0.143777470|1.49365276|
|2|535|0.00236519315|0.975795897|0.119321159|1.49363563|
|3|612|0.00214522708|0.978753112|0.120017741|1.49359221|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|289|0.00216484834|0.819444444, 0.128072800, 1.45122458|0.999776181|1.49370095|0.898102279|0.885673160|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.208864567, 0.918519737, 0.663194444)$. The minimum divided vertical speed is 0.0759873978, the minimum divided area is 0.473386519 and the minimum sampled cylinder margin is 0.120960473. 
The maximum over the local best relative directional differences is 6.92409e-9. The last finite free-comparison window is 0.00204794085 to 0.00204796085, with active pair sampled at 0.8159722 and 1.000000. 

On 55900 independent spatial sites we also take 649 equally spaced angles in the time variable $t=(1-\cos\theta)/2$. At each spatial site the full tensor error relative to the final central tensor is a symmetric matrix trigonometric polynomial of degree at most $2d$. By the degree bound stated [here](../results/R940-sharp-temporal-cost-of-the-actual-marked-waist-and-a-cubic-position-remedy.md) the sampled peak 0.0021592105 gives the uniform-time estimate 0.0021674583. The maximum sampled focal ratio 0.99789233 occurs at $(t,v,\phi)=$0.61294786, 0.0058960000, 0.067765629.

On those same sites use $q=\det G$ and $W$ the matrix of the unnormalized cross product contracted with the spatial second derivatives and multiplied by the proposed radius. The squared focal test is
$$
 q^2G-W\operatorname{adj}(G)W\succ0 .
$$
The other three tests in order are the divided vertical derivative, the divided dot of the horizontal cross and position, and the squared cylinder margin. The trigonometric degrees are at most $10d,d,3d,10d$. Recover the cosine coefficients $a_k$ by a type-I cosine transform, then first derivatives by the corresponding sine transform. On an angle interval of width $h$ take cubic Hermite controls of the entries and subtract an entrywise remainder $h^4\sum k^4 |a_k|/384$. For the two by two matrix subtract the maximum absolute row sum of this remainder from the least control eigenvalue. There is no positive conclusion if this lower estimate is negative. All transforms and these bounds are evaluated in floating point. No enclosures between spatial sites are assumed.

Sampled minima 0.00036715656, 0.075322245, 0.13017341, 0.0037574899. Lower estimates including time interiors 0.00036533641, 0.075282724, 0.13017341, 0.0037574898.

The worst focal sample on the first independent grid lies very close to one. Its time .6631944444 and normalized radial variable .20886457 are both interior. The other grid, despite its finer time sampling, misses this spatial peak. In a further test both variables and the longitude must be varied continuously near the observed sites. The active two-time lower estimate on the finite grid already exceeds .00204, so reducing the error on this branch requires changing the actual positions.

## An exact lift of the five positions before adding new physical waves

**Numerical evidence.** Resume pivot-1.npz of the smooth five-position solve. Retain the first and last three knot intervals and insert twelve interior knots, leaving both radial two-jet functions unchanged. Insert knots into each free body coefficient spline. Extend each Cartesian block from 21 to 28 angular functions, the normal angle from eight to twelve harmonics and the shared waist Gauss curvature series from six to eight coefficients by zero padding. The second pose pair keeps its first harmonic fixed. Before any optimization the old and new boundary data agree at the tested angles and the largest absolute discrepancy among the six unscaled free-body jets is $6.15\cdot10^{-13}$ or less. This expands the 4,613-dimensional joint problem to 8,653 dimensions.

Use [script](https://github.com/Rogerhu12/math-research-public/blob/7b034a8a53833077962e7f3f111e28ce31d95b76/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/7b034a8a53833077962e7f3f111e28ce31d95b76/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48904649683. Input annulus/pivot-1.npz SHA-256 735f6a3d2f238b3a062204ec4e6a5f5ac472de3418ef29ed5556bdb2817221ee from archive 16586360028 SHA-256 901d38a1916471c5334e2ed4c0c51e1440e27cf3ed04ba65f0d60a38cb251e65. Output archive 16585753769 SHA-256 65a1ea8357e8bb1d5be41e62be8f2a6f83c0385cb58d6e4ee44c67c51fc80579. pivot-0.npz SHA-256 a4e4894748d732e0ba4b8276ed0b42f75272c56994d7bd3b112efc43d90389e9, pivot-1.npz SHA-256 6ebe3cdcfa7e8220de7d129c98285f0291a9f98ad93318ba449b001d2e20b427. 

The stages below use one reference disk each. The reference and its tensor can move between stages. The first line uses the input. These are independent checks at 253 angles and 19 radial sites per span. Focal checks use 0.29872. The last two columns apply only to position zero.

|stage|worst index|peak relative Gram|$v$|$\phi$|focal index|focal ratio|$v$|$\phi$|radius|half-chord gap|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|input|9|0.00058033855|0.028677684|0.19196258|0|1.002775|0.0001507368|0.9930061|1.493078964|0.8977955788|
|0|9|0.00056327303|0.028677684|0.21699519|18|1.007273|0.02173032|0.06679952|1.493075503|0.8977972858|
|1|9|0.00039132631|0.029835579|0.22325334|9|0.9858873|0.01747042|0.1418974|1.493063744|0.8977953351|

Maximum of the best relative directional gradient discrepancies 6.336262e-9. Final shared data, in the order of the waist coefficients followed by the log square root of the polar determinant, are $(0.173137917,-0.151399924,-0.151854957,0.705862659,-0.493376846,0.219447262,-0.0250495754,0.0178372344,0.262126764)$. The smallest sampled divided area is 0.32618371. Finite stages give neither an all-time path nor a reach bound.

The largest sampled focal ratio on the first output is 1.00727 in the reference disk. On the second it is below .986 on the shifted audit grid. The initial radius and half-chord gap still leave a strict sampled margin. The reference varies through this optimization, so this decrease does not demonstrate convergence for a fixed metric. In the next trial the full inward location of the mark may move.

## Opposite continuations at a fixed middle metric

**Numerical evidence.** Use [script](https://github.com/Rogerhu12/math-research-public/blob/09152bf7a5b4940513b1c0671e0d07b0a29c3d0e/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/09152bf7a5b4940513b1c0671e0d07b0a29c3d0e/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48904879162, input annulus/pivot-1.npz SHA-256 735f6a3d2f238b3a062204ec4e6a5f5ac472de3418ef29ed5556bdb2817221ee from archive 16586360028 SHA-256 901d38a1916471c5334e2ed4c0c51e1440e27cf3ed04ba65f0d60a38cb251e65. The output archive 16585764809 SHA-256 193d4728766af2ad466d3c5385554bd965be0180096aba0d0d9bc5708311116d includes bridge.npz SHA-256 8a4dfad31301c1f5df0c6820574adf7c827dd2c770a4bbb405b9a911d9dd706c. The file retains all 23 positions on the first half, including both arrivals on each of the two prescribed harmonic cross sections.

Keep all the shared data and the actual reference map of the 581 ppm five-position test. On the stretch from the initial disk to the ninth disk, and from the ninth to the eighteenth (middle) disk, hold the first angle harmonic successively at the equally spaced values between the two saved ones. Advance five steps from either side on a ten-step mesh. At each new position optimize every remaining individual coefficient against the same reference. At each of the two meetings the first harmonic matches. The following table lists the realized maximum discrepancies over sampled sites in the six position jets, then the relative tensor peak and focal ratio at the arithmetic mean of the two maps. The radial and angular units for the jets are $L$ and $C(1-v)$.

|first harmonic|position|radial|angular|radial second|mixed|angular second|mean tensor|mean focal|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1.0845456|0.11126058|0.39497784|0.66021649|10.845792|3.8362472|17.117641|0.069496823|1.0551314|
|0.44957244|0.037712132|0.48257829|0.23430348|14.124567|4.3921178|7.8223512|0.029348277|1.0250940|

For a complete proposed path also interpolate the **coefficients** between these 23 actual first-half states, rebuilding the exact waist functions and the polar logarithmic curvature at each check. Use the reversal and quarter shift for the other half. The independent test with eight subdivisions per segment returns a peak .066958261, at segment index 5 and fraction .5, near $v=.183311488,\ \phi=.07078557$. The largest sampled focal ratio is 1.1401202 with radius 0.29872. Both failures matter. The individual one-sided paths already exceed the required tensor and tube thresholds. The parameter bridge between the mismatched arrivals worsens the tensor considerably. The first harmonic is insufficient as matching data for this computation. A true joint time correction can handle a different incoming state on each side and the fields between them.

## Searching the physical degree eighteen polynomial in all three coordinates

**Numerical evidence.** Reuse the complete fixed 19-control map. Use [script](https://github.com/Rogerhu12/math-research-public/blob/a509bc64515b1c6cb38543994b6a3c9422ff98bf/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a509bc64515b1c6cb38543994b6a3c9422ff98bf/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48905288424, input annulus/half-0.npz SHA-256 dc6ad07b9a48451d4f3923ba12dfe0569e757722b62a33497d9fa3ad63f0f273 from archive 16585313106 SHA-256 bf0813f665e4d74e4439cbac96be123d7178a9f51e805f2df076095b995e497c. Output archive 16585122997 SHA-256 72e1b696e4295ba810606414ff5826795ac34bf3a798fd02c90a2199a7066d2e. The scalar evaluator agrees with the earlier physical map through six scaled jets to within $1.29\cdot10^{-8}$ in the comparison, including the high angular derivative near the pole. It takes the Chebyshev interpolation after reconstructing every position.

The starts use 245 first-half times including the center, and the listed sampled meridians with 13 radial sites per span and added contacts. Discard nearby redundant starts and allow time, meridian and angular coordinate to move continuously under bounded local optimization. The initial radius calculation keeps time at zero. These are observed maxima, with no proof of global optimality.

|quantity|starts|grid|after search|$t$|$v$|$\phi$|report SHA-256|
|---|---:|---:|---:|---:|---:|---:|---|
|tensor|65|0.002164948462|0.002165537366|0.1812966671|0.1279548339|0.1209377095|116c58c88083ab11c743bf21e0e7b8e8eb55c95da7094ba036858895c4518ebf|
|focal|75|0.9997207837|0.9999606469|0.3760665949|0.04759995556|0.3724432243|934ca09a6b52f9ee46f58dd6c47d8ca7e4635aee4b81fd4b35566a9d72380bec|
|radius|12|1.493702048|1.493718850|0.000000000|0.3124516315|0.1552316149|3375f30614e6148b262664bd114e7ae6df938bedf6d04f3acec3a340f33faa9c|

The reports are contacts-0.json through contacts-2.json respectively. At $R=.29885$ the shoulder neighborhood near $(.338454,.208953,.652252)$ reaches .99990820. A distinct point near $(.376067,.047600,.372443)$ gives the higher .99996065. Both are closer to the focal limit than the previous grid observation. The initial-radius observation admits very little reduction of $R$ under the required ratio, since even the current sample gives $D_0/10$ about .298744. Feed both interior regions and the new radius contacts into a genuine position correction.

## A joint spatial lift with cubic interpolation of physical positions

**Numerical evidence.** [script](https://github.com/Rogerhu12/math-research-public/blob/a267df43afd1da06d1752cfa943a4ac8e88acffb/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a267df43afd1da06d1752cfa943a4ac8e88acffb/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48899162236. Insert ten interior radial knots into each of the 37 maps from the linked center solve. Increase Cartesian terms from 21 to 28 per axis. Use not-a-knot cubic interpolation on each half on the physical maps before testing the moving comparison, with an exact chord for the first and last 1/8192 and linear blend over another 1/8192 adjacent to each of these chords. Focal tests use .298765.

Input annulus/half-1.npz SHA-256 1c39b01667ac4ae155ec97c3b52d9f97e5bd66e3b24b193a10bae34e751e1c71 from archive 16578909487 SHA-256 3f3ce15210d3bf4f6eecd14d99bd97f3d8c9d0a529017bba8cf712fcbf5ac742. archive 16586083922 SHA-256 f38cb6d92d10c54a04cec325542ab980c29f69d29235fea40a78e55551eb2c10. half-0.npz SHA-256 0301e2f891fa6288d705f488bb2a79908be22c618c845cb9ded06212e59e4e02, half-1.npz SHA-256 d3eb5860dd365c37dc1109d9188331468558312692a7e84051080e01b142ab30. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|455|0.00433882704|0.981382320|0.141546293|1.49367023|
|2|493|0.00281218573|0.973867759|0.145168660|1.49314111|
|3|465|0.00321555369|0.973503120|0.160202076|1.49334212|
|4|537|0.00258850190|0.973066331|0.140417664|1.49304916|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|217|0.00307557530|0.00000000, 0.0221020000, 0.184668720|1.06356599|1.49315708|0.897877733|0.889981922|
|1|217|0.00260516234|0.00000000, 0.0221020000, 0.184668720|1.04613728|1.49305272|0.897929398|0.890054795|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.985160000, 0.753950610, 0.444444444)$. The minimum divided vertical speed is 0.0889375676, the minimum divided area is 0.426063058 and the minimum sampled cylinder margin is 0.137479416. 
The maximum over the local best relative directional differences is 6.69782e-7. The last finite free-comparison window is 0.00219234188 to 0.00219236188, with active pair sampled at 0.000000 and 1.000000. 
The focal ratio misses the target even at one of the control times. Interpolation between times cannot repair this. The correction has to include the physical controls around the pole, including the annulus between .984 and .987. The physical endpoints and the central comparison have all moved in this run. Neither the free-comparison estimate nor the larger space gives a refinement series for a fixed metric.

## A single moving central metric and a coupled clock across both shoulders

**Numerical evidence.** [script](https://github.com/Rogerhu12/math-research-public/blob/ff4820888d8642e9c5ea9dd66636f2d98ecae39c/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/ff4820888d8642e9c5ea9dd66636f2d98ecae39c/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48904368467. Start from the full set of 37 linked disks. Their ordinary body and waist-angle coefficients, polar height and log anisotropy give a cubic spline in time after enforcing the exact quarter-shift rule for the right half. Add continuous piecewise affine corrections on the first nine equal intervals of the half-clock. At the center constrain each correction by the quarter-turn action and extend the result by reflection. Reconstruct the waist by integrating its new unit tangent at each time and recompute the nonlinear polar curvatures and seam data. The five nonconstant multiples of four in the common waist Gauss curvature are free along with its mean and the common logarithmic scale at the pole. The same middle disk defines the comparison for every time in each trial.

Each time sample contributes to the central disk and at most two adjacent affine corrections. Form the full normal equations for the sum of squared residuals with damping. Fold the last correction into the central block by its signed expansion, eliminate ordinary blocks in clock order and back substitute. The marked constraint here is on the waist half-chord difference.

Input annulus/half-1.npz SHA-256 a433bb77041ca313834fc5ceb8d53c0d099c0a3fa6a27c45c46683f60c797ebf from archive 16580679748 SHA-256 adb69c4367dbaa7eaa31469b1451b80722b5d97c7fbe331212299050db0937a7. Output archive 16586734547 SHA-256 1fc71bf9702cd303e4cd32a5fad05a9ae911e06121d52261313b41f74bc60e41. clock-0.npz SHA-256 aa94dd4d2d98f51e9a2c940b08b976b54c036c5daf49492f3536fb89ac11e731. clock-1.npz SHA-256 1d92a55d17335ca45a70db16b90a79403689793e0096bb0c43972f5614b851fc.

The solve has 17473 variables. The maximum over the per-block best relative directional errors for the half sum of squares is 5.8074654e-9. The focal column uses radius 0.29866. Radius is tested on the initial pose. The clock count includes the reflected half.

|stage|times|relative tensor|focal ratio|cylindrical margin|vertical ratio|initial radius|marked gap|
|---|---:|---:|---:|---:|---:|---:|---:|
|input|289|0.0032856154|1.3707495|0.021688329|0.010354222|1.4928315|0.89816501|
|training 0|55|0.0039834767|1.0414942|0.10874360|0.058790190|1.4940521|0.89737249|
|test 0|289|0.0040287707|1.1223944|0.090628795|0.048180636|1.4941111|0.89737249|
|training 1|73|0.0033471922|1.0411728|0.090175324|0.057703500|1.4946267|0.89709542|
|test 1|289|0.0034175927|1.0570525|0.040202608|0.024597037|1.4945922|0.89709542|

The last independent tensor maximum sample has $(v,\phi,t)=(0.062079339, 0.20028253, 0.0000000)$ and the focal maximum sample has $(v,\phi,t)=(0.0027549091, 0.79982311, 0.15972222)$. The six common Gauss data at the waist and the common log polar curvature in that order are -0.37493779, 0.35590631, -0.16161066, 0.23049385, -0.071471104, 0.076493562, -1.5999010. The final independent relative tensor peak is worse than the input. The near-pole curvature peak was reduced, but the new limiting ratio at the waist exceeds one and $5R$ is below the observed radius. Subdivision is being carried out on the corrections, with the whole cubic function held as a base. Changes to the central disk make this a design search.

## A positive cubic clock on the parameters with nonlinear reconstruction

**Numerical evidence.** [script](https://github.com/Rogerhu12/math-research-public/blob/403a8098340ef48fa241b1eb78f8c66609c390a2/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/403a8098340ef48fa241b1eb78f8c66609c390a2/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48900122408. Take 19 control rows for the first half, including the shared center. Use a clamped cubic B-spline clock with interior knots 2 through 16 on the interval from 0 to 18. Apply it to the angular coefficients, Cartesian free terms, height and logarithmic polar curvature. Reintegrate the unit waist tangent and rebuild both boundary jets at each time. Jointly change the center and all other controls. The comparison for each test is the metric of the physical middle disk of that test. The focal ratio uses .29878.

Input annulus/half-1.npz SHA-256 1c39b01667ac4ae155ec97c3b52d9f97e5bd66e3b24b193a10bae34e751e1c71 from archive 16578909487 SHA-256 3f3ce15210d3bf4f6eecd14d99bd97f3d8c9d0a529017bba8cf712fcbf5ac742. archive 16587049759 SHA-256 6afb6828db8c25490d851baea485fc858b4f7f8672df0c30b00b7d1a64dc1b4b. half-0.npz SHA-256 02792f666ac174473787023ca69cddf1c134c61f70441737b8f8e9cbf8482352, half-1.npz SHA-256 05ff3726dc3a4a170cfe73f7d020141080b704c096607bdbf01525aa52628e2a. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|473|0.00371241120|0.971927922|0.192865865|1.49379206|
|2|522|0.00255003262|0.973369965|0.144950781|1.49350705|
|3|612|0.00292762017|0.973713460|0.122189910|1.49382672|
|4|683|0.00229922292|0.975973529|0.119607588|1.49352615|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|217|0.00255540513|1.00000000, 0.300651978, 1.45796262|1.03115418|1.49384667|0.897988376|0.889552837|
|1|217|0.00232986958|0.00000000, 0.289500530, 0.00000000|1.04392040|1.49360312|0.898029621|0.888481840|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.180291040, 1.11744034, 0.708333333)$. The minimum divided vertical speed is 0.0817252694, the minimum divided area is 0.381871348 and the minimum sampled cylinder margin is 0.110846950. 
The maximum over the local best relative directional differences is 8.69565e-9. The last finite free-comparison window is 0.00215827570 to 0.00215829570, with active pair sampled at 0.000000 and 1.000000. 
On the independent grid both saved stages exceed the curvature budget even though neither work grid displays this. The second peak is near the shoulder rather than at the first near-waist contact. The finite error decrease includes changes of the reference. No all-time bound follows from these tests.

## Keeping the linked middle disk through ten further radial insertions and seven new waves

**Numerical evidence.** [script](https://github.com/Rogerhu12/math-research-public/blob/243193e057de274c7c084969ed50b502e17bb81f/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/243193e057de274c7c084969ed50b502e17bb81f/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48900681391. Keep the original linked middle disk, K and all 36 physical time spans. The reference is evaluated from its input coefficients before any insertion. Insert .047, .059855, .062563, .08267, .15693, .18786, .26214, .269673114, .28139, .449 and add seven Cartesian harmonics per axis by zero padding. The two work grids give maximum observed six-jet-array transfer differences 1.670e-13 and 2.203e-13. The focal check uses .298743.

Input annulus/half-1.npz SHA-256 a433bb77041ca313834fc5ceb8d53c0d099c0a3fa6a27c45c46683f60c797ebf from archive 16580679748 SHA-256 adb69c4367dbaa7eaa31469b1451b80722b5d97c7fbe331212299050db0937a7. archive 16587807116 SHA-256 854f2aab5b9f79ac66ea6daf752c14333f9b0e19bc44c85b6b08bc6f81ba7c72. half-0.npz SHA-256 cc13295aee44eb4c93151e31124982da19142b75aa4302ad989246ef21003cf7, half-1.npz SHA-256 2edc37ccef91784f8dcc1552c99ed228d900eda450554e37613c6222bca69c73. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|469|0.00393091042|0.989870017|0.158169005|1.49333525|
|2|440|0.00291390746|0.980251800|0.158080189|1.49334182|
|3|518|0.00322305642|0.976424214|0.158190148|1.49340727|
|4|564|0.00242852923|0.977947828|0.158130284|1.49338098|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|217|0.00293211643|1.00000000, 0.0315400000, 1.57079633|1.12205429|1.49334243|0.897862098|0.893627310|
|1|217|0.00242447824|1.00000000, 0.0315400000, 1.55516216|1.03656294|1.49338198|0.897962674|0.893756251|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.0374580000, 1.27052121, 1.00000000)$. The minimum divided vertical speed is 0.0834437360, the minimum divided area is 0.657471511 and the minimum sampled cylinder margin is 0.158844094. 
The maximum over the local best relative directional differences is 1.94970e-9. The last finite free-comparison window is 0.00233745813 to 0.00233747813, with active pair sampled at 0.000000 and 1.000000. 
The parent gave .002723573 on a different 145-time grid with focal ratio .991312. The new tensor sample decreases but the curvature violation is already on the terminal surface, hence also on the initial surface by symmetry. To train on the first half, reflect the terminal peak through $\phi\mapsto\pi/2-\phi$ while keeping its material radius. The same-metric comparison gives no admissible refinement claim with this failure.

## A moving marked point from the best sampled interior sign orbit

**Numerical evidence.** Use the [orbit inequality](../results/R940-three-material-reflections-give-the-exact-marked-optimum-and-allow-a-sign-changing-waist.md). At the initial pose compare every radial sample on eight tracks with its counterpart from the rotated terminal map. For the largest displacement with coordinate products nonnegative up to roundoff, differentiate its length using both sets of boundary jets and the full body coefficient differences. Include this constraint in the coupled normal equations whenever it is stronger than the waist gap and the threshold is active. Keep all previously released physical variables.

Use [script](https://github.com/Rogerhu12/math-research-public/blob/5d0f2e4ae78031e0dc6e09fa4214936ad0743ce4/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/5d0f2e4ae78031e0dc6e09fa4214936ad0743ce4/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48908332898. Input annulus/pivot-1.npz SHA-256 6ebe3cdcfa7e8220de7d129c98285f0291a9f98ad93318ba449b001d2e20b427 from archive 16585753769 SHA-256 65a1ea8357e8bb1d5be41e62be8f2a6f83c0385cb58d6e4ee44c67c51fc80579. Output archive 16588054983 SHA-256 11b366e250d6fbef1693d5b70ee37248bf505a597a73421e88b0fb4962b7e1f5. pivot-0.npz SHA-256 2872de6d3abb78a9e2d228628847e03ff39d8840a4d6943e73615609e65df9cf, pivot-1.npz SHA-256 be14ddc04517eeaeca4af251f89850087f4fd18553202c42935b7aa84caddc80. 

The stages below use one reference disk each. The reference and its tensor can move between stages. The first line uses the input. These are independent checks at 267 angles and 19 radial sites per span. Focal checks use 0.29872. The last two columns apply only to position zero.

|stage|worst index|peak relative Gram|$v$|$\phi$|focal index|focal ratio|$v$|$\phi$|radius|marked gap|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|input|9|0.00039132631|0.029835579|0.22325334|9|0.9858873|0.01747042|0.1418974|1.493063744|0.8978841107|
|0|9|0.00060444935|0.027519789|0.21073703|18|1.013769|0.02173032|1.493658|1.493145308|0.8977942512|
|1|9|0.00045208711|0.027519789|0.20447888|0|0.9864257|0.001413895|1.249590|1.493101276|0.8977901095|

Maximum of the best relative directional gradient discrepancies 2.881345e-9. Final shared data, in the order of the waist coefficients followed by the log square root of the polar determinant, are $(0.238527740,-0.260085024,-0.0623252580,0.640603412,-0.467214175,0.220569940,-0.0484794746,0.0323424465,0.247252864)$. The smallest sampled divided area is 0.31020292. Finite stages give neither an all-time path nor a reach bound.

The maximizing test tracks were axial at each stage. The material radii at input and the two outputs were .00688758, .00878621 and .00820726, versus waist-only half-chord gaps .8977953351, .8976495219 and .8976589871. The final interior label improves the gap by more than .000131 on this grid. Despite that release, the final worst metric discrepancy is higher than on the parent, with its limiting sample still on disk nine. The parent remains the better design by that comparison. Keep the improved criterion and release the imposed common spatial scale in the next design.

## The fixed degree eighteen middle disk after adding both actual contact neighborhoods

**Numerical evidence.** [script](https://github.com/Rogerhu12/math-research-public/blob/a9feb1d3a808071fdbba68a1a6f6e71c6acade13/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a9feb1d3a808071fdbba68a1a6f6e71c6acade13/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48907908320. Retain the exact physical degree-eighteen interpolation scheme and the same middle control. Rebuild all nine free positions and their quarter-shifted mates while including the two earlier contact regions in the spatial and time sets. No low-turn control was blended during transfer. There are 16533 variables. Use tube radius .29887 for the focal check.

Input annulus/half-0.npz SHA-256 dc6ad07b9a48451d4f3923ba12dfe0569e757722b62a33497d9fa3ad63f0f273 from archive 16585313106 SHA-256 bf0813f665e4d74e4439cbac96be123d7178a9f51e805f2df076095b995e497c. archive 16587564723 SHA-256 c4c2c45b0ce1954768a1cfad3ce4f6ac37fec9dbef9da679c8b2bd8142b0ee81. half-0.npz SHA-256 cfaec9eb745fab83e8235c5968d469f4013e6a941ac4bf03dbea0b625c0bc89c. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|336|0.00242953731|0.970571987|0.120149526|1.49368732|
|2|425|0.00206147873|0.972614151|0.119502836|1.49363173|
|3|320|0.00193680138|0.974040819|0.119579374|1.49355239|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|325|0.00195228759|1.00000000, 0.0342620000, 1.53317917|0.989634832|1.49353195|0.898091732|0.885611835|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.0593393603, 1.24633810, 0.617283951)$. The minimum divided vertical speed is 0.0543965504, the minimum divided area is 0.473338993 and the minimum sampled cylinder margin is 0.117247149. 
The maximum over the local best relative directional differences is 1.01722e-8. The last finite free-comparison window is 0.00181497581 to 0.00181499581, with active pair sampled at 0.000000 and 0.1327160. 
On a separate set of 61854 material points, 649 cosine nodes gave maximum tensor sample .001954104451 at $(t,v,\phi)=(1,.034774,1.533139384)$ and maximum focal sample .990063319 near $(.387052138,.059855,.331322060)$. Applying the scalar trigonometric norm estimate to the directional relative errors gives a floating time estimate .001961568813. The separate cubic Hermite test of the four polynomial constraints (focal Schur complement after clearing denominators, divided height velocity, cylinder dot and squared cylinder inequality) gave lower estimates .000930635233, .0655304492, .1309777609 and .00380395705. The fourth-derivative allowance uses absolute cosine coefficients weighted by the fourth power of their frequency and a factor $(\pi/648)^4/384$.

The new tests are below .002 for the tensor and one for the focal ratio. The old continuous optimizer and these sampled estimates use different searches. No claim is made on the untested spatial regions or rounding. Apply the separate positive reconstruction to the physical controls and recover new candidate extremizers.

## Inverse autocorrelation on the parent degree eighteen motion

**Numerical evidence.** Before applying the contact correction, evaluate the parent with the new requested radius .29887, increased from the earlier .29885. Use [script](https://github.com/Rogerhu12/math-research-public/blob/13e70b150c4b7807170303160b66b6369654ab03/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/13e70b150c4b7807170303160b66b6369654ab03/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48911341052. Input annulus/half-0.npz SHA-256 dc6ad07b9a48451d4f3923ba12dfe0569e757722b62a33497d9fa3ad63f0f273 from archive 16585313106 SHA-256 bf0813f665e4d74e4439cbac96be123d7178a9f51e805f2df076095b995e497c. Output archive 16588179977 SHA-256 772518e2c4bbe45f349398b691192b691c1db2bd09af9b315c568753f5d28baa. positive-0.json SHA-256 fabd2c648eec527308a9f0897d9cbaaba182b634a62f452c52524e7ac68ab03f. positive-1.json SHA-256 e9ce5da6c8831e79611202dff099c442da3b851b68f6fc69490f6090ab47ef3f.

Apply [positive reconstruction](../results/R940-a-positive-reconstruction-of-all-time-tensor-and-normal-tube-inequalities-for-polynomial-positions.md) to physical degree 18. Use degrees 18, 36, 54 and 72 for height velocity, metric, sufficient focal test and sufficient cylindrical test. Interpolate each polynomial from the same 73 cosine nodes. The modified focal pencil applies the degree-54 multiplier to **both** the metric part and the signed curvature part. The ordinary column uses the same sufficient focal test with no modification. It is a comparison with the sufficient matrix bound, not the principal-curvature ratio itself. The test parameters are $R=0.29887$, $\epsilon=0.0022$, $\gamma=0.00000303567147724995$.

|material sites|N|ordinary tensor|modified tensor|ordinary focal|modified focal|min height velocity|min cylinder margin|min modified focal reference|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|14007|85|0.00216175462|0.00220499733|0.998738913|1.02553437|0.0717586699|0.0550900178|0.995870751|
|14007|144|0.00216210982|0.00217451801|0.999948923|1.00372955|0.0740371871|0.0553361568|0.995972212|
|14007|288|0.00216447522|0.00216718609|1.00002808|1.00060207|0.0741535094|0.0553887096|0.995992394|
|14007|576|0.00216536981|0.00216601119|1.00002808|1.00015873|0.0743812830|0.0553981139|0.995995734|
|14007|1152|0.00216544076|0.00216559643|1.00002808|1.00005931|0.0743945981|0.0554001379|0.995996194|
|48051|85|0.00216175462|0.00220499733|0.998726926|1.02854239|0.0717586250|0.0548007678|0.995868336|
|48051|144|0.00216210982|0.00217451801|0.999948923|1.00373892|0.0740356743|0.0550515222|0.995959199|
|48051|288|0.00216447522|0.00216718609|1.00002808|1.00060207|0.0741535094|0.0551050459|0.995989410|
|48051|576|0.00216536981|0.00216601119|1.00002808|1.00015873|0.0743812830|0.0551146241|0.995992503|
|48051|1152|0.00216544076|0.00216559643|1.00002808|1.00005931|0.0743945981|0.0551166856|0.995993058|

On the last grid at the largest N the modified tensor and focal maximum samples are at $(t,v,\phi)=(0.181750509, 0.127954830, 0.120937710)$ and $(0.375866380, 0.0475999600, 0.372443220)$. The modified focal ratio remains above one. The smaller ordinary grid on 85 intervals would miss the issue. In particular the new test does not certify the parent. These calculations use floating point and finite spatial grids.

## Knot insertion at fixed time and fixed central metric for the positive parameter spline

**Numerical evidence.** [script](https://github.com/Rogerhu12/math-research-public/blob/484363a43b64a32fda7d3f1e2415576e3effadc1/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/484363a43b64a32fda7d3f1e2415576e3effadc1/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48909893684. Rescale each half-clock from $[0,18]$ to $[0,36]$, doubling all existing internal knots. Insert the missing integer knots in $2,\ldots,34$, including those inside the two long end spans. This is exact for the whole parameter vector by the B-spline refinement identity. Recomputing all nonlinear geometric data therefore starts at the same physical path. The largest observed parameter discrepancy at 313 times was $8.89\cdot10^{-16}$ or less. Optimize the 36 independent noncentral rows with the central disk and polar product unchanged. Its stored middle-row drift is zero. The input sampled training maximum and focal ratio were .002329863 and 1.043975, respectively.

Input annulus/half-1.npz SHA-256 05ff3726dc3a4a170cfe73f7d020141080b704c096607bdbf01525aa52628e2a from archive 16587049759 SHA-256 6afb6828db8c25490d851baea485fc858b4f7f8672df0c30b00b7d1a64dc1b4b. archive 16589124654 SHA-256 0d8272b8198c2856c6b4558ff7ee44c0457235bf3ac8eadf524a109435cd1221. half-0.npz SHA-256 e136ff5b2234fb6c5a7833755bec1b631428c1bb317b316c0b466f07c9968b3f. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|336|0.00336334068|0.973328708|0.119975902|1.49352060|
|2|375|0.00262404816|0.973328708|0.119914097|1.49337619|
|3|308|0.00219793735|0.973328708|0.119921665|1.49321272|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|289|0.00231970886|0.996527778, 0.0598550910, 1.35910131|1.00234316|1.49321273|0.898163058|0.883677865|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.0841877100, 1.30417837, 1.00000000)$. The minimum divided vertical speed is 0.0817252694, the minimum divided area is 0.381767834 and the minimum sampled cylinder margin is 0.109651321. 
The maximum over the local best relative directional differences is 3.49739e-9. The last finite free-comparison window is 0.00206782530 to 0.00206784530, with active pair sampled at 0.000000 and 1.000000. The source sets the focal radius to .29878. The independent focal sample still exceeds one and the largest independent tensor sample occurs very near the end. Relative to the earlier independent .00232987 the decrease is small. This single time refinement gives no convergence evidence at the requested tolerance.

## All four positive reconstruction tests on the corrected degree eighteen motion

**Numerical evidence.** The common middle disk is unchanged from the parent. Use the new outer contacts and the corrected physical coordinates throughout. Use [script](https://github.com/Rogerhu12/math-research-public/blob/b33357164a1e9f45a851bae5dc4f335ce8c62c1b/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b33357164a1e9f45a851bae5dc4f335ce8c62c1b/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48912315784. Input annulus/half-0.npz SHA-256 cfaec9eb745fab83e8235c5968d469f4013e6a941ac4bf03dbea0b625c0bc89c from archive 16587564723 SHA-256 c4c2c45b0ce1954768a1cfad3ce4f6ac37fec9dbef9da679c8b2bd8142b0ee81. Output archive 16589462873 SHA-256 4f1395a8cbcec04397a5dc1c91ffa6757a0a887aab6323111dc7f1b35cfd4a45. positive-0.json SHA-256 80dde3b951524cfe3a5d5786b3b9acf798b906b9008823b2bcd35d38060a7c2b. positive-1.json SHA-256 e2e28840bfb79083fe26cff157683e7b9927787090883a5a9baeee6cc985359a.

Apply [positive reconstruction](../results/R940-a-positive-reconstruction-of-all-time-tensor-and-normal-tube-inequalities-for-polynomial-positions.md) to physical degree 18. Use degrees 18, 36, 54 and 72 for height velocity, metric, sufficient focal test and sufficient cylindrical test. Interpolate each polynomial from the same 73 cosine nodes. The modified focal pencil applies the degree-54 multiplier to **both** the metric part and the signed curvature part. The ordinary column uses the same sufficient focal test with no modification. It is a comparison with the sufficient matrix bound, not the principal-curvature ratio itself. The test parameters are $R=0.29887$, $\epsilon=0.0022$, $\gamma=0.00000303567147724995$.

|material sites|N|ordinary tensor|modified tensor|ordinary focal|modified focal|min height velocity|min cylinder margin|min modified focal reference|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|14007|85|0.00194473278|0.00198320206|0.980527586|1.00734525|0.0779522539|0.0553431019|0.996297420|
|14007|144|0.00194473278|0.00195575927|0.982252291|0.986485152|0.0781306682|0.0556140676|0.996348254|
|14007|288|0.00194473278|0.00194716690|0.985066468|0.985972720|0.0815869270|0.0556719602|0.996362060|
|14007|576|0.00194473278|0.00194530699|0.985066468|0.985273145|0.0819368305|0.0556823224|0.996364794|
|14007|1152|0.00194473278|0.00194487235|0.985066468|0.985115918|0.0819485624|0.0556845527|0.996365406|
|48051|85|0.00195401631|0.00199710612|0.989131873|1.02695487|0.0779522539|0.0550395256|0.996287561|
|48051|144|0.00195401631|0.00196636840|0.989303086|0.992612635|0.0781306682|0.0553156651|0.996341280|
|48051|288|0.00195401631|0.00195674333|0.990782215|0.991242191|0.0814777012|0.0553746526|0.996355866|
|48051|576|0.00195401631|0.00195465964|0.990782215|0.990886939|0.0815589428|0.0553852109|0.996358758|
|48051|1152|0.00195401631|0.00195417269|0.990782215|0.990807247|0.0815962825|0.0553874835|0.996359406|

On the last grid at the largest N the modified tensor and focal maximum samples are at $(t,v,\phi)=(1.00000000, 0.0347740000, 1.53430111)$ and $(0.386461868, 0.0598550000, 0.330406115)$. The last grid has positive margins in all four sufficient tests for every N from 144 in the table. In particular inverse reconstruction works on this spatial sample while the preceding physical disk still missed the sufficient focal bound. At N=85 the sufficient focal test fails here as well. No interval spatial enclosure is implied. These calculations use floating point and finite spatial grids.

## Nonuniform physical chords chosen in a single orthonormal frame

**Numerical evidence.** Sample the degree-18 physical position interpolant on the lattice $i/2160$. In the frame of the same central disk let $X,Y$ be the two $3\times 2$ endpoint differentials of a proposed physical chord, $L=I-X^TX$, $P=I-Y^TY$, $B=(X-Y)^T(X-Y)$. On each fifth $[u,v]$ of that chord, the middle Bernstein coefficient for the loss of metric is
$$
 (1-h)L+hP+(h-uv)B,\qquad h=(u+v)/2.
$$
Use the maximum eigenvalue on the search grid to select the next node by expansion and bisection with safety factor 0.946. This is a greedy heuristic with no claim of monotonicity or minimality. For each chosen chord, independently check all five middle coefficients and seven equally spaced positions including both ends on a shifted material grid. Reflect the first half in time with the usual quarter shift in material and inverse spatial rotation. The interpolation is of Cartesian positions, including the polar and waist terms.

Use [script](https://github.com/Rogerhu12/math-research-public/blob/0a6f201a01c5a5b5d5cb8cfc82c3d4660233a164/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0a6f201a01c5a5b5d5cb8cfc82c3d4660233a164/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48912640464. Input annulus/half-0.npz SHA-256 cfaec9eb745fab83e8235c5968d469f4013e6a941ac4bf03dbea0b625c0bc89c from archive 16587564723 SHA-256 c4c2c45b0ce1954768a1cfad3ce4f6ac37fec9dbef9da679c8b2bd8142b0ee81. Output archive 16590187303 SHA-256 ce1cf64cb683308af737987694d250cb39ab1081235ede95cfa7c5b1b0229a98, limits.json SHA-256 69e64eedc5900369693af6e1544e6932267fd384f4a60f7d498040f1337f054b. The last column uses $R=0.29887$.

|nominal loss budget|half chords|sites|peak relative tensor|middle loss|focal ratio|
|---:|---:|---:|---:|---:|---:|
|0.002045|33|48848|0.00198688909|0.00200475380|0.989645116|
|0.0022|30|48848|0.00212112777|0.00214252165|0.989824790|
|0.00235|28|48848|0.00224910882|0.00228014124|0.990235888|

For the first choice the lattice numerators are 0, 10, 41, 101, 147, 190, 220, 250, 285, 318, 351, 383, 414, 443, 471, 498, 526, 555, 583, 612, 641, 670, 700, 732, 763, 794, 827, 862, 897, 932, 967, 1007, 1052, 1080. The smallest sampled divided vertical and cylindrical margins exceed .07261 and .12050, respectively. The maximum initial radius on that grid is below 1.493553. The grid maximum of the five middle loss tests occurs on the short first-shoulder portion at time .08199074. A full interval enclosure is needed to use this as a whole-sphere result. This changes the time path without changing the central tensor.

## A quadratic spline through the two fixed boundary controls of the walked disks

**Numerical evidence.** Use [script](https://github.com/Rogerhu12/math-research-public/blob/00f808e7c387cd9a0c5ea7f025197e105774e695/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/00f808e7c387cd9a0c5ea7f025197e105774e695/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48910442672. Input annulus/bridge.npz SHA-256 8a4dfad31301c1f5df0c6820574adf7c827dd2c770a4bbb405b9a911d9dd706c from archive 16585764809 SHA-256 193d4728766af2ad466d3c5385554bd965be0180096aba0d0d9bc5708311116d. Output archive 16591080207 SHA-256 72419ab96fb94554fabc456cb41413a56848f9cd2177ba8d82900396a14f6523. string-0.npz SHA-256 c03bf5d372f7c1938c1ccff499da0413adcef590d7e8b10dbe5d3add1dd35284, string-1.npz SHA-256 bdaa16519d3cb47c27d5a1859d8a1ed742a6b81de78b2786ca1a3a2137f6a6c8. 

On the half path hold the initial and middle controls from the walked disks and the entire central comparison tensor. Use a clamped quadratic spline in the parameter vectors on 21 intervals. The 21 inner controls, each with 1,837 coordinates, are now free together. Rebuild the actual geometry and its derivatives at each observation. The Gauss–Newton matrix has block half-bandwidth two since at most three consecutive controls enter at any time. The worst of the four best relative directional tests was 1.72340210e-9. The focal column uses radius 0.29872. Counts include reflection.

|stage|times|peak relative Gram|time|focal ratio|vertical margin|cylindrical margin|
|---|---:|---:|---:|---:|---:|---:|
|input|337|0.0669553394|0.119047619|1.11133377|0.0502015737|0.0994052620|
|work 0|85|0.0192033702|0.119047619|1.10811128|0.0735098184|0.148597849|
|check 0|337|0.0195836293|0.119047619|1.25035505|0.0599454698|0.119404720|
|work 1|127|0.0189559918|0.119047619|1.12806663|0.0561992425|0.104903792|
|check 1|337|0.0190482194|0.119047619|1.13047789|0.0510511539|0.0915589295|

The final independent tensor sample is worst at $(v,\phi,t)=(0.154063840, 0.0857594379, 0.119047619)$ and the highest sampled focal ratio occurs at $(0.00589760000, 0.00000000, 0.136904762)$. The initial radius and half-gap are 1.49306216 and 0.897795579. The residual is strongly concentrated in the interior. The result fails both the metric and focal targets on samples. The construction holds the comparison fixed but does not show convergence.

## A direct reference read for the enlarged physical end contacts

**Numerical evidence.** [script](https://github.com/Rogerhu12/math-research-public/blob/e000ee04bb87269b030d9943396045e2d363d314/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/e000ee04bb87269b030d9943396045e2d363d314/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48909514728. Restart from the enlarged disk controls. Use the original central row from a second input annulus/center.npz SHA-256 a433bb77041ca313834fc5ceb8d53c0d099c0a3fa6a27c45c46683f60c797ebf obtained as half-1.npz in archive 16580679748 SHA-256 adb69c4367dbaa7eaa31469b1451b80722b5d97c7fbe331212299050db0937a7. The binary polar product is the same. Keep the lifted middle row unchanged and evaluate its comparison against the original unconsolidated field throughout. The maximum transfer discrepancy reported on the check grid was below $1.71\cdot 10^{-13}$.

Input annulus/half-1.npz SHA-256 2edc37ccef91784f8dcc1552c99ed228d900eda450554e37613c6222bca69c73 from archive 16587807116 SHA-256 854f2aab5b9f79ac66ea6daf752c14333f9b0e19bc44c85b6b08bc6f81ba7c72. archive 16589359048 SHA-256 9e81ff24d1d5bcfc9cfefc564e193d6ce902996b658a416d12c37960aa30483e. half-0.npz SHA-256 770bba202113dab9449cdf77beb6dcfb40f6394856e4e953b5b4df2bcf5faeec. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|336|0.00390673878|0.969661299|0.160825168|1.49341493|
|2|469|0.00304621559|0.968984910|0.161378523|1.49331376|
|3|426|0.00250406049|0.971945323|0.161395367|1.49330942|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|253|0.00250690794|1.00000000, 0.240178280, 0.0400863673|0.994614045|1.49330494|0.898029738|0.894120681|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.988200000, 1.03403659, 0.777777778)$. The minimum divided vertical speed is 0.0839955471, the minimum divided area is 0.657394296 and the minimum sampled cylinder margin is 0.162522920. 
The maximum over the local best relative directional differences is 3.09370e-10. The last finite free-comparison window is 0.00220978298 to 0.00220980298, with active pair sampled at 0.000000 and 1.000000. The final independent focal maximum is below one but the largest relative tensor error on the independent grid moves to the terminal time. Its .00250691 exceeds the parent's .00242448. Retain the earlier maximum as the better one on its own grid. Neither the comparisons on different grids nor this unsuccessful continuation establish a floor.

## Physical disks through a moving diagonal waist harmonic

**Numerical evidence.** Use the [diagonal reflection basis](../results/R940-turning-the-first-waist-harmonic-through-a-single-diagonal-mirror-and-a-section-test.md) with the two ordinary coordinate reflections released. Lift the retained five-position field exactly into the larger half-turn basis. The solve has 9,135 variables. Change the sine coefficient of the first nonconstant middle turn harmonic to .013, solve all the independent disks together, change this coefficient to .032 and solve again. Before the two corrections the largest training tensor discrepancies were .010779 and .015956 respectively. Only this harmonic of the middle turn and one cosine coefficient of position nine are prescribed in the moving waist blocks.

Use [script](https://github.com/Rogerhu12/math-research-public/blob/bd01e7bf3a357e4e6ae34d5c056831493f1414ee/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/bd01e7bf3a357e4e6ae34d5c056831493f1414ee/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48912285374. Input annulus/pivot-1.npz SHA-256 735f6a3d2f238b3a062204ec4e6a5f5ac472de3418ef29ed5556bdb2817221ee from archive 16586360028 SHA-256 901d38a1916471c5334e2ed4c0c51e1440e27cf3ed04ba65f0d60a38cb251e65. Output archive 16591300605 SHA-256 5d7553df6fea9be76fdbbf311b115b72d5404f8560167b99ade3b0f42b580174. pivot-0.npz SHA-256 877a43c0903ef7de306a32053949ad0af7ba2057a95d3e9fb0402e90c0433a05, pivot-1.npz SHA-256 e357cdc2459ad48bcc84dfec14fc761a1506892ac0b8ac09744ac16c73d89696. 

The stages below use one reference disk each. The reference and its tensor can move between stages. The first line uses the input. These are independent checks at 315 angles and 14 radial sites per span. Focal checks use 0.29872. The last two columns apply only to position zero.

|stage|worst index|peak relative Gram|$v$|$\phi$|focal index|focal ratio|$v$|$\phi$|radius|half-chord gap|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|input|9|0.00058049009|0.028775857|0.18688963|0|1.006364|0.0001262857|2.144112|1.493073986|0.8977955788|
|0|9|0.00080523040|0.031918714|0.20696371|0|1.008695|0.09236153|2.806556|1.493112986|0.8977972847|
|1|9|0.00066784797|0.030347286|0.20696371|0|0.9948091|0.004126286|0.9798156|1.493152179|0.8977944971|

Maximum of the best relative directional gradient discrepancies 7.062050e-9. Final shared data, in the order of the waist coefficients followed by the log square root of the polar determinant, are $(0.281266542,-0.419075056,0.319242343,0.230570789,-0.163692182,0.0320742433,0.185834590,-0.172113268,0.175870238,-0.0605259098,0.0361077395,0.0423597784)$. The smallest sampled divided area is 0.39368307. Finite stages give neither an all-time path nor a reach bound.

The half-circle test uses the half-chord **norm** difference. The common curvature basis is $1,\cos(4\phi),\ldots,\cos(20\phi),\sin(2\phi),\sin(6\phi),\ldots,\sin(18\phi)$, followed by the shared polar logarithm. In the second output the first interior radial samples have a maximum focal ratio below one. In particular, the radius column alone cannot decide the reach.

**Boundary check.** Separately use the saved waist coefficients from each PIVOT_END line. For $j=0,\ldots,20000$ put $\phi=\pi j/20000$. With $K_0$ in the preceding basis and $w$ in the logged order, evaluate
$$
 .29872\cdot1.0477\,|K_0(\phi)|\bigg/\left(1+\sum_{i=1}^8 [w_i\cos(2i\phi)+w_{i+8}\sin(2i\phi)]\right).
$$
This is the ratio for transverse normal curvature exactly at the waist. In disk order 18, 0, 9 the floating maxima are 0.67462049, 1.0203323, 1.0185506 for the first solve and 0.80834600, 1.0533228, 1.0215797 for the second. The last initial-disk maximum is at $\phi$ near 1.530584. Thus the interior maximum .994810 on its grid misses the limiting contact at the waist. Include the boundary curvature explicitly in further solves. This is a defect of the saved positions at the specified radius, with no exclusion of the diagonal mechanism.

## Exact insertion into the coupled piecewise affine time correction

**Numerical evidence.** [script](https://github.com/Rogerhu12/math-research-public/blob/7e7645113b32a549a22f959003cd96464a3b62c2/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/7e7645113b32a549a22f959003cd96464a3b62c2/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48908658373. Keep the cubic spline of the 37 physical parameter rows. Bisect each half-clock correction interval, recording its old value at each new knot. The parameter function and hence all nonlinear geometric data agree for every time at entry by affine interpolation. The recorded maximum parameter difference in a comparison with seven subintervals on each refined interval is below $4.45\cdot10^{-16}$. The dimension increases from 17,473 to 34,006. After this lift the solve moves the central reference along with the physical positions. The end witness now also tests interior sign orbits.

Input annulus/clock-1.npz SHA-256 1d92a55d17335ca45a70db16b90a79403689793e0096bb0c43972f5614b851fc from archive 16586734547 SHA-256 1fc71bf9702cd303e4cd32a5fad05a9ae911e06121d52261313b41f74bc60e41. Output archive 16591381168 SHA-256 5c03a7d988683c98941fe8e5776a2156fa10893156406975e41e8cb3a0ee33bf. clock-0.npz SHA-256 ceee9ce33257ff1240b9de7544d9f854756302c9deeaabb4e297d2b04eed6b91. clock-1.npz SHA-256 29e1e7c23042cfeb50bad869e6e4cad07d50a0cd5f32d60cda1b9a2f76e06d60.

The solve has 34006 variables. The maximum over the per-block best relative directional errors for the half sum of squares is 2.3538379e-9. The focal column uses radius 0.29866. Radius is tested on the initial pose. The clock count includes the reflected half.

|stage|times|relative tensor|focal ratio|cylindrical margin|vertical ratio|initial radius|marked gap|
|---|---:|---:|---:|---:|---:|---:|---:|
|input|397|0.0034192178|1.0569329|0.040617709|0.024826912|1.4945989|0.89709572|
|training 0|109|0.0048108336|0.99601535|0.17939328|0.084536483|1.4938449|0.89732442|
|test 0|397|0.0048039051|1.0040720|0.13782922|0.060782173|1.4938997|0.89732444|
|training 1|145|0.0044040861|0.99637212|0.17788955|0.083668249|1.4939942|0.89724553|
|test 1|397|0.0044277893|0.99635083|0.16652642|0.073561331|1.4940171|0.89724552|

The last independent tensor maximum sample has $(v,\phi,t)=(0.030576000, 0.0000000, 0.0000000)$ and the focal maximum sample has $(v,\phi,t)=(0.0020276364, 1.1936236, 0.38383838)$. The six common Gauss data at the waist and the common log polar curvature in that order are -0.36700718, 0.33405575, -0.14976204, 0.20808969, -0.065664712, 0.068583838, -2.4146431. On this common independent grid the final improvement in sampled focal ratios costs a higher tensor error at the initial disk. The sampled initial radius is still above the cage $5R=1.49330$. The last interior witness at $v=.00057309$ adds less than $1.3\cdot10^{-8}$ over the waist. Nothing here implies a tube or fixed-input convergence.

## Correcting the interior polar contact of the thirty seven position cubic

**Numerical evidence.** [script](https://github.com/Rogerhu12/math-research-public/blob/4be2c9b814e9095d31f12202dee79c36d2f15506/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/4be2c9b814e9095d31f12202dee79c36d2f15506/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48908396098. Return to the enlarged half-clock of 19 independent positions and their reflected mates, keeping the central position and its full tensor. Use a not-a-knot cubic on each half in physical Cartesian space. Up to distance $1/8192$ from a terminal time use the actual first chord, blending back to the cubic linearly by $2/8192$. Add the polar neighborhood missed by the earlier check near $t=4/9$ to the training set. The initial sampled training tensor and focal maxima are .002605545 and 1.047618. The reported middle transfer discrepancy and the final stored central row drift are both zero.

Input annulus/half-1.npz SHA-256 d3eb5860dd365c37dc1109d9188331468558312692a7e84051080e01b142ab30 from archive 16586083922 SHA-256 f38cb6d92d10c54a04cec325542ab980c29f69d29235fea40a78e55551eb2c10. archive 16591026880 SHA-256 804f158a037691f0eb2f05ee88a73b106cabcb85884899b6c7d21bbbc61b182e. half-0.npz SHA-256 1285e733f33755c10c741cdf4b02f41cb68c1f57b97fb674d337570c56344279. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|340|0.00382851366|0.961554817|0.154154915|1.49302917|
|2|426|0.00251786884|0.967453237|0.154172483|1.49274774|
|3|355|0.00220870996|0.972455168|0.154181513|1.49261053|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|217|0.00223999685|1.00000000, 0.314492000, 1.54461990|1.00751276|1.49262078|0.898172263|0.889116897|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.189366400, 0.0581616331, 0.115740741)$. The minimum divided vertical speed is 0.0937985465, the minimum divided area is 0.426093933 and the minimum sampled cylinder margin is 0.147374455. 
The maximum over the local best relative directional differences is 3.78831e-9. The last finite free-comparison window is 0.00201994491 to 0.00201996491, with active pair sampled at 0.000000 and 1.000000. Both the tensor and focal peak samples fall on the independent check compared with the previous .00260517 and 1.04614. The focal peak moves off the polar region to an intermediate radius, with ratio above one. This remains a failed curvature check even at the improved tensor peak.

## The nonremovable focal contact in the first quintic span

**Failed interval tests, with an independent analytic explanation.** Use annulus/pivot-1.npz SHA-256 735f6a3d2f238b3a062204ec4e6a5f5ac472de3418ef29ed5556bdb2817221ee from archive 16586360028 SHA-256 901d38a1916471c5334e2ed4c0c51e1440e27cf3ed04ba65f0d60a38cb251e65. In [script](https://github.com/Rogerhu12/math-research-public/blob/605efbc15f794f2282f9ef7b4d9373220133bfe3/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/605efbc15f794f2282f9ef7b4d9373220133bfe3/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48907489148, archive 16590282135 SHA-256 7050763ab45a8f6440b065de33c2ab6351bbc3fce2a7e5f4b7dd4d31f22007d9, disks.json SHA-256 6f3d8e1667958f75c7c4d0304bab12fd1b57820ef9cdd8985f6a7bba4359b5d8, axis.json SHA-256 a447b497112bba6ce46dd178e628c3aa2f14e0bd6bec2541863ed11cfd46b4e0, the 384 angular panels on every span gave 5,158,449 accepted leaves and twelve unresolved focal tests, all in span zero at position zero. At radius .29872 with relative tensor threshold .000607 the radial depth limit was 11 and the angular limit seven.

Use [script](https://github.com/Rogerhu12/math-research-public/blob/71ace952c78bbfa0a565ee7090c439a550276d87/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/71ace952c78bbfa0a565ee7090c439a550276d87/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48914094313, archive 16590937675 SHA-256 ce45d6ba1a21965689d75c5b9536aff94f69ae03d49ef53466769584fdb45aa6, disks.json SHA-256 53bb5af4f8d433bf3bdf04f78ef199161dce995a791a936b0fcf5b4dd5b27759, axis.json SHA-256 db2f949df83eef1cd0cae071f06182fc5b913ded369aeba183971d5d175bc16e on precisely that entire span of the first disk. Reducing the trial radius to .298685, increasing the angular Taylor degree from 13 to 17, and allowing radial depth 17 and extra angular depth 14 gives 24,548 accepted leaves and the same count of failures. Both computations give a sampled material-axis witness at $v=.00410546112060546875$, with norm between .89783055032934 and .89783055032935. That witness does not resolve the focal problem.

The discrepancy is already present at the boundary. At $\phi=.995$ in position zero the ratio $.298685\,C |J|/q$ exceeds 1.027 using the first-order turn $q$ and shared Gauss field $J$ of the unmodified positions. The boundary acceleration therefore requires an actual correction. Its cause is distinct from the even-order primitive issue. Both orders used here are odd.

## Infinitesimal and higher order metric equations on the adjusted middle disk

**Numerical evidence.** Use the [adjusted middle map](../results/R940-the-sign-changing-waist-has-a-uniform-exact-annulus-for-the-prescribed-central-disk-metric.md) itself as comparison on the complete double disk. Freeze its waist curvature polynomial, pole determinant and all position coefficients. Write $x=w_1$ for the first moving arclength turn coefficient, in its original units. Require the moving disk at $-x$ to be the quarter-turn conjugate of the one at $x$. This separates the formal equations into two linear systems.

Write $(Z_j,B_j)$ for the coefficients of $x^j$ in header and free body, and $F_j$ for the Cartesian position coefficients after **nonlinear reconstruction**. In the body, at frequency index $l$ the horizontal coefficients satisfy $Y_l=(-1)^{l+j}X_l$ and vertical coefficients vanish for $l+j$ odd. The changing turn coefficients have index of parity $j$. Pole height may vary at even orders and logarithmic anisotropy at odd orders. The clock gives $(w_1)_j=[j=1]$. In particular the dimensions before fixing the clock are 933 for even orders and 904 for odd orders.

If $U_i$ is the derivative of $F_i$ in a reference orthonormal frame at a material point, the coefficient to cancel is
$$
 \sum_{i=0}^j U_i^T U_{j-i}.
$$
The $j$-th header and body enter only through the linearization at the fixed center. Use the lower orders in the power series for the unit normal, reciprocal turn, polar exponentials and arclength integral, then apply the resulting known term on the right. The linear operator in each parity is computed once. Fit the two diagonal entries and $\sqrt2$ times the mixed entry with a small quadratic regularizer on the field and its spatial derivatives. The solve uses normal equations in binary64. The independent coefficient check uses the nonlinear recursion again on a different grid. At nonzero $x$ substitute the truncated **parameters** in the original analytic map before measuring its first and second derivatives.

Use [script](https://github.com/Rogerhu12/math-research-public/blob/bbace4f5e3f7ae64503926cc080212e700f6af95/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/bbace4f5e3f7ae64503926cc080212e700f6af95/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48917090088. Input annulus/pivot-1.npz SHA-256 735f6a3d2f238b3a062204ec4e6a5f5ac472de3418ef29ed5556bdb2817221ee from archive 16586360028 SHA-256 901d38a1916471c5334e2ed4c0c51e1440e27cf3ed04ba65f0d60a38cb251e65. Output archive 16590949314 SHA-256 4fb2f442f64591d4ff6400a44c446e05630c8dd8910da8a8ed78bea0fc209a30. Fit at $30\cdot8$ radial sites and 89 angular sites, check at $30\cdot12$ and 179 respectively. For $\mu=10^{-8}$ the columns give the spectral peak of the individual coefficient, its rms, maximum Euclidean position coefficient, and the independently reconstructed full relative error and focal ratio at $x=.01$ using all coefficients through that degree. The radius in the ratio is $.29869$.

|degree|coefficient peak|rms|max position|relative metric|focus|
|---:|---:|---:|---:|---:|---:|
|1|0.02718033|0.004207732|0.3491187|0.0002783250|1.268116|
|2|0.2754078|0.02160610|0.6126361|0.0002759402|1.197917|
|3|4.462622|0.2672556|5.588971|0.0002762849|1.208782|
|4|236.0662|12.11813|507.6375|0.0002762959|1.205224|
|5|14563.96|674.1478|9195.547|0.0002762953|1.205564|
|6|554995.7|27096.37|1001781|0.0002762945|1.205743|

For all three regularization choices the first-order peak occurs at $(v,\phi)=(.2882578783,.8928779053)$ on this check. At $x=.003$ the degree-six parameters in block zero give metric peak $.00008196590$ and focal ratio $1.05657$. The waist principal curvature ratio is below $.746$ there. At $x=.033$ the predicted minimum turn is already negative. Small regularization changes do not solve the linearized defect.

|block|regularizer|first-order peak|series and price file SHA-256 in order|
|---:|---:|---:|---|
|0|1e-8|0.02718033|598ca9ca64629f3f57d1556e2cb5a07dddd86ad869c74d915785356c7e9287bb 06d2f223f21c728199dabf2a94d903819bf2a065eac852a5e999302a2ff63a38|
|1|1e-10|0.02717993|aea967dfbec92ef18e95db8728398cee4f11a83baa9972a7300d7f5fe0eac3dc ed4b2e3fcbe5eea47ee3f9537b82f40853c4317cc47dc99e0450d533942601a5|
|2|2e-12|0.02717992|b91b0abedc55f7f3a6196ee9e20262070f0b192e45e4243718fa73b9a85fd956 ca5832fe96f97d48735629eb3da816ddf88c3083dde679f22879b80184338d16|

Files are series-i.npz and prices-i.json, with i the block number. The coefficient peaks are sampled residuals from a finite, regularized system. They do not prove an obstruction to an infinitesimal bending. This result motivates varying the center jointly with a normalized velocity, while retaining the actual distant poses and a positive finite excursion in the objective.

## The actual first-span Cauchy recurrence on the two noncentral disks

**Numerical evidence on the physical data.** Use the adjusted quintic prescription of [the exact strip calculation](../results/R940-the-sign-changing-waist-has-a-uniform-exact-annulus-for-the-prescribed-central-disk-metric.md). Set $u=v/.008$ on this first span and $\ell=.008 L$. Write $X=\sum_j u^j X_j(\phi)$ and use $Y$ for the adjusted central map, always keeping $Y^*e$ fixed. Start with the first three position coefficients of the actual noncentral map, which match the required boundary jets. There is a direct triangular calculation in the $u$ powers.

At order $j\ge3$ take the defect $Y^*e-X_{<j}^*e$ and extract its $uu,u\phi,\phi\phi$ coefficients at orders $j-1,j-1,j$, respectively. Call them $a,b,c$. Then
$$
 X_j=\frac{a}{2j\ell}e_z+P T+Q n,\qquad
 P=\frac{b}{j C},\qquad Q=\frac{c/(2C)-P_\phi}{q}.
$$
Indeed the missing terms in the three equations are $2j\ell X_j\cdot e_z,jC X_j\cdot T,2C\,T\cdot\partial_\phi X_j$ and $T_\phi=-qn$. These determine the same series as the analytic continuation. They can be evaluated with derivatives in angle at each actual test site without any spatial differencing.

Use [script](https://github.com/Rogerhu12/math-research-public/blob/a14ab8a21d3d0229805939fda2bd4740452b0d6a/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a14ab8a21d3d0229805939fda2bd4740452b0d6a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48916527829. Input annulus/pivot-1.npz SHA-256 735f6a3d2f238b3a062204ec4e6a5f5ac472de3418ef29ed5556bdb2817221ee from archive 16586360028 SHA-256 901d38a1916471c5334e2ed4c0c51e1440e27cf3ed04ba65f0d60a38cb251e65. Output archive 16592380511 SHA-256 e896264e1931bef6b4ddd304a5cafbaa992b33784ea0eeb941bd7937c0fb4b08, front.json SHA-256 b55a161f7ecd9e942b402ca0c84a4ec76e6346b61eb38b95a66da5d413a28847. Use 256 angular centers per quadrant and 121 equally spaced values on each selected interval, including zero and the right edge. Angular jets are calculated using Arb at 210 bits and order 25 before extracting the Cartesian coefficients and their first and second derivatives. The later evaluation and extrema are floating point. The two noncentral positions are indexed 0 and 1 in the output, corresponding to actual slots 0 and 9.

For the **series alone** at maximum $u=1/16$ the following columns list the peak relative full Gram error and peak focal ratio for radius .29869. Both are measured against the original full first span of the adjusted central disk.

|degree|slot 0 Gram|slot 0 focal|slot 9 Gram|slot 9 focal|
|---:|---:|---:|---:|---:|
|3|0.0006999458|0.9750275|0.0006989652|0.9754015|
|4|0.00001369322|0.9750275|0.00001369322|0.9754015|
|5|6.293940e-8|0.9750275|5.286238e-8|0.9754015|
|7|8.910462e-10|0.9750275|1.617485e-9|0.9754015|
|9|6.815522e-12|0.9750275|1.549906e-11|0.9754015|

Keeping degree nine and changing only the evaluation length gives the following. The last four columns concern a different map, a **compact correction** of the actual closed disks. Through the indicated order match the new series at zero by adding $c_i u^i(1-u/w)^3$ in increasing order starting at three, with $c_i$ the new coefficient minus the current coefficient. Keep the old map for $u\ge w$. This preserves two derivatives at the join. It includes the old contact at $w$.

|$w$|series 0 Gram|series 0 focal|series 9 Gram|series 9 focal|compact 0 Gram|compact 0 focal|compact 9 Gram|compact 9 focal|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0.0625|6.815522e-12|0.9750275|1.549906e-11|0.9754015|0.000007434333|1.257706|0.00001521406|1.355855|
|0.125|3.212765e-9|1.097561|7.320600e-9|1.028483|0.00002675861|1.654545|0.00005076692|1.739477|
|0.25|0.000001460725|1.354544|0.000003274578|1.285484|0.00008977237|2.406930|0.0001326974|2.372130|
|0.5|0.0006539277|2.726956|0.001316647|2.482181|0.0003445429|3.681982|0.0004319333|3.777593|
|1|2.687003|73.06076|16.32716|99.73118|0.001580441|4.499109|0.002200569|6.547373|

At $w=1/8$ both degree-nine series miss the focal target near $\phi=1.31001959$ despite small tensor errors. Even at $w=1/16$ the degree-nine compact return has a new focal peak. The leading positions of the two raw series at this length differ from their adjusted physical maps by up to 2.249870e-7 and 2.273640e-7, respectively. Thus the small position gap alone does not permit a rapid join. The data neither estimate a tail of the infinite series at $w=1/8$ nor exclude other ways of joining to the caps. The explicit central third and higher jets, the rate of return to the outer disk and the available curvature margins must be coupled.

## Raising the actual Cartesian motion from degree eighteen to degree twenty six

**Numerical evidence.** [script](https://github.com/Rogerhu12/math-research-public/blob/22dfdc74a5d30df9e6141deec9f1346b2379ef78/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/22dfdc74a5d30df9e6141deec9f1346b2379ef78/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48912930631. The objects here are the physical positions themselves. Lift the degree-eighteen movie to the 27 Lobatto times by interpolation. Add at each new node the actual changed disk minus its own seed disk, then interpolate these Cartesian differences at degree 26. Store all three parts as coarse, rows and zero. The arclength parameters at seed indices 5, 8 and 11 were pulled toward their neighboring chords to retain positive turn. This cancels from the lifted map at zero increment. It is essential to subtract the actual seed maps, even away from the seam. Interpolation is exact on the starting polynomial by uniqueness. On 301 check times the largest entry of the difference of cardinal matrices was $6.995\cdot10^{-15}$ or smaller. The solve with 23881 variables holds the middle map and its full metric unchanged. Use radius .29887.

Input annulus/half-0.npz SHA-256 cfaec9eb745fab83e8235c5968d469f4013e6a941ac4bf03dbea0b625c0bc89c from archive 16587564723 SHA-256 c4c2c45b0ce1954768a1cfad3ce4f6ac37fec9dbef9da679c8b2bd8142b0ee81. archive 16591734624 SHA-256 9c61ec76342ca7957f948dacd112d1f9f5aab8bb09843216d2f243c60d08191c. half-0.npz SHA-256 c63121cc4e136e86bc6bb492f3319e41cdf096bb1bcb11fd371c2163493d9dd7. 

The following are finite samples. Here a block is the work between two penalty changes. The radius column is at the initial time only.

|block|steps|peak|focal ratio|cylindrical margin|initial radius|
|---:|---:|---:|---:|---:|---:|
|1|427|0.00236389795|0.971625386|0.126369970|1.49366653|
|2|481|0.00202088172|0.974728054|0.120577781|1.49358433|
|3|397|0.00192112031|0.974942136|0.120066499|1.49353795|

|saved stage|independent clocks|relative tensor peak|$(t,v,\phi)$|focal ratio|initial radius|end half-chord difference|penultimate difference|
|---:|---:|---:|---|---:|---:|---:|---:|
|0|365|0.00191622192|1.00000000, 0.299143114, 1.45122458|1.00824137|1.49352253|0.898089872|0.877416083|

On the last independent grid the maximum focal sample occurs at $(v,\phi,t)=(0.0776880273, 0.754610555, 0.579670330)$. The minimum divided vertical speed is 0.0727456671, the minimum divided area is 0.473368428 and the minimum sampled cylinder margin is 0.117552367. 
The maximum over the local best relative directional differences is 7.30564e-9. The last finite free-comparison window is 0.00180404002 to 0.00180406002, with active pair sampled at 0.000000 and 0.1373626. 

The independent 729-time cosine grid gives peak $.0019216423$ rounded upward at $t=0,v=.301948658,\phi=.120476916$. Its focal ratio reaches $1.01008191$ at $t=.420504358,v=.0778512,\phi=.816265893$. The last optimization grid had focal peak $.97494214$. This missed contact prevents using the degree-26 result as a thick improvement.

## Inserting two physical disks on the near side of the five position clock

**Numerical evidence.** Start with the three independent positions of the lower dimensional five-pose fit. Form the two conjugates by reflecting the turn and polar signs and interchanging the two Cartesian coefficient arrays with the Fourier signs. Use the Lobatto index clock on these five full parameter rows. Insert slots 4 and 13 at the new abscissae $\cos(\pi/8)$ and $\cos(3\pi/8)$ between successive positive-half nodes, respectively. The largest safe tested fraction of the degree-four prediction relative to the local chord was .25 and 0, respectively. Their first harmonics are 1.173613665 and .486613701. Keep every existing control exactly at insertion. On this new nine-position object first keep all 941 center parameters fixed and only then admit common shape changes. The maximum parameter changes on that center in the two free solves were .68912 and .17047 respectively.

Use [script](https://github.com/Rogerhu12/math-research-public/blob/1af804d10b81bc509d1ef1d3a48b08539a6ad55a/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/1af804d10b81bc509d1ef1d3a48b08539a6ad55a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48914481125. Input annulus/pivot-1.npz SHA-256 735f6a3d2f238b3a062204ec4e6a5f5ac472de3418ef29ed5556bdb2817221ee from archive 16586360028 SHA-256 901d38a1916471c5334e2ed4c0c51e1440e27cf3ed04ba65f0d60a38cb251e65. Output archive 16592494298 SHA-256 7850986b4a3724908ed3ad4df0f3037268b7c88f9871c9340f787f090240217a. pivot-0.npz SHA-256 8e44728f22d892817f906ccecc96e15ecc2e17ef85df5a3fa1bd3ae3075f7ad3, pivot-1.npz SHA-256 671813940db90f26a945253191c2e01d9c9a7dd65ae485be845b27268db6d2d5, pivot-2.npz SHA-256 88656f2cad6b81c2836b69e395184f111f0062fd2bf432bedf912cb08a22ac06. 

The stages below use one reference disk each. The reference and its tensor can move between stages. The first line uses the input. These are independent checks at 209 angles and 16 radial sites per span. Focal checks use 0.29872. The last two columns apply only to position zero.

|stage|worst index|peak relative Gram|$v$|$\phi$|focal index|focal ratio|$v$|$\phi$|radius|orbit bound|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|input|13|0.13348463|0.17128000|0.56719583|4|1.123222|0.0002000000|1.570796|1.493072200|0.8978305114|
|0|13|0.0060083824|0.18025600|0.58347352|13|1.093798|0.1526800|0.8032222|1.493151601|0.8977973553|
|1|4|0.0025909011|0.031925000|0.16839262|13|1.008225|0.01446250|0.000000|1.493418144|0.8976297468|
|2|0|0.0023945235|0.029175000|0.16025378|4|1.003763|0.1619800|0.2416422|1.493573718|0.8972833864|

Maximum of the best relative directional gradient discrepancies 2.584696e-8. Final shared data, in the order of the common log scale, the waist coefficients followed by the log square root of the polar determinant, are $(-0.0199666894,0.280686434,-0.609513855,0.537806040,-0.154078789,0.120712852,-0.0531025406,-0.507690606)$. The smallest sampled divided area is 0.40914254. Finite stages give neither an all-time path nor a reach bound.

After the last stage the interior focal peak is in the newly inserted slot 4. On the boundary, a direct evaluation of $R C |\sum k_j\cos(4j\phi)|/(\exp(s) q(\phi))$ at $\phi=12638\pi/40000$ in the same slot gives approximately $1.07458$. Here $s$ is the shared log scale. Inserting both new physical shapes exposes the importance of fitting their true seam curvature along with the whole shoulder.

## Nonlinear correction of the three relative metric entries with a common spatial scale

**Numerical evidence.** Use the higher-frequency five physical disks, now adding a common log scale as the first variable. In each trial take the actual nonlinear change of the three metric entries in the old whitening frame, subtract the linearized change and propagate the remainder through the derivatives of the spectral penalties. Apply the transposed position Jacobians to this new right side. Solve with the same factored matrix of the joint step. Test the resulting curved step against the straight one in the actual nonlinear objective, including the geometry penalties and the sign-orbit mark. In the two stages 32 out of 46 and 40 out of 55 accepted steps respectively used this correction.

Use [script](https://github.com/Rogerhu12/math-research-public/blob/5628d0ae7d7ad7e2a1a699830423783a16d8c793/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/5628d0ae7d7ad7e2a1a699830423783a16d8c793/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48914781564. Input annulus/pivot-1.npz SHA-256 6ebe3cdcfa7e8220de7d129c98285f0291a9f98ad93318ba449b001d2e20b427 from archive 16585753769 SHA-256 65a1ea8357e8bb1d5be41e62be8f2a6f83c0385cb58d6e4ee44c67c51fc80579. Output archive 16591609886 SHA-256 40b4a963cd5182d52fc14dfba24f97036227018878e629c438dff154e222258a. pivot-0.npz SHA-256 34eb20b2e7bd5d36c57d65f8e0c72944ab6be350c23c6c7a5bf5789c14feb500, pivot-1.npz SHA-256 2d959f06f44fd4ee110635af8f6cd930e263221be313b131e4134fcf837cfb5a. 

The stages below use one reference disk each. The reference and its tensor can move between stages. The first line uses the input. These are independent checks at 267 angles and 19 radial sites per span. Focal checks use 0.29872. The last two columns apply only to position zero.

|stage|worst index|peak relative Gram|$v$|$\phi$|focal index|focal ratio|$v$|$\phi$|radius|orbit bound|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|input|9|0.00039132631|0.029835579|0.22325334|9|0.9858873|0.01747042|0.1418974|1.493063744|0.8978841107|
|0|9|0.00038353843|0.027519789|0.18570442|18|0.9875592|0.01631253|0.000000|1.492981356|0.8977993890|
|1|9|0.00022708005|0.029835579|0.17944627|9|0.9844943|0.0001507368|1.274623|1.492844603|0.8978000468|

Maximum of the best relative directional gradient discrepancies 7.744379e-9. Final shared data, in the order of the common log scale, the waist coefficients followed by the log square root of the polar determinant, are $(-0.0274926245,0.260721505,-0.302431226,-0.0282038103,0.513463566,-0.318987833,0.0756922361,-0.0349151766,0.0803310004,-0.474103300)$. The smallest sampled divided area is 0.41320866. Finite stages give neither an all-time path nor a reach bound.

The last marked orbit was at $v=.00436126316,\phi=0$, with the waist alone giving $.897757369$ approximately. The apparent curvature reserve in the table is misleading because the first radial sample is interior. At the middle pose on the waist the absolute radial curvature times the tested radius is
$$
 \frac{R C|\sum k_j|}{\exp(s)(1+\sum w_j)}
 \simeq\frac{.29872\cdot1.0477\cdot.24567026134}{.97288185806\cdot.07397782026}
 \simeq1.06830
$$
at angle zero, with $s$ the shared log scale. At $\pi/2$ slots 0 and 9 likewise give $1.06796$ and $1.05663$. These direct evaluations use the boundary jets of exactly the saved parameters. Thus the lower interior metric error of 227.1 ppm does not provide a tube of the requested radius. Include the exact left boundary among both fitting and independent nodes.

## Successive projection of the five first spans with a full return to their original caps

**Numerical evidence.** Use the [convergent joint metric recursion](../results/R940-the-five-physical-disks-determine-one-analytic-metric-by-minimizing-every-successive-position-coefficient.md) on the five adjusted quintics with equal weights. Here $u=v/.008$. At each order take the particular solution with the new central coefficient zero. For the others, obtain the three particular components by the recursion in [the fixed-reference computation](#the-actual-first-span-cauchy-recurrence-on-the-two-noncentral-disks). Project the five discrepancies in the three moving frames, using the two conjugates explicitly even when evaluating in the first quadrant. Derivatives in angle are propagated on the same polynomials before taking the numerical values.

Use [script](https://github.com/Rogerhu12/math-research-public/blob/c14e7ddb43ee7c04c3140ab4786600fe5e187442/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c14e7ddb43ee7c04c3140ab4786600fe5e187442/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48920697454. Input annulus/pivot-1.npz SHA-256 735f6a3d2f238b3a062204ec4e6a5f5ac472de3418ef29ed5556bdb2817221ee from archive 16586360028 SHA-256 901d38a1916471c5334e2ed4c0c51e1440e27cf3ed04ba65f0d60a38cb251e65. Output archive 16593192970 SHA-256 938206e689ea5d465c08c055f53d5dfbde4250f3491514ab86bcebcac8e762c5, joint-front.json SHA-256 e2ed142fc76ace966753ce999f1e2d47d8b5c31957fc7f894643c897ec0302e0. The angular primitive uses order 31. The code checks the conjugacy of all five input fields through two angular derivatives at the quadrantal sites. It also checks that the interval jets for the new metric differences contain zero at the new radial order through two angular derivatives. The extrema below use floating point on 256 angular centers and 101 values each on $[0,w]$ and $[w,1]$. No error bound on the infinite tail is inferred.

On the inner part use the simultaneous series truncated at the stated degree. On the rest of the first span apply the quintic return in the joint proof, using that series for the two-jet at the join. Keep the outer spans unchanged. Both comparisons use the actual newly obtained middle map at that width and degree. The focal columns are maxima for radius 0.29869, including the middle map. The last two columns give the maximum change of inner position from the original adjusted quintic and the maximum change of the second derivative with respect to $u$ on the return.

|degree|width|inner metric|inner focus|return metric|return focus|position|second derivative|
|---:|---:|---:|---:|---:|---:|---:|---:|
|3|0.0625|0.000002110076|0.9764345|0.0005142972|1.075448|2.082137e-7|0.0004639337|
|5|0.0625|3.137175e-8|0.9757185|0.0005142972|1.069136|1.625732e-7|0.0002366716|
|7|0.0625|4.602793e-10|0.9757216|0.0005142972|1.069075|1.625655e-7|0.0002366142|
|9|0.0625|6.870620e-12|0.9757216|0.0005142972|1.069074|1.625655e-7|0.0002366137|
|11|0.015625|1.998401e-15|0.9753986|0.0005142972|1.001520|2.642392e-9|0.00006408853|
|11|0.03125|1.776357e-15|0.9753991|0.0005142972|1.009681|2.086321e-8|0.0001248253|
|11|0.0625|1.113555e-13|0.9757216|0.0005142972|1.069074|1.625655e-7|0.0002366137|
|11|0.125|2.117467e-10|1.007327|0.0005142972|1.233743|0.000001233331|0.0004241920|
|11|0.1875|1.715067e-8|1.026823|0.0005142972|1.477462|0.000003945663|0.0005676850|
|11|0.25|3.830082e-7|1.035805|0.0005391173|1.828424|0.000008863121|0.0008138708|
|11|0.375|0.00003000006|1.037185|0.0006552282|3.050932|0.00002679243|0.001806607|
|11|0.5|0.0006487159|1.384994|0.002442397|5.957521|0.00005666948|0.003933096|
|11|0.75|0.02118568|66.88608|0.2157506|158.7855|0.0003460290|0.1023254|

At degree 11 and width 0.0625, the output entries for the largest inner and return focal ratios are $(0.9757216, 201.0000, 0.06250000, 1.236389, 1.000000)$ and $(1.069074, 4.000000, 0.4375000, 0.02761165, 1.000000)$. The entries are value, angular index, normalized radius, angle, and slot among 0, 9, 18. Comparison across different widths changes the joined reference. The inner maps through successive orders come from a single metric problem. A fixed metric tolerance on the whole closed path and a rigorous radius of convergence remain open.
