# R3387. Three more accurate clocks and a stronger early block on B

## A second version of the early block

In R3307 keep $Z$ until the very end of 4, omitting the return. On 5 use the corresponding first solve with $m=24$, $D=1$ and the same right taper as on 9. The common position at $1/6$ is then the first solve, and the right endpoint at $1/4$ is unchanged. This reduces the entire early block 3–5 below $.324485$ ppb, a decrease above $.237315$ from the old price by R3307, before the three insertions below.

Use R3307's physical fits on 5 and the same metric check as for 4 with degree $29$, squared degree $60$, clock mass below $6.021$, and 181 cosine intervals. The degree-five taper is evaluated using multiplication for its square. Use the completed geometry checks on 5 in R3307's combined run, with the same jet conventions. The two price upper bounds and geometry estimates are

Chart | Price | Stretch above | Position | Tangent | Hessian
---|---:|---:|---:|---:|---:
Shoulder | .318575 | .20860 | $4.658\cdot10^{-8}$ | $1.547\cdot10^{-6}$ | .000216
Disk | .232278 | .81762 | $2.406\cdot10^{-8}$ | $5.388\cdot10^{-7}$ | .000877

All the R3307 mixing estimates persist. Indeed the old R3179 fifth correction has shoulder tangent bound $.480$ millionths and on the disk use the uniform R3179 increment. Thus the new variance coefficient on 5 is below $.083$, and every convex weight between the old and new fifth positions gives price below $.513$ there. The geometry uses the same $p,q$ bounds as in R3307. Since all modifications are off piece 13, the full price of the resulting motion remains exactly $M(W)$.

[Metric run](https://github.com/Rogerhu12/math-research-public/actions/runs/49118422694), [source](https://github.com/Rogerhu12/math-research-public/commit/c85aca507b3372b1b6cc86f3843dd7f2cceac4bb). SHA-256 of metric then geometry reports, shoulder before disk

    64923db5d02b97b56bda32881e35babffad38d09ed910748835113d3b85bc7a8
    5d327c0c96926943e16b1c50b58b94bac1e1d3d77ec484717d9c8b11a9cdfd9d
    c9edf8cab7c41b64ed6e0449f10d9220d9a2eca54d79dfaf4f1dd310cbe0ec27
    ebe658073eb6fddc9ddd937b6781e9d938216dcafabd7916ce1162943a448d57


## Three insertions into both versions

At each of the exact binary times $1/4,1/8,3/16$ take the R2606 third position, using parts $9,16,19$ respectively. Retain the full B predictor and the $(434,284,83)$ position coefficients. Add the $(1229,768,92)$ fourth field by the R2634 solve with seven probes per nonempty interval. In each archived group choose the second position. The two nine-probe held grids give prices below $.005828,.007641,.004278$ ppb respectively. The same test on the first position of each group, $7/512,1/12,1/24$, still has samples above $.01$ ppb. We use only the second positions below.

**Signed tests over the entire material sphere.** Use the R2658 test on both
$$
 g_B\pm10^{11}(G_i-g_B),
$$
where $G_i$ is the actual physical Gram of position $i=3,4$. For $i=3$ use the R2606 sampled witness only to select a chart and radial cell. Test both signs and retain one nodal eigenvalue below $-2\cdot10^{-5}$. The pointwise test needs only the arithmetic charge. For $i=4$ use the full interpolation and arithmetic charges over the complete partition, then apply the independent R3286 curvature signs at $3.02378$. Thus the true prices in ppb satisfy $E_4<.01<E_3$.

For the third positions the first tested sign on the disk cell 478 at $1/4$ gave a nodal value below $-1.568$. On shoulder cells 576 and 652 at $1/8$ and $3/16$ the same test gave values below $-.0695,-.0197$. These are indices from zero with eight radial intervals and 256 angular intervals per quadrant. The full fourth-position checks gave the following common lower bounds over the three positions.

Chart | Gram cells | Signed Gram margin | Curvature cells with splits | Stretch | Curvature margin
---|---:|---:|---:|---:|---:
Shoulder | 1234 | $.00003348$ | 1234 | $.20895$ | $.01551$
Disk | 802 | $.08006$ | 815 | $.81784$ | $.32862$

**Differences from the original clock.** Let $D=Z-Y_R(e)$ with $Z$ the fourth position at $e$. At $1/4$ cancel the common predictor and subtract the single knot field of R2874 from the last two fields in $Z$. At $1/8,3/16$ retain the full predictor displacement in $Z$ from $P(e)$, subtract the affine interpolation of the two complete knot displacements from $P$ and subtract the remaining cosine interpolation of R2874. This uses pieces 4 and 5 respectively, with $h=8$ and unit weights in the R3310 rule. Merge the radial cells and apply the two-jet tests and signed tests of R3310 with $g_B-M_0(dD)^{\mathsf T}dD$ on the closed charts.

Take $M_0=1.5\cdot10^{11}$ throughout. In shoulder and disk order there are $848,560$ cells for the difference at $1/4$ and $1234,812$ for each other clock. The following absolute upper bounds use Euclidean combination of the two tangent costs and the sum of the two Hessian costs.

Chart | Position | Tangent | Hessian
---|---:|---:|---:
Shoulder | $4.240\cdot10^{-8}$ | $2.04\cdot10^{-6}$ | $.000256$
Disk | $2.842\cdot10^{-8}$ | $8.42\cdot10^{-6}$ | $.00491$

**Common intervals.** Apply R3306 with all parents included in the common cutoff, taking $C=0$. The three supports are disjoint from the earlier supports and from the return near $1/6$ of R3307. On these supports every parent from the original six of R2874 agrees with $Y_R$ since only pieces 8 and 13 differ there between those levels. Every later parent at $1/4$ has exactly the same center. At $1/8$ the added field from $Y_R$ is that on piece 4 of R3179 or R3307. At $3/16$ it is that on piece 5 of R3179 or the new fifth piece above.

The live new law $Z+P(t)-P(e)$ costs below $.010002$ ppb by R3306. The variance coefficient in ppb of the chord on the support is below $.15$. Indeed for a parent $Y$ on the shoulder use
$$
 \sqrt{10^9}\|d(Y(t)-Z-P(t)+P(e))\|_{g_B}
 \le\sqrt{10^9/M_0}+\sqrt{10^9}
       (2.028\cdot10^{-6}+2\cdot10^{-16})/.22477
$$
and square. This uses the R3307 bounds for 4 and 5 including the old increments and the option above. On the disk use $1.69$ millionths and $.79$ by R3179 and R3306. At $1/4$ the parent increment at the center is zero.

Thus any upper price $A\ge .17$ for the parent on a support can still be used since
$$
 (1-s)A+.010002s+.15s(1-s)\le A .
$$
In particular on the stronger block one can keep $.324485$ on the whole of 3–5. At the quarter-time join use this bound only on its left side. On the other side use the original bound off 13. For the original R3307 version use $.513$ on 3–5. For $Y_*,Y_{**},U$ use $.796$ on the affected pieces by R3227, R3231 and R3383. Their largest prices are attained elsewhere. On the six earlier motions use the previous global upper bounds. All lower witnesses on pieces 8 and 13 remain, including R3107 on $Y_R$. Hence all nine strict global decreases persist, with $W$ of R3307 as the ninth improvement. Both replacements on 13 in R3350 are unaffected. Whenever those replacements use this same exterior the price off 13 is still below $.521321$. On the last five motions in the nine-step sequence there are now twenty shared positive clocks, eighteen with accurate neighborhoods. The failures at $.972,1$ persist.

For geometry first freeze at $e$. Both ends pass the $k=3.02378$ signs by R3006, R3179, R3307 and the new tests. Apply R3310 with $p=.0000106,q=.009,H=401,b=.199$, adding at most $.000002028,.004$ to the table for the parent increment. With the live allowance the loss is below
$$
 (2kp^2+2pq/b+3H(p/b)^2)/8+3\cdot10^{-8}<.000001 .
$$
Add $.00010$ to $k$ at stretch above $.198$. The global comparison uses R2742 at $Y_R(e)$ with the table and the R3179 or R3307 position and differential increments. The position and chart derivative costs from $P$ remain below $.00039,.00783,.00834$ as in R3310. Thus R2694 gives embedding with reach above $.3307$ throughout, and both displacement bounds are retained.

Each plateau has the identical law $Z+P(t)-P(e)$ for all parents. The strict sphere tests give accurate closed intervals about the three centers by continuity. No lower bound on their widths is claimed. In the version using R3294 at $1$ and the new position at $1/4$, the old B meshes of R2862 are retained by exact equality at $0,1/2,3/4$ only. The original endpoint and quarter-time meshes do not specify the new positions.

[Fit](https://github.com/Rogerhu12/math-research-public/actions/runs/49107420228), [source](https://github.com/Rogerhu12/math-research-public/commit/7bb54a01064c8444f73a1bc0301ab6326de16d64), artifact 16677179975. [Verification](https://github.com/Rogerhu12/math-research-public/actions/runs/49118423395), [source](https://github.com/Rogerhu12/math-research-public/commit/c85aca507b3372b1b6cc86f3843dd7f2cceac4bb). SHA-256 for the three fit states then the sphere checks in chart order, within each chart in the three-clock order above, and at each clock Gram, curvature, transfer

    0bfedaf5234916a9cd5b3c573e8ea998bbb2359e85d5e756c97f0267ad97937b
    65914992265648e959ebc01f7f8fd7684a3c00656886756ad26902252b5de1ee
    5be592bce62845cdf7044e192d6a6c60cb8f1bc824ee790732c762d7ea48283f
    4e12dd1698c44b05b92f1537241411d618e4e584968f03580819199fa36e1bf3
    0ee5dec7f51688c433fc0f6daaed4de5a83692b897d3d8c0b540576e818ca65a
    4bba1fdb097a154bcef4571013f3a023ce265a56ebeffdccf359f116df0d8c5e
    9c678a0867da15cf1596d1d46a8689cf1252a57f0f60391a053d9c044497cfb1
    b26f303ecb23e766451e3fbd67318f5ea5b97e66d3b146342b8a957cf85a17eb
    10f1f02052d6a29c12240766ebb2cf38f8e1210088c2e8a55fb3e1a946ca9c27
    64b5571c8e5998fd8da7e9eb8ec65bd85843441f9cb9320ef5e72a5c0f016228
    e5dafeac7d6966e5a4189cd9d82c5f3609b0aa4ea32172064a3380379e88a100
    2dd4c245a4742d67e23cf373407edabb211ed2df9cb7932bc9a79cbbc51162a9
    33b6a4db748c8a20ca793e2a3034cf30223c66ee5b2290dbb29af79b39af93a7
    3e5bba4d3760d537bd7e312ea87efb814ec35fb9ee44f07e3dbd11c66209d10b
    549da1338cb622669b0be76dcd7bf835dcc809acab351db787191a0ce048303d
    400f1d3f054f9ba3375e177e6a52743004e285064b734e6a00f0c891f8143cac
    e6e331650fdf2df7eb6b80524b77b73f79c4aea440424e6b1fbd457eeb955bd1
    78ef1163261d8aebaad0432e4572bfd76c90f2191448c60f8f393a7f3db5048d
    52f2fee0182bc67909fefff2a8e23cd018d7dc0c7d4929692790f137840c9826
    4834b8a9f79748d8456b8b8ab245fd149e6353e44d4bc45194a733081df0fe6a
    3ea228b82170a750354d3ac3fd35fe8dfbc7bc5590bd0a500511927b816cdcd0
