# Signed real-time positions on changing middle spheres and off-grid stress tests

## Simultaneous central geometry and velocity

**Numerical evidence.** [Parity-separated Cartesian fields and joint metric derivative solve](https://github.com/Rogerhu12/math-research-public/blob/7ffe197985f0968cb496c676a085260a3047ef9c/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/7ffe197985f0968cb496c676a085260a3047ef9c/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49142453407, archive 16688856509 SHA-256 9449393eaf112c47c8eeed722b59f7ee1da44c677a70c459ee3d15f4577e43d6. The seventeen-position source fields are pivot-3.npz SHA-256 3ad625aa350f0408b60da92c38245fff10f91a4bc0d835a37107c69ffc2c0f6a and local-0.npz SHA-256 d49334e13657a16d52481af53c673f65d2dce29f1f09031d466fa5e3111db0f6. Use only the central pose to initialize these new movements.

The central correction is invariant under axis exchange and meridian angle complementation. The velocity is anti-invariant, with unit velocity of the difference of the two intercepts. Use opposite parities also for the Cartesian polar columns. In every iteration form the joint differential of the symmetric cross product of the two first jets. Retain a quadratic lift of the residual from the product of the two increments, eliminate the velocity normalization by a rank-one correction and keep the curvature rows active near the old focal limit. The fitted tensor changes with the proposed new central pose. For each evaluated trial form its actual induced tensor once, and hold that tensor fixed while computing the higher position coefficients and testing the full interval in the signed time variable. Use the same pointwise absolute coefficient bounds as in [the previous velocity solve](./R940-time-derivatives-and-the-real-strain-cost-of-joining-large-closed-positions.md).

On 371592 test points, with focal products taken against .298699, the fifth-degree trials give

| angular spans | step | center moved | first spectral coefficient | largest first differential of velocity | central focal product | accepted time radius |
|---|---|---|---|---|---|---|
| 80 | 0 | 0.000000 | 0.001469900 | 3.34827 | 0.984331 | 0.000266329 |
| 80 | 2 | 0.001791 | 0.001128547 | 3.53057 | 1.185671 | 0.000000000 |
| 80 | 5 | 0.003612 | 0.000997506 | 4.30498 | 1.160040 | 0.000000000 |
| 80 | 9 | 0.009441 | 0.000893120 | 8.65283 | 1.181354 | 0.000000000 |
| 80 | 15 | 0.018891 | 0.000887145 | 24.60352 | 1.120749 | 0.000000000 |
| 80 | 20 | 0.024293 | 0.001996989 | 55.55106 | 1.088085 | 0.000000000 |
| 120 | 0 | 0.000000 | 0.001491661 | 2.25731 | 0.984331 | 0.000437777 |
| 120 | 2 | 0.001383 | 0.001031737 | 2.24212 | 1.548217 | 0.000000000 |
| 120 | 5 | 0.003724 | 0.000848525 | 3.06308 | 1.423193 | 0.000000000 |
| 120 | 9 | 0.007188 | 0.000750965 | 5.63992 | 1.332171 | 0.000000000 |
| 120 | 15 | 0.014192 | 0.000643393 | 13.62356 | 1.240734 | 0.000000000 |
| 120 | 20 | 0.018525 | 0.000532867 | 22.33226 | 1.173704 | 0.000000000 |

On 120 spans each changed center has the same worst focal witness at $v=.1319$, $\theta=\pi/4$. A nearly threefold improvement in the first coefficient comes with an increase of about a factor of ten in the maximum differential of the velocity, and even the central focal condition is lost. The next solve must include actual changed-center curvature at trial steps, with the velocity differential controlled in addition to its marked normalization. This experiment gives no accepted extension of the closed movie.

The position fields use step-{level}-{step}.npz. SHA-256 values for the respective evaluation files and the last position fields are

- velocity-0.json 1699fc920b8bd3f0e7d4f4ff24f677d7e1904f728840d1bc9b8567d88eeadf06
- step-0-20.npz 64c5a8b2bf494c7e987c5fb09848276f339a0679cc6859d773ea5d296ae306ea
- velocity-1.json 7182184af1b2ba3f9dcd1c650f9d0db81395ccfbd717c3b21b08a7d1d9704aa0
- step-1-20.npz 442d59660168803ec5a590aaaa767ddba007e29882a340dc26257f01ec4a65d6

## The signed equatorial price, three resonant inputs and an oblate input

**Numerical evidence.** [Signed elevation and polar alignment test](https://github.com/Rogerhu12/math-research-public/blob/ef8ce4c6a1873cf8f57130ccb31c177960cfc7e8/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/ef8ce4c6a1873cf8f57130ccb31c177960cfc7e8/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49142681888, archive 16688233602 SHA-256 6dec9f4a99bd1a7acb7906e6bcdf8ca3f59c40592c8c4b6465e6d7b29012a074. Use the same reflected quintic basis and free meridian-speed objective as in [the earlier four odd inputs](./R940-time-derivatives-and-the-real-strain-cost-of-joining-large-closed-positions.md) but this time select the waist itself and impose the actual height change, initially in the negative direction. The meshes use thirds and sixths of 42 meridian and 26 angular spans. In branch 2 the rotational reference is replaced by the explicit oblate spheroid with radii 1 and .69 before taking the position derivatives used in fitting. The q and the turning data in that branch's ORIGIN line are unused diagnostics of the overwritten seed.

On the 39564 checks of each saved surface use the [signed test](../results/R940-signed-height-across-the-alternating-waist-under-all-rigid-alignments.md) with the near-polar axis orbit at the last sampled radial row. The scan is restricted to $h\ge0$ and $h+2k\ge0$. Divide by twice the sampled maximum radius in all marked and barrier columns. The table includes the attaining blocks of the selected waist ratio and the scanned estimate in each branch, followed by the last relaxed fit.

| seed | block | waist | scanned | improper barrier | focal | peak ppm |
|---|---|---|---|---|---|---|
| 0 | 5 | 0.0540127 | 0.1075451 | 0.5735523 | 0.0963773 | 2268.6335497 |
| 0 | 9 | 0.0167931 | 0.0336278 | 0.5748317 | 0.0956179 | 130.5777301 |
| 1 | 5 | 0.0509829 | 0.0993445 | 0.5746549 | 0.0363720 | 2034.4673739 |
| 1 | 9 | 0.0002772 | 0.0005121 | 0.4978104 | 0.0962742 | 9.2709997 |
| 2 | 5 | 0.0535563 | 0.1103040 | 0.5723303 | 0.0976317 | 1998.8903626 |
| 2 | 9 | 0.0349619 | 0.0765212 | 0.5708134 | 0.1001214 | 32.3309308 |
| 3 | 5 | 0.0536128 | 0.1066389 | 0.5708706 | 0.0834152 | 2140.8965799 |
| 3 | 3 | 0.0485238 | 0.1073943 | 0.5725153 | 0.0799075 | 1441.6088514 |
| 3 | 9 | 0.0026225 | 0.0049854 | 0.5742230 | 0.0868259 | 35.7980650 |

No improving branch drives the waist height itself to the necessary range. The largest selected fraction is .054013, while the largest scan is .110304 on the oblate branch. Of the doubled tests with focal ratio at least .1, the highest scan is .0828542 at about 106.515 ppm. The challenge here is the physical metric and curvatures, with ample margin against improper alignments. The barrier, as well as all radii here, remains a sampling diagnostic. These inputs do not verify a material slide with the required proportions.

SHA-256 values for the listed positions

- position-0-5.npz f438d302e25e56f0719f6cf6eddba8299d65c7eb7f65ab9554b1860ecdbe6fce
- position-0-9.npz 8671d6c0ed768822287627f99c2e63a405a2498126225150135dc7f77db0d39d
- position-1-5.npz 8c9f957ff901d456c2cffa65f52a471914176f8766b635542ccccea22731e56f
- position-1-9.npz ffc333fe3393e6d9e27701fc7d3297c934aef5bd127370cc64c43c9c2403a5e6
- position-2-5.npz 5539eef239013fc03a74e352b109159e43af3f3ea727f523d3c02f646974dc5e
- position-2-9.npz 858bf8f1e83a1d8a07c4cbe048375c0eef48eb03a26457e58fb21c62fd66258b
- position-3-5.npz 888ceba8742cd17f9b5260ad52a95af95f06aca557e8257e1297f8b58174c83d
- position-3-3.npz 20a104511f65a1c7f6b106deb0befab3613e076e13d76a03acc266bca3737fce
- position-3-9.npz bfdf6463a071c96c5fcee3cf6248c9a38fab52334a75f9444ee287a7d9763f9e

## Changing the middle with curvature and velocity restrictions

**Numerical evidence.** [Constrained position and velocity solve](https://github.com/Rogerhu12/math-research-public/blob/6d9e158ea64490f6bcc6ed058686397393a1b6b8/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/6d9e158ea64490f6bcc6ed058686397393a1b6b8/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49143856904, archive 16689225942 SHA-256 f8845c06ac37cb90f97d2fbf211eb55a7d9d1c2925074e49ba136eefa29e4e79. The two-sided focal penalties at the indicated time widths use the linearized motion of the two principal rates. A separate test evaluates the actual changed **middle** at every accepted step. Reject any trial above .996 in the central focal column or above 3.96 in velocity differential with the training normalization. Polar and cylindrical tests are also applied. The correction grid uses 120 angular spans. Normalize the first-order signed intercept gap to one. Recompute the metric from each changed center for its own row. There are 371592 evaluation sites.

| step | first Gram | second Gram | differential | middle focal | deg 2 radius | deg 5 radius |
|---|---|---|---|---|---|---|
| 0 | 0.001580662 | 0.0623250 | 2.22117 | 0.984331 | 0.000507370 | 0.000507098 |
| 1 | 0.001310117 | 0.0630363 | 2.00861 | 0.990085 | 0.000754733 | 0.000760075 |
| 3 | 0.000917514 | 0.0738251 | 1.93410 | 0.989650 | 0.001072749 | 0.001088849 |
| 7 | 0.000707286 | 0.2352124 | 1.98988 | 0.987713 | 0.001391726 | 0.001404552 |
| 10 | 0.000597763 | 0.3655400 | 2.16627 | 0.986301 | 0.001174235 | 0.001455541 |
| 13 | 0.000581495 | 0.3832385 | 2.19980 | 0.995751 | 0.001111654 | 0.001105148 |
| 17 | 0.000581256 | 0.3837675 | 2.20059 | 0.995982 | 0.001097927 | 0.001055658 |

The two time columns are **absolute** radii using the sum of individual coefficient norms in the Gram polynomial and the cubic focal numerator polynomial. These diagnostics use the working absolute tube radius .298699. For example at step 17 the initial diameter in the fifth-order test is approximately 3.13543, so the tested radius itself is only .09527 of that diameter. Even the central sampled focal radius implied by the maximizing rate is below a tenth of that diameter. Reducing the first-order peak has moved its maximizing foot to $(.130361,.495832)$ and increased the second-order cost by a factor above six. The largest fifth-order time radius occurs at step 10, where the normalized radius is .00046423. This gives no improvement to the large path. The second and third coefficients must enter the same fit, and the working radius must reflect the actual starting diameter of the branch.

SHA-256 for velocity-0.json 52e1349e6177c7f1aa6d12ab473cf8a435c53bbf95b2e74ba03d47248a3f5b4f. Positions and higher coefficients are saved together.

- step-0-0.npz 64b955c926ea6c866d586cf1d35b3a2f621d8724e8b182a9e2bb87e3222691bd
- step-0-1.npz d79dc37d1842bf84c7bbabd659f647aaa5d03e5183637d105be69d46f7759349
- step-0-3.npz c1cb9ce3b16e35b2edd846477996ea4853e34beede82f3c8bb655d2f7cc7d1e9
- step-0-7.npz d55263e32b2ae3bbb01e35b2f2e02d6f5c7341e9c1ba906a432e239e1cfb8f10
- step-0-10.npz 71869d05f8d7f2af29cec7c92f1ebf072ff0124f6ca281da8113a6116c0cc370
- step-0-13.npz 511313a1dadc44cdacad69f5383c51eda203e7e5e417e5041e566582a11ef27c
- step-0-17.npz 36c5ec22f61c09a6507710e175148dff2b022a2af81c7905ffeacd397d78a517

## Real amplitudes from the fourteen-degree match

**Numerical evidence.** [Real-width ramp solve, moving-frame integration and time refit](https://github.com/Rogerhu12/math-research-public/blob/880ec38d8e0fbd6d80dacc4b063b598353b94e82/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/880ec38d8e0fbd6d80dacc4b063b598353b94e82/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49143991077, archive 16689625005 SHA-256 4b64dd4b0608ec611e9ba6e2278e61264e0f1af0b2b972561d6caa20f086ec62. Start from the block data of the [five-variable proof](../results/R940-five-simultaneous-amplitude-matches-on-a-smooth-sphere-with-a-067-tube.md). Replace the jumps by flat-ended seventh-degree ramps and approximately refit the seven compatibility rows at the finite transition widths in the parameters. The check uses 19 Chebyshev intervals per block or ramp and 96 equiangular sites for reconstruction. Coefficients of the positions through degree fourteen come from the frame equation with the skew logarithmic derivative written in the reference frame. Each truncation is tested with simple powers of the signed amplitude or with independent higher weights chosen by a least-squares projection of the actual metric. Both use degree 22 Chebyshev interpolation in time, including parity and the exact center. Evaluate the quadratic metric residual and the cubic focal numerator at 67 time arguments and sum the operator norms of their Chebyshev coefficients at each spatial site. The reported focal ratio divides one minus the Gram majorant squared in the form $(1-e)^2$ by the product of diameter and maximal numerator majorant.

| ramp input | order | refitted weights | amplitude | gap / D | Gram majorant ppm | focal ratio |
|---|---|---|---|---|---|---|
| 0.014 | 10 | no | 0.1316187 | 0.0151248 | 0.849482 | 0.1002923 |
| 0.014 | 12 | no | 0.1403312 | 0.0161078 | 0.355148 | 0.0989642 |
| 0.014 | 14 | no | 0.1544292 | 0.0176915 | 0.307688 | 0.0968625 |
| 0.014 | 10 | yes | 0.1457391 | 0.0167164 | 0.464868 | 0.0981511 |
| 0.014 | 12 | yes | 0.1683347 | 0.0192446 | 0.437842 | 0.0948447 |
| 0.014 | 14 | yes | 0.1904906 | 0.0216998 | 0.392527 | 0.0917366 |
| 0.025 | 10 | no | 0.1321862 | 0.0151959 | 0.847430 | 0.1015978 |
| 0.025 | 12 | no | 0.1409673 | 0.0161872 | 0.355162 | 0.1002408 |
| 0.025 | 14 | no | 0.1551153 | 0.0177774 | 0.307593 | 0.0981035 |
| 0.025 | 10 | yes | 0.1462497 | 0.0167820 | 0.462603 | 0.0994358 |
| 0.025 | 12 | yes | 0.1687220 | 0.0192982 | 0.394354 | 0.0961033 |
| 0.025 | 14 | yes | 0.1903703 | 0.0216995 | 0.381200 | 0.0930271 |

The gap used here is the computed difference of the two axial half-chords. The highest value in all four runs with the focal majorant ratio above .1 is .0161872 at the .025 input in degree twelve. With the modified weights in degree fourteen it reaches .021700 but misses the focal threshold. The interval selection first bisects on a coarse Gram test and takes at most six further reductions, so this is no optimum assertion. The estimates are floating and sampled in space. In particular the full list of unweighted pole coefficients still has a discrepancy about .000022 at input .025, and these calculations cannot serve as a closed-surface certificate.

SHA-256 for the four reported position-weight archives

- paths-0.npz 01d3c9d5aa7d93dd44893c5a3840023b43f83c4c37de11a0c63199617cd26143
- paths-3.npz 102409d13521ca4a018d116f17dacc74e15cf9eff81edb2a1cfbcf926037c955
- paths-6.npz 182814613a6033533a0f8d1574af41fd858201a8756c5c85ca1c81e268e51abc
- paths-8.npz cf28933d8d010495fd675090503d7814e56a694c3e47a703c496ea8edabac8eb

## Interpolating the five level-fifteen positions using the measured gap

Numerical test on an additional pair of positions, [reported program](https://github.com/Rogerhu12/math-research-public/blob/36e98ef1c0ff50f04ef0e04213477fbe66178493/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/36e98ef1c0ff50f04ef0e04213477fbe66178493/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49147786924, archive 16690517775 SHA-256 b349cd0a71d98d0132ad69555e3179c3b0718c51fd41899b77902424fead8801. Keep all five positions including the central one fixed. Use the original center's whitened coordinates, shift the metric by center_field with 42 rounds, and freeze it during both refits. At 629475 sites the resulting conservative estimate on the five original poses is 1.006473 ppm. This is one choice of comparison tensor. It need not coincide with the sharper simultaneous minimax choice.

Interpolate the Cartesian placements in the gap divided by its outer value, with nodes 0, ±.59536619945616 and ±1. At the two midpoints the sampled spectral norms of the relative tensor difference in the *original* whitening are .116214 and .108178. For each new placement independently, add Cartesian splines and regular pole coefficients. Fit by damped linearized least squares with a second-order metric correction, switching on simultaneous projection of the linearized metric and curvature constraints. The target gap enters as a penalty. Here are the sampled maxima after each patch, together with $R$ times the largest absolute principal curvature for $R=.298654$ and the recovered gap.

|angular|gap requested|gap reached|peak|focal|refill output SHA-256|
|---|---|---|---|---|---|
|64|0.26685853|0.25923772|0.001994061|1.425408|1242239dba68f50003cdadabe1cd90442f5bd1a0e9b91581b4ac0ae30a63952c|
|64|0.71508440|0.65298437|0.005136295|1.513794|ef8e7b8182905746a52a0deac03084f75d9ea1f59b6dd46a834b09d75f5552b1|
|112|0.26685853|0.26124982|0.001561520|1.298186|82ec2ac656e36d96b4b455ddd9e4470560a9ab2060d8173832397e2fc0fc6080|
|112|0.71508440|0.65475386|0.004233841|1.450300|2f4529e667dc3b0a3fb2e512060d0b4eb00eb85e63d2df20333b2fc34be92148|
|164|0.26685853|0.26154488|0.001524808|1.279211|935193fe1d58428a3b66ba0ac685bfb51298dec3b6d6b8d3df3467e61769db67|
|164|0.71508440|0.65483188|0.004182184|1.446959|40c415bcb7a9033270608a154f3add01bddb191b490741f0a1e7d9efd26d1ffc|

Even the first added pair misses both tests by large margins. This initial polynomial in the gap poorly tracks the surface in the interior. Use independent nearby physical positions as seeds, and transport changes of the base shape before refitting. No exclusion of intermediate placements or of any motion follows.

## Fitting the actual quadratic clock and the reference surface together

Numerical evidence, [solver](https://github.com/Rogerhu12/math-research-public/blob/459af8cd7ff89a2b59681f5b413343aac99d4441/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/459af8cd7ff89a2b59681f5b413343aac99d4441/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49148455313, archive 16691266692 SHA-256 dd75fb3fd8f10e506fd1e53c193d7fcdb767ee359259faad748a558d6ba62fba. Use .315 as the radius in all focal tests, also recomputing the diameter of each trial starting surface by twice the largest sampled distance from the origin, using inversion symmetry. Apply even and odd exchange projections to get $X+tV+t^2W$ with signed waist intercept gap $t$. The time scale in the solve is .00175. The four Gram coefficients enter the same normal equations, including variation of $X$. Impose linearized focal and meridian conditions at zero and both signs of the time scale with actual focal line search. This fit is followed by the older recursive linearized metric solve for the terms of degrees three to five. Each checkpoint uses its own center metric, then keeps that metric for its whole short symmetric time test.

For the 330408 spatial samples evaluate a majorant of the complete polynomial in time. At each site bound the whitened Gram change by summing the spectral norms coefficient by coefficient with weights $u^j$ for $|t|\le u$. Bound .315 times the normal numerator of the second form in the same way, using the unnormalized cross product of the whitened tangents. The correction factor for the cross-product norm and the inverse first form together is at most $(1-\text{Gram bound})^{-2}$. The table gives the material scale $u/D_{-u}$, not the full change in the difference of intercepts. Under any alignment the change of a single antipodal axis distance forces error at least $u$. Both degree tests fix the same gap.

|step|first peak|quadratic scale|fifth scale|quadratic Gram bound ppm|quadratic .315 / diameter|
|---|---|---|---|---|---|
|0|0.00146594|0.00000|0.00000|9.40704e-10|0.1004972|
|2|0.000917540|0.000346763|0.000346966|1.00000|0.1004891|
|5|0.000783747|0.000367975|0.000367949|0.906690|0.1004853|
|8|0.000667540|0.000332460|0.000332448|0.698407|0.1004844|
|12|0.000546758|0.000400338|0.000400246|0.695653|0.1004808|
|17|0.000407154|0.000532657|0.000528591|0.710757|0.1004388|
|22|0.000339895|0.000558516|0.000556428|0.622376|0.1002708|
|26|0.000333941|0.000567389|0.000566003|0.625559|0.1001439|

Step zero fails even the static focal condition. At step 26 the quadratic test has $u=.00178470615$ and the full first derivative of velocity has sampled norm 1.29092. The third metric coefficient drops from 10.4422 to 1.97974 after the higher extension but the focal check tightens slightly. No reach conclusion follows for unsampled locations or for distant pairs. We still need a much larger window at a single metric.

Output SHA-256, velocity-0.json 08e64084fe44330038e48ddf2cc07c1471647aad9edb633b0964000c2efd6aa4. Coefficients in each corresponding npz

- step-0-0 307d503bf546de711578efc3b4a5f0b005f3d5631a808ae94b75d58edfaae453
- step-0-2 90398eafe61de4122b2abdc2884915903096c88f49cf66e1b493eba7176ddb83
- step-0-5 841a9e5c8476e61291e906084468ec610157306d875e8d69c2d15cfab436f0c1
- step-0-8 c7e989a14a316d0949634916a620686f35b88ac27116d868f8131b4893b875f3
- step-0-12 dd7b1dcb7d23e947b445046a7a33d38977f07fff191d52f43689fdb38cf1a777
- step-0-17 c3b7b25b83a13cef26680a0d489d18fe94e8b35d56026b70f12913601265d4af
- step-0-22 01dc9d24c56618d7b6b0a46fce374e795a245f7edac3f1796b3c02de29b8c37b
- step-0-26 6285bdd865d19a3e5fabacc531c0fc5b8d535f762164411073e5f6bb771b0a94

## A new seventeen-pose fit with polar freedoms and a free comparison tensor

Numerical evidence from [solver](https://github.com/Rogerhu12/math-research-public/blob/0282a085dee3657b1ec83bafc097302e1a2b128f/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0282a085dee3657b1ec83bafc097302e1a2b128f/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49138081053, archive 16691427999 SHA-256 7162def789121762600e5b102a9aac53ab2e85cb41ac33a067527a3619262ebb, local-0.npz SHA-256 e62bad7f91cb809323e25d3b79f27ee6a0166ebb3a190a5e46663dd227139e24.

All nine independent physical positions including the central surface were changed, with eight further positions by exchange. This adds a 124-span angular correction and independent regular polar freedoms, retaining a quadratic regularization while releasing the earlier hard coefficient bounds. Compare the positions on 620256 sites of a quadrant of one hemisphere. In the whitening of the old middle pose take an exchange-equivariant shift of the comparison tensor by simultaneous spectral ball projection. Report the largest remaining spectral difference divided by one minus the maximal shift norm. The lower diagnostic uses the largest of the pairwise difference norms divided by two plus the norm of the sum of those errors before shifting. The step merit in COUPLED_END additionally uses a 36th power mean and a focal penalty, so its value is not the spectral bound.

|accepted changes|comparison iterations|lower ppm|upper ppm|largest focal multiplier|
|---|---|---|---|---|
|0|19|36.95714|36.96783|1.00016390|
|1|19|36.98309|36.99399|0.99711934|
|2|19|36.67348|36.68270|0.99722282|
|3|19|35.33540|35.33869|0.99728912|
|4|19|33.36825|33.45186|0.99793293|
|5|19|32.46044|32.54510|0.99768729|
|5|65|32.46044|32.53751|0.99768729|

The initial waist gap after this solve is the difference of intercept radii, .89649382513. The largest initial sampled radius is 1.49320791036. The gap divided by twice this radius is .30019 to five decimal places. The signed slopes and radial support checks have the required signs in this test. The last pairwise price occurs between actual stations 2 and 11 at $v=.1782649$, angle .6112171191. The last eight proposals were rejected. This is an indication to change the physical search space and to treat these two motions jointly in the critical belt. The stations cannot be claimed to pass one ppm on this evidence. No time interpolation or reach guarantee follows here.

## Testing whether the long movie stays strictly star-shaped about the origin

In [support search](https://github.com/Rogerhu12/math-research-public/blob/3d79c252deb6b9262847fe992082bc298862e54e/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/3d79c252deb6b9262847fe992082bc298862e54e/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49149258420, archive 16691606788 SHA-256 505672f81bd759b21c9411f46bff3aea7ae736d5fb7eb56cc9f4b246ed63ac5f, bound the normalized support at every time by the position and the two tangents. Use angular Taylor intervals, radial and temporal Bernstein hulls, splitting these last two down to combined depth eight and angular depth five. Try to verify $X\cdot N>.025$ in actual spatial units. For the seven groups of cubics this leaves 213 unresolved cells among 411600 tried, starting near angular block 199 of 240. For the 43 affine links it leaves 656 among 872814 tried, with failures near block 194. Each worker stops after a block with more than 30 cumulative failures. These are incomplete searches. No lower bound on the support of the full motion follows. The support test is additional to the already certified metric, diameter and reach tests. Check the affected meridians directly before continuing with a smaller threshold.

- support0.json SHA-256 fa35e622f1dc71d90eefd1b9339334900666009792f15b0bed47568b2c3717c1
- support1.json SHA-256 ce8fa5c393e1663d7fe9bd123c156b2c017f3f02b6cb04aaef162fc65279cfe0

## Carrying the two missing interior shapes from the seventeen-position branch

Numerical evidence, [solver](https://github.com/Rogerhu12/math-research-public/blob/80362cc612454e1248d13fcfebfd2c232da92a06/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/80362cc612454e1248d13fcfebfd2c232da92a06/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49149979987, archive 16690424978 SHA-256 994956eb41e68984cd85aa5fbfad380141dd64ce0b416b00578044b64d415ff6. Take the earlier actual seventeen poses with their polar coefficients and the independent five poses at level fifteen. For each of the two new stations 14 and 4 retain the old seventeen-branch position, then add the linearly interpolated difference of the new and old enclosing stations in Cartesian coordinates. These differences are taken at stations 9 and 18 for the first, 0 and 9 for the second. The new desired intercept gaps are .25863319064 and .67566098047. Refit each inserted surface to the frozen five-pose comparison tensor as in the gap interpolation test, with a stronger gap penalty and focal weight. On 674900 check sites the two initial spectral maxima in the whitening of the new middle are .05378184 and .04520519.

|angular|station|recovered gap|peak|focal|refill output SHA-256|
|---|---|---|---|---|---|
|64|14|0.25937776|0.001435159|1.397195|344711450d7815a924cb512ef4f048d05f92c879fffc8859019827b136a13322|
|64|4|0.64874219|0.002120414|1.379845|2e79884cf1e28b3d8a123297e29d43ef64f059e9644be27d14fab6b2ee688afd|
|112|14|0.25884800|0.0009989423|1.148938|31f3fe090c684ad2457e4b26cc273b4856281b8c58da4aac8b9b3a57113415a2|
|112|4|0.64865406|0.001682487|1.273786|8366deaded63416d251e1f389ba35b94e989224e49df3d5c3fed9a780f6626f0|
|164|14|0.25883299|0.0009731877|1.138370|85f068651f35b237369f1f013e29f78cd1c3c61aa3cbd6c6c80c1ac1893dcdca|
|164|4|0.64884640|0.001677515|1.271228|f9975d4d9a2b72f5a39ca37f791ad0065b3f82d924c4b3989835c16b0135674d|

The two errors on the final grid improve over the direct gap interpolation experiment, with the different gap targets indicated above. Both still exceed 970 ppm and fail the focal test. No continuation between the two branches follows. The two groups of anchors differ enough that merely interpolating the change of shape at the known stations is inadequate for this fit. Continue with all positions free to move.

## Seeking an intrinsic circle action directly from a wide fifteen-layer physical endpoint

**Numerical evidence, unsuccessful.** [Latitude fit](https://github.com/Rogerhu12/math-research-public/blob/269cfe2ab6c0b1163179099fb0a98cc0c6a2f00d/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/269cfe2ab6c0b1163179099fb0a98cc0c6a2f00d/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49151388114, archive 16691519506 SHA-256 c342c8707d34a8ab462f40d2956d56fc31a007eb5d45eadc711201d762fc319c. Take the first wide pose with fifteen position corrections. In its actual coordinates take a diagonal metric whose squared speeds are the angular averages of the two squared speeds on each latitude. This would make every angular translation a material isometry in the exact zero-residual case. It could then supply the large marked motion with a small additional changing part needed to move the image. This ansatz also requires checking a marking under rigid alignment.

Fit both squared speeds per sampled latitude alongside a full three-component regular Cartesian correction in each of three successive spaces. Penalize focal overshoot and loss of the axis gap normalized by twice the centered radius. The following are dimensionless, including the error column, on the sampled grids. The ratio measures the available axis asymmetry. No reach or actual motion is inferred.

| Angular order | Peak | Axis gap / twice radius | Focal product for 0.1 times twice radius | Output SHA-256 |
| --- | --- | --- | --- | --- |
| Start | 1.3587883 | .3002151 | .995427 | Input |
| 64 | 0.4029629 | 0.2925999 | 4.784392 | a2af5e8000e08b9cf16525a1b7558eb3ba052d80d5ceeb590238897d25e55115 |
| 112 | 0.5493467 | 0.2959336 | 2.756779 | c3f7fb48b9a87f9ecc61bb6881f4fa4978f73e1220b2924489026822fb9b83d4 |
| 125 | 0.5578254 | 0.2969953 | 2.000750 | f56fc7cea2eef46567dde96f787a53c51d4f9a65dd7f73258223b4b42d54566e |

Even the last correction has about twice the allowable focal product while the angular variation remains macroscopic. Angular averaging of these coordinates is a poor starting point. The small simultaneous residuals of the five positions exploit a genuinely angular target.

## Joint spatial fit of the two cubic fields at four long gaps of the seventeen-position movie

**Numerical evidence, unsuccessful.** [Cubic position fitter](https://github.com/Rogerhu12/math-research-public/blob/a4086abff830db2bd2e0883144394b4616a17faa/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a4086abff830db2bd2e0883144394b4616a17faa/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49151962899, archive 16692393456 SHA-256 fa291942cb609ef8e4728452685c1caf2b7795ea6b266ea61180812b66fb71d3. Use the 17-position fit including its polar fields. Recompute a common angular target at 135408 sites on the working grid. The endpoint family now costs 32.65078 ppm by the comparison below. Use $X=(1-t)A+tB+4t(1-t)(U+(2t-1)V)$. Both free fields are regular Cartesian fields in the same material coordinates. Fit them simultaneously with the same target at .104, .273, .5, .727 and .896, including a reweighted metric term, curvature guard and second-order correction.

In central orthonormal coordinates the trial target is $I+T$. Divide the maximum operator norm of the degree-six time Bernstein controls of $dX^T dX-I-T$ by $1-\max\|T\|$. Degree elevation to 12 and 24 successively sharpens this continuous-time bound at the sampled material points. These floating calculations have no rounding allowance. The other two columns sample the unadjusted operator norm at the 39 internal fortieths in ppm, and the focal product there for radius .298699.

| Gap | Degree 6 | 12 | 24 | Interior ppm | Focal | Field pair SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| 16 to 18 | 208.434 | 141.976 | 125.143 | 117.207 | 1.009623 | 48c4c4a131adc77cc74e67a92e59e7c4e65fc1aa1f0660eb0501991da661771a |
| 9 to 11 | 582.767 | 281.274 | 236.493 | 207.668 | 1.057719 | 36f4e5112e4c90eb5fd936131c50bec3c4ebbc7c1b3b42d86257deac51eb42f9 |
| 2 to 4 | 298.653 | 146.242 | 137.024 | 129.791 | 1.036250 | b6dc4235fd5eee9358243c8e884518ad6193f202f93667bd5c389f18ea167df0 |
| 0 to 2 | 792.374 | 331.838 | 277.275 | 243.600 | 1.058575 | 1ff81e11cc1eaabc8364d185efe033c3a523d953306844da86f6e3cb96c75c5a |

The fit misses the focal threshold in all four gaps. The long first interval has the largest Gram excursion. A design using additional movable intermediate positions and short arcs can redistribute both costs.

## Sixteenth physical correction with the full determinant test at every accepted step

**Numerical evidence.** [Physical fit and complete determinant prices](https://github.com/Rogerhu12/math-research-public/blob/eee2f36125fc431c914a2914126273580ac5dadb/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/eee2f36125fc431c914a2914126273580ac5dadb/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49147782803, archive 16693264218 SHA-256 e78a14a5646914ec71dbfbfd685e11c8b918650ad3c71596169b5345ff00be19. Use the fifteen-layer controls of the [all-material certificate](../results/R940-five-positions-on-the-whole-material-sphere-to-1-035-ppm.md). The additional regular three-coordinate cubic grid uses 192 angular intervals, the specified 117 additional radial knots and an independent exchange-symmetric change of the middle. Output local-0.npz SHA-256 cf80568159958aa2f18aeebb2bb4ac0f736d21a25fe82d5809617f6c932f3858.

For each point reprice the five actual tensors in the same frame. The test first maximizes the absolute pencil eigenvalues for pairs $(G_i-G_j,G_i+G_j)$. It also compares
$$
 (1-\eta^2)\sqrt{-\det(G_i-G_j)}\sqrt{-\det(G_k-G_l)}
 \quad\text{with}\quad h_{ik}h_{jl}+h_{il}h_{jk},
 \quad h_{ik}=\sqrt{\det(\eta(G_i+G_k)-(G_i-G_k))},
$$
for the unordered indefinite pairs in the code and bisects above the pair maximum if the former exceeds the latter. The code scales prices by a million. This is a floating diagnostic. The step merit, including physical penalties, ended at .913213 in ppm units and is not an upper bound.

At 1421390 fit sites, ten updates take the largest determinant price from 1.01661543 to .91584038 ppm. The last worst site has $v=.00221954$, angle .08648730 and indices $(1,4,1,3)$ in the order $0,9,18,36,27$. At this site the pairwise price alone was .91069817. Even at $v=.20495712$, angle .50349632, a pairwise price .77354667 becomes .89965219. The independent comparison by 60 iterations of spectral projections gives a sampled upper estimate .93256104 ppm. The fitted gap .896451732697 divided by twice the sampled initial radius 1.493014336832 gives .30021538 to within .000001.

Repeat the angular sweep over the 10080 subdivisions of one quadrant, with both ends and the exchange axis included in the batches, at 19 radial offsets per span. Counts include repeated axes. Each sweep evaluated 66088897 prices. Before the change there were 256 above one ppm, peaking at $v=.15725195$, $\theta=2256\pi/20160$, between 27 and 9. Afterwards none exceeded one. The largest was .96198468 ppm between 0 and 36 at $v=.20916,\theta=.6047877524$. 29380427 evaluations exceeded the pairwise diagnostic by more than .00001 ppm. The maximum reported focal product for .298654 was .99709979. Full interval verification, the other time positions and a frozen target sequence are still needed.

## Joint cubic position and velocity solve with the real gap clock

**Numerical evidence, unsuccessful.** [Cubic joint fitter](https://github.com/Rogerhu12/math-research-public/blob/09223f8895ab976e2c3e57357b9fda440b33133e/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/09223f8895ab976e2c3e57357b9fda440b33133e/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49150542317, archive 16693757791 SHA-256 d021131d0961fb30a0a092ff8618aead70c045eed1167944caee1bda19f38c4a. Output velocity-0.json SHA-256 1115bb0977f47b23a06f828160dd45fdcdaba1a36614d47728fb3febb7bfaeb7. Fit $X+tV+t^2 W+t^3 U$ with the even, odd, even, odd exchange rules. Lock the velocity of the first intercept minus the second to one, and the cubic coefficient of this difference to zero. Use all six nonconstant Gram coefficients in the moving central frame, with internal rescaling $\sigma=.00335$. Each linear solve uses 74558 columns. The final step-0-33.npz SHA-256 is 35e0b50daf4cb33f8a4d98bd324c2f905402b83a1f756cb804a2e7da715ee8b6.

The continuous-time comparison at 330408 sampled spatial sites bounds each polynomial by the sum of its coefficient norms times the appropriate power of the trial half-time $h$. For the focal condition use the unnormalized normal in the form numerator, and require the resulting scaled norm below $(1-\epsilon)^2$ for Gram price $\epsilon$, with test radius .315. The following are the cubic rows. Diameter values here are sampled twice-centered radii at the negative endpoint.

| Step | First Gram term | Second | Third | $h$ | Diameter | $h/D$ |
|---|---|---|---|---|---|---|
| 0 | .000333941 | .036755 | 1.97974 | .001781157 | 3.145473 | .00056626 |
| 3 | .000331864 | .021542 | 3.89043 | 0 | 3.147186 | 0 |
| 7 through 33 | .000298275 | .015616 | 3.21403 | .001260036 | 3.154761 | .00039941 |

Step 3 fails even at the middle. The last Gram comparison is .380013 ppm at the listed half-time. The final twice-radius already exceeds 3.15, so this fixed focal test does not even cover one tenth of the final diameter estimate. The total change of the intercept difference is $2h$, while the exchanged opposite pair gives only $h$ as a marked lower estimate. The first coefficient improved but the admissible time decreased, and the final 26 proposals gave no further improvement. A diameter-scaled curvature constraint throughout the trial interval is needed for this approach.

## A single frozen middle on all seventeen positions and a comparison of the two peak directions

**Numerical evidence.** [Frozen-middle fit with spatial directions](https://github.com/Rogerhu12/math-research-public/blob/fb7edb20161808b2477b659a301f1940a0700c9f/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/fb7edb20161808b2477b659a301f1940a0700c9f/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49154784896, archive 16694501977 SHA-256 079c9a9fe74680353826a0fc80c51199db346945b1700b49d2196d79f6cf371d. Use the tenth physical middle with its actual polar correction from the earlier free comparison fit. Fix its induced tensor, all baseline coefficients and clocks. Refit only the eight independent noncentral positions, and copy by symmetry. The evaluation grid has 213 radial spans, five offsets in each, and 373 angular samples in a quadrant. No change of comparison tensor is made anywhere in this experiment.

The sampled operator norm maxima in ppm for the individual labels are as follows. The last column is the final maximum sampled absolute principal curvature times .298699.

| label | before | 64 | 112 | 136 | focal |
| --- | --- | --- | --- | --- | --- |
| 2 | 62.68997 | 58.73996 | 55.56168 | 53.33031 | 0.998964 |
| 11 | 60.84617 | 49.23823 | 42.23805 | 38.25345 | 0.997181 |
| 0 | 63.21682 | 53.79683 | 47.63963 | 44.50874 | 0.998230 |
| 9 | 63.60230 | 54.87890 | 48.09945 | 47.37795 | 0.997007 |
| 16 | 58.95745 | 36.64558 | 28.44851 | 23.28141 | 0.997784 |
| 4 | 62.77041 | 49.49187 | 42.29391 | 38.06801 | 0.997952 |
| 6 | 61.23723 | 41.93488 | 34.49032 | 30.64327 | 0.998354 |
| 14 | 61.80440 | 44.25863 | 38.74351 | 37.64125 | 0.997601 |

The sampled maximum over the whole set changes from 63.60231 to 53.33032 ppm with 58.73997 and 55.56168 as the two intermediate upper roundings. The worst station changed from 9 to 2. The final station 2 maximum occurs at $v=.236902,\theta=1.1443166789$. The sampled first marked gap .89649345082 divided by twice its sampled radius gives .30019240. The final fixed-label-2.npz files include the lower levels. In table order their SHA-256 values are

- 2 — 978b7a544ff9bbffdd94258d69f8376c341b2c4adcce5ca77dd4056b59058e18
- 11 — ad3afa99428d6c22c5a75473c619f127405bde99b27f5401079dfeefc0712aa8
- 0 — ba1d133e31c3e74829053ee2f1930182b84000ce8dfe0d747f88caeab916f32c
- 9 — dbd973853ad4732d87872e6db9233a5ab602ec6da0d2607201392ffb14f4d29b
- 16 — 88fe275057f1c1a01caede9d18e18955d066ff1c4ac046bcad6ea4017be72649
- 4 — c36ef2def5b7da847e088cebf5673ab14633316d55fa7d63ba1053474fc134c9
- 6 — 7c9e33ccf1c7e03f13cd44fd8cad4343c12372f084c53d7d088590d537eed7c7
- 14 — 692053b4cc38e55d27954d6ef6a32997357fd169b95c4bba7b890580b02418cd

At each position separately select the signed eigenvectors reaching 94 percent of its own peak. Map each vector forward and normalize it in space. At the last resolution, station 2 gives 1216 upper and 999 lower slots, whose minimum opposite distance is .00221092. At station 9 all four selected slots are upper. At station 0 the two lists of lengths 4679 and 4262 do intersect in base points, but the largest absolute cosine found among opposite directions up to .001 apart is .018555 rounded up. These comparisons search only up to 64 nearest neighbors per query and use the sampled quadrant. At an 80 percent cutoff station 2 already has both signs at common points and a maximum observed opposite cosine above .999999 at distance up to .01. These finite scales do not establish any limiting collision, nor equicontinuity, nor a reach bound. The whole sequence remains far above the required tolerance and is still discrete in time.

## Four real arcs after adding three independently resolved inside positions to each gap

**Numerical evidence, unsuccessful.** [Free midpoints and four cubic bridges per gap](https://github.com/Rogerhu12/math-research-public/blob/0b8bb7204b5de41dee59651c024597c9d4fc6d06/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0b8bb7204b5de41dee59651c024597c9d4fc6d06/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49156053521, archive 16695835213 SHA-256 19e1d76197df4d0ce1c6902d36017bd3ee2829fe5354aa593b03476719903817. Use the same seventeen base positions and the pointwise 86-step middle comparison, sampled price 32.650772 ppm on 135408 sites. In each of the four gaps, use the preceding fitted cubic as a seed at one, two and three quarters. Add separate position corrections there. Keeping those positions and the endpoints fixed, fit two physical fields for each of the four subarcs. Initialize them by exact cubic restriction before allowing separate updates.

| labels | largest new vertex residual | highest vertex focal product | highest interior residual | highest interior focal product | continuous price at degrees 6, 12, 24 |
| --- | ---: | ---: | ---: | ---: | --- |
| 16 to 18 | 61.921 | 0.9962522 | 72.773 | 1.0119300 | 175.952, 76.854, 74.793 |
| 9 to 11 | 132.317 | 1.0078573 | 167.783 | 1.0153442 | 319.271, 179.578, 173.050 |
| 2 to 4 | 83.585 | 1.0028710 | 117.676 | 1.0044154 | 383.067, 139.913, 125.750 |
| 0 to 2 | 196.339 | 1.0216516 | 350.591 | 1.0311007 | 616.168, 374.908, 362.480 |

Residuals and prices are in ppm. The vertex and interior residuals use the original whitened operator norm of the difference from the chosen comparison. The interior columns sample 39 interior times per subarc. The focal product uses .298699. The last column includes endpoints and takes maxima of the time Bernstein control norms, with the comparison denominator bounded below by one minus the maximum comparison correction norm. This covers time only on the spatial grid and up to arithmetic errors. Even on the middle gap where all three added positions pass the sampled focal test the second and fourth subarcs lose it. On the outermost gap all three new positions already fail. The low error on the seventeen bases does not transfer to this refinement. New fits need to constrain curvature at the added positions and strictly inside the intervening arcs simultaneously.

The SHA-256 values of short-left-right.npz in row order are

- 8a905733dbb08cfcaa6986ff1f31e958b039be106ca1c3fc7b24157d9f44cb14
- 3ba98262f4b673445a03fa38f07dc82ede6f80c09258d789f82a19e058842acd
- 9cb530cabb0a2cc44996df39f72be19dbad9d2166711432e605befbf665bff5c
- 0f54ae698c816e294b949b4a2a0c1b8f5715b505cf7055b25e7e29cd7e0cb25a

## Near-optimal pointwise repricing of seventeen actual positions after an eleventh layer

**Numerical evidence.** [Position changes and planar minimization of the largest absolute eigenvalue](https://github.com/Rogerhu12/math-research-public/blob/0a1eda9640cc301947b64e3f9478e17088692c6d/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0a1eda9640cc301947b64e3f9478e17088692c6d/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49151180273, archive 16696258737 SHA-256 1e07c78c1be9a10a0f7d00e052e5b0e6f838b5741bbb28c65a6ca83126a01044. The output local-0.npz SHA-256 is 867aaab930eb1d16f7dedd99d989dd7b47db63d734dc30879c584fbda554d16c. On a grid of 550228 sites in a quadrant, including both axes, refit the nine independent positions with 136 angular intervals and 116 additional radial knots over the base grid. Retain the polar freedoms. Use the reflected counterparts of all eight noncentral ones in the pointwise fit. All positions, including the central one, can move.

In the whitening of the input central position, represent each tensor difference from the identity by its half trace $a_i$ and the pair $b_i$ consisting of its half diagonal difference and its off-diagonal entry. At a trial traceless center $x$ the optimal choice of trace costs
$$
        (\max_i(a_i+|b_i-x|)+\max_i(-a_i+|b_i-x|))/2.
$$
Update the trial center by ellipsoid cuts using the two attaining displacement directions, with at most 66 steps. Test the resulting comparison against every tensor, dividing the maximum difference norm by one minus the largest norm of the comparison correction. A lower test for any comparison at a site with two differences $E_i,E_j$ is $\|E_i-E_j\|/(2+\|E_i+E_j\|)$ by applying both signs to the pair. The table gives these two estimates in ppm. It uses the actual bound in CENTER_EVAL. The quantity called peak in COUPLED_END is an objective combining the supremum, a 48th power mean and focal penalties.

| accepted updates | pair test | common comparison |
| ---: | ---: | ---: |
| 0 | 33.030929 | 33.032733 |
| 1 | 32.160415 | 32.162254 |
| 2 | 30.698754 | 30.700724 |
| 4 | 29.558412 | 29.560718 |
| 6 | 28.268635 | 28.271135 |
| 8 | 27.850341 | 27.852806 |
| 10 | 27.585836 | 27.588286 |
| 12 | 27.372874 | 27.375673 |

The final pair attaining the lower test has labels 9 and 2 at $v=.2044663,\theta=.96796878910$. Recomputing with up to 140 cuts gives the same final upper estimate, while the mean tensor costs 49.25543 ppm. The initial label's sampled intercept difference 0.89649397721 divided by twice its sampled maximum radius 1.49320439456 gives 0.30019131. The largest sampled focal product with .298699 was .997786 rounded up. This refinement changes real positions and the comparison tensor. Neither convergence at a frozen metric nor an intervening motion follows from the seventeen tests.

## Simultaneous physical changes at 199 stations of the fixed-middle path

**Numerical evidence, missed focal bound.** [199-node whole movie correction](https://github.com/Rogerhu12/math-research-public/blob/d0798eb20750f13994550d1f598a44497a6921a8/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/d0798eb20750f13994550d1f598a44497a6921a8/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49162612348, archive 16697031677 SHA-256 f2904e52625900ffd844e798e74f202f5ec3372a7ecb0d2fb13d941f7865a338. The initial launch 49162414606 stopped on the first report because the RMS entry is scalar. The working script reads it separately.

Reconstruct the [actual 142-piece family](../results/R940-the-entire-142-piece-movie-at-128-ppm-with-the-original-middle-metric.md) with both compact position repairs and all original clocks. The old comparison is the induced metric of the unmodified central configuration. Use the first half only, extending the second by exchange. Add a spatial field at each old affine endpoint and midpoint, and at local times $0,5/32,1/2,27/32,1$ on each cubic. Count shared endpoints once, giving $43\cdot2+28\cdot4+1=199$ positions. Hold position 198 unchanged. At each other position solve with 9959 spatial variables including the polar corrections, then interpolate the displacement in local time by the unique quadratic or quartic. At the initial station the solver also charges loss of intercept gap or excess radius.

Test on 78744 sites of the material quadrant. Every time polynomial on both halves of each single piece is priced by its Bernstein control norms, of degree four or eight for the tensor residual. This last step uses an ordinary floating inverse, and all numbers are numerical diagnostics. The focal column checks the time interpolation nodes of the Bernstein conversion at radius .298773. Each row concerns all pieces of that type on the first half, plus their copies by symmetry.

| update | original pieces | max time-site ppm | time-control ppm | focal |
| --- | --- | ---: | ---: | ---: |
| 1 | affine | 95.45107 | 95.45107 | 1.00071026 |
| 1 | cubic | 76.42212 | 79.06961 | 1.00661380 |
| 2 | affine | 103.65125 | 103.65125 | 1.01092355 |
| 2 | cubic | 74.60860 | 76.51968 | 1.00271503 |

Before the first change the maximum sampled at the movable stations was 97.20690 ppm and the maximum focal product there .99840066. After the first change all these station products were below .999917 but intermediate times already lose the bound. At the second change the vertex merit trading height and focal headroom against strain let the error rise on the first links. These two defects suggest using positive piecewise linear interpolation of the correction with a denser clock and a separate hard restriction on the metric peak. Output SHA-256 for layer-0.npy and layer-1.npy respectively

- 71c3ace2b6ef4fe63932d1c60509381b02b709c6657736dc6f58ae17aa1c511f
- 746f24ea7e99722bcd3a8b2bc612e7d81aa833359a6883cd1b6361f8bd1651c5

## Two further refinements and the rotation of the loaded derivative

Numerical evidence from [the fixed comparison and polar transport experiment](https://github.com/Rogerhu12/math-research-public/blob/4b49cd2d6c815cfd3445f9779256df3a956167d9/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/4b49cd2d6c815cfd3445f9779256df3a956167d9/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49158330944, archive 16696927423 SHA-256 fd4dc826d21bc1b9605f288508185bf3c3ab25a2d241836835b4763666d70172. Keep the preceding eight independent noncentral positions, their symmetry copies and the same physical middle metric. Rebuild the three local resolutions from fixed-*-2.npz before adding the 158- and 192-piece angular fields. The check now uses 277 radial spans, five offsets and 481 longitudes per quadrant. Re-evaluating the 136-piece output on this new grid gives 57.60418 ppm and focal product 1.006852 (upper roundings). Thus refinement of the checks matters even at the previous last step.

| label | previous on finer grid, ppm | 158 | 192 | final focal product |
|---|---|---|---|---|
| 2 | 57.60417 | 52.63363 | 50.24414 | 1.0014638 |
| 11 | 38.62591 | 36.74419 | 35.20933 | 0.9988558 |
| 0 | 47.09194 | 44.89649 | 43.97061 | 0.9989901 |
| 9 | 47.39487 | 45.40140 | 43.26431 | 0.9999950 |
| 16 | 25.41880 | 25.28556 | 21.85110 | 0.9979296 |
| 4 | 39.15803 | 35.14690 | 34.27751 | 1.0021688 |
| 6 | 31.85761 | 29.94639 | 26.71368 | 0.9998761 |
| 14 | 38.43081 | 32.72746 | 30.97067 | 0.9987943 |

Focal product is .298699 times maximum absolute principal curvature on this grid. The peak on the final grid is at label 2 and $(v,\theta)=(.2347784,1.1224648752)$ approximately. Labels 2 and 4 still violate this guard on the samples. The global maximum focal product fell to 1.003905 and then 1.002169, rounded up. The new gap at label 0 is .89649334377 for sampled diameter 2.98639631576.

In the common orthonormal material frame write $A$ for the finer and $B$ for the preceding differential, $Q$ for the polar isometry of $B$. At the 83 upper slots of label 2 at 97.5 percent of its last peak take the maximizing material unit vector $v$. The maximum of $|Av|-\langle Av,Qv\rangle$ was below $1.066\cdot10^{-7}$. Replacing $Qv$ by its transport under the shortest rotation of the old oriented normal into the new reduced this maximum below $2.713\cdot10^{-9}$. Yet $\langle Av-Bv,Qv\rangle$ was negative on all 83 slots, with minimum about $-1.106\cdot10^{-6}$. The previous map itself therefore supplies no uniform positive directional reserve there. This gives neither a limiting frame nor a continuous-time estimate.

SHA-256 of the polar-label-1.npz outputs containing both extra fields, in table order

- 2 — 0e5f4c3426f7c61561c102ed45712fee12415e831c2b549e562746699a33fd00
- 11 — 68d6b334c7f9729ad0db7666527a4b47b1109c99f109618f90a6ec20c0d49ff3
- 0 — fd90eef18d4583082312be139eea3ecba40909b20a90dd33440275a3f86e8d04
- 9 — f57f510d35087d1e6d03318d32efe2e95b6983ba796c16cce63970eff17a8186
- 16 — 60281ad89838a4eb07c219982f7d2f2b8ddaab818b77f6692ea5b6670427c8c0
- 4 — 844dc534ef43b5c3ec42acb27bed2afd10fcf1bd6aa86248a3d8cb00fdc8f137
- 6 — 2fc880f8244f9a93271458c8c5771fda4cca73a41baa4f9edb56e851bcd9f704
- 14 — 59c7c91efbc312f16ce3d9220ba6c70b3788c225503e997710d3ebc92ec8d9a7

## Positive interpolation of the changes on 310 actual half-movie subintervals

Numerical evidence, [positive interpolation and nodal hard guards](https://github.com/Rogerhu12/math-research-public/blob/e53afcb514f40b0d1615c30d482bfd111b048e91/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/e53afcb514f40b0d1615c30d482bfd111b048e91/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49163662059, archive 16699867212 SHA-256 331411c0e623fa51721adbfa0868d01304189ef975e00a1d3cbe68f2774473ac. Use the same original middle and repaired whole family as for 199 stations. Keep the old physical time curves exactly, add only corrections interpolated with the two nonnegative linear weights between consecutive new stations, and extend by the old exchange. Use two equal parts on each of 43 old affine pieces and eight on each of the 28 cubics. This makes 310 moving stations plus the unchanged middle. At each moving station use a new 14903-variable spline and regular polar field. On each pass reject changes increasing the sampled metric peak at that station or exceeding the separate allowance for focal product, cylinder inequality, height, initial supporting ball or marked gap.

The common quadrant test has 147492 sites. All 310 movable stations accepted a change at each pass. Time controls use the tensor polynomial of degree two or six on each subinterval, via floating point Bernstein conversion. The focal product at radius .298773 is sampled at the times of the conversion. The original largest moving-station sample was 98.52681 ppm.

| pass | new station ppm | max sampled within pieces ppm | time-control ppm | largest focal sample |
| --- | ---: | ---: | ---: | ---: |
| 1 | 94.99194 | 94.99194 | 94.99194 | 0.99851971 |
| 2 | 93.75764 | 93.75764 | 99.38730 | 0.99916851 |
| 3 | 93.27173 | 99.71483 | 119.00750 | 0.99910096 |
| 4 | 92.56559 | 106.46770 | 133.59592 | 0.99905219 |

At pass one the largest time control moved to the boundary of pieces 36 and 37 (zero based). The initial radius test was 1.493194721 rounded up, and the waist gap exceeded .6 times the radius by .000565892. At pass four the gain at the stations continued, but piece 0 had an interior **sample** above 106.467 ppm and a control above 133.595 ppm. Piece 7 also had a control above 108.83 ppm. This is consistent with a negative metric defect on an affine chord between two corrected stations. Even positive interpolation cannot be charged solely at its vertices. The cylinder and height diagnostics remained strictly favorable at all the times and sites tested in these four passes. No unsampled geometry or metric assertion follows. Next split the subintervals at genuine interior positions and charge the resulting time controls.

Output SHA-256 in order, layer-0.npy through layer-3.npy

- e9d42f4c7e05e75e15b9b99a64673cc2af7be50321e0fb5ceb9a5a269ba4bb84
- cc2f64293b0a119ec3d10d181784df2bcf9da08522f90a20510dd45b76f5c5ae
- cfd783f465f63a7dc9095fefa6aa5c753d69298c64b380a2fa3c1b6a2bd24fd6
- 1a3da0d36a5a1c5252c891208051d6e95b2c7601aa538ce3e01bf52759bb9aa8

## Fixed middle of the seventeen stills, three added levels on the two limiting labels

Numerical evidence from [the fixed-target constrained correction](https://github.com/Rogerhu12/math-research-public/blob/995b16443db928ea83db5e07186b28375d00f256/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/995b16443db928ea83db5e07186b28375d00f256/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49164444988, archive 16700491202 SHA-256 6e4ecc1da72f797bd6a7506321c05daeaf165b5e72543547dc9254447291897b. The parent uses the same nine independent fields and the same archived annular corrections followed by two polar-enabled levels as in the preceding fixed-target test. Do not transfer the comparison of the eleven-layer free-center solve to this experiment. Here the central embedding and its metric are unchanged. The common quadrant grid for **all** rows consists of 325 radial intervals sampled at five fractions and 667 angles, 1083875 sites. On this grid changed sample locations raise the entering maxima, particularly the curvature for label 2. Peak denotes maximum absolute eigenvalue in ppm. Focal uses .298699 times absolute principal curvature.

| angular intervals in added field | label 2 peak | label 2 focal | label 4 peak | label 4 focal |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 50.83178 | 1.00965525 | 38.28069 | 1.00034422 |
| 208 | 48.53386 | 1.00704216 | 32.63580 | 0.99905820 |
| 238 | 47.63648 | 1.00599170 | 31.66445 | 0.99873741 |
| 258 | 46.29397 | 1.00465271 | 31.06402 | 0.99855163 |

Use the existing normal-equation proposal with both quadratic and linear step trials. The line test now rejects a metric peak increase or focal excess above the larger of .99918 and the incoming product, and also demands the height and cylinder margins. Label 4 recovers sampled headroom; 2 still exceeds the curvature guard. The latter has its final metric peak near $(.2347784,1.12267125)$, with 3514 and 3088 slots of the two respective signs above .94 of the peak. The metric and curvature maxima can occur at different sites. These numbers do not cover the other positions or times or the unsampled cells. Output hashes for the cumulative three new fields, tight-label-2.npz

- 2 — 15cd1c46c35771e0cc77514383f0d2a72f1099dba5494d94216db6963d707bec
- 4 — 7940333996c510fa78630beac59333c44cfab8d8cc8fa2ac6d054f9c0a3a1e63

## The first affine piece reacts badly to independent refinement

Numerical evidence from [the insertion solver](https://github.com/Rogerhu12/math-research-public/blob/e79d47413bd688b8d8e6a133fac441944c755eaf/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/e79d47413bd688b8d8e6a133fac441944c755eaf/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49170664001, archive 16700896147 SHA-256 231aad491a90ef9024f7a9e6bd3943c84aed2d813bf45d996368ad5ae39a7db0. Read the fourth-pass coefficients above, keep their basis, physical middle and time range, change the 147492 point quadrant to 261936 sites with eight offsets and angular parameter 320. Already **before** touching station zero the sampled peak there changes from 92.56559 to 101.60147 ppm. At the old stations actually sent through the first solver stage the largest focal product now seen at radius .298773 is 1.00658125. This diagnoses spatial undersampling in the previous trial.

Work on the 87 stations touching the 43 affine pieces, allowing five further solves per station. Insert actual corrected midpoint configurations to depth three on each half if the quadratic time controls exceed 85 ppm or focal samples reach .99952. The solver allows focal values already excessive to stay as high as their old values. There are 80 inserted stations, giving 390 pieces on each half-movie. The new station zero itself reaches 96.93052 ppm. The whole computation outside original piece zero has largest sampled-space time control 83.64380 ppm rounded up (piece 39), yet 11 original pieces have focal samples above one, up to 1.00367975. On piece zero the first newly formed half-chord costs 555.885 ppm in controls. Solving and inserting 10 stations in that piece still leaves a 249.105 ppm interior sample and 412.078 ppm control. Thus moving station one far from the amplitude-constrained station zero is expensive even with repeated midpoint solves. The first segment needs a coupled move, or else a different branch of shapes at the initial amplitude. The trial is discarded. Both saved coefficient arrays renewed-42.npz and renewed-70.npz have SHA-256 011898f26b16129ec9c54f96712d4bd834b6f70873dd5dc7135b7e2004693cb8.

## A small allowance on the metric while releasing the second station's focal peak

Numerical evidence, [the curvature-first search](https://github.com/Rogerhu12/math-research-public/blob/1e47e7e203491be6f15b6a5baca60ca2ac19e81f/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/1e47e7e203491be6f15b6a5baca60ca2ac19e81f/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49171876269, archive 16700653878 SHA-256 01094de268e9a79add965f1f892b1d88b85a9a3f98db48673340fd4133164c05. Start at the preceding label 2 with the middle metric unchanged. The new quadrant has 1217125 sites at 749 angles. Permit up to a 2.1 percent relative increase in the metric peak on a single step while the .298699 focal product exceeds .99924. Still require no increase in a focal product over .99918. Add two actual position fields with 218 and 281 angular intervals and seven proposed updates per field.

| state | metric ppm | maximum sampled focal product |
| --- | ---: | ---: |
| incoming on this grid | 46.30761 | 1.00245046 |
| after two updates | 46.96341 | .99943037 |
| first field | 46.57190 | .99910829 |
| both fields | 46.45815 | .99909131 |

The final focal site is $(.0153,.08819979)$, far from the metric maximum $(.2341456,1.11929738)$. Thus a small temporary relaxation is useful at the sampled level. Changing just the grid already moved the incoming product from 1.00465 to 1.00245, more than the entire final slack. Dense independent testing of the actual field is necessary. Neither the tube nor any time interval is certified here.

Output SHA-256 for focal-2-0.npz and focal-2-1.npz respectively

- 6adee067e740670ad1252af4bc57efa2de8fbacd4ceddefb6a19a05c5431b421
- 8856ccbf9126f0b3f713199e48f4d9f9ddefc72f41a972e59e32212e7f782243

## Pairwise area decreases while a denser independent focal test still fails

Numerical evidence, [the physical quadrature and peak sweep](https://github.com/Rogerhu12/math-research-public/blob/779977f70f1b0c202b11a09a29722c2699e982fc/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/779977f70f1b0c202b11a09a29722c2699e982fc/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49174897034, archive 16700854726 SHA-256 0af9e43a0bb940cad914dce92ce6c0ef5c7b6953b5b42053f7f983a0526fb6ac. Output area.json SHA-256 72d685e1ee134665a9375f4070658bc394bc4ccd7659d82a433530937185e664. Reconstruct the three preceding iterates of position 2 and the unchanged central embedding. Use 3376 angular intervals on the quadrant and a composite trapezoid in angle. Use Gauss rules of 5 and 11 nodes on each of the 325 radial spans, with the left endpoints additionally tested at zero weight. The volume element in code is the actual area element of the middle, restoring the two derivative normalizations and multiplying by eight for the symmetry copies. Compare the other position to that one, not to a refitted average. The SAMPLE field off prints the final polar indexing offset 26, as the local name was reused after construction of the grid. The actual quadrature node enters Sheet before this reuse. Use the reported physical coordinates of peak sites. Elapsed time there is per single radial fraction.

Use $s\ge q$ for singular values, $J=sq$, $m=\max(1,s,J)$. Integrate $L=\int(2m-1-J)$ and $I=\int((s-1)_++(1-J)_+)$ as in the [short area estimate](../results/R940-area-alone-under-pairwise-shortness-and-the-frozen-input-limit.md). The 11-node estimate of the middle area is 23.06091200.

| added fields | peak ppm | .298699 focal | $10^6 L$ | $10^6 I$ | $10^6\int (J-1)$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 46.30689 | 1.00460742 | 274.8295 | 194.5890 | 17.5098 |
| 1 | 46.60567 | 1.00449337 | 196.2521 | 148.6535 | 10.3669 |
| 2 | 46.50022 | 1.00240149 | 188.4342 | 143.5628 | 10.1290 |

The five-node estimate of the final $10^6 L$ is 188.42525. The peak rose slightly but $L$ fell by about 31.4 percent. The last dense focal peak at $(.147683735,.500644801)$ exceeds one. This disproves the practical sufficiency of the preceding sampled slack, subject to numerical precision. Even the location is far from the old coarser peak. No all-material upper bound, time interval or convergence statement follows. Keep both off-grid focal sites and knot lines in subsequent optimization.

## Total area on the actual 142-piece motion, with all time powers of the half trace

Numerical evidence, [fixed-motion quadrature](https://github.com/Rogerhu12/math-research-public/blob/707fb0682cea827b4ca8869eb355a7673cd8baf8/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/707fb0682cea827b4ca8869eb355a7673cd8baf8/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49176614582, archive 16702247897 SHA-256 b81d5752dd051865fcba2cfd6e84d3543f71e2060f0d49b21b3c4d73d77e09ba. Use the [unaltered 106 ppm positions](../results/R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md), including changes at 32 and 41, with the real middle as reference. Write $A_0,A_c$ for initial and center areas and
$$
   U(t)=\frac{1}{A_0}\left(A_c+\int\tfrac12\mathrm{tr}_{g_c}(g_t-g_c)\,dA_c\right)-1 .
$$
The pointwise arithmetic-geometric mean inequality gives $A_t/A_0-1\le U(t)$. The integrand is a polynomial of degree two on each affine piece and six on each cubic. Recover the Bernstein controls and compute critical points including both ends. Only the half motion is needed by exchange. Spatial integration uses angular trapezoids on the quadrant and Gauss rules in each radial span.

| angle count | Gauss | $A_0$ | $A_c$ | first 43 maximum | next 28 maximum | joint minimum |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 480 | 4 | 23.06086163144 | 23.06086680747 | 1.82629304 | 2.56363614 | -9.27921549 |
| 1200 | 6 | 23.06086162320 | 23.06086679717 | 1.82626961 | 2.56360841 | -9.27921860 |
| 1920 | 10 | 23.06086162320 | 23.06086679716 | 1.82626961 | 2.56360847 | -9.27921857 |

The last three columns are ppm of $U$. The maximum Bernstein ordinate on the fine grid agrees with the polynomial maximum, 2.56360847 ppm, at the end of the first cubic in the new ordering. The maximum of the direct area samples there gives 2.56279412 ppm. The difference between area and the middle half-trace proxy reached .00189305 ppm rounded up at the sampled times. Applied to all poses, a true upper ratio below $(.298773/.298768)^2$ would allow equalizing areas about the origin without violating the tube estimate, retaining each endpoint because their areas agree. The numbers are favorable for this operation but are not certified by floating quadrature. The operation by itself would not match the metric tensor.

Output SHA-256 for the files areas-N.json

- 480 — 30028576bab11a8da234bb801ac2eb577e6d42fef222c3a9a9b5c0b799305378
- 1200 — 19eda3530e1afb4b8fcdc695e4794ed4d90803632aba2ee8dd542a1e9f3c6403
- 1920 — 1df1e49952562fec391fd0b25fc141cb3b65cc3f8d57cec21ea45988f87b37c7

## A twelfth correction to all seventeen positions on a displaced angular grid

**Numerical evidence.** Use [the simultaneous derivative constrained solver](https://github.com/Rogerhu12/math-research-public/blob/4149937a6fe110b6ba4a87a5348726ebeb295fab/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/4149937a6fe110b6ba4a87a5348726ebeb295fab/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49165945004, archive 16702294214 SHA-256 955f0fec31fec0e247e28b00c44041117f31844abf962bfba702cb4bf5cc0f7f. The resulting local-0.npz SHA-256 is 9fd47f45db061929d188061ebfda8acbacdf3224beaa7ef336aa6151a64a5508. Use the eleven fields of the preceding 27.375673 ppm fit, add a new control layer with 152 angular intervals on each quadrant, and keep the two polar variables for the central sphere and three for each other independent disk. The training problem includes bounds on first and second derivatives of increments in the reflected spline basis, plus focal cuts at the most severe sites from the previous full trial step. All nine independent disks move. Test 693966 material sites per quadrant on a lattice with 532 angular intervals and a union of the radial grids, using the new offsets in the configuration. On **this** test the input violates the focal target. Use the pair and joint tensor prices of the preceding seventeen-position calculation, here with 66 cuts. Each row is an evaluation on the actual corrected positions.

| accepted steps | pair ppm | joint ppm | maximal .298699 focal product |
| ---: | ---: | ---: | ---: |
| 0 | 28.704373 | 29.186001 | 1.00405732 |
| 1 | 31.091510 | 31.095078 | 1.00278632 |
| 2 | 28.403495 | 28.407615 | 1.00133794 |
| 3 | 26.956659 | 26.961227 | 0.99976005 |
| 4 | 26.259490 | 26.263705 | 0.99847723 |
| 6 | 25.438560 | 25.442671 | 0.99882446 |
| 8 | 24.243001 | 24.247335 | 0.99883558 |
| 10 | 23.296106 | 23.300309 | 0.99861429 |
| 12 | 22.880349 | 22.884622 | 0.99838989 |
| 14 | 22.685087 | 22.689349 | 0.99846962 |

The last limiting pair of the lower test is the initial shape and its exchange (indices 0 and 9 in the 17-element working list), at $v=.261251883$, $\theta=.5964301842341525$. Using up to 140 center cuts there is no appreciable change in the final joint test. The arithmetic mean comparison costs 41.673867 ppm. The sampled first disk has intercept difference .89648635399 and maximum radius 1.49319839774. All observations here are finite evaluations. The common comparison changes in this fit and the focal product needs a spatial enclosure. The revised active annulus and displaced focal errors motivate refining physical positions there before fitting intervening times.

Separately the [initial-radius attempt](https://github.com/Rogerhu12/math-research-public/blob/9f4d9ebe36d1e20f9943f5518d06bc25adb71804/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) with [radius 1.493215](https://github.com/Rogerhu12/math-research-public/blob/9f4d9ebe36d1e20f9943f5518d06bc25adb71804/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49177284618 for the original 142-piece input stopped at the angular subdivision assertion with no radius file. This is no certified lower bound. Use multiple sufficient thresholds and the all-time area comparison for that movie.

## Actual 620 intervals with a single frozen table from all time controls

**Numerical evidence.** Use [the complete chain solve](https://github.com/Rogerhu12/math-research-public/blob/3b24c4e43ed8ea9b6d52550d498875044a988816/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/3b24c4e43ed8ea9b6d52550d498875044a988816/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49171672558, archive 16703599136 SHA-256 37a090b8cdadddab09414a9107c518cfeec6d36cae3636a8892aff4d45106a0a. The target.npy SHA-256 is 25a12ed6641b7ead9e69f913c59167ccfadcdee6b4de7095801c73832130f950. For modified-0.npz through modified-2.npz respectively the output SHA-256 values are

- 3eb2dd11df424befea52fc92b8e4b90e0135437f3e8294ac82699cd6d8a5c491
- c5a72a654d7a9262577d5e75be284758c955e48d4ec74f4c7b56a458d804e294
- ac703961a246b304c32cc051903645cad9411cfc6f28bdcd11bb6697f91f2929

Begin with the positive 310-interval fit on the first half. Each of the 43 affine links has two subintervals and each of the 28 cubic pieces has eight. Whiten by the absolute initial middle before modifying the stations. At each of 147492 sites per quadrant, form the exact-degree Bernstein coefficients of the relative Gram differences by numerical interpolation, 86 times three plus 224 times seven controls. Fit one common comparison including exchange by 64 center cuts on **all** these coefficients and freeze its table (about 47.7182 ppm away from the original middle in maximum norm). Thus every candidate is charged for the interior of each time piece as well as the station errors. The table controls only these material sites; it is not a certified smooth continuum metric.

Propose actual station displacements using derivative and focal constraints, including the symmetric central station. Among zero and specified fractions of each proposal choose a path by dynamic programming on all transitions, charging the 40th power of the local maximum control cost. Use the same frozen reference for all three cycles. Include the denominator correction for the norm of the reference shift as in the seventeen-position test. The last column shows the prediction with a freshly fitted comparison used only for diagnostics.

| update | largest station or internal time sample ppm | all controls at frozen table ppm | focal product at time samples | refitted controls ppm |
| ---: | ---: | ---: | ---: | ---: |
| 0 | — | 92.272677 | 0.99851971 | 92.272677 |
| 1 | 91.42159 | 91.425952 | 0.99898500 | 91.246070 |
| 2 | 90.85860 | 90.862933 | 0.99917519 | 90.602879 |
| 3 | 89.43265 | 89.788716 | 0.99913783 | 89.356454 |

For the time-sample column use the unadjusted difference norm in the original whitening, the geometric diagnostic. The source row was evaluated before setting the new table and hence has no such diagnostic against that table. The selected full steps at the three cycles numbered 307, 264 and 251 out of 311. On the final trial the middle took the zero step. The adjusted maximum has moved from time control 221 at $v=.1251747$ to control 1 at $v=.1085576,\theta=.14398966329$. The largest focal product is for radius .298773 at temporal samples only. The final sampled initial radius is 1.49319543. This experiment decreases the sampled upper test with an unchanged comparison on the full clock, and does not establish all-material error, all-time reach or recovery under refinement. Recreate the same comparison on an independently displaced grid and check the new locations of both peaks.

## Displaced-site failure of the 620-interval geometry test

**Numerical evidence.** [Displaced audit of all time controls](https://github.com/Rogerhu12/math-research-public/blob/34b3a25fe70268d1930fef9a57b1a65b17eb4d86/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/34b3a25fe70268d1930fef9a57b1a65b17eb4d86/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49181569652, archive 16704879465 SHA-256 4ef59271e9b3057c8adcfbcf19351eefcb1d5289311d7a18d2306123181761d5. The new target.npy SHA-256 is 496223881e5ddf63677932d3ebdc951ca612b6dba7b946767927400986e077ab. The three arrays of corrected physical positions come from the preceding 620-interval experiment with the SHA-256 values specified there. Reconstruct the same initial center rule on 170136 sites per quadrant instead of 147492. Use radial fractions 0, .068, .311, .519, .723, .922 per span, and 277 equal angular intervals including their endpoints. Price all 1826 controls plus exchange at that initial center with the denominator correction. Only the column for a fresh center changes the comparison rule after each update.

| corrections | fixed table ppm | fresh table ppm | maximum .298773 focal product |
| ---: | ---: | ---: | ---: |
| 0 | 93.116905 | 93.116905 | 1.00323100 |
| 1 | 91.604151 | 91.192043 | 1.00438701 |
| 2 | 91.540392 | 90.612348 | 1.00478243 |
| 3 | 91.296244 | 90.241931 | 1.00539908 |

For the first row use the newly made table, not the zero comparison used in the course of constructing it. The last active control at the fixed table is 0, at $v=.2739018$, angular coordinate .867623963898. The peak of the focal test is over the interior time samples and the link endpoints. Even the starting data are outside the allowed focal budget on this grid. Thus the sampled decrease with a fixed comparison persists but the old apparent curvature slack does not. This concerns the physical position corrections in the 620-interval solve, leaving the rigorous tube of the original 142 pieces intact. Use explicit curvature repair in the trajectory selection as well as in the local updates.

## A common vertical stretch of the original continuous movie

Numerical evidence. This experiment applies the same Cartesian map diag(1,1,z) to every original physical position and to the actual reference middle. It starts from the certified 142-piece movie, with none of the extra 310-position correction fields. It changes the input geometry. The sampled calculation is [the vertical-scale script](https://github.com/Rogerhu12/math-research-public/blob/a7e669325c91493c3946d86b929d3ae2dcf7fd78/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a7e669325c91493c3946d86b929d3ae2dcf7fd78/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49188067580. The nine scale factors, all original construction dependencies and all source hashes are in those parameters. At each of the 71 first-half pieces the five times 0, .25, .5, .75, 1 are evaluated on 174 angular intervals and the six prescribed radial offsets. The exchanged half has the same extrema.

| Vertical factor | Sampled relative metric error in ppm | 1/(2 max initial radius times max curvature) | Initial waist gap/(2 max initial radius) |
|---|---|---|---|
| 0.992 | 8727.308415 | 0.099277829 | 0.300821711 |
| 0.995 | 5464.564650 | 0.099792542 | 0.300587009 |
| 0.997 | 3300.739643 | 0.100135639 | 0.300428967 |
| 0.999 | 1153.405844 | 0.100417021 | 0.300270858 |
| 1 | 97.945824 | 0.100389614 | 0.300191077 |
| 1.001 | 1136.620776 | 0.100298687 | 0.299921344 |
| 1.003 | 3252.770733 | 0.100090226 | 0.299340001 |
| 1.005 | 5367.195269 | 0.099747223 | 0.298760875 |
| 1.008 | 8526.962227 | 0.099236486 | 0.297896316 |

These are sampled diagnostics. The radius and curvature maxima can increase between sampled sites, and this test does not bound distant two-foot contact. Consequently neither of the last two columns certifies the corresponding reach or displacement ratio. The identity input has the smallest measured metric error. The factor .999 improves the sampled focal ratio slightly, but increases the sampled metric peak from 97.945824 ppm to 1153.405844 ppm. Factors at least 1.001 also consume the marked-displacement margin on this sample. A common linear stretch alone therefore supplies no improved simultaneous candidate among these nine tested values. The unscaled original retains its previously proved full-domain certificate. A new physical optimization could still use one of these inputs, paying the new metric discrepancy explicitly.

The output scale.json has SHA-256 6f14ca18560b8ceb9f2023866d832f932607a394c896c16acc70d76f99891e60. archive 16707530629 SHA-256 a0299b04a71fb8cdba9ffb2cf5fb7e8bc1029e78911fc81ef4f5afd6d0a24453. No regenerated arrays or archive are committed.

## Joining the twelve-layer seventeen-pose family on the actual old clock

Numerical evidence, unsuccessful. [The complete bridge generator](https://github.com/Rogerhu12/math-research-public/blob/bbabe1f7176a08d671b3418bca8400d8d4ef0d4f/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/bbabe1f7176a08d671b3418bca8400d8d4ef0d4f/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49182542014 starts with the original 142-piece physical movie and the twelve-layer seventeen-pose data. It adds the difference between each refined anchor and its corresponding old physical anchor. The first displacement is relative to the actual first point of the 142-piece path. The original nonuniform link times are retained. It interpolates the displacements by these original times, first linearly and then by the centered Hermite slopes. Both constructions exactly match all nine independent anchors. Two-jets of adjacent pieces and all anchor two-jets are checked directly before optimization. The original cubic interior fields are retained.

The new material grid has 930 by 317 sites. Already on the unchanged refined anchors its common-reference spectral peak is 24.445970 ppm and its focal ratio R|kappa| reaches 1.004586940 at the anchor with physical index 2. Thus the preceding seventeen-pose sampled curvature margin did not cover this new grid. Neither the anchor input nor its interpolation carries a full-domain tube certificate.

The shared reference for the bridge experiment is computed from these nine actual anchors and then frozen. The initial linear interpolation costs 4014.746135 ppm, while the initial Hermite interpolation costs 4411.312509 ppm. Each physical piece is evaluated at enough time sites to recover the degree-two or degree-six Bernstein coefficients of its three metric entries. Their operator norms give a time-continuous upper bound on each fixed material grid site. This is a time bound at sampled material sites, with no spatial enclosure. Focal curvature is evaluated only at the stated time sites. Four subsequent physical corrections move the non-anchor stations.

| Step | Displacement interpolation | Bernstein metric peak, ppm | Endpoint peak, ppm | Largest sampled R abs(kappa) |
|---|---|---|---|---|
| -1 | linear | 4014.746135 | 3975.073239 | 1.561464988 |
| -1 | Hermite | 4411.312509 | 4370.794481 | 1.639956323 |
| 0 | linear | 2464.544648 | 2464.544648 | 1.535954642 |
| 1 | linear | 2343.238616 | 2343.238616 | 1.507786866 |
| 2 | linear | 2297.046590 | 2297.046590 | 1.481124746 |
| 3 | linear | 2186.755465 | 2186.755465 | 1.455846439 |

The final degree-six bound is 2186.755465 ppm. Curvature still reaches 1.455846439 times the proposed reciprocal tube radius. This input cannot serve as the connecting movie. Refining its time sampling would retain these genuine pointwise failures. The ongoing direct original-movie solve starts instead with the certified continuous geometry and changes intermediate positions there. The separate coupled seventeen-pose solve continues to change the physical anchor input, with new off-grid focal tests.

The saved anchor-table output has SHA-256 1253d949667476e1306f94916529d68d611c0dfa4df977ec4eef7665b2e61540. For correction stages zero through three, the output hashes are

- Stage 0 — a681f9921bdfa03c894661679f912735ac71856814b8fbc2295ddfa72abf3ad9
- Stage 1 — c148ccc5cf12a716bb9ef935ffbc5e56e5d5a98ae646e610ea4704e86a3c1d3d
- Stage 2 — b477aaa2f2c6169d1eb0dbcc5c64cccd19ac92ccb550e59ff54623569686aa6d
- Stage 3 — 1f5288cbea7a556e778f9b4af25bb6feb20dfee22efa63bcec76f90679cc8d3a

archive 16707750381 SHA-256 5f01bf10b2cbb57b2f77bbfb0310f7bbbf33d65559e9c67842fbfdf38a66a994. The generator and parameters are committed, with no regenerated archive or arrays in git.

## A coupled Newton step for all seventeen physical positions

Numerical evidence. [The coupled solver](https://github.com/Rogerhu12/math-research-public/blob/ef7c09fb02b3e28b166e525ef1512f0803330138/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/ef7c09fb02b3e28b166e525ef1512f0803330138/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49186446778 eliminates each physical displacement block and solves the Schur system for one exchange-invariant shared comparison tensor. Each solve includes the actual Gram derivatives, both curvature signs, the initial-radius and marked-gap constraints, and a full second-order Gram correction. A new 456-angle, seven-offset material grid evaluates every physical pose. The new coefficient layer has 90 angular spans. The thirteen stored levels include the original twelve levels unchanged.

On this grid the input common-tensor lower and upper diagnostic bounds are 25.797144 and 25.798324 ppm. The largest measured R abs(kappa) is 1.006716315, already above one. Only two of eight proposed physical steps are accepted, each at fraction .012. The final common-tensor bounds are 25.200588 and 25.202096 ppm, with focal maximum 1.006669750. The output therefore still fails the sampled tube condition.

The coupled linear solutions have large displacement derivatives. Their quadratic Gram terms reach .0047 to .0082 before the accepted line reduction, compared with metric discrepancies of about .000026. Their predicted unweighted spectral residuals also exceed the initial peak. Increasing the metric-tail weights alone did not correct this mismatch. The next physical solve increases the curvature price and the displacement regularization, and explicitly bounds the proposed first and second derivative changes. This changes the actual shape equations and their step selection, while keeping the complete focal diagnostic in the acceptance criterion.

Output global-0.npz SHA-256 d8b1e6b21d1a7be56f7cfad70dab4aa728da54ffec35115fdd5a336955d7a5e3. archive 16706574780 SHA-256 f3f94e9f7171131660ae6e28533f375502352e7660f22abeae5eff5d593208cf. These are finite-grid nonlinear-solver observations, with neither a continuous tube certificate nor a fixed-input refinement claim.
