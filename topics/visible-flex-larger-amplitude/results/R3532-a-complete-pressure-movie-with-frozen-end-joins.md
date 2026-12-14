# R3532. A complete pressure movie with frozen end joins

Keep R3524 with R3719's actual pair. Elsewhere take R3442's fine base and add the physical increments from [49207350575](https://github.com/Rogerhu12/math-research-public/actions/runs/49207350575). Use R3516's interpretation on the three consecutive blocks of integer knots through knot 61, interpolating the increments linearly. Freeze the base position at knot 61 on the first half of the last time interval and decrease this increment linearly to zero. Traverse the last R3442 arc without increment on the second half. Knot 18 agrees in both blocks and increments agree with R3524 at 0,36,38. On 35,38 omit the linearly extended high field of that fit. Instead compress each of these base arcs with its increment into the outer half of its time interval. On the remaining inner halves take straight segments at fixed base clocks 36,38 respectively, keeping the common increment.

[Transfer](https://github.com/Rogerhu12/math-research-public/actions/runs/49210688339) uses R3516 on every exterior shoulder through arc 60 in R3442, including R3094 on 20,21. Where the margin after transfer is below $10^{-6}$ on 73 strips, [repeat](https://github.com/Rogerhu12/math-research-public/actions/runs/49213471834) R3442 with finer subdivisions at the **same** $k$, keeping the original derivative bounds and recomputing the signed margin. These margins less the same losses exceed $.00223$. Discard the separate tests on arc 61. Its omitted increment could not be paid by this absolute test. The test on arc 60 covers the entire frozen segment at knot 61 by monotonicity in the increment. The disk is unchanged. Position and regular derivative increments are below $6.986\cdot10^{-9},9.977\cdot10^{-7},2.917\cdot10^{-7}$ respectively.

On the two frozen segments at 36 and 38 the increments cancel from endpoint differences. Use regular first and second jet bounds $.000535,.0091$ by R3346 at 36 and the sum of R3090 and R3342 at 38. The differential gap in B units is below $.000041$ by R3346's entrance multiplier and by adding $\sqrt{1.270001\cdot10^{-9}}+\sqrt{.020\cdot10^{-9}}$ at the exit. Old endpoint prices are below 10 ppb by R3438, R3246 and R3342. The R3524 increments cost below $.000004$ in relative tangent norm by R3522. Thus the entire chord has relative stretch above $.9999$ and the gap in segment units is below $r=.000042$. With Hessian cap 401 as in R3346 and R3524 the R3363 loss at $k=3.0238$ is below
$$
 (2k(.000535)^2+2r(.0091)+3\cdot401r^2)/8<.0000006 .
$$
Stretch above $.199$ pays this at $3.02388$.

Over R2151, R3442 and R3719 with these increments give position and regular derivative errors below $.000381,.00771,.00831$, also on chords by convexity. Hence R2694 still gives normal error below $.0341$, positive support surplus, embedding and reach above $.3307$. The same comparisons give $D<3.306939$, $\delta_{\rm mat}>.66288$, $\delta_E>.06458$. The paths are continuous into spatial $C^2$. Metric refinement remains open.

SHA-256 for the three states, transfer and fresh signs

    bf7bfabb76dedccd79f7e4c82617efd9904eef74911a476d99796e75bcafbf98
    50d6f87e673e35294ed9a4c2597977fcac1f8a602d4d5b3b91f8967a93174c3f
    0f7d1ea47b2594137ce99b9ac010cbc5fdc00bc923e6f5bf390dfec228ecafd5
    357f33535eb58d978a14152852885f16e107aab3f3786404acdee53bbd431d35
    50dfafbdb1de862c2a6efa5ffc21af3fdd64cb8511e01a3badac7be1036db758
    773f5620258adf3f30c1c0c62fa48a690aa53c1f679e0fb3bd4968404fd33878
    33e156d59a32430995fef055a2ee7f26e8c46d469c0fb3949cdde786466f6b09
