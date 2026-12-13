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
