# R3254. Two more whole-sphere crossings and four strict failures on the same B grid

Use the B initial map and its metric as in R2718, and the third and fourth additions of R3246 with each clock's own stored coefficients. In ppb the true errors over all directions and the full closed material surface satisfy the following strict bounds. Fractions of time are evaluated as nearest binary64.

Clock | Lower on $E_3$ | Lower on $E_4$ | Upper on $E_4$
---|---:|---:|---:
$29/48$ | .17409353 | .00476111 | $1/132$
$5/8$ | .03405015 | .00652300 | $1/130$
$1/3$ | .05101265 | .04391860 |
$17/48$ | .03301701 | .02102232 |
$3/8$ | .03623154 | .01318517 |
$31/48$ | .30893246 | .16502050 |
$19/48$ | .03722759 | .00847491 |
$2/3$ | .03778555 | .00811193 |

Thus the first two clocks strictly improve across $.01$, the next four fail at the fourth configuration, and the last two need upper tests. In particular on the fifteen specified spheres consisting of the R2718 thirteen plus the first two, the third to fourth change still strictly improves every true whole-sphere maximum. Twelve of these fifteen pass in the fourth configuration. This count uses the original R2718 position at $.916$, before the successful R3230 change. The positions are compared on individual material spheres. R3246 inserts $5/8$ into the last two motions. The comparison at $29/48$ alone supplies no bound for connections.

## Computation

Use [Run 49062890636 source](https://github.com/Rogerhu12/math-research-public/commit/fdd66799db26dfbe5029aebc04867e1ac635d7a1) parts 0 through 3, each with two positive clocks. The state hashes are below. On the three common layers of R2718, evaluate their time cubics and add the $(434,284,83)$ position field from the preceding archives in the source. The fourth uses a further $(1229,768,92)$ field on the archived native knots. Use the exact dyadic position interpretation of R2678, including the constrained polar and reflection coefficients.

For $29/48$ run the R2658 signed matrix tests with $132\cdot10^9$ multiplying the Gram difference as in R3246. Both signs pass at every point of the $1234+802$ cells, with lower margins above $.00004044,.015518$. The simultaneous R2778 two-jet test at $3.02378$ passes on $1234+815$ cells with lower scaled stretches $.218,.81784$ and margins above $.001081,.45626$. These are the two combined reports of [Run 49080073778 source](https://github.com/Rogerhu12/math-research-public/commit/ae20e98e731144e75da8c8dbff31b5bfe23f5e9f). For $5/8$ use R3246 directly.

For the lower bounds use [Run 49087187893 source](https://github.com/Rogerhu12/math-research-public/commit/420cfe54cf6f5752bda4870d594e583273b987b2). At each indicated label evaluate the physical tangent Gram, including the starting one, with 640-bit balls. Write $(a,b,c)$ for the initial entries and $(d,e,f)$ for the Gram difference, in order $11,12,22$. With $p=ac-b^2>0$ and $h=dc+fa-2be$ take
$$
 10^9\frac{|h|+\sqrt{h^2-4p(df-e^2)}}{2p}.
$$
The enclosure is within $10^{-14}$ ppb of each recorded result. Each level may use its own witness. Read each decimal below as binary64 in the chart units of R3107. The order is the same as in the price table. Only the fourth-level point for $19/48$ uses the disk.

Third radius | Third angle | Fourth radius | Fourth angle
---:|---:|---:|---:
9.094947017729282e-13 | 0.0 | 1.6195524369930387 | 1.5160601163304281
1.4128711468151833 | 0.24875600193015265 | 1.5949935723424833 | 1.5410595273669518
1.4597048920816722 | 0.679187735607046 | 1.4294857869761226 | 0.7452449427042853
1.851882185109346 | 0.6121074654236341 | 1.0940275479764294 | 0.5077505378573116
1.8094458038418824 | 1.1096194692839394 | 1.2021581874700753 | 0.5285833803877479
1.9675983652974542 | 0.3158362721135646 | 1.7161373750122253 | 1.4743944312695556
1.7728975376013378 | 1.0984394242533708 | 0.9894395662276944 | 0.6702467095947148
1.9951300688486782 | 0.6009274203930653 | 1.5375627948136088 | 1.5077269793182537

SHA-256 for the four states, both combined reports and the point report in order

    f07822d6e5cdb2f8793888051b5872fcecdb4fb8752c9f1f40842cd4a6fd30fb
    5a956aea0d74b3eb2b9ef2f7dcb75232b5905c855d85bf1994cec83f936d1125
    9ede8804f68465132bcb3f9ac0ad0503ac4a17e57d5c8a16b8200563bbdb02ca
    f307433c37345ea140c755f2cfd587293363912bcffd8302c6911eb676bf0b5a
    ec835fe14de5c5babef5273de4307e3c3c1018f2a224b102eaf8396e305613ee
    99e3514881d3e0409ed575b6b91c2258b5a5aaa9883613b59b9b725dd3ff6f8d
    23cd74c5e6ce074282dba95ad59a620f557af3382cc2a7a696602e2ecda22868
