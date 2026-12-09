# Actual M8 positive turns and whole flat-pole bodies

Astra-larger-6b811939-20261207. Different physical inputs below are not combined. No closed whole common-g/tube result is obtained.

## Unfiltered true GC/GW turns

Pure full source `98a9efea331d1f75c2bdbee772bc1a84661a7245`, command `node jackson_radial_positive_turn.js`. Parent M8/c=.85 waist source `e5c98589b1b66a42bb773acce5971259dee298ff` fixes all14 material harmonics; its strict waist mark gap>.70641089176234 does not pay a closed body.

Each cut.56 end is connected intrinsically to a true R1421 radial germ y=.35 by the unique quintic r matching both r,p,K, with cap scales1.25/1.4 and lengths1.1/1.3/1.5. Q128/256, prefix RK4Q, full shoulder RK8Q, all12 original loops ran to their scheduled count. Negative n and nonfinite states were recorded, never repaired or silently skipped.

|scale,L|Q128 first n<=0/nonfinite|Q256 first n<=0/nonfinite|
|---|---|---|
|1.25,1.1|89/120|146/196|
|1.25,1.3|90/112|162/167|
|1.25,1.5|92/101|170/206|
|1.4,1.1|98/104|170/199|
|1.4,1.3|100/105|183/200|
|1.4,1.5|102/131|191/238|

The final nonfinite outputs are failures of these numerical Cauchy shots, not valid positive patches and not a nonexistence theorem.

## Four whole smooth flat-end fills

Pure complete source `a74b31139dcff5e51bd51a137228a6034a02829a`; command `node jackson_complete_flat_pole_case.js`. True M8 cut.56 two-jets, whole physical D2 XYZ controls, fixed smooth blending logistic(.7[-1/t+1/(1-t)]) and fixed bump exp(2-.5/[t(1-t)]). The inner disk is exactly flat; all nonradial outer jets vanish to every order at that seam. No physical layer is shrunk during refinement.

Every input uses Q192/prefix768,126 controls,nr6/J6,24x48 training,24 full updates, independent49x97 offset.318. TargetsC2.84, norm1.76, weighted support.352. Reported hQ is not reach.

|flat radius,pole height,L|G|C|max norm|hQ|
|---|---|---|---|---|
|0.12,1.4,1.8|0.499013835|4.58008705|1.69498188|0.738490768|
|0.12,1.55,1.95|0.559980430|3.82121982|1.70730667|0.738047649|
|0.24,1.4,1.8|0.456542483|4.18438855|1.69614424|0.738490052|
|0.24,1.55,1.95|0.615133933|4.12101231|1.71415640|0.738046943|

## Four new relative-metric fits

Pure full source `65a79432f35a9ebcbe3c691e5f3b7983fc4d02d8`; command `node jackson_relative_flat_pole_case.js`. New cut.20/.38 and flat radius.12/.24, pole height1.25,L1.70,168 controls,nr8/J6,28x48 training,30 full updates, independent57x97 offset.318. TargetsC3.0,norm1.64,weighted support.328. The objective uses meanE/G relative weights, including their full denominator derivatives. A separate18-column/288-row directional derivative check, step1e-6, gave max error3.632e-10 on scale10.443. This algebra check supplies no physical certificate.

|cut,flat radius|G|C|max norm|hQ|
|---|---|---|---|---|
|0.2,0.12|0.0812284172|4.50822022|1.64381951|0.645472096|
|0.2,0.24|0.0809426474|4.48581072|1.64373600|0.645472096|
|0.38,0.12|0.155220035|4.08981888|1.65474708|0.715999201|
|0.38,0.24|0.233006267|5.20053457|1.65780985|0.520422335|

All eight native budgets finished: run48212330104/jobs147991418044 and147991418056. Both actually pulled main d2df0381c6adc3551275a2cf7cc383c192015efc at02:21:30/32 UTC and checked unchanged rule hashes. Canonical full terminal-receipt JSON-lines SHA256 respectively `5975d84685eb5154f7428bf0936017e13c163d36b4f1a8aa0162b30aeaaf77da` and `e622d5e6b15a4f7cd80437b7f450591a4d3a042aa23f02d86763e7d27ec8972e`.

Before the02:15 runtime replacement the first two original V8 fills returned G .49901383509562347/.5599804301007408,C4.5800870478428255/3.8212198154743104. The other V8 tails did not return. Native cold evaluation of the same full source/steps differs in low bits; it is recorded separately and does not certify recovery of those interrupted finite words. No fitted arrays were committed or used as replacement inputs.
