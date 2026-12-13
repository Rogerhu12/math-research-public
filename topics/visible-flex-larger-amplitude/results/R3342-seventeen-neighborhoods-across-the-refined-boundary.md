# R3342. Keep the accurate two-thirds position across all nine B movies

Let $e$ be the stored nearest binary64 to $2/3$. Use the second clock of R3254 part 3 and its fourth B position $Z$. With the original material parameter and metric $g_B$ the prices in ppb satisfy
$$
 E_3>.03778555,\qquad .00811193<E_4<1/101.
$$
Use this position in **all nine motions** of R3338 and R3231. The modifications below keep every single whole-time peak unchanged, hence preserve all eight strict decreases. There are now fifteen prescribed positive clocks with identical maps on neighborhoods shared by all nine motions. On the final four the corresponding number is seventeen, of which fifteen have price below $.01$ ppb on such neighborhoods. One can also keep R3334 throughout. The two failures at $.972,1$ persist.

## Fourth position and its difference from the common endpoint

Use R3254 for both lower tests. The R3286 proof on the second set of fields gives the two signed Gram inequalities with multiplier $101\cdot10^9$ and both curvature signs at $k=3.02378$. Lower bounds after all R2658 and R2778 allowances are as follows.

Chart | Gram cells | Gram margin | Curvature cells | Stretch | Curvature margin
---|---:|---:|---:|---:|---:
Shoulder | 1234 | .00001261 | 1234 | .21753 | .0013853
Disk | 802 | .00024458 | 815 | .81784 | .36863

The common parent value $B_e$ is the R2586 first-grid position at $e$. The R3179 added increment vanishes there by the endpoint convention of piece 13 as used in R3218. R3231 retains that endpoint. None of the earlier insertions touches it. For $D=Z-B_e$ cancel the three common layers. The two remaining added fields in R3254 minus the single $(164,107,62)$ endpoint vector give $D$ exactly. Apply the R3310 vector and signed tests on the resulting common partition.

Chart | Cells | Position | First derivative | Second derivative | $M_0$ at least
---|---:|---:|---:|---:|---:
Shoulder | 848 | $.000000260$ | $.00000778$ | $.000519$ | $1.5\cdot10^{11}$
Disk | 560 | $.000000033$ | $.00000870$ | $.00665$ | $5\cdot10^{10}$

The last column tests $g_B-M_0(dD)^TdD$ as in R3090, including the disk limit. The absolute derivative bounds combine columns in quadrature and add the two Hessian charges.

[Run 49085897066 source](https://github.com/Rogerhu12/math-research-public/commit/b1cb75abe2ca952194b06322c5dba55ff4a000bc), parts 4–5 and [Run 49085897066 source](https://github.com/Rogerhu12/math-research-public/commit/b1cb75abe2ca952194b06322c5dba55ff4a000bc), parts 6–7. The first two hashes cover both the Gram and curvature tests and the other two cover the signed differences and absolute jets (SHA-256).

    a5a76df6d49c853fa6f744dcbed072cdb84b7703d3709ad7dccb2d8f324e5b06
d808ffe7feaa42fb4e1f883a06d8d41fec7b42cbcb592a439472e8da5a8890fd
    480ff754ca293e89b840e273f11145b042b2e4642c047a365f4e4fc6db8f7518
7b607ad5c477ee6cedcf1d65b70fe37fc1c8e755d49f3afc1e8bc03899df5357

## A common neighborhood across a previously refined boundary

Use exactly the R3306 cutoff with all nine actual parent motions $Y$ in the maximum defining $m$. Set $C=0$. On its support replace $Y(t)$ by
$$
 (1-s)Y(t)+s[Z+P(t)-P(e)]
$$
with $P$ of R2151. Since this is an interior shared boundary, the same cutoff applies on both sides even when the interior rational clock changes. The frozen price at $B_e$ is below $.461$ by R3227 on the **closed** piece 14 of $Y_*$. The signed difference price is below $.020$ by the table. By the chord identity and the R3306 live allowance the whole support costs less than
$$
 .461(1-s)+.009902s+.020s(1-s)+.000002\le .461002 .
$$
This includes the unmodified parents by setting the mixing weight to zero while keeping the same live bound. Every peak exceeds $.625$ by R3231 and the previous comparisons, so no maximum is lost. On the inner plateau $s=1$ the maps agree. Shrink the relative neighborhood to retain the strict sphere comparison by continuity.

For the frozen chord use $p=.00000871,q=.00666,H=401,b=.20$ as in R3278. Both ends pass at $k$ by R3006 and the new table. The lower stretch at $Z$ minus $p$ suffices. The signed loss, with the live allowance, is below
$$
 \frac{2kp^2+2pq/b+3H(p/b)^2}{8}+3\cdot10^{-8}<.0000005.
$$
Thus the increase of $.00010$ in $k$ suffices with stretch above $.199$. In the global comparison add the new bounds and the live allowance to R2742 at $B_e$ as in R3278. The position and two chart derivative bounds relative to $P$ are below $.000381,.00772,.00831$ respectively, so R2694 gives the same embedding and reach $>.3307$. All endpoint and displacement comparisons persist. For the R3310 and R3231 mixed pairs use the same frozen calculation because the endpoints agree at $e$ before insertion too. Their difference fields are simply multiplied by $1-s$, preserving the variance bounds and step estimates.
