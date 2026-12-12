# R2430. Repeated radial knots on both sides of the real polar rim

Compare **both** R2354 first and second physical initial maps (0, 1 respectively), each against its own induced metric. Use all times of each of the two preceding layers exactly as for the finest predictor of R2386. Change only the space of additional positions, retaining the ten continuous weighted solves and the marked waist row. The purpose of the repeated knots is to resolve limited native regularity or a thin polar rim without imposing a jump in the position two-jet.

All four variants have degree five, the same reflection and pole regularity and the full eight-block normal assembly. T uses triple interior knots on 82 and 63 cells with the .80 grading and angular count 68. D doubles each interior knot of the two native R2118 subsequences retaining every other breakpoint (176 and 112 cells), with angular count 65. R uses the same subsequences with simple knots except for the last 32 interior knots on each side toward the common rim, which are triple. S uses 240 and 176 cells with simple interior knots and .80 grading. R and S use angular count 67 and have exactly the same numbers of position unknowns. Every radial cell uses 9 training and 13 audit nodes in the three repeated-knot experiments, and 5 and 7 in S. All audits use the independent .232 shift, axes and endpoints, and the R2386 angular counts. Thus the audit nodes need not coincide across representations.

|Knots|Reference|.015225383132953851|.31640625|.703125|1|
|---|---|---:|---:|---:|---:|
|T|0|0.060351|0.145290|0.119674|0.186163|
|T|1|0.027154|0.063346|0.120360|0.193821|
|D|0|0.061265|0.097853|0.187866|0.296467|
|D|1|0.044839|0.072949|0.325209|0.639371|
|R|0|0.045397|0.098089|0.168501|0.158088|
|R|1|0.031121|0.183097|0.164372|0.175091|
|S|0|0.064925|0.044493|0.084420|0.123104|
|S|1|0.031133|0.038054|0.079033|0.121794|

Entries are re-evaluated relative spectral peaks in ppb. The maximum of each four-time row is smallest for S within each reference. At time 1 the matched-count R gives .158088 and .175091, against .123104 and .121794 for S. Concentrating extra freedom near both sides of this seam did not solve the remaining defect. In particular with D on reference 1 at time 1 the maximum has moved to the shoulder at radial coordinate 3.184846. The observed absolute principal curvature stays below 3.0141 throughout these tests. These are samples on actual surfaces. A maximizer at another time, the exact global reach and fixed-input convergence still require separate control.

Use the [run source](https://github.com/Rogerhu12/math-research-public/blob/fac5987cd8e98b03580e7f0b064b333571c4b2d2/.github/workflows/larger-6b811939-free-coupled-shoulder.yml) with SECTION 0 through 7 in row order. It includes all input ZIP and inner state identities, with R2246 and R2354 for regenerating the states. [Returned archives](https://github.com/Rogerhu12/math-research-public/actions/runs/48930471503), IDs and SHA-256 follow.

~~~text
JetRim 0 16599334188 821d32d39a1eada01dcc98a10a6ce5640ab823d300b1479d0542e50c1e2f05bb
JetRim 1 16599083010 aa64cbce51ad43a8c9f3387b80a9edb17beef0143dbec1202ed00de0b8e95184
JetRim 2 16598514748 db97133e87dfbeb99758785d80d9bfd5055ef4901c534f881b3bac682a942110
JetRim 3 16600061255 6af6b53de179d699a89e7264e19920b091d3b77488890c60e773a35488ddd309
JetRim 4 16599936186 02f24dc66dacea147b7a093d53e18d9fdba65d3f5a6c818a6e9276de8bbcd4b2
JetRim 5 16599946286 9f3e8eb57dc512ac824dd7549ce422eea3a981336723d08e62356ddcebd9dd86
JetRim 6 16599048917 360e4a9f7738106402223677c3bb507508fee669c49862c784294a2420376e54
JetRim 7 16599424267 dcd96c8632ccd25ec5274674554501d4595b29c337a3baaceaadbc793100b6a7
~~~
