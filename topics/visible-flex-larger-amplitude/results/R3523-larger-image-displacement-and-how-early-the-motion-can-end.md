# R3523. Larger image displacement and how early the motion can end

For an embedding family equivariant under the three coordinate signs, the optimal material alignment of two frames is identity. Indeed each image coordinate can vanish only on the corresponding material mirror by injectivity. Thus for corresponding points $x,y$ the products $x_i y_i$ are nonnegative by continuity. For orthogonal $Q$ and translation $b$ average the squared registration error over that sign orbit to get
$$
 |x|^2+|y|^2+|b|^2-2\sum_i Q_{ii}x_i y_i\ \ge\ |x-y|^2.
$$
Maximize over labels. The problem takes one frame to be the initial one.

**Two chords.** Write $x$ for the positive first-axis waist radius. Put $d=2\sqrt{y^2+z^2}$ at zero-based shoulder knot 299 and angle $\pi/2$, using one point at one clock and its central inverse. Thus $\delta_{\rm mat}\ge|x(0)-x(t)|$ by the waist chord and $\delta_E\ge(d(t)-D_0)/2$ by the diameter Lipschitz bound for Hausdorff distance, both after arbitrary rigid motions.

Strict lower bounds, using the binary64 clocks for $P$ of R2118 and the B chain of R3398. 

Frame | $x(0)-x$ | $d$ | $\delta_E$
---|---:|---:|---:
$P(1)$ | .664999 | 3.573430 | .133315
$P(.9943)$ | .661391 | 3.572628 | .132914
$W_4(1)$ | .664999 | 3.573144 | .133103
$W_4(.9943)$ | .661391 | 3.572341 | .132701
$Y_R(.9943)$ | .661391 | 3.572341 | .132701

Use $D_0<3.3068$ for $P$ and $D_0<3.306938$ for the B levels. Thus one may **cut every level at $.9943$** and linearly rescale that fixed interval to $[0,1]$. This preserves the geometry, material amplitude criterion, positive image displacement and all eleven strict whole-sphere decreases of R3398. The four earlier R3431 meshes remain valid for the last level after dividing their clocks by $.9943$. The old final mesh belongs to the uncut version. Convergence to $.01$ ppb remains open.

Indeed on piece 25 off the two R3306 supports the first six levels equal $Y_R$ by R2874 and the next six equal $Y_*$ by R3179 and the later replacements. Both supports have radii at most $.0001$. At $1$ take the R3294 frame for $W_4$. The first five peaks exceed $125$ ppb so cannot lie on 25, where $Y_R$ costs below $16.2$ and the late insertions cost below one. For $Y_R$ the lower witness of R3107 on 13 survives. On the next three levels use R3227 (piece 25 below $.415$) and R3306 (terminal support below $.56156$), below their lower bounds $.844$ or higher. For the last three levels R3398 puts the peak on 13. The full and cut chains are separate, each with one fixed metric and time range. No descent is counted between chains.

[Run 49143761656](https://github.com/Rogerhu12/math-research-public/commit/34236dcce3d7560099f3be35552349525185597c), part 0, CUT_PROOF, SHA256

    330d0f3937fa093e85e47e278a45fcf14f5d04478233bcae32ca7a64840b8875

Evaluate the native positive Bernstein quotient at the two knots, then add R2151 spectral, R2742 secant and degree-eight interior and R3179 corrections in that order. For the last correction interpolate at degree 32 the not-a-knot cubic through the seventeen cosine nodes of the first field, all in Cartesian coordinates. At $1$ take the R3431 recipe for the live frame instead. The four columns are native, R2151, $Y_R$ and the last level. The program encloses each reported quantity to $10^{-14}$ with 640-bit Arb.

## Can another label allow an earlier cut?

For the native R2118 motion, even allowing **any two clocks** before and including $T$, the maximum point displacement is below

$T$ | .972 | .99 | .993 | 1
---|---:|---:|---:|---:
Upper | .647431 | .658685 | .660575 | .665004

Diameters exceed $3.305159$ throughout and $3.32554,3.36426,3.39952$ after $.05,.15,.25$ respectively. Thus reaching the amplitude forces the initial native time below $.05$ and some other time above $.993$.

More generally assume a continuous native clock $\tau$ and pointwise material distance to the frame at $\tau(t)$ at most $\epsilon$ after a separate rigid registration for each $t$. Charge $2.4\epsilon$ against the gap to $.2D$, allowing $2\epsilon$ for the pair and $.4\epsilon$ for initial diameter. For $\epsilon\le .0056$ the initial native time must be below $.25$ and some time above $.972$. For $\epsilon\le .00097$ these sharpen to $.15$ and $.99$. Even folded clocks must traverse the intervening intervals.

[Run 49142849103](https://github.com/Rogerhu12/math-research-public/commit/28e5c38dc2272d819ed9fa3c242516e184b14549), part 0, MATERIAL_CUT, last list first entry and first scalar after the clock. Report SHA256

    664894124db2fb7c54d37875bd8f6d15079012972de794b14b40ea3d006bdc62

Use the positive rational Bernstein controls on each time subinterval (polarize the 25 factors at its endpoints), radial quintic Bernstein controls and a 512-cell angular quadrant with step $h=\pi/1024$. Apply $H=I-\Delta^2/6$ on angular samples by sign reflection. For each radial control and angle take the coordinate box over all preceding transformed time controls, including the current interval. Its diagonal bounds every transformed difference there by time convexity. Radial convexity extends that norm bound. On the full period $H^{-1}$ preserves positivity and constants by the minimum principle. Cubic interpolation between nodes is convex in raw and transformed samples, since the weights on the two transformed values at fraction $s$ are $s(1-s)(2-s),s(1-s)(1+s)$ and those on the two raw values are $(1-s)^3,s^3$. By Bernstein on scalar projections the error costs at most $3(25h)^4/128<8.2\cdot10^{-7}$ times the true maximum. Divide by one minus this factor. For the diameter lower bound take a knot and one angle per time subinterval and project its unfiltered time controls on a single unit direction, doubling the minimum by inversion.

Charge $10^{-7}$ absolute before angular extension. The trig tables and time weights have entry errors below $10^{-13},10^{-15}$ by 640-bit Arb. In binary64 each radial component combines at most four terms with scaled jets below 100 including both seam contributions. The subsequent sums have 26 time and 13 angular terms. Even allowing $10^{-13}$ relative per product path through these sums and the three-point filter (fewer than 200 roundings), the absolute sums with time mass one and filter mass $5/3$ give below $3\cdot10^{-9}$ per coordinate including table errors. This covers the box subtractions, norms and projections within the stated charge, with unit direction normalization error below $10^{-13}$ and negligible additive underflows.
