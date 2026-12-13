# R3354. Use the same three thick motions to decrease the peaks on five domains

For the same R2698 initial surface, $g'$, material coordinates, and **one triple of entire motions** on $[0,1]$, there are two strict drops of the actual error in each row of the table. Units are ppb. Let $I$ be the full enlarged R3217 closed interval, with left end $t_9-2^{-51}$ and right end $.731015625+2^{-34}$. All clocks have their original stored interpretation.

Closed domain | Coarse | Middle | Fine
---|---:|---:|---:
$[0,1]$ | $(7610,11760)$ | $(312.18,530)$ | $<20.18$
$[1/3,3/8]$ | $>7610$ | $(28.32,91)$ | $<17.85$
$[5/8,2/3]$ | $>3125$ | $(312.18,530)$ | $<8.53$
$I$ | $>182.4$ | $(2,26.2)$ | $<.01$
$[.972,1]$ | $(3.471223,21.51)$ | $(.55384,2.15)$ | $<.409$

The terminal drops exceed $1.321223$ and $.14484$ ppb. Use the three material spaces $(164,107,62),(244,142,69),(434,284,83)$ and degrees $4,8,16$ for the terminal interval. Together with the first two windows this gives three disjoint closed regions of simultaneous spatial and temporal refinement. On $I$ it suffices here to change the central time polynomial as in R3178. Each level keeps all twenty-four positive maps, the unchanged original initial and final maps of this construction, embedding, continuity in spatial $C^2$, reach $>.3307$ at all times and both R3082 displacement bounds. Only the fine comparison interval $I$ is asserted to be accurate among the five full domains.

### The middle terminal map

Use R2918 FixedLate part 1 with its own endpoints and seven interior fields as in R2990. The unmodified motion $V$ over the entire interval passes both signed curvature checks by R3238, including all $1044+669$ interior cells. At $e=.972,1$ use
$$
 D_e=X_4(e)-V(e)
$$
where $X_4$ is the prescribed R2846 position, **on the R2698 input**. The difference is computed by subtracting the stored middle endpoint correction from the last two increments in that position. Use the R3238 endpoint test with exact common radial partition. The columns are upper bounds on position and on first and second derivatives in the R2830 regular frames. In the last column the signed test $g'-M(dD_e)^TdD_e>0$ passes at least at the indicated $M$.

Clock | Chart | Cells | Position | First | Second | $M$
---:|---|---:|---:|---:|---:|---:
.972 | Shoulder | 892 | $.000000014$ | $.00000109$ | $.000236$ | $4\cdot10^{11}$
.972 | Disk | 592 | $.000000038$ | $.00001005$ | $.00425$ | $1.5\cdot10^{11}$
1 | Shoulder | 892 | $.000000021$ | $.00000134$ | $.000259$ | $4\cdot10^{11}$
1 | Disk | 592 | $.000000033$ | $.00000900$ | $.00416$ | $1.5\cdot10^{11}$

[Run 49056865976 source](https://github.com/Rogerhu12/math-research-public/commit/da5fecd5f97220cb19054d8dffe15dc245aed73a), parts 4–7. FIELD_RATES report SHA-256 in this order

    7eed5849ac8b2a5c65a3b6e11342a9fb6b8f1ce9abc9d81ef4069830b7f585fd
75d13c336ba9fbe2b06b485ad0d79e6eae39931a7d6d2864094ea46af28e5ffd
2bc4088cc9fb9f17339dabad1706e25d11ff56560f6814a14e73d97032ade849
8558456331835868004c8ab18023fb654a92eadf868db6f73433eb8cd8fcaf53

At both ends use precisely the R3126 cutoff $s$ and position $V(t)+sD_e$, retaining $V$ off the supports. All four rows meet the same R3126 thresholds $4\cdot10^{-8},.0000105,.0045$. Thus R3238's proof applies with the endpoint curvature tests, the frozen chord loss below $.0000006$, the live allowance $3\cdot10^{-8}$ and $k$ raised to $3.02388$. The interior position bounds are the middle ones in R3238 and remain within the R2694 comparison after the addition. The whole price is bounded by
$$
 (1-s)2.15+.022s+s(1-s)/150\le2.15
$$
using R2990 on the unmodified portion and the live allowance at the prescribed endpoint as in R3126. At $.9886203333333333$ the R2918 witness remains unchanged since the time distance to both ends exceeds $10^{-6}$. This proves the new open price interval.

### Same three motions

For the exterior use R3217 with the coarse and middle joint motions of R3178 and the last fine version of R3218. On the central interval $[.697,.703125]$ take their respective linear, quadratic and quartic laws. The enlargements of $I$ are already accurate on all three levels. For the terminal part use R3238 on the coarse level, the construction above on the middle and R3126 on the fine level. The attachments at $.972$ give exactly the same prescribed position on both sides. The three terminal bounds fit the corresponding whole-time estimates and the other lower witnesses lie outside this region. Thus R3178, R3218 and the compatibility statement of R3217 prove the other rows without inferring a strict decrease by comparison of upper bounds alone.
