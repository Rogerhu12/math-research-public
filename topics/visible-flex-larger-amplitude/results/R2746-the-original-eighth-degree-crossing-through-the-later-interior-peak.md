# R2746. The first time refinement crossing one ppm on the later high interval

**A continuum threshold crossing with the early controls unchanged.** On the original interval 13 (stored $.622$ to stored $2/3$) the R2586 quartic has a genuine physical error above $1.37657$ ppm. At degree eight the full closed-sphere maximum is **below .931 ppm**. Thus if $E$ denotes the maximum in ppb on this interval with its original B metric,
$$
 E(Y_4)>1376.57>931>E(Y_8)>566.44>122>E(Y_{16})>25.18>20>E(Y_R).
$$
Here $Y_4$ takes the even controls in the R2586 interior array. All three strict decreases concern the actual maxima on a common domain. The last two decreases are from R2730. This gives no solver-tolerance claim.

**Lower on the first member.** Apply R2726 at the shoulder label $x=2^{-40}$, angle $.943651309286061$ and time $.6366757916666667$ with the decimals interpreted as binary64. This gives $1376.5766768417895$ ppb with absolute difference from the stored value below $10^{-10}$ ppb.

**Upper on the second.** Apply R2654 to the original R2586 controls, without the R2642 higher-degree replacement. For $d_9=17$ and $h=8$ the polynomial for the correction in a fixed material direction has time degree at most 25. Use 76 equal cosine-angle intervals, one more than three times this degree. The norming factor is at most $\sec(25\pi/152)<1.155$. The following spatial test is applied at all 77 nodes.

* On the shoulder use 96 radial intervals and 512 angle intervals per quadrant. The factors $\sec(d\pi/192)\sec(278\pi/2048)$ are below 1.9 for $d=54$ and 1.31 for $d=33$. Use these for the frame and signed correction respectively. The inequalities are also checked by balls.
* On the disk retain 72 and 384 and the original factors 3.15 and 1.62, with the $1.266$ radial factor where necessary. Neither the clock degree nor the new grid changes the arithmetic lengths of R2654. The interior absolute weight sum is checked below six. At the test points the frame defect is below .02234 and the Frobenius correction speed below .00176.

Use the same arithmetic allowances $2\cdot10^{-7}$ and $8\cdot10^{-9}$ and the original background allowance 7.71 ppb. The largest of the **cellwise** node prices is below $.77937$ ppm. The R2618 time argument with the new factor therefore gives in ppm
$$
 1.155(.77937+.01371)+.01371<.931 .
$$

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/9695eec8cfcf89224d28d7059e54a7f45ee06f1a/.github/workflows/larger-6b811939-separating-the-real-interior-peaks-by-material-directions.yml) · [Public run 48968979344](https://github.com/Rogerhu12/math-research-public/actions/runs/48968979344) part 1, R2726 inputs and SHA-256 of coupled-report.json 92868f9fbc0a7743ca248a501edc5d4056d5d69d28bb5e44e4caea08378df87d. [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/47c2b732dc7cefb16339d546f24c0694153ffa42/.github/workflows/larger-6b811939-bound-the-same-entire-physical-sphere-before-the-two-clock-replacements.yml) · [Public run 48971007821](https://github.com/Rogerhu12/math-research-public/actions/runs/48971007821) parts 0 and 1 for the full enclosure with the R2654 row convention. Each last field is the SHA-256 of coupled-report.json.

```
0 13 965 0 [964.0, 351.0, 3.1974814722941507, 3.2, 1.7892066321357292, 0.0006929722873910498, 4.666405616543667, 5.75273352084365e-07, 0.013415328953865435, 0.0005750387471999452, 2239063.0, 0.025489505012344326, 7.793617439075346e-07] 1318da3cdc13aa266bbcb13f67ec8bb1bd84e3c77e4be7b94f18c162ca8ad3ec
1 13 634 0 [633.0, 223.0, 1.182530673469289, 1.1839549258101194, 7.190586993714548, 0.012325930311403518, 1.5580572307022096, 2.495089189403769e-09, 0.022335311171498826, 0.001759605937384064, 2191960.0, 0.08907178500082015, 3.12390141348571e-08] 5038b0c114a184423fed0c0638841025c822b7c1ec5b15a2abdb4002328c1da2
```
