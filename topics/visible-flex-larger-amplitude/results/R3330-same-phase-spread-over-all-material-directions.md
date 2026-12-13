# R3330. Bound the optimal time-dependent scale on the sixteen-position B motion

In ppb on the **entire** final B motion of R3310, call the true peak $M$. Then
$$
 1.2227714<M<1.348765.
$$
Even if arbitrary positive spatial similarities at each time are allowed, relative to the **same** $g_B$, the smallest possible whole peak lies in
$$
 (1.2119834,1.3357).
$$
This minimum is attained by a continuous choice preserving all sixteen prescribed neighborhoods, the endpoints, displacement witnesses, and thickness. It is a bound on a restricted device for refining a fixed motion. A genuine retuning of the spatial coefficients is needed. In particular strict improvement does not follow just by comparing the upper bounds.

## Coupled phases

Use piece 13 as in R3318. [Run 49101841597](https://github.com/Rogerhu12/math-research-public/actions/runs/49101841597) and [source](https://github.com/Rogerhu12/math-research-public/commit/a587c7b1df7d78d38c87d3512bcdfa89e731103e) use the R3318 paired array, with 548 shoulder cells, 961 common phases and six entries for each such pair. Read PAIRED_RANGE. The report SHA-256 is

    a73ffdd88bd196e811efff048da46d097c59a34aee1a17eacddafe0db52e615e

Write $P(t),N(t)$ for the spatial maxima of the signed squared-speed errors in the two signs, including all $g_B$-unit directions. They are continuous. On a retested cell write $d=k+2\cdot10^{-7}<.013413$ with $k$ from the original R3179 shoulder test. For the initial metric in the test frame, $\|G-I\|\le d$ on the grid and $\|G-I\|\le b=1.32d$ on the cell. At a phase node and in that cell, write $p,n$ for the raw maxima of the positive and negative signed residuals in the test frame, without sign truncation. At a positive numerator, $(p-.013)/(1+d)$ is a lower bound on $P$, and similarly for $n,N$. This uses just a single raw direction at the test location, including the measurement allowance of R3318.

For upper bounds put $h=(p-n)/2$. Norm the residual matrix $R-hI$ in the test frame. Subtraction of this constant leaves all approximating spaces and tails unchanged, including the reflections at quadrant boundaries. The R3275 product rule reproduces it. Returning to $R-hG$ costs at most $b|h|$. Thus use
$$
 q=\frac{r((p+n)/2+.013 w)+.002+b|h|}{1-b},
 \qquad P_{\rm cell}\le q+h,\quad N_{\rm cell}\le q-h.
$$
Use $r=1.32,w=1$ on raw data and $r=1.013,w=1.935$ with $p,n,h$ recomputed from the filtered data. Take the smaller upper bound for each sign **before** maximizing over cells. These operations use the spatial estimates only. The displayed decimal inequalities below allow more than $10^{-8}$ ppb for reduction roundoff on numbers of size below ten, with all divisors above $.98$.

Over the retested cells the phase-node upper bounds are $1.302180,1.275330$, respectively. The maximum of the half-sum **at a common node** is below $1.288755$. On all remaining cells use $.779$ including the disk, by R3318. If just one extremum comes from the latter region the half-sum is below $(1.302180+.779)/2$. For any two material directions, at possibly different material points, take half the difference of their errors. This again has the same rational phase bound, with factorization remainder at most $.000202$ ppb. Applying the R3179 phase test as in R3318 and then taking the supremum over the pair proves
$$
 (P+N)/2<1.036(1.288755+.000202)+.000202<1.33561.
$$
These are statements for the unmodified piece. Outside this piece or on inserted supports one can use the full absolute price $<1.156$ of R3318 instead.

For lower bounds on the unmodified piece the raw readings yield $\max P>1.2227714$ and $\max N>1.2011957$. Independently the maximum of the half-sum of the **two node-wise lower bounds** exceeds $1.2119835$, at the phase printed as $.024204938240371603$ (the phase angle in the R3179 clock, not physical time). The insertions do not remove these witnesses. Indeed on the old side of each support of this piece R3306 and R3363 bound the unchanged background below $.562$, including the live drift where it is frozen. At the stated common node at least one of the two signed magnitudes exceeds $1.2119835$.

## Exact minimization over scale

Put $\epsilon=10^{-9}$. At time $t$ a multiplier $a>0$ on squared speeds gives the two extreme prices
$$
 aP+(a-1)/\epsilon,\qquad aN-(a-1)/\epsilon .
$$
The first is increasing and the second decreasing. Equating them gives
$$
 a_*=(1+\epsilon(P-N)/2)^{-1},\qquad
 m_* = a_*(P+N)/2 .
$$
The pole, arbitrary rotations, translations and orientation changes require no additional cases. Since $\max(P,N)<1.348765$ and $P+N\ge0$, we have $|a_*-1|<1.35\cdot10^{-9}$. The bounds above give the claimed interval for $\max_t m_*$. Let the weight on $a_*$ rise linearly in $\max(P,N)$ from zero at $1.16$ to one at $1.20$, clamped at the ends. Interpolate with $1$ and use the square root on positions. During interpolation the maximum is at most $1.20$ by convexity. Hence this cutoff realizes the same global optimum. It acts only on the unmodified part of piece 13. There R3179 gives reach at least $\min(.3308,1/3.02378)$ before scaling, sufficient after multiplication by $1-1.35\cdot10^{-9}$. Elsewhere use R3310 unchanged. This proves the assertions without claiming a new level of joint refinement.
