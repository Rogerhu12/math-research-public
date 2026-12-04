# A new radius clears the first spindle obstruction and meets a second one

Run [47245321427](https://github.com/Rogerhu12/math-research-public/actions/runs/47245321427), job [144747014191](https://github.com/Rogerhu12/math-research-public/actions/runs/47245321427/job/144747014191), completed successfully on the first push at `2d954c96a5415fd4b64622d9271e597e22425a9d`. It kept both physical mirror curves, both poles and their original arclength labels from `24607d2200f6386c25d674f78b8e094855a61c868b891e9fee205f6d5a3eb45c`. A new rational radius preserves the two endpoint values, slopes, and the original endpoint shape coefficients. The true positive-curvature frame inequality rejects this new radius at a different latitude, even with the weaker diameter-dependent curvature budget. This excludes an exact embedding with those data and its convergent realizations. A single small $C^0$ metric discrepancy does not give the required convergence of frames and curvature.

## Physical stages and costs

The job restored the original 7,646-byte mirror file and the 3,573-byte `1a786476ffdac17269d2bd3ee389cf32ad28f0e5a04b6edc2b7e31b3479a8050` receipt. At 816 working stations the two physical mirror axes, their reflections and the two poles gave 6,530 positions. The finite candidate search for a point entering a retained normal ball found largest *tested directed lower bounds* $-2.73575\,10^{-7}$ at $r=D_{\rm low}/10$ and $-2.83438\,10^{-7}$ at $r=1/4$. An actual positive directed bound would have stopped the radius search. The negative results leave the clearance of untested pairs open.

One initial linear program and seven groups of five separated linear programs changed the 52 coefficients of the common meridional acceleration. Each group tested five step fractions, for 35 working trials. At trusts $8,6,4,3,2,1.25,.75$ the fractions selected were $1,0,0,0,1,1,1$. The worst sampled working defect ended at $0.06627494074$ under $B=3.995$. Two exact rational adjustments at coefficient indices 48 and 20 restored $p(L),p'(L)$. Both endpoint coefficients were preserved, the radius floor was at least the stored endpoint value of $.55$, and the full Bernstein tests for both physical mirror curvature rows were strict at $B=4$. The two mirror displacement solves, old free bridge positions, shoulder PDE, cap and old trust steps incurred zero repeats. Outer operator time was 12,301,271,456 ns including 11,624,773,045 ns inside the entry.

## Directed checks on 1,632 independent cells

The round-trip lower diameter was $D_{\rm low}>2.41213772746914$ from real antipodal data. The final column uses $B=10/D_{\rm low}$ with outward rounding. Each positive table entry in the first five rows is a rounded-down whole-domain margin. The last row is a rounded-down **pointwise defect**, where positivity certifies exclusion.

| Test | $B=4$ | $B=10/D_{\rm low}$ |
| --- | ---: | ---: |
| $B^2-\lvert K\rvert$ | 10.188079 | 11.374910 |
| Quarter circumference minus its spatial chord | .0840160 | .0840160 |
| Scalar frame integral | 1.004112 | 1.110808 |
| Unconditional two-column frame bound | .617420 | .651000 |
| Sufficient common margin for every scalar projection | .601834 | .701782 |
| Signed positive-curvature frame defect at span 45, subcell 31 | **.08503518** | **.04349604** |

The positive-curvature frame *whole-cell lower margins* at span 46, subcell 0 were $-.096737$ and $-.054058$. The full-turn Spin lower margins at span 42, subcell 0 were $-.066037$ and $-.030006$. These negative one-sided margins alone certify no failure. It is the separate directed pointwise frame evaluation at span 45, subcell 31 that rejects both budgets.

For comparison, the first excluded radius had at $s=.00137175\ldots$ the directed values $p=.81911069587\ldots$, $p'=.03336501396\ldots$, $p''=-6.99562481844\ldots$, $K=8.54051211118\ldots$, and $f_0=2.14140151004\ldots$. With the diameter-dependent cap its unscaled normal and tangent integral columns were approximately $(-4.44631897,2.12424492,-.35958576)$ and $(.03003569,.34377942,-.06650471)$. The normalized defect there exceeds $3.45286624$. The new profile respects $p''\geq0$ throughout the first same-positive-turn chamber, as required for any candidate by the [signed all-radii bound](../results/R938-all-radii-sharing-the-two-registered-spindle-mirrors-obey-a-signed-frame-curvature-bound-and-two-end-moments.md).

## Reproducible objects

Core `6904f1f25ec2a9d4942a632d5e294a00ace22e27`, entry `7f9845ef8ad8d47177abeaa7b1956ba5579b1b76`, configuration `bd3f477cf959d0d6f3226c87a561cb04378ea9ca`, workflow `669ccea6f2ac40d899d15f365693c813b8824e27`. [Artifact 15793096414](https://github.com/Rogerhu12/math-research-public/actions/runs/47245321427/artifacts/15793096414) contains 12,806 compressed bytes, SHA-256 `536b08d472752d0a27bebe9dfec711a805902305864c569a4435956654dc7467`. The new fixed material field has 7,038 bytes, SHA-256 `6effdd182ebbd915bd7e961f22709c050fae4dc7e97318353960d9a1a2b8b57a`. The 10,272-byte summary has SHA-256 `a04bc8c36d4b42890e6f6c1054082c6878c27af9fa728ac8ddb67beb903dc79b`. The two accepted poles and mirror curves remain available as physical inputs when testing other radii. No two-dimensional placement was fitted to this excluded metric.
