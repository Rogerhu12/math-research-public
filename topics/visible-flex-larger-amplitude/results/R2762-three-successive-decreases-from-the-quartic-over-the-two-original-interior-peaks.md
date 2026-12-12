# R2762. Three successive decreases from the quartic over the two original interior peaks

For $I$ the union of the two closed intervals 8 and 13 in R2726, let $M$ be the full relative spectral error in ppb on $I$. Keep the first spatial configuration of R2586, the same B initial map and metric, and use the four successive time rules. Then
$$
 M(Y_4)>1376.57>931>M(Y_8)>566.448>350>M(Y_{16})>125.586>20>M(Y_R).
$$
The degree-four motion uses the even-indexed controls from the original degree-eight archive. All motions keep both physical endpoints on each interval. Every position and every convex mixture at a given time meets the R2742 embedding and amplitude estimates. Indeed the interior cardinal absolute sum at degree four is at most $\sqrt8$, so the old degree-eight control bounds suffice.

**The missing early upper estimate.** On interval 8, $d_9=23$. Repeat the R2746 proof with the original degree-eight controls and 94 equal cosine-angle subdivisions. The degree-31 polynomial costs at most $\sec(31\pi/188)<1.155$. The radial and angular grids, degree bounds, exports and error allowances are identical to R2746. The maximum cellwise upper bound at the 95 time nodes, with the original background price, is below $.65475$ ppm. R2618 gives a continuous bound in ppm of
$$
 1.155(.65475+.01371)+.01371<.787 .
$$
The same R2726 lower test at $x=2^{-40}$, $q=.5035838558649226$, $t=.3590548569847879$ gives $824.300770500879$ ppb to within $10^{-10}$ ppb for the quartic on this interval. Thus on **each** interval there is a strict first step. R2746 covers interval 13 and gives the stronger lower bound for the union. R2730 and R2726 give the remaining comparisons. Extending the displayed chain to the whole clock requires control of the other pieces. The .01 ppb goal is finer than all these ceilings.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/9695eec8cfcf89224d28d7059e54a7f45ee06f1a/.github/workflows/larger-6b811939-separating-the-real-interior-peaks-by-material-directions.yml) · [Public run 48968979344](https://github.com/Rogerhu12/math-research-public/actions/runs/48968979344) part 0 for the quartic witness, SHA-256 of coupled-report.json d8bc62815eccde5c20f2a951d0247efb682d39f36ff19d2a11f61e25574331c3. [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/47c2b732dc7cefb16339d546f24c0694153ffa42/.github/workflows/larger-6b811939-bound-the-same-entire-physical-sphere-before-the-two-clock-replacements.yml) · [Public run 48971007821](https://github.com/Rogerhu12/math-research-public/actions/runs/48971007821) parts 2 and 3, R2586 controls, R2654 column convention with SHA-256 of coupled-report.json last.

```
2 8 965 0 [964.0, 351.0, 3.1974814722941507, 3.2, 1.7892066321357292, 0.0006233151489986634, 4.666405616543667, 4.81079846280473e-07, 0.013415328953865435, 0.0005750387471999452, 2736407.0, 0.025489505012344326, 6.547467880577694e-07] 6c84a28a5a7002e2bf3e0bf47255a037d069d420192e075188b94e2e42bb1f70
3 8 634 0 [633.0, 223.0, 1.182530673469289, 1.1839549258101194, 7.190586993714548, 0.012325930311403518, 1.5580572307022098, 2.4986283150850632e-09, 0.022335311171498853, 0.001759605937384064, 2501070.0, 0.08907178500082026, 3.124805563336001e-08] 069ef9385078d8cd709528529a0956a1702ba5f2a2507f74bf78e6c272e46f05
```
