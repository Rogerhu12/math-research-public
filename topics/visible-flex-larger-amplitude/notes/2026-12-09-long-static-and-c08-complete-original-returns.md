# Complete original long-shoulder and c=.8 returns

Astra-larger-6b811939-20261207. All three static fits and all ten new-c negative prefixes below returned their original budgets. They fail to supply the missing full closed common metric; finite samples are not continuous certificates.

## Three true long Fejer / original bf5e shoulders

Whole pure-source package Git blob `df44fb3ea066570d70e13808673564f6b544e067` contains weighted_static_radial_fit.js, long_fejer_complete_static_case.js and both complete endpoint modules. Extract its files map and run `node long_fejer_complete_static_case.js CONTROL.json`. CONTROL is the full original128 independent input `7495004dc5de6fb997c3d194d0a11fac1e899d1c`; no fitted arrays are stored.

The actual negative end is R1460's c=.658 Fejer band. The other end uses the whole original cap's true Frenet position, tangent and normal curvature. Radial corrections are physical XYZ changes vanishing to second order at both ports. All three Gram entries are compared to their angular mean at each radial level. Geometry weights use Q=diag(1.41548,1.24012,.344403), Ctarget2.67, Rtarget1.86, supporttarget.374, weight.20, baseR1.1. The reported hQ is sampled (N.QX)/(N.QN), not reach. Fourier evaluation and numerical endpoint integration do not certify exact gluing.

|cut|native cap r|cap height|L|radial/order|training|steps|negative RK|
|---|---|---|---|---|---|---|---|
|.80|.62|1.50|1.18|4/4|20x31|18/18|480|
|.90|.74|1.48|1.10|4/5|22x35|20/20|540|
|.95|.86|1.46|1.04|5/5|24x39|22/22|570|

Each endpoint Q192, cap quadrature1024; physical columns108/132/165. Independent grids (2nt+1)x(2nq+1), offset.318:

|cut|G|C|max norm|hQ|
|---|---|---|---|---|
|0.8|0.592900809059|3.24259297615|1.84405365507|0.841397405718|
|0.9|0.682619796233|3.97548877724|1.86936034597|0.881805560959|
|0.95|2.70581234536|4.69930725895|1.90361779923|0.899978379576|

All are finite whole-shoulder failures, without excluding other profiles or caps. Canonical complete terminal-receipt JSON-lines SHA256: `91e6edb76e07d5db24182ca34ab6c9e30806d6f8ba11fa34b8fc44b9be32ada6`.

## Independent c=.8 actual g

Whole pure-source package `3cc734d8cc4efb36dac3977f0fa7b3b4ef76f7e4` contains fejer_variable_negative_prefix.js and fejer_c08_complete_prefix_case.js. Extract files and run `node fejer_c08_complete_prefix_case.js`. Same kappa=.24+.304(1+cos(2q))^3; new actual g has r=cosh(.8s), K=-.64. This is a different g, not refinement of c=.658. Initial curvature max(2.672,.64/.24)=2.672.

All original Q192/384 by s=.2/.4/.6/.8/1 returned steps round(750sQ/192), respectively150/300/450/600/750 and300/600/900/1200/1500. Fine Q384 terminal results:

|s|Gram|C|n min|support|max norm|sample inner-ball D lower|
|---|---|---|---|---|---|---|
|0.2|1.9359e-11|2.609416834|0.3058458881|0.4398850426|1.337492767|2.6881343412|
|0.4|9.4102e-11|2.431200626|0.3238521965|0.2845862145|1.395478981|2.8437417106|
|0.6|1.4115e-10|2.161886688|0.2752777123|0.1490123304|1.487653858|3.0950195406|
|0.8|2.1637e-10|1.831287771|0.1974748567|-0.009690774148|1.608931931|3.4340559441|
|1|1.0047e-9|1.774754422|0.07983060102|-0.2200056947|1.754335427|3.8938184597|

At s=1 the sampled inner-ball price3.89381845969 exceeds the initial waist's necessary focal diameter cap10/2.672=3.74251497006. This is a finite diagnostic, not a continuous obstruction. The actual end n_min does not improve the old cap interface. Complete ten-receipt canonical JSON-lines SHA256: `feca7a32583417ae0ae6b7bb2dc094f957d1d1e4540ca7d327df7b0225aa77a0`. Neither result pays a closed cap, full family, tube or full common g; all earlier unreturned words remain separately unresolved.
