# Time derivatives and the real strain cost of joining large closed positions

## Two clocks and two different branches

**Numerical evidence.** Use [the two-branch test](https://github.com/Rogerhu12/math-research-public/blob/a901cde07da0dee708962e9a79de6815788d38d8/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a901cde07da0dee708962e9a79de6815788d38d8/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49121512179, archive 16678319983 SHA-256 e9ac902565b94453a8e3e24ea5471fecfb4e91adfdf378e3d7211bb070686534, temporal.json SHA-256 24bb19dfcd99ce6ec01ab55ba02db65ea5521df04d75fcb95873470304bb0c61. The four source files in the order of the two lists have SHA-256 3ad625aa350f0408b60da92c38245fff10f91a4bc0d835a37107c69ffc2c0f6a, d49334e13657a16d52481af53c673f65d2dce29f1f09031d466fa5e3111db0f6, 5942790f92722618220befc2fcbd3d9fac09b523be2e8bd3d369476e1827768a, cda9c84f973b025f7d4aaa68a4a581d538ffd24dd12a34d64f9963e2dbd0dc5c. The first branch uses all eight local fields at each of seventeen physical positions. The second branch uses all twelve local fields of the 315 calculation at five positions. Reflect the arrays of the six spatial jets in material angle with the corresponding spatial exchange and change the sign of each odd angular derivative. The previous trial in run 49121347900 failed when asking for a quintic through only five positions. Here the highest degree is four for those positions.

Use 492 radial tests times 187 angular tests. The signed difference of waist semiaxes at label 0 in the two branches is .896497088 and .896451733, respectively. Nevertheless, in the common material chart the two initial maps differ by up to .0717288 in ambient position, and the spectral norm of the difference of pullbacks in the **second branch's middle frame** peaks at .844367. At their middle positions the corresponding numbers are .0505918 and .844374. In particular these two approximate movements cannot be spliced by identifying their label 0 maps. The figure .844 is a comparison in this specific frame and correspondence.

Use the not-a-knot temporal splines through the actual positions. Use either the original indices or the clock one minus the ratio of the current and initial waist differences. For the index clock check the midpoint of each gap. For the waist clock check the seven interior eighths of each gap. The tensor for each branch is the common 40-iteration pointwise estimate of the discrete poses in its own middle frame. Use the spectral norm of the difference from that estimate in the same frame. For the curvature column use the absolute maximum principal curvature multiplied by that branch's target rolling radius. Here are sampled maxima within the **first** gap.

| positions | clock | degree | metric difference | curvature |
|---|---|---|---|---|
|17|index|1|.019820|1.00432|
|17|index|3|.015393|1.31712|
|17|waist|3|.026954|2.12859|
|17|waist|5|.104997|4.61211|
|5|index|3|.188938|1.23967|
|5|waist|3|.093911|1.10782|
|5|waist|4|.108682|1.14142|

The waist-clock cubic still gives a sampled peak .002757 in the gap starting at label 6 on the seventeen-position branch. This explains why a small set of accurate stills does not in itself give a time refinement.

In the same test fit a velocity field normalized to change the marked difference at rate one. The radial union with 40 uniform stations and a second set concentrated near the waist was inadequately sampled. For example at the seventeen-position initial map and penalty $2\cdot10^{-10}$ the rms spectral strain rate on the training set is .0001544 and evaluation on all sites gives 2.827 with a peak near .07164. Even at 84 the corresponding estimates are .000447 and .02689. A follow-up uses several samples in every radial knot span. The coarse result gives no inference about actual infinitesimal rigidity or a time obstruction for physically corrected positions.

## Gap speed one on resolved cells

**Numerical evidence.** Use [the resolved tangent script](https://github.com/Rogerhu12/math-research-public/blob/659a52516cae03fee65e51bc724e56c4cc3d9d67/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/659a52516cae03fee65e51bc724e56c4cc3d9d67/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49121772727, archive 16679587284 SHA-256 a9b62bccee15dbcfec64002d73f63979e0f971369bb582ede7f62f2d655b6c1c, temporal.json SHA-256 fc95804a156a0f40671a1861a4ebeccb9e1ae4796dd6274d3445944e9e936875. The four input hashes and both branches are as above. Write $Y$ for a fixed actual position and $V$ for its unknown velocity. With scaled spatial derivatives $D$ and the whitening of the frame of $Y$, the problem is linear least squares on
$$
              E=(DY)^t DV+(DV)^t DY,\qquad
              V_x(0,0)-V_y(0,\pi/2)=1.
$$
The subscripts in the normalization denote Cartesian components. Penalize all six jets with weights in velocity_probe, and use the symmetric Frobenius representation for fitting. The position data stay fixed. Use $n$ angular intervals and $n$ radial spans with density proportional to $1+2\exp(-5v)$. Test five abscissae per radial span and the angular thirds including the nodes. Omit the radial abscissa .711 and one angular third from the solve and include both in evaluation. The cubic velocity perturbations in this run vanish through two derivatives at the pole. Inverting the penalized matrix on the single marked row and normalizing gives the constrained minimizer in exact arithmetic. The finite numerical solve here supplies velocities only.

The following numbers are rms spectral norms of $E$ on the evaluation points with multiplier $3\cdot10^{-11}$ for the weighted penalty. The last column is the peak operator norm of $DV$ at $n=136$.

| positions | label | 36 | 64 | 104 | 136 | speed gradient |
|---|---|---|---|---|---|---|
|17|0|0.007172|0.002144|0.0009622|0.0006586|10.79|
|17|9|0.003828|0.001276|0.0005722|0.0003827|13.79|
|17|18|0.001890|0.0004739|0.0001262|0.00006460|2.654|
|5|0|0.008461|0.003137|0.001179|0.0008011|32.27|
|5|9|0.004129|0.001514|0.0006082|0.0003797|16.83|
|5|18|0.002291|0.001151|0.0006609|0.0005024|12.69|

The smallest discrete cost occurs at the middle of the seventeen-position branch. There, at $n=136$, the full peak is .000710409 and the peak outside $v<.32$ is .000082957. With penalty $2\cdot10^{-8}$ they are .000686603 and .000080604. The corresponding peak for the five-position middle at the smaller penalty is .019247, despite the more accurate stills on that branch. This comparison concerns the particular velocities. It does not prove a lower bound on infinitesimal strains. The short near-equator oscillations in the fitted positions and the fixed pole may both affect this test.

## Releasing the true height and curvature parameters at the pole

**Numerical evidence.** Use [the free-pole calculation](https://github.com/Rogerhu12/math-research-public/blob/f6b156d272a7207c81cf3a9f7c11eda591b511f8/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f6b156d272a7207c81cf3a9f7c11eda591b511f8/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49122054393, archive 16679437427 SHA-256 14cdb2ee55db175bb47f7b183d67bd75efbe4bfd6cc877dac103a47f27ebbc2b, temporal.json SHA-256 46079a82b65cbf16ff4b74d25832d31e071e73dbbafda78d7a5c89dfdac6b596, on exactly the same inputs and velocity meshes. Add to the vertical component the free constant, isotropic quadratic and diagonal trace-free quadratic in the local polar coordinates. Each is multiplied by the same quintic cutoff, zero through .58 and one from .91. The basis functions in between have the full derivatives of the product. The unit gap functional is unchanged. Here are the estimates at 136 intervals and penalty $3\cdot10^{-11}$. Values from the fixed-pole column come from the preceding run.

| positions | label | rms | peak fixed | peak free | peak at $v\ge .32$ free | height velocity | gradient |
|---|---|---|---|---|---|---|---|
|17|0|0.0004565|0.01111|0.007301|0.001067|-0.1548|6.822|
|17|9|0.0001110|0.02096|0.001665|0.0001955|-0.09462|2.379|
|17|18|0.00006460|0.0007104|0.0007104|0.00008296|-0.000001333|2.654|
|5|0|0.0007303|0.02735|0.02205|0.0002304|-0.1003|26.02|
|5|9|0.0001731|0.008111|0.002518|0.00009357|-0.09803|4.109|
|5|18|0.0005024|0.01925|0.01925|0.00007236|-0.00003162|12.69|

There is a large reduction at label 9 on both branches, with nearly matching height velocities there. At the exchange-symmetric middle the fitted height derivative is close to zero. Its release does not appreciably reduce the strain. At the initial position the gradients are still large, in particular on the five-position example. These are estimates of individual velocities. Neither integrability along a finite path nor a lower bound on the strains follows from this test. The new intermediate-position solve includes all three polar variables.

## Joint ninth correction of the seventeen positions with full knot pairs

**Numerical evidence.** Use [the seventeen-position lattice solve](https://github.com/Rogerhu12/math-research-public/blob/bc8e2551abb73604e5cb2e11407138fdb551682d/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/bc8e2551abb73604e5cb2e11407138fdb551682d/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49117337378, archive 16679514160 SHA-256 fe8c14d279da6cc947589ee8d003034c7d5b8530d19fda271f7e0a420885a6e0, local-0.npz SHA-256 b56fb9c7d476a2ac0782c4ba81bcaf0b80fa9302aed32ccee7a383a8451a0b60. The initial pivot-3 and local-0 inputs have SHA-256 3ad625aa350f0408b60da92c38245fff10f91a4bc0d835a37107c69ffc2c0f6a and d49334e13657a16d52481af53c673f65d2dce29f1f09031d466fa5e3111db0f6. This is an alternative ninth field over the eight-level input. Its polar changes are in pole in the same archive, in order of the central pose followed by the eight noncentral poses. Use two coefficients on the central pose and three at each of the others.

In the new 120-interval angular field select all tuples of the new angular knots and midpoints with the radial knots and midpoints mapped to the nearest sites in the simultaneous grid. Supplement them by stratification, high current errors and curvature peaks, and the most recent two sets of errors found on attempted full steps. Include an entire-grid quadratic penalty by tensor products, a box on derivative coefficients using the spline differences, and the physical pole height and quadratic data. The inverse factors have sizes 50783 and 25462. For each proposed common tensor balance its trace by making the maximum upper and lower signed eigenvalue deviations agree, without changing the deviator or material exchange symmetry.

On 525252 evaluation sites, the 19-step estimate against one common tensor changes from 41.668286 to 36.230209 ppm. With 65 center steps the final same-site result is 36.223971 ppm. It uses the maximum of the spectral norms of all differences in the original middle frame divided by one minus the maximum shift of the center in the same norm. The latter shift is .0001281940502. The value 33.8974 in ppm from the step selector is a weighted optimization score and cannot be used as a maximum. The sampled lower diagnostic is 36.216309 ppm from indices 4 and 13 at $v=.173064$, $\theta=.6381360077604267$. Initial marked difference .8964931288 and sampled radius 1.4932123444 give a sampled ratio .30019. The maximum normalized absolute curvature reported is .997173817. The data are for stills. Uniform spatial bounds, a joining path and convergence at a fixed target are not supplied by this calculation.

## A scale mismatch in the fully radial static fit

**Failed numerical test.** In [the initial fit with two open metric functions](https://github.com/Rogerhu12/math-research-public/blob/daa12032bf6a524b3896a6c4608bd4fd52f2d8fe/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/daa12032bf6a524b3896a6c4608bd4fd52f2d8fe/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49122666839, archive 16680001815 SHA-256 06252da4d8932b59e4d5c1856b7b408661f6daf328b93fcd81a554fa8e125e89, final position-9.npz SHA-256 07511d79ad732f38af670c12eb633a1c53af4c1eb6b29e4b7c5aa18261128010, I normalized the angular derivative by $L(1-v)$, where $L=2.19491236187433$ is the starting half-meridian length. The penalty on the waist was written for division by $1-v$. The unmodified sphere already gave .455599056 instead of 1 for this scalar and a cost above 72 with unit weights even though the largest sampled angular metric defect was only $4.35\cdot 10^{-7}$. The optimizer drove a scale change and lost the marked amplitude. Its terminal marked ratio was about .00914. This run is not a test of the intended normalized optimization. The corrected version changes the divisor throughout, including the Cartesian and polar variations. The two reference scripts used in these fits are those of the [fifteen-percent interpolation](R940-a-closed-C2-interpolant-with-analytic-coordinate-derivatives-for-the-fifteen-percent-waist.md).

## Direct continuation of the fifteen-percent sphere in two radial metric functions

**Numerical evidence.** Use [the corrected two-function physical fit](https://github.com/Rogerhu12/math-research-public/blob/3390b44fc2772712c21e0654c96828c120acbf6a/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/3390b44fc2772712c21e0654c96828c120acbf6a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49123181938, archive 16679996797 SHA-256 78e3553930e63c9830da1657de5af8cb7d3221165b74a96d52ed866082ff7e2e. The Node sources in the same commit, listed in the configuration, construct the physical medium-grid sphere directly at all requested material points. Retain its meridian interval $[0,L]$ and material angle. For fractional meridian position $v=s/L$ use derivatives $U=X_s$, $V=X_\theta/(1-v)$. A trial deformation adds reflected $C^2$ tensor cubic splines vanishing through order two at the pole and four extra terms there. In the region $v\ge .91$ these are one common horizontal slope in both Cartesian directions and the height and two quadratic vertical components. The radial spline remainder there is order three in the polar radius, with the corresponding derivative estimates.

Fit the two free functions $A(v)=\langle |U|^2\rangle$, $C(v)=\langle |V|^2\rangle$. At each sampled station the angle brackets use the arithmetic mean including both endpoints of the quadrant. Use the errors $|U|^2/A-1$, $U\cdot V/\sqrt{AC}$, $|V|^2/C-1$ in a symmetric two by two matrix. Use $C(0)=1$ as a separate scalar objective. This supplies two radial unknowns in the linearization at each station, with the angular one fixed at the waist. In the line search recompute the means. The last free scalar is a bound on the radius, used both to normalize the axis difference objective and to charge both principal curvatures. The run uses all 150 by 115 sites in fitting. The sampled curvature price in the table is the reciprocal of the largest absolute principal curvature divided by the sampled diameter.

| field | axis difference | diameter | marked ratio | curvature price | least support | rms | peak |
|---|---|---|---|---|---|---|---|
|start|0.440957|2.93892|0.150041|0.100042|0.346941|8.11096e-8|4.34240e-7|
|0|0.449523|2.90149|0.154928|0.100367|0.342258|0.00000296613|0.0000847204|
|1|0.471802|2.89169|0.163158|0.0998312|0.336633|0.0000180644|0.000284281|
|2|0.509836|2.92814|0.174116|0.0988406|0.305134|0.0000625800|0.000727618|
|6|0.540104|2.92500|0.184651|0.0904240|0.294329|0.000147163|0.00185469|
|10|0.497167|2.88970|0.172048|0.0758518|0.282134|0.0000380689|0.000338271|

Use position-0.npz SHA-256 5898184a9572e1341f0bc14b25697fd457b64d6b1f271625db97d260d52b2d98 for the first improvement, and position-6.npz SHA-256 3fb4e21ab88917f452b8a1b6a2e67e34306932ada68fa0c809364eb132b84638 for the largest sampled ratio among the block ends. The first field improves the marked ratio and retains sampled curvature and support margins, with the largest cost on the waist at angular index 2. Its peak of 84.721 ppm measures the static mismatch to the radial target. Large steps lose even the local curvature margin. The table does not bound the reach or spectral error on the continuum, prove convergence, or give an unmarked change. A follow-up uses quintic corrections with a clamped polar end to separate the waist discretization error from a branch obstruction.

## Eight physical midpoints forced to take the arithmetic value of the mark

**Numerical evidence.** Run [the constrained physical midpoint solver](https://github.com/Rogerhu12/math-research-public/blob/2f6aa9b1e7c8fb838a422373c982d0ae602acee5/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/2f6aa9b1e7c8fb838a422373c982d0ae602acee5/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49122334276, archive 16680187341 SHA-256 9fcd4de8bcfb901e3ff24a4a513e1e5e713bd4d26901f297b8491c527e30d53e. The two inputs on the seventeen-position branch are the original pivot and eight-level fields, with SHA-256 3ad625aa350f0408b60da92c38245fff10f91a4bc0d835a37107c69ffc2c0f6a and d49334e13657a16d52481af53c673f65d2dce29f1f09031d466fa5e3111db0f6. Compute one target from their seventeen pullbacks in the original middle frame with 26 steps. For a gap with endpoints $X,Y$ take $Z=(X+Y)/2$ and $V=(Y-X)/2$. Then
$$
                         G(Z)+G(V)=(G(X)+G(Y))/2
$$
exactly for the pullback Gram matrix. The first column of numbers below is the price of the missing term alone, in the middle frame. The new physical position adds a Cartesian tensor cubic and all three vertical polar variables to $Z$, imposing its same linear difference of the waist intercepts after each correction, including the second-order lift. All peaks are sampled. The after column compares the new position to the fixed pointwise estimate, in the same frame. The curvature column is dimensionless, using .298699.

| gap | missing ppm | after ppm | rms ppm | focal factor |
|---|---|---|---|---|
|0–2|19803.2|588.35|52.29|1.126015|
|2–4|7475.0|188.74|23.62|1.013758|
|4–6|6218.1|139.42|17.83|1.006713|
|6–9|5591.4|150.18|21.25|0.997429|
|9–11|19274.7|497.99|30.76|1.009419|
|11–14|15805.8|300.17|26.57|1.018848|
|14–16|16154.6|100.19|14.36|0.996329|
|16–18|14769.6|112.63|12.16|0.995757|

The first gap and the one starting at 9 are especially costly. The positions are additional stills. A sampled factor above one violates the specified local target in floating-point evaluation. Even a passing midpoint does not guarantee a continuous gap.

SHA-256 for the individual new fields

- step-16.npz 4fbcda8fd255b7ec08f93c70fe366c32ce6c3047b5d31da68f772667296cffaa
- step-0.npz f2c44609c035ac87811506f037e32382c058aa23362be40e00816586ef67dc1c
- step-6.npz 4bbc2c6db980f848fbfa56e9083034ef00766447806d79fcaf450ca209dcf7d5
- step-9.npz 7e5ae1682052a5830f23520f3161c6500af08eaab87c782d8033bb5eecc72754
- step-2.npz 6a5b0ae0568a3dae16ca7b7f396fb97a49ccea2563ed9f7b25103340b7d93b86
- step-14.npz d649541cc5eb90e53f3df9918e6e9d09926b1f9a126f31305a1cd1118d83a86c
- step-4.npz 50e5a1906c4710715977c98c3abdce5cc6f7ffe4682e5a63cf9457d9e4b0c486
- step-11.npz d1a517e5598f6a61d1cf8cdea4459a7302964dbf5edbd724f18cd7744b815737

## Quintic coordinate corrections to the fine shooting input

**Numerical evidence.** Use [the whole-sphere quintic solver](https://github.com/Rogerhu12/math-research-public/blob/73e3b72c84a5cd3ee8c56e039fbb2a8f89dbff22/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/73e3b72c84a5cd3ee8c56e039fbb2a8f89dbff22/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49123827441, archive 16680541455 SHA-256 b4c551ee291af53e01c22583ec09472fd76c83d7b66d36d35c941f27b25a3ce7. The same two Node scripts now generate the fine starting sphere. Use 49 meridian and 44 quadrant intervals, degree five in each variable. At the waist and both angular axes extend coefficients by the required signed reflections. Clamp the meridian end at the pole and set the last three coefficients to zero. Thus the radial remainder vanishes through its second derivative, while third and higher derivatives at that end are free. The four polar parameters are as above. A function of polar radius vanishing cubically with bounded scaled angular derivatives through order two extends with zero Cartesian two-jet, so the added fields retain the regularity at the poles.

At 147 by 133 sites use the same two measured functions and scaled derivatives as for the corrected 38-interval test. Here the results from selected blocks are

| field | marked ratio | focal radius / diameter | support | minimum squared meridian speed | rms ppm | peak ppm |
|---|---|---|---|---|---|---|
|0|0.153975|0.100347|0.345736|0.972351|1.46088|38.4982|
|1|0.155465|0.100340|0.344214|0.811093|1.46660|36.8109|
|2|0.155299|0.100291|0.342108|0.708264|0.935365|22.6037|
|3|0.154454|0.100310|0.341629|0.669023|0.462838|8.18343|
|4|0.158774|0.100311|0.338499|0.702371|3.61015|51.5624|
|6|0.155443|0.100302|0.333481|0.520542|0.803247|13.2540|
|7|0.160479|0.100095|0.330031|0.484193|5.78262|60.0741|
|8|0.165051|0.100170|0.326494|0.351486|20.7526|155.102|
|9|0.161391|0.0998794|0.320458|0.131507|7.04103|76.3812|
|10|0.156116|0.100313|0.315750|0.00607667|1.38937|13.0629|

The best peak comes from position-3.npz SHA-256 ce14876e5acd7a40012cc1af643e900dae5a164f9d9d3f80cf6c9c80db637da1. At the larger amplitude of position-8.npz, SHA-256 0e4b508b5bc693eb0761c466c1f329c6f47d3b164827efcdeb854ef20c934f5c, the sampled focal radius is again adequate but the metric peak is over 150 ppm. At the terminal position-10.npz SHA-256 c80920dce160c421a259059e2096f3905821625c700c3f9d3c2aa9d158d60171 the squared meridian speed drops below .0061. The last decrease in the cost uses severe compression of the meridian coordinate. The largest deviation in fields 3, 6 and 10 occurs at the waist near the first axis. These results motivate the denser angular knots there, a floor on meridian speed and evaluation with new sites. Neither a continuous check nor a genuine change of unmarked image has been made here.

## Static quadrant passing one ppm at all 143232 evaluation sites

**Numerical evidence.** Use [the waist-refined Cartesian sphere fit](https://github.com/Rogerhu12/math-research-public/blob/462fee956c658e4df349c7742044178bc4afc7cc/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/462fee956c658e4df349c7742044178bc4afc7cc/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49124493499, archive 16679999478 SHA-256 47684ab1641fab0e311217341731f9b5c422143adf1dd60ffe32864729c00b44. Use the same fine JS input as in the previous quintic solver. Fit 11909 variables with 64 meridian and 62 quadrant intervals. If $u$ is the equispaced angular knot in radians, use $u-.13\sin(2u)-.076\sin(4u)$. Use the nonuniform meridian knots in prepare. The fitting grid uses thirds of both sets of spans. Penalize the three Gram entries with the common amplitude $1+2.5a+1.75b+2.5ab$, $a=\exp(-v/.021)$, $b=\exp(-\theta/.132)$, and reject squared meridian speed below .52 on the first axis. The evaluation grid uses sixths of every span. The Gram comparison on each additional radial line uses the same angular thirds to evaluate the metric functions there. Thus the comparison tensor for each fitted shape can be defined at every $v$ independently of evaluation mesh. All numbers below are on the larger grid.

| field | marked / diameter | local focal / diameter | min support | RMS ppm | max ppm |
|---|---|---|---|---|---|
| 0 | 0.15408859 | 0.10035649 | 0.3470689 | 0.499315 | 3.112367 |
| 1 | 0.15509589 | 0.10035876 | 0.3457054 | 0.363554 | 2.105937 |
| 2 | 0.15509787 | 0.10035747 | 0.3454221 | 0.159887 | 1.025207 |
| 3 | 0.15511246 | 0.10035876 | 0.3450794 | 0.115203 | 0.760797 |
| 4 | 0.15510825 | 0.10035927 | 0.3449783 | 0.098120 | 0.755037 |
| 5 | 0.15697950 | 0.10035735 | 0.3431970 | 0.561913 | 4.218436 |
| 6 | 0.15693273 | 0.10040548 | 0.3431101 | 0.229656 | 1.545901 |
| 7 | 0.15666788 | 0.10041361 | 0.3436738 | 0.152505 | 1.153171 |
| 8 | 0.15927139 | 0.10031553 | 0.3373720 | 1.801029 | 12.158125 |
| 9 | 0.15896221 | 0.10030974 | 0.3372378 | 1.042529 | 7.427828 |

Field 4 is position-4.npz SHA-256 e00cff379148ece9d9d0da52c2da277bf984f7d0997e1f37bedf0abc04919398. Its axis difference is .45268920726 and sampled enclosing diameter 2.91853718052. The largest error occurs at $(v,\theta)=(.1231405483742,.4176567010849)$. Field 3, position-3.npz SHA-256 55744480d84ba91bd2140b95800fc82c92624f48e454eaa45332e5b277ad2ee1, has a slightly larger marked ratio and also passes at these sites. The endpoint pole itself is omitted. This is a check on frozen fields only at the indicated sites. There is no supremum or tube certificate and no fixed-metric refinement evidence. The quarter translation of one such shape would still have identical unmarked image and about half the required marked motion. The nearby higher target 7 still fails the sampled tolerance.

## Projecting a common metric in the coupled linear solve

**Numerical evidence.** Use [the joint physical and metric solve](https://github.com/Rogerhu12/math-research-public/blob/c9fdcd829aff3459cb42340304b9d45a12a87ddd/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c9fdcd829aff3459cb42340304b9d45a12a87ddd/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49121718318, archive 16680253487 SHA-256 37ea001f7f2b3e3061b61cca0dce01ad0f5f3c5595b2928e10b81db63e294640. The two input hashes are the same as for the seventeen-position lattice solve. Here the alternative ninth level has 84 angular spans, 25471 variables per noncentral field and 216528 overall, evaluated at 210288 sites. Use local-0.npz SHA-256 2c132b096248cb341462b44f2a81b85bc98e5cad0324d99b07e59d65c7a192fd for the output.

The weighted physical blocks $J_i$ now contribute to a single projected metric equation. With penalized normal inverse $H_i^{-1}$ and mean and exchange projection $P$, use the matrix
$$
        (1+\tau)I-P\operatorname{diag}(J_iH_i^{-1}J_i^t)
$$
on the space of common tensors. The central position is counted once and the others twice, including exchanges. Solve by conjugate gradients both on the original errors after a physical step with the old mean and on the quadratic errors of the proposed displacement. The logged exit statuses were all positive. Even the first linear metric solve stopped at 89 iterations with relative residual .000248, and the last first-order solve at 412 with relative residual .024994. These are approximate directions.

The mean squared Frobenius objective about the exchange average, expressed as a root mean square, decreased from 37.06023 to 33.36070 ppm in twelve accepted cycles. The six-step common spectral test went from 47.68913 to 44.64298 ppm after four steps, then increased to 48.24524 ppm. The terminal 65-step estimate is 48.24509 ppm and the pair test gives 48.22799 ppm at indices 0 and 4, $v=.1695$ and $\theta=.26647438$. The accepted fractions never exceeded .017. This direction improves a mean but does not improve the earlier peak. Its endpoint is a different physical set of positions, with no continuous-time or between-site claim.

## Nonplanar waist with a quarter-turn exchange

**Numerical evidence.** Use [the alternating waist solver](https://github.com/Rogerhu12/math-research-public/blob/2520b616f7bde6269bb053a0003940091c68277b/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/2520b616f7bde6269bb053a0003940091c68277b/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49125811041, archive 16681366651 SHA-256 9df9c86df6ee788a99f8177585d41b6c43cef1082a9e5fc9bd5454c36dd14dbd. Start at the unsmoothed $\sigma=.3$ rotational [Airy shape](../results/R940-a-waist-resonance-with-alternating-heights-and-two-arithmetic-gaps-on-a-thick-Airy-sphere.md), $T=.281108260059$. Integrate in projective parameter up to $T$, then in $1-\exp(-q(x-x_T))$ on the ellipsoidal end. Invert meridian length to get the physical seed on uniform relative meridian stations, $L=5.547120184$. Use 34 by 26 quintic spans on the quadrant. At negative radial coefficient indices reflect to positive, interchange the first two Cartesian components and reflect the angular index about its midpoint, reversing the height component. Make the same identification at index zero. Together with the angular mirrors this enforces the physical quarter turn with height reversal across the entire waist for the added positions. Retain the earlier polar completion.

At $v=21/102$ compare the two axis points by both radius and height as in the [four-label calculation](../results/R940-an-exact-image-changing-thick-sphere-with-alternating-heights-on-a-material-geodesic.md). Initially the first-axis minimum squared speed is one and the focal ratio .12487. However the minimum support is just .00222 against a requested $.035R$ near .1353. The support deficit alone is active even with zero deformation. The first two stages push the first-axis squared speed to .46000026 against the .46 floor. No further improvement follows at the later block ends.

On the doubled grid the final position-11.npz SHA-256 c85e693cc002db601f8d455fb7d1b7f836ce0acac9261e22085040788112d0e8 has radius difference .0913070, signed height difference −.0501389 and positive height product .715735. Its ratio using twice the sampled origin radius is only .016797. The largest metric error is .00154072 and local focal ratio .0945334, both failing. At the fitting sites the estimates were .00145511 and .0966363. This is a failure of that constrained continuation. The following test frees the support and uses just one meridian length.

## Moving the metric target outward from two real midpoints

**Numerical evidence.** Use [the constrained midpoint continuation](https://github.com/Rogerhu12/math-research-public/blob/2c1f0a6d29456ea75a03695317facb7e17e093f0/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/2c1f0a6d29456ea75a03695317facb7e17e093f0/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49124133113, archive 16680284338 SHA-256 ff39249a2a3d0f972a78e2ba7d82d059af64caf053a2c153da55cfb79df50164. Take the same eight-level inputs as above and a 140-span additional angular field for each new pose. For the two costly gaps write $V=(Y-X)/2$ and take the target in the original middle frame to be $C-(1-u)G(V)$ where $C$ is the 26-step common tensor and $G$ the metric of a field. Set $u=.16,.35,.56,.77,.91$ for four steps each, then $u=1$ for twenty. This starts near the Gram matrix of the physical midpoint. Preserve the mean of the two endpoint waist differences. Include focal pressure in fitting and the line search and enforce the two positivity tests in score.

| gap | midpoint deficit ppm | terminal peak ppm | RMS ppm | focal factor | new deficit to left ppm | to right ppm |
|---|---|---|---|---|---|---|
|0–2|19803.47|8970.80|2010.21|.995385|5624.96|4375.99|
|9–11|19275.70|5859.48|1342.85|.996090|5078.12|4945.78|

The two new deficits measure the physical chord midpoint errors from the quadratic term alone. There were 79 accepted steps in 80 trials but the sum of accepted line fractions on the two paths was only 4.398. Both discrete curvature prices are inside one. Their metric errors are much worse than in the less constrained direct midpoint correction. Use step-0.npz SHA-256 6365aec82e0380a1ae5ca1c5a55aaefd7fdcf573d310abccb39180c761dcd511 and step-9.npz SHA-256 c8b4562550e0d2c1a1cb7de2731d09ecb1cc09bdc6d2ebae9a5c03d4ead84917. No complete time interval is certified by these stills.

## Alternating belt in a common arclength coordinate

**Numerical evidence.** Use [the single meridian scale fit](https://github.com/Rogerhu12/math-research-public/blob/41c178118cf30c358d24c1a20b5702471c400472/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/41c178118cf30c358d24c1a20b5702471c400472/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49126383469, archive 16681432348 SHA-256 7d7eed286f42fef3572eef70b43c6ae0aef8e79eb5bf8bc82eb439022a0ac0ef. Use the same unsmoothed rotational input and the same exchanged Cartesian coefficient conditions. Free the lower support term down to $-1.25R$. Fit a single squared meridian speed for the entire physical grid. In each new line trial take it as the overall mean of the first Gram entry, the angular target still being a function of the meridian station alone. Use 48 by 32 spans, fit with thirds and evaluate with sixths at 55584 sites. At $v=29/144$ the product of the two heights stays positive in the reported tests.

| field | marked ratio | radius difference | height difference | local focal ratio | rms ppm | peak ppm |
|---|---|---|---|---|---|---|
| 0 | 0.0119650 | 0.084675 | -0.036978 | 0.1198892 | 3.5807 | 36.0396 |
| 1 | 0.0219446 | 0.153364 | -0.068939 | 0.1025824 | 6.2482 | 64.3581 |
| 2 | 0.0309011 | 0.210207 | -0.101917 | 0.1003554 | 8.3370 | 76.9641 |
| 4 | 0.0433140 | 0.266677 | -0.144674 | 0.1000839 | 15.3455 | 138.1449 |
| 5 | 0.0527504 | 0.288376 | -0.175642 | 0.0999280 | 25.6517 | 245.1655 |
| 7 | 0.0621191 | 0.300558 | -0.157092 | 0.0979103 | 71.5562 | 527.7230 |
| 10 | 0.0679321 | 0.320020 | -0.167958 | 0.0970540 | 280.3561 | 2937.2970 |
| 11 | 0.0317905 | 0.137272 | -0.081137 | 0.0966139 | 13.7938 | 113.7344 |

Position-4.npz SHA-256 fb62eb681a22cc2efb217d8023f2d793a832e987a615973ff9e816bd40a1c933 still has a sampled focal ratio just above .1 but misses the metric tolerance by over two orders of magnitude. Position-10.npz SHA-256 8f476ced6258fd3b6b314474f313cdc65311b45ede6a204b17270efeade7cd08 moves the marks further with much larger metric and focal cost. The final low amplitude penalty gives up more than half this ratio. In this branch the signed support is already negative at field 0, so using it as a sufficient global tube test would need a different shape. No global tube test follows from the local radii here.

## Thirteenth physical correction on the five-position branch

**Numerical evidence.** Use [the coupled 315-interval continuation](https://github.com/Rogerhu12/math-research-public/blob/109d0964f7d0de3ac2e1da34311e591887388bd2/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/109d0964f7d0de3ac2e1da34311e591887388bd2/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49083673555, archive 16681557913 SHA-256 9beb85947fe046a15e76405d58ca73bc36cadf38b1e6a1dff0d518a2a029dfd1, local-0.npz SHA-256 f993885b2cf41b9bec279236436b1b9565cd63dded9d4984e62912458e85b95c. The two inputs have SHA-256 5942790f92722618220befc2fcbd3d9fac09b523be2e8bd3d369476e1827768a and cda9c84f973b025f7d4aaa68a4a581d538ffd24dd12a34d64f9963e2dbd0dc5c. This adds a new physical level to the second 315 case of the [two off-grid obstructions](../results/R940-two-off-grid-obstructions-for-twelfth-fields-in-the-five-position-search.md). It changes the embedding at each independent label. Use ids 18, 0 and 9 in the input, then the two exchanged positions. Use all thirteen levels in the output. The outer radius and focal diagnostics below use the physical units with the fixed scale as in price.

The new field has 264564 unknowns per noncentral label. On the 2355381 evaluation points the 22-step common tensor estimate decreased from 1.033999665 to .966002783 ppm. The 60-step estimate at the output is .965268816 ppm. This uses the maximum spectral distance in the old middle frame from one exchange-equivariant center divided by one minus its maximum shift, the latter being 1.007861697 ppm. The pairwise diagnostic is .962121087 ppm at $v=.001$, $\theta=.01589496283$, labels 9 and 36. The raw maximum at the initial pose against the old reference alone is 1.969979980 ppm. The final line search score .962021761 ppm is a weighted objective.

| label | maximum origin radius | axis difference | focal factor at .298654 |
|---|---|---|---|
| 0 | 1.4930155937 | 0.8964517327 | 0.9951000000 |
| 9 | 1.5403347788 | 0.5337364953 | 0.9950998718 |
| 18 | 1.5689959734 | 0.0000000000 | 0.9858416279 |

Using twice the first sampled radius gives a marked ratio .30021513. All sampled height and cylindrical tests in evaluate pass. The margins are narrow and the previous level had a rigorous failure between sites. This is a new set of five positions. It has no between-site, connecting-time or frozen-target convergence claim. In particular a fresh common tensor estimate after a change of the physical fields is not a fixed-input refinement test.

## Physical continuation from a smoothed four-block profile with the metric frozen

**Numerical evidence.** Use [the planar four-block coordinate solver](https://github.com/Rogerhu12/math-research-public/blob/e600aeee7adbc084807e8cd0df259f61cf7a75eb/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/e600aeee7adbc084807e8cd0df259f61cf7a75eb/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49127605694, archive 16681712906 SHA-256 67fc72ac0a3b3dff89845fd252d6c32326147ffd503cad9d3dd70f518ec4447f. Runs 49127249188 and 49127258028 had stopped at an obsolete sigma diagnostic after the resonance solve. The repaired version logs the actual dilation instead. Start from the parameters of the [sixth-order waist calculation](../results/R940-a-sixth-order-change-of-signed-waist-amplitude-on-one-thick-smooth-closed-sphere.md), with third phase .895566581899 and scale .9075344. At each break use the polynomial $35v^4-84v^5+70v^6-20v^7$ in the affinely normalized transition coordinate. The half-width in the undilated variable is the smaller of .085 and .47 times the length of the block on its left. Recalculate the physical terminal rate by zeroing $F'+2qF$ at the last smooth transition for $F''=4BF$, $F(0)=1$, $F'(0)=0$. This only retunes the **linear** resonance. No cubic or quintic cancellation is used after smoothing.

The run gives $q=1.06629212012$, pole height 1.83978846. The three break centers are at relative meridian lengths .06735, .23661 and .51370. Add planar reflected quintic Cartesian fields, with 62 by 30 spans, nonuniform in both directions, including the polar variables from the earlier physical fits. Measure each first form against that of the same rotational reference in meridian arclength. The doubled evaluation grid has 67332 sites.

| field | marked ratio | local focal ratio | RMS ppm | peak ppm |
|---|---|---|---|---|
| 0 | 0.0059363 | 0.1050724 | 11.7812 | 99.8737 |
| 1 | 0.0161851 | 0.1008395 | 32.4439 | 296.8613 |
| 2 | 0.0239695 | 0.1001703 | 58.3144 | 509.0531 |
| 3 | 0.0282301 | 0.1001458 | 90.0828 | 657.1058 |
| 5 | 0.0381621 | 0.0990244 | 221.2947 | 1036.4362 |
| 9 | 0.0584401 | 0.0965135 | 913.5507 | 3536.5662 |
| 10 | 0.0249436 | 0.0882377 | 62.1585 | 554.6030 |

Position-0.npz SHA-256 1c97b6a48945f0385c120bfad8959bd12e9ce1ef4ef6784d00d77ab0215fc96a misses the metric threshold even at the first step. Position-9.npz SHA-256 670ae162274096dec3e8413337f486c3c624e27c92b0a4968936d2d6636f6ec0 gives the largest reported axis gain but loses the focal margin. The fit did not include an exact infinitesimal mode in the physical basis, and the meridian knots do not track the short transition regions. Thus the observed early cost is not a lower bound on the fixed-metric problem.

## Releasing the metric and then retaining the exact infinitesimal column

**Numerical evidence.** Use the same smoothed four blocks and normalization as above.

First release the rotational target in the [four-block solver](https://github.com/Rogerhu12/math-research-public/blob/fa37c80096f934c36ab8ca58858d0f36b1b1bdb7/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/fa37c80096f934c36ab8ca58858d0f36b1b1bdb7/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49127611650, archive 16682356327 SHA-256 55685e3b93d894547f7e65159c5dfad6ed6e08e7d0e32d48ab18cf9153ae7e2f. The new metric on the evaluation grid is obtained from angular averages on the fitting lines as in the direct fits. Field 0 gives marked .006454 with focal .10181 and peak 85.92 ppm. Field 3 gives .039237 with focal .10017 and peak 493.02 ppm. Field 10 (4f479db4f81716b505204014ee3cbcf867d32fadfccd4c7bf1256b67ab54f9ad for position-10.npz) reaches .167175 but the focal ratio falls to .09269 and peak rises to 3624.6 ppm. This release does not compete with the single-belt static fit.

Next return to the original frozen metric and add one global analytic-form column to the position basis in the [exact tangent calculation](https://github.com/Rogerhu12/math-research-public/blob/af00fbaa284c3879ead89a271b202dc34e7dba96/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/af00fbaa284c3879ead89a271b202dc34e7dba96/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49128359563, archive 16682276856 SHA-256 89dea87d3119760ccceaf7e431f3fe85485f0f5b3a33797612e5fd124637ea40. Here $X=(e_r/f,z)$, $z'=1/f^2$, $f''=B f$ in the block variable, $F''=4BF$ with the even normalization and the decaying tail of the previous entry. Put
$$
 a=F/(3f),\qquad c=f'a-F'/12,\qquad
 U=a\cos(2\theta)e_r-(a/2)\sin(2\theta)e_\theta +c\cos(2\theta)e_3 .
$$
Then $c'=f'a'$ and $c=f'a-(fa)'/4$. Substitution in the three first-form variations gives zero exactly. The waist difference derivative is $2/3$. The largest of the three contractions tested on the two grids is $2.23\cdot10^{-16}$ or less. This places the solver on a first-order branch without requiring the splines to resolve its rapid meridian changes.

The following physical fields include all fitted corrections. Both errors are in ppm on 67332 sites, with the unchanged reference.

| field | coefficient of $U$ | marked | focal ratio | RMS | peak |
|---|---|---|---|---|---|
| 0 | 0.00222156 | 0.000402507 | 0.107757 | 0.0021501 | 0.014159 |
| 1 | 0.00551885 | 0.000999975 | 0.107456 | 0.013271 | 0.087406 |
| 2 | 0.0110352 | 0.00199990 | 0.106956 | 0.053077 | 0.34982 |
| 3 | 0.0220507 | 0.00399948 | 0.105968 | 0.21224 | 1.4020 |
| 4 | 0.0439480 | 0.00799689 | 0.104043 | 0.84787 | 5.6456 |
| 5 | 0.0761911 | 0.0139861 | 0.101280 | 2.5883 | 17.523 |
| 6 | 0.110143 | 0.0205549 | 0.100275 | 13.283 | 115.72 |
| 9 | 0.159939 | 0.0350683 | 0.0997407 | 159.91 | 858.57 |

Position-2.npz SHA-256 51b69ce993d4be9e3fbfe2180e5871a7b2fed207ed4696855f5e9f20c61a6e65, position-5.npz SHA-256 bd451c84ddcf7db4f8faf885b212847df1ae99f4326d42d04d6f15c551fa2ce1. The approximately quadratic growth at first is consistent with a missing accurate second order field on the short transitions. A direct sample of this static branch is still far from the required amplitude. Neither physical computation verifies continuous time or image change.

## Three adaptive transition regions and the full quadratic displacement column

**Numerical evidence.** The common frozen metric in the preceding smoothed four-block calculation has short transitions on the three relative meridian intervals (.034988,.100610), (.193875,.276239), (.491050,.537011). Keep the shooting bracket and the linear resonance. Take meridian knots by inverting the cumulative sum on 8193 uniform abscissae for the density
$$
 1+4.3\sum_j\exp(-((v-r_j)/w_j)^2)
$$
with pairs (.06735,.043), (.23661,.044), (.51370,.049), and angular knots $a-.015\sin(4a)$ at uniform $a$.

* Use the [one-column adaptive fit](https://github.com/Rogerhu12/math-research-public/blob/12366520f0a70c009a579e97686c4b722af438e4/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/12366520f0a70c009a579e97686c4b722af438e4/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49129508185, archive 16682243628 SHA-256 cfadffe90ff65952ccb3c6acaa69636e73f1bf607e5a5a7f8020900a0e393e44, 118 by 32 spans, 136644 evaluation sites. Position-3.npz SHA-256 d428d99e5a6ced919f51377e25256c7a703d9d990520dba3f278c146601e4268.
* Use the [two-column adaptive fit](https://github.com/Rogerhu12/math-research-public/blob/3cd792bb89688e9da9a4d5c4428cb80a03d285dd/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/3cd792bb89688e9da9a4d5c4428cb80a03d285dd/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49129954177, archive 16683290374 SHA-256 0d8ba429b593293f4e52ddb77cff538cc39b831162d10dea245108a970cc5231, 92 by 26 spans, 86664 evaluation sites. Position-3.npz SHA-256 ac9104747a12bdfb44aff04a4c59fa024074a7c3a162e74f0e8be967320cd0c0, position-4.npz SHA-256 fdc694adca7e704892c584006812cc53961004677a1d9b5d7982df9e39d8656a.

The second solve integrates (1) of the [physical position recurrence](../results/R940-explicit-inhomogeneous-position-equations-through-every-fixed-order-on-the-closed-resonant-sphere.md) for the fourth frequency and integrates the vertical mean. Use (2) on the constant end, with 48 Gauss points after changing the integration variable to $\exp(-q(s-x))$. Solve the regular condition for $D(0)$ by taking the difference in the terminal row on adding a homogeneous unit column. That difference is $-6.517330423$, giving $D(0)=-.03515080233$. With $U$ as in the preceding entry and $V$ this quadratic correction, the unscaled second-order strain contractions on both grids have absolute value below $1.2\cdot10^{-15}$. The position $X+u U+u^2 V$ alone gives peaks .001770, .014168, .113504, .910601 ppm for $u=.001,.002,.004,.008$. For the actual position solves allow independent coefficients $u,v$ of $U,V$ plus all quintic fields and polar controls.

| columns | field | marked | local focal | RMS ppm | peak ppm | $v/u^2$ |
|---|---|---|---|---|---|---|
| 1 | 0 | 0.001003758 | 0.1074543 | 0.00042196 | 0.00503582 | — |
| 1 | 1 | 0.002003707 | 0.1069540 | 0.0017039 | 0.0200975 | — |
| 1 | 2 | 0.005008274 | 0.1054760 | 0.011584 | 0.126158 | — |
| 1 | 3 | 0.009006374 | 0.1035672 | 0.044818 | 0.411288 | — |
| 1 | 4 | 0.01401226 | 0.1012674 | 0.14048 | 1.00596 | — |
| 1 | 5 | 0.01592780 | 0.1003393 | 1.7157 | 24.9954 | — |
| 2 | 0 | 0.002004675 | 0.1069540 | 0.00031660 | 0.00144611 | 0.9994190 |
| 2 | 1 | 0.005006874 | 0.1054772 | 0.0049632 | 0.0227138 | 0.9997706 |
| 2 | 2 | 0.009007827 | 0.1035671 | 0.029385 | 0.134233 | 0.9996956 |
| 2 | 3 | 0.01400867 | 0.1012699 | 0.11403 | 0.523618 | 0.9994123 |
| 2 | 4 | 0.01595666 | 0.1003704 | 1.8088 | 22.6446 | 1.000599 |

The quadratic coefficient tracks the square of the first with no imposed relation. The peak increase near .016 coincides with active curvature control. These are two finite approximation spaces, each evaluated at doubled resolution for a fixed position. No uniform-in-space bound or approximation at the same nonzero amplitude to arbitrary precision follows.

## Solving for the waist and a free negative profile at the same time

**Numerical evidence.** Use [the simultaneous transport and terminal solver](https://github.com/Rogerhu12/math-research-public/blob/483151dc0347ec78ccd3699a9e349f401d278f7f/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/483151dc0347ec78ccd3699a9e349f401d278f7f/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49132384682, archive 16683927776 SHA-256 b275fa67680908aa2483066de1dc62c125278bccd02051c9bb7eb37f019de556. The script contains the initial coefficients and coordinate solver. On $0\le x\le X=\beta/b-L_r/2$ use
$$
       B(x)=-b^2\exp\left(\sum_{j=1}^5 d_j
                   (1-(-1)^j\cos(j\pi x/X))/2\right).
$$
Integrate $f''=Bf$ along with the transport. At $X$ the value of $B$ is $-b^2$. The cubic ramp and the constant positive cap use $b,q,L_r$ varied in the same least squares solve as $\beta$, all five $d_j$, all waist Fourier coefficients and the diameter variable. The objective includes the angular mismatch at the cut, sectional curvature pressure through the largest absolute principal value, the common origin-radius bound, the waist gap and the extra penalties in fun. The three paths put progressively more weight on reducing $|B(0)|$ relative to $b^2$ and use three different pressure schedules. The jointly varied variables have no requirement to satisfy the closing equations exactly.

Fit eight and then twelve normal-angle harmonics. At the last twelve-mode field evaluate also with nineteen harmonics by padding zeros without refitting the waist. The column $F$ is the maximum mismatch of the retained angular equations at the mixed boundary. The last column bounds the observed error of the transported terminal points and frame entries against the common pole frame by taking the maximum coordinate difference. The focal column uses reciprocal sampled peak curvature divided by the sampled enclosing diameter. Here the amplitude is the lower-witness diagnostic of the meridian calculation on the sampled fields. It is not an amplitude certificate for an embedding.

| path | modes | amplitude | focal | $F$ | terminal |
|---|---|---|---|---|---|
| 0 | 12 | 0.154583 | 0.0994111 | 2.77475e-7 | 0.00148556 |
| 0 | 19 | 0.154554 | 0.0993923 | 0.000934827 | 0.00182562 |
| 1 | 12 | 0.164875 | 0.0995601 | 0.00000305775 | 0.00369048 |
| 1 | 19 | 0.164840 | 0.0993823 | 0.00345186 | 0.00609471 |
| 2 | 12 | 0.154339 | 0.0990105 | 0.0000413327 | 0.00145162 |
| 2 | 19 | 0.154322 | 0.0989993 | 0.00102594 | 0.00187867 |

On path 1 the final twelve-mode waist coefficients start with $-.72631069,-.07375415$. The mid-ramp tuning gives $b=1.78150367$, $q=2.26814565$, $X=.26888455$ and $\log(b^2/|B(0)|)=.43569982$. Its terminal fixed point update is below $6\cdot10^{-9}$, but its full angular trace error is .06671. On path 2 the earlier eight-mode step 3 with positive fourth coefficient .116 reaches about .210 on the amplitude diagnostic with a terminal defect about .390. The positive fourth term is lost on paying for improved closure. These profiles neither close accurately nor retain the full focal margin. They give no upper bound for other negative profiles.

* ray-0.json SHA-256 aa9465af51e41d0614974db48e02124fbb396296e1d9329d3b7837f135825ec9.
* ray-1.json SHA-256 34955793a86ee94ea80bf4d92a2fd7d32f28ac95a07236d97e45053557c46552.
* ray-2.json SHA-256 b10c53acd5c7bf210a8315941fe1872ec5f25f8958a10245b1ceaa3b59044a77.

## A fourteenth level selected from small cells of the three independent positions

**Numerical evidence.** [Physical redistribution and point selection](https://github.com/Rogerhu12/math-research-public/blob/a3980d1189773eb771060057ab05c2a87db20b35/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a3980d1189773eb771060057ab05c2a87db20b35/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49130479271, archive 16684697377 SHA-256 09e653e5b8fb321ab5278a141d909a76e93613ae57d65528c125f796a1d45a36. The thirteenth-level input is the local-0.npz with SHA-256 f993885b2cf41b9bec279236436b1b9565cd63dded9d4984e62912458e85b95c. The archive actually read is 16681557913 SHA-256 9beb85947fe046a15e76405d58ca73bc36cadf38b1e6a1dff0d518a2a029dfd1 as in the workflow. Use the workflow for the archive identity. It supersedes the older archive number in the parameter metadata. The new local-0.npz SHA-256 is 575aa6be8931cfb682035eb5857137fe47b17019cb093c012eea5aa39bd184cc.

The cell selection uses thirteen meridian offsets on the union of the radial partitions and the paired azimuths on a 10080 subdivision of the quadrant. Retain the largest previous price in each 8-angle block, reinforce high-price blocks by halves, include focal peaks, two angular strata per row, and the axes. This includes the missed thirteenth-level region. Add 178923 position unknowns on 168 angular spans across the middle and both asymmetric poses, with their exchanged images defined by symmetry. The actual common metric center is recomputed as the positions change.

* On the 1231682 selected sites the initial 22-step sampled price is 1.05766775 ppm. The new 60-step sampled price is 0.95290703 ppm with pair lower test 0.94971712 ppm. The former is the CENTER_EVAL bound and differs from the averaged optimization score. Using the simple mean instead gives 1.50773813 ppm on this same updated field.
* The sampled first radius is 1.49301527 and the gap is 0.89645173. Against radius parameter .298654 the highest sampled focal product is .99584640. The pole-regularized height and cylindrical tests have positive sampled margins.

The selected set depends on the **previous** field. The spatial supremum of the new field, a single frozen target under further refinement, and the intervening movie are all still open. The next physical level changes the angular scale and samples the cells again.

## Velocity and higher coefficients about the actual seventeen-position middle

**Numerical evidence.** [Frozen middle and velocity solve](https://github.com/Rogerhu12/math-research-public/blob/276ceb8eee98f1f6ad0f2ede60237fbb0c5a3744/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/276ceb8eee98f1f6ad0f2ede60237fbb0c5a3744/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49133219328, archive 16683838946 SHA-256 92fb2ccec2f1c0bcabe1e7daf687d12317e62889428d074b1144ae8da9b9e7b5. The reference tensor is exactly the Gram field of the input middle position. The same weighted linear solve sets the first coefficient to unit axis difference and the higher coefficients to zero axis difference, fitting the nonlinear Gram right sides through fifth order. Five regularization and reweighting choices are applied to the sparse position fields including independent Cartesian polar coefficients. This construction has no fitted variation of the target tensor.

On the 480168 check points, group **all** coefficients by total degree in the time variable and sum their pointwise operator norms times the corresponding absolute time powers. For the focal check use the unnormalized cross product normal, multiply by .298699, and compare the bound with the square of one minus the metric price. These are continuous-time triangle estimates in floating arithmetic at sampled material points only.

The best half-interval in this comparison is choice 3. It gives first metric coefficient .001310351 and first whitened differential norm 1.96131. Using two, three and five coefficients gives half lengths .000448862, .000448723 and .000448711. The cubic Gram coefficient falls from 111.119 to 8.15301 after adding the third correction. It hardly changes the limiting test here. The degree-five price is .588963 ppm at the indicated half length and the focal test is nearly tight. With the direct sampled diameter 3.1344145 the two-sided **change of axis difference** is only .00028631 of the diameter, and even .298699 is below a tenth of that diameter. This does not give a reach or marked certificate. It also shows why improving the high-order time terms alone around this particular frozen middle is unpromising. Both the linearized error and the focal restriction must be addressed.

* polynomial.json SHA-256 3e94b971751bfd5b01780d58d9cb31ce39bc26cf1e43b686a817758398f524f9.
* polynomial0.npz SHA-256 21929a58db42331bdd577ea7744d5e4de577f25d56b357d761e2af016d1cd543.
* polynomial1.npz SHA-256 6e0c74ecc4b32feb70662b9b3061ca7c5cf1a2d891b7fa8a4d594dfa58fe783a.
* polynomial2.npz SHA-256 4ee71ada9fd259ce726267b8575c241a62827397e248ca77b5d9eb5b97becfee.
* polynomial3.npz SHA-256 d3e5804a0f58561cb7d629a4b72e500f73e505af7f036f3c41747d64776b8941.
* polynomial4.npz SHA-256 6a9104734b5f8a0d133aab382ce03c4a6055603b02b8c92d4666da72c08dbbd6.

## Depressing the magnitude of the Gaussian curvature next to the waist

**Numerical evidence.** [Cartesian changes with a negative-curvature shoulder](https://github.com/Rogerhu12/math-research-public/blob/e8565210a03d3af22aad3c0ea577e1e4fbedbdcf/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/e8565210a03d3af22aad3c0ea577e1e4fbedbdcf/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49131841454, archive 16684757539 SHA-256 4e33f1dee4170dff840fee00d35d703473ba32618e19b1680703b7857e61c9ee. Apply a squared positive-part penalty on the excess of negative Gaussian curvature over a quadratic ramp, differentiated using both first and second fundamental forms. The ramp occupies a prescribed fraction of the meridian coordinate. Its top connects to the constant limit 2.75 and its bottom is moved through zero. The coordinates use a free common horizontal polar scale and independent vertical Hessian corrections. The distortion objective uses the angular averages of the two diagonal Gram terms at each meridian with zero mixed term.

The density-doubled holdout uses 96396 points. In block 0 the normalized axis difference is .1526805, local focal ratio .1004221 and peak distortion 5.674 ppm. In block 3 the most negative waist value is already reduced in magnitude to .72552, with the new shoulder trough at meridian fraction .03851 and curvature -2.0210. This gives .160490, but focal .097400 and 99.27 ppm. Blocks 4 through 13 give no acceptable move. With the curvature penalty switched off at block 14 the fit recovers to 11.181 ppm with axis ratio .159629 and focal .097408, still missing both limits. The innermost meridian squared-speed inequality is active at .52000000058 and is an imposed coordinate constraint in this search. The waist curvature now lies between -.37051 and -.34714, with an interior trough -2.03475 at .02422. Relaxing meridian parametrization and using arclength variables directly are alternatives to keeping the artificial lower bound.

The final position-14.npz SHA-256 is 9aec3e58c970a0e2cb9b1519b09fa406a86110ec8e4c7d033584377ca89c79ba. These are static rotational-tensor tests only.

## Nine-degree compatibility at the block limit from the true eighth-order branch

**Numerical evidence.** [Twelve-cell continuation](https://github.com/Rogerhu12/math-research-public/blob/0a6754e3d7e36068591de01a07522c0fda30ea99/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0a6754e3d7e36068591de01a07522c0fda30ea99/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49136733026, archive 16685642949 SHA-256 9f7b4bca7a2a448f4e430d6134329a1f9a3ad5142df07e3e8e832ed183c5c769. Use the [fixed eighth-order proof](../results/R940-a-fixed-thick-sphere-with-a-genuine-change-of-amplitude-through-degree-eight.md) for notation and the required distinction between the discontinuous limit and a real smoothed metric. The four starting points on the seventh-order zero locus split the same three successive signed phases into 2, 4 and 6 subintervals. In every trial the first rate and the last phase correct the fifth and seventh compatibility equations, with the linear and cubic equations solved by the tail rate and common dilation. The remaining rates and phases move along a chosen direction. Probe changes of sign of the ninth order and re-solve the lower rows along the crossing, excluding steep fourth coefficient jumps and testing the curvature after each move.

There were thirteen detected near-zeros in the four tracks of the 84-trial search, including 12 with the sampled local focal ratio above .1. These are detections, without any claim of distinctness or rigorous existence. Representative final evaluations use Taylor length 32.

| track | trial | row in output | diameter | local ratio | fourth coefficient | ninth residual | eleventh |
|---|---|---|---|---|---|---|---|
| 3 | 13 | 13 | 5.243981 | 0.1349596 | 3.822508 | -1.045858e-7 | 0.2222079 |
| 2 | 13 | 13 | 5.472862 | 0.1250704 | 3.639173 | -1.556960e-8 | 0.08597870 |
| 1 | 13 | 13 | 5.748418 | 0.1049518 | 3.759202 | -3.324211e-8 | 0.06635835 |
| 2 | 28 | 29 | 4.979781 | 0.1186842 | 5.576883 | -4.024656e-10 | 0.7789365 |
| 2 | 33 | 35 | 3.955260 | 0.1020386 | 6.939043 | -6.472582e-9 | 26.02292 |
| 0 | 38 | 38 | 3.901814 | 0.1043534 | 8.480482 | 0.000002801816 | 39.91902 |
| 1 | 61 | 63 | 5.602443 | 0.1067518 | 4.484503 | 3.296563e-11 | 0.1239580 |
| 2 | 80 | 84 | 4.658379 | 0.1309824 | 6.534470 | 2.657288e-10 | 1.995739 |

The ninth residual is markedly reduced, but **all thirteen** next residuals are positive, from .06635 to 68.12. A promising well-separated thickness case is trial 13 on track 3. It decreases predominantly the signed rate in subinterval 7, numbered from zero, and the terminal pole limits the sampled focal radius. Neither continuity of curvature at the jumps nor simultaneous zero at the next order has been established by the search. The next tests are interval enclosure of a three-variable crossing, smoothing, and a second physical direction independent of these continuations.

- high0.json SHA-256 1270d293871b52997ff88093e3fc470f7d5541f93f9e3de7d1abc358afd42a71.
- high3.json SHA-256 0e64da3e6681e7d298312282b505040728fb34bda8b92b1dec9efa35cd0a4d98.
- high1.json SHA-256 b2cebc86e7bbde473b0136df6d9ee3943034cef896a2e78af6e9a69c0b9e17ca.
- high2.json SHA-256 3e8902acd9b166ce052f593d73dc1deeacd433991055126544bc8c79fc35d709.

## Actual material position fields from the eighth-order equations

**Numerical evidence.** [Three finite ramp continuation and meridian integration](https://github.com/Rogerhu12/math-research-public/blob/423a3b33f586037751a3a387795074be6b7006ea/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/423a3b33f586037751a3a387795074be6b7006ea/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49137030817, archive 16686385081 SHA-256 6efca273d795e945e939c240683572efed05600a594e3e9838543b233c454cf9. For each ramp half-width in undilated distance, solve for the first signed rate, third phase, dilation and physical terminal rate. This enforces the four odd mode-two rows at orders one, three, five and seven. Use piecewise Chebyshev integration through degree eight in amplitude, the finite pole polynomials, a frame relative to the reference, and the actual position from integrated meridian velocity. The seventh-degree step polynomial in the coefficient ramp has three vanishing derivatives at the ends. It gives numerical models separate from the existence proof with arbitrarily short smooth transitions.

To describe the embedding calculation, let the columns be the unit meridian tangent $E$, angular tangent $T$ and outward normal $N$. The meridian derivative per arclength is given by $E'=-kN$, $T'=-mN$, $N'=kE+mT$. If $U_0$ is the reference frame and the moving frame is $P U_0$, then $P'=P U_0 (J-J_0)U_0^T$ with $J$ the skew matrix of the above rates in frame coordinates. The difference has zero constant term. Consequently at each new order only an ordinary integral is needed. At the waist the angle comes from the angular primitive of the curvature change, and integrating its tangent periodically with zero mean gives the starting positions. On the pole the rates use $u/y^2,v/y^2,H/y^4$ with the corresponding powers of $y$ absorbed in the background. After truncation the physical differential columns are the polynomials for $E,T$. For each normal coefficient take the dot product of the actual normalized cross product with the truncated polynomial for $kN,mN,nN$, respectively.

For seed 0 and width .04 the 22-degree solve gives $(-1.5988189893900786,.865792220947623,.7830640240734997,.847853249643168)$. Re-evaluated with radial degree 32, the four rows have absolute values below $8$ times $10^{-13}$, unweighted coefficient mismatch at the pole join below $8.1$ times $10^{-10}$, and position-coefficient scatter at the pole below $6.71$ times $10^{-9}$. We obtain $C=5.69613764$ and reference diameter $4.427573$. Use 96 angles and compare the endpoint tests against the **fixed reference** Gram field, with the same profile at every degree.

| retained degree | half-amplitude at sampled one ppm threshold | axis difference / endpoint diameter | focal / diameter |
|---|---|---|---|
| 2 | .0085980 | .0012946 | .12078 |
| 4 | .0358642 | .0053916 | .11787 |
| 6 | .0654393 | .0098026 | .11456 |
| 8 | .0900007 | .0134221 | .11172 |

The signed half-chord difference between opposite amplitudes is represented by the axis difference at one endpoint, by exchange symmetry. At radial degree 20 the last ratio was .0134413. None of the thresholds certifies intervening times, unsampled material points, or global reach. These are order comparisons on one fixed profile, **not** evidence of convergence at a fixed amplitude to all orders. The degree-eight construction supplies a physical initial family for stronger time bases.

- fields0.json SHA-256 ca5ca98454d32c61547d06525d1cd7b6510cdf8f6dc34372f91409dda65f6fff.
- fields2.json SHA-256 7f3686eca3bf2cb69157bfbab3a6bbdc23da1e7ff5615804a0b60c648beb0fd6.
- fields1.json SHA-256 af572531b1152a51dd404ceb140816db8a0844e7fa6d30eab3fbd2c0161b7959.

## Releasing the hard meridian speed constraint

**Numerical evidence.** [A soft two-sided meridian penalty](https://github.com/Rogerhu12/math-research-public/blob/c7a5f68064e2930fadd128a5a3f68341960e945d/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c7a5f68064e2930fadd128a5a3f68341960e945d/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49135659122, archive 16686077189 SHA-256 e7122fd559d43c1aea51e80fe4919b6cfeca57d0b7a29a4b132d2d9d5c4f0be3. Replace the previous .52 cutoff on meridian speed squared with quadratic penalties below .37 and above 1.85, leaving a low immersion safeguard .035. Increase the weight on focal excesses and use 44 angular and 59 radial spans with the old positive-part fit on the shoulder curvature. This is a new search over actual position maps.

* At the first block the denser holdout gives .152494 of the diameter on the axis test, .100367 on the local focal test and a peak 5.6262 ppm.
* The highest observed axis ratio is .180550 at block 11, meridian minimum .19486. The focal ratio is only .091974, the peak 1372.18 ppm. The corresponding position-11.npz SHA-256 is 7d9ab89d07e3bb3b77c3b4997c79c5632c1c07624ee28ffe1450c8ce7ce7629a.
* The final block recovers .159209, .0980951 and 40.989 ppm, with minimum .35971. Its position-14.npz SHA-256 is e2049dab0e9d4e38fd0eb2685b6f47f71c3921e15f51a54cb8c33fe731ef703a.

The coordinate restriction was active and hindered further changes in the old search. Its release did not retain a thick almost rotational metric on this branch. Further static searches use actual three-dimensional off-waist material differences, including reflected off-axis labels.

## Continuing the physical profile through the eleventh signed-amplitude row

**Numerical evidence.** [Four continuations with twelve independent constant blocks](https://github.com/Rogerhu12/math-research-public/blob/aea38f10251ee33a21df8344b569c2cac864c2fc/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/aea38f10251ee33a21df8344b569c2cac864c2fc/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49137936844; archive 16686870282 SHA-256 a5cf5f3f03eff98f6530b6a27b9f02884a167ffed5dfc91eb0b4fedcf243f67a. The input is the preceding ninth-row archive (archive 16685642949 SHA-256 9f7b4bca7a2a448f4e430d6134329a1f9a3ad5142df07e3e8e832ed183c5c769), expanded in the working directory. Keep its twelve hits of sampled local ratio above .1001 in file order. On each, vary the signed rates and phases jointly, taking the three earlier mismatches as dependent coordinates by a maximum weighted three-column determinant in their Jacobian. Cancel the linear and cubic mismatches again at every evaluation. The 119 paths on each worker continue for up to 48 accepted steps. After a sign change, interpolate the entire profile, recover the earlier matches again, and retest at radial order 32 through signed degree thirteen.

Two hits occur, both in high0.json. Only the first keeps a focal estimate above the threshold.

| trial | row | $D$ | sampled focal ratio | $C$ | eleventh | thirteenth |
|---|---|---|---|---|---|---|
| 71 | 71 | 6.2307963 | 0.1045384 | 2.343340 | -1.87710e-8 | 0.00690305 |
| 89 | 90 | 4.7542629 | 0.0994094 | 6.300425 | 1.83769e-7 | 12.9606 |

At trial 71 the fifth, seventh and ninth absolute residuals are respectively below $3$e−14, $3$e−13 and $6$e−11. The sixth-mode homogeneous denominator is about −3.877 and the twelfth-mode one is about 2009.86. The small eleventh residual therefore occurs away from a visible twelfth-mode singularity at this point. To get to an actual fixed-metric position polynomial needs an interval crossing in four coordinates and removal of the discontinuities. The sampled focal estimate alone does not give a reach bound.

- high0.json SHA-256 63f720b5dd3567d1a6c41d668d1aebf4c841f136ec1d983b5ce724aaf2b71299.
- high1.json SHA-256 93bd203112b023625d3fe1e516e9145aff5fbfe915ee48af034d5ed2b4da826e.
- high2.json SHA-256 c461ee86221c2dca566ecf5f5ba9a448b8d46f1ae0f8be1beb2e62cd54c763b2.
- high3.json SHA-256 b145ff73dec43c791756867f1cfed181d7b299c8c612c8402fa90a8a8f9950f0.

## Real position amplitudes from the tenth-order sphere

**Numerical evidence.** [Five coupled matches and tenth-degree position reconstruction](https://github.com/Rogerhu12/math-research-public/blob/1f41e247a996796befe733715f18b0f851575e05/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/1f41e247a996796befe733715f18b0f851575e05/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49138605640, archive 16686252503 SHA-256 dc86b6ed1d76d7f91a42cd363c52f5669bcb2989b91353f3e211adbded63727d. The output fields0.json has SHA-256 b7cb9cb23b6d01f75d825efd07cf5521b72c582300b49acd53316a088702ca21. The six jumps of the [ten-jet](../results/R940-a-tenth-order-real-amplitude-isometric-jet-on-one-smooth-closed-sphere-with-reach-above-0-70.md) are rounded with the degree-seven monotone transition with vanishing first three derivatives at both ends. Use undilated half-width $w$, solve the five rows on degree 14 Lobatto grids and evaluate the same input at degrees 17 and 25 and 96 azimuths. Reconstruct the entire material position, first derivatives and covariant second derivatives by truncated integration. Only the reference is used as target at each fixed width. Varying width changes it.

The following values are on the degree 25 check. The first three columns after the width are the axis gap divided by sampled diameter at the estimated first positive endpoint where the sampled principal strain reaches one ppm, with focal-ratio cutoff .1. Degrees refer to the position polynomial. For the final two columns sum the pointwise operator norms of all the polynomial metric coefficients times the corresponding absolute powers. Also sum the bounds on the normal numerators of the second form and use the metric bound for both the unit normal and shape operator. Use a cutoff $1/.525$ for this absolute curvature estimate and one ppm for the strain. This estimate includes the intermediate amplitudes at each sampled material point up to floating point error.

| $w$ | sixth | eighth | tenth | time majorant amplitude | axis ratio there |
|---|---|---|---|---|---|
| 0.00002 | 0.0091901 | 0.0117612 | 0.0123780 | 0.0975390 | 0.0123104 |
| 0.001 | 0.0091902 | 0.0117594 | 0.0123721 | 0.0974904 | 0.0123046 |
| 0.004 | 0.0091928 | 0.0117312 | 0.0122843 | 0.0967670 | 0.0122183 |
| 0.009 | 0.0092042 | 0.0115858 | 0.0118658 | 0.0933434 | 0.0118065 |
| 0.014 | 0.0092236 | 0.0111595 | 0.0108202 | 0.0849946 | 0.0107854 |
| 0.02 | 0.0092562 | 0.0099692 | 0.0086128 | 0.0673512 | 0.0085949 |
| 0.03 | 0.0093308 | 0.0125792 | 0.0137133 | 0.1063858 | 0.0136197 |

At $w=.03$ the five parameters in order $a,\tau,c,b,q$ are approximately -1.60082409363, 0.109751626937, -1.34087374275, 0.682994007081, 0.724693068856. The positive endpoint $e=.10712896$ has sampled absolute gap .07075584, diameter 5.1596621 and focal ratio .122783. For a simple unconditional marked lower bound on this grid use the pair of opposite first-axis labels and the two signs of $e$. Their half-distance change equals that gap by quarter-turn exchange. The maximum coefficient-wise pole discrepancy is about $7.2$e−8 before weighting by powers of $e$.

An even scalar denominator of degree ten, with numerator obtained by truncating its product with the position and refitting against the eleventh metric coefficient, reduces that leading price from about 46192 to 27652 in the unweighted fit at $w=.03$. But the same absolute time estimate now reaches the curvature cutoff at $e=.06563$, earlier than the polynomial. A gain at leading order by itself is insufficient. These are sampled estimates for the floating polynomial fields. They are far below .3, and neither global normal injectivity at these endpoints nor a convergent fixed-metric sequence at finite amplitude follows.

## Off-equator exchange measurements and an angular grid correction

**Numerical evidence and failed test.** [Free-speed positions against off-equator labels](https://github.com/Rogerhu12/math-research-public/blob/58a64d7fdffea57dce382dadcf93f47fd472e9a1/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/58a64d7fdffea57dce382dadcf93f47fd472e9a1/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49137535071, archive 16686143504 SHA-256 6863e7ed5809723b0c4c9c72d09ac504c6ba4ac1974c54cea11668202828949e. The three-branch run defines a paired price by reversing the angular array. Its knots are $b-.13\sin(2b)-.076\sin(4b)$ and the opposite indexed angle has the same shift $-.13\sin(2b)$ from the complementary target instead of the opposite shift. Consequently the field called best and its witness are **discarded**, as is the marked value in branch 2 with an interior angular label. In particular a large reported value at the central angular index here does not represent a valid exchange measurement.

The prescribed marks at the two ends of the quadrant in branches 0 and 1 do form complementary pairs. On the doubled grid the final block on branch 0 at radial fraction near .245 gives .127418 for that particular ratio, focal ratio .096293, peak metric error 57.41 ppm. Branch 1 near .395 gives .079408, .099836, 21.12 ppm respectively. The principal relative errors here refer to the two averaged meridional and angular Gram entries with mixed target zero. In particular neither final pose tests positively even at its chosen labels. The next run uses an angular perturbation odd under quadrant reflection and checks complementarity of all nodes before solving. No bound for the static optimum follows.

## Complementary angles on the free-speed sphere

**Numerical evidence.** [Three further off-axis objectives on an exactly paired grid](https://github.com/Rogerhu12/math-research-public/blob/0da917e0d36c927e8d6a672eb46740eccc8a0187/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0da917e0d36c927e8d6a672eb46740eccc8a0187/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49139006569, archive 16686189886 SHA-256 88b77ce59ac19e3bdc389500c169caa01b4aee056b6151e895db8e6245950758. The knots are now $b-.142\sin(4b)-.016\sin(8b)$. The script checks both knot and sample complementarity to $10^{-14}$ on both grids. The support penalty starts at $.135R$ and the angular test has the same weight near the two axes. Each marked objective takes the nearest radial sample to the prescribed fraction and angular index nearest to the given fraction of the quadrant grid. The full exchange field includes all three coordinates, also on the second grid. The following values use the doubled grid. For each branch show a block giving the largest sampled exchange, then the last block if different.

| branch | block | chosen ratio | full ratio | focal ratio | peak ppm |
|---|---|---|---|---|---|
| 0 | 2 | 0.0894593 | 0.1803774 | 0.0896580 | 1180.675 |
| 0 | 7 | 0.0801546 | 0.1672185 | 0.0985486 | 157.457 |
| 1 | 1 | 0.1138838 | 0.1802141 | 0.0729327 | 1238.435 |
| 1 | 7 | 0.1138838 | 0.1802141 | 0.0729327 | 1238.435 |
| 2 | 2 | 0.1345814 | 0.1845498 | 0.0824171 | 1954.607 |
| 2 | 7 | 0.1207231 | 0.1701062 | 0.0879842 | 232.032 |

In every one of the 24 retests the maximizing sampled label remains the waist at the first axis. The largest exchange is still below .185, at a substantial cost in focal ratio and strain. Branch 1 stagnates even when the goal penalty decreases. Thus increasing the weight on a single displaced label in this neighborhood did not move the maximum off the equator. This says nothing about nonplanar waists or about other components of the admissible shape space.

## Thirteen signed degrees after continuation in twelve blocks

**Numerical evidence.** [Four higher continuations](https://github.com/Rogerhu12/math-research-public/blob/a165e350cb3e639e39b8cfafce4114723acc36a8/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a165e350cb3e639e39b8cfafce4114723acc36a8/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49138763932, archive 16686997143 SHA-256 3a9e4a6ec94869f4b7b4ab2427376aa74452769225754c1a829e5ab1343620d4. Unzip the high files of the previous eleventh-row run (archive 16686870282 SHA-256 a5cf5f3f03eff98f6530b6a27b9f02884a167ffed5dfc91eb0b4fedcf243f67a) first. Use the sole hit with sampled focal ratio above .1001. Choose four dependent parameters by the scaled Jacobian determinant, continue along the corrected tangents, and solve again for rows 5 through 11. Apply a bracketing correction for row 13 before increasing radial order to 39 to recompute through degree 15. This procedure reports 67 hits, with no claim that they are distinct. Of these 64 have sampled focal ratios above .1.

| track | trial | row | diameter | sampled focal ratio | C | row 13 | row 15 |
|---|---|---|---|---|---|---|---|
| 2 | 82 | 95 | 5.756910 | 0.1174109 | 2.698644 | 0.00001208409 | 0.2496562 |
| 3 | 61 | 71 | 5.928254 | 0.1162121 | 2.680377 | -0.000005168519 | 0.1765096 |
| 1 | 83 | 99 | 5.940962 | 0.1160285 | 2.595653 | 0.00003472208 | 0.1670625 |
| 0 | 52 | 61 | 6.319771 | 0.1016011 | 2.275128 | 4.384852e-7 | 0.05050448 |

On track 2 trial 82 the four earlier residuals after the degree increase have absolute values below $2.1$e−10, $2.4$e−9, $2.3$e−8 and $9.5$e−8. For a five-coordinate integer test retain the signed rates in blocks 8 and 10 and phases in blocks 11, 0 and 7, numbering from zero. The fifteenth row is positive at all 67 samples, from .05050 to 2.686. The present search has only floating precision, in particular the large factor between the degree 13 and 15 residuals needs a higher precision check. Nothing here shows convergence on a fixed amplitude interval.

- high0.json SHA-256 8924ca5bcba289b82020c0972582b74a18139ed67c596746b5a6eb9aeb258db7.
- high1.json SHA-256 a27b67eec65031cb2c9495b25bd65c0bacfd62f3b5cd42fa92b39d52ad057d2c.
- high2.json SHA-256 43562b99df6036e347ade345f0e92377cb9af85231913a990ac75a0361eb17c7.
- high3.json SHA-256 dc9c06b983b27e5d09266fcac6b44c31836028ac4d157cacc49149acd8a70819.

## Continuing four odd resonances in the physical position variables

**Numerical evidence.** [The positive-equator profiles and the actual position variation](https://github.com/Rogerhu12/math-research-public/blob/b45f31ec5f7755314e7b6e7724d41c0116d94bae/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b45f31ec5f7755314e7b6e7724d41c0116d94bae/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49141532932, archive 16688212893 SHA-256 7b4b04d06e9ebe907c5863c51a178a632812072a917610e5184e779ae0733e66. The last seed uses the three blocks of the compact odd calculation. For all four, smooth each switch over a half-width .059 and retune the final positive rate by decaying the odd solution. Select a meridian station on the original sphere by its linear radius-height norm. The selected fractions are .557823, .585034, .448980 and .659864. The last profile has the largest initial linear ratio coefficient, about 1.208. Use signed exchange across the nonplanar equator and two vertical meridian mirrors, a free angular mean for each diagonal entry, and a soft penalty on meridian speed. The added fields include four regular polar controls. Fit with thirds of 49 radial and 28 angular spans and reevaluate on sixths. On the doubled mesh retain the same angular columns as before in forming the target means. The archived fields use position-{branch}-{block}.npz.

The selected ratio uses all three coordinates after the axis exchange, normalized by twice the sampled maximum radius. The scan in this run keeps labels with nonnegative height product only. It is a diagnostic of exchange in the displayed alignment. The chosen label has positive height product in all forty evaluations. The last two geometric columns show how far a fit to sampled local principal curvatures can miss the same test off the training grid.

| seed | block | selected | scanned | train focal | doubled focal | doubled peak ppm |
|---|---|---|---|---|---|---|
| 0 | 6 | 0.1073210 | 0.1081899 | 0.0989668 | 0.0951925 | 3262.1117233 |
| 0 | 9 | 0.0013862 | 0.0016526 | 0.1005663 | 0.0973867 | 76.8679114 |
| 1 | 6 | 0.0967640 | 0.1036598 | 0.0992413 | 0.0641329 | 2416.3433258 |
| 1 | 9 | 0.0022079 | 0.0028221 | 0.1004081 | 0.0680679 | 32.2317149 |
| 2 | 6 | 0.1115946 | 0.1122573 | 0.0991664 | 0.0867943 | 2248.6417763 |
| 2 | 9 | 0.0051502 | 0.0058254 | 0.1003881 | 0.0850891 | 48.8674952 |
| 3 | 6 | 0.0843757 | 0.0946531 | 0.0993371 | 0.0839462 | 1946.4987726 |
| 3 | 9 | 0.0011282 | 0.0015962 | 0.1002997 | 0.0566816 | 35.8192526 |

The largest scanned value on each branch occurs in block 6. None of the forty doubled checks passed .1 even for the focal test. The weak final amplitude penalty moves all four profiles back toward rotational shape. In particular a large linear coefficient by itself was a poor predictor at this excursion. The next test uses the [signed intercept and polar orbit](../results/R940-signed-height-across-the-alternating-waist-under-all-rigid-alignments.md) and also changes one reference to an oblate surface. No upper bound for other embeddings follows.

SHA-256 values of the eight physical outputs in table order

- position-0-6.npz e27f93bdf1c7ab170a6ccf8fef2b37b97b9ad3e0446e41a2eb497e9f7ee63b64
- position-0-9.npz 0eb0fb960d921777dfa9d7b91d03be355370ec699eacc6e6ce3802604cb0f778
- position-1-6.npz 6916ae1f52f4266040b154480f7e14b2ab677360a22b222cc99392a7e76c8534
- position-1-9.npz b1addfb6d7daf32a1950b4c8869ad0e5d5a0fd9ee61cdf93e3522c6b1357cfec
- position-2-6.npz d7e5e9a9b5930fa06f3a6daee481434987355c7700b2024fb09c6a7bdef8884d
- position-2-9.npz 6ff5cdf422485008b6e1b860a3d2c59deb46785a0e863b74bcbb70c125495acf
- position-3-6.npz 8328a76839fa4512c8c85e2eae0cff800755cb0b3a9be1cbeabbb132b8e8d5f3
- position-3-9.npz 58a0a63ee7d86afadf5a51d1df255ec0e4c47608eb0ff6b5a2797239f9f31459

## Five actual positions with 190 new angular spans and a relocated interior pair

**Numerical evidence.** [The fifteen-level physical positions](https://github.com/Rogerhu12/math-research-public/blob/4f90a8a6490c54050439f22d968ce4e0aec74736/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/4f90a8a6490c54050439f22d968ce4e0aec74736/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49135274355, archive 16688502071 SHA-256 0728d188d7cc8a6c535dd1f6bb1d17d614b950e632883bef0136951fee1fa622. Inputs pivot-1.npz SHA-256 5942790f92722618220befc2fcbd3d9fac09b523be2e8bd3d369476e1827768a and the preceding local-0.npz SHA-256 575aa6be8931cfb682035eb5857137fe47b17019cb093c012eea5aa39bd184cc. The new field local-0.npz has SHA-256 bd2de8b85cafff438ff164147b1f5e67c9ee8c873b187cc772ce14052ad4b746.

Repeat selection on the union of radial partitions with seventeen offsets on each interval. At each radial cell use the paired angular tests on 10080 divisions of the quadrant, taking the most expensive mark in each eight-site angular block and further splitting the blocks under load. Include first and middle angular columns, two stratified random angles in each sector for each radial row, and focal sites. This gives 644833 pairs of sites, counting 1289666 with the two angles of each pair.

At the start the level-fourteen evaluations have a sampled bound of 1.1589851 ppm. The pair estimate already reaches 1.15896468 ppm at $v=.16041875$, $\theta=7809\pi/20160$ for poses 0 and 9. The discrepancy exceeds the headroom at the preceding selected tests. This motivates the simultaneous continuum verifier on the radial Bernstein coefficients.

Add a level of 202298 Cartesian variables, with 190 angular spans. The line fractions over the ten accepted changes are 1, 1, .038, .081, .038, .165, .038, .32, .59, .59. The final spectral bound with 60 center steps is .94660287 ppm, while the mean-center value is 1.49750606 ppm. The sampled pair estimate is .94603742 ppm, now involving 9 and the exchange of 0. The first sampled radius is 1.49301567, the axis gap .89645173, and the highest sampled principal rate times .298654 is .99605333. The angular and radial tests were chosen on the preceding field. The upper estimate on this set alone does not resolve the five surfaces on the continuum, and neither the static metric nor the intermediate poses are held fixed in this experiment.
