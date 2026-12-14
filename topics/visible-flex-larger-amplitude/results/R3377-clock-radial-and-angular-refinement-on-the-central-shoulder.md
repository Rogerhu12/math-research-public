# R3377. Clock, radial and angular refinement on the central shoulder

Retain the motion in R3361. On the shoulder of the unmodified piece 13 the price in ppb is below $1.371323$. Restricted to the portion used after attaching the accurate intervals it is below $1.039705$. Neither statement changes the actual positions.

[Uncut refinement](https://github.com/Rogerhu12/math-research-public/actions/runs/49215957275). Keep each R3361 direct cell below $1.33$. On the others use 1280 phase intervals at the same degree, so the factor including the R2686 allowance is below $1.020$. Use 160 radial cosine intervals and 660 angular intervals per quadrant, replacing the $1.32$ factor in R3317 by $1.131$ as justified below and replacing $.948$ there by $.988$. Indeed $e+f+ef<.012$ for
$$
 e=3(34\pi/160)^4/128,\qquad f=3(294\pi/1320)^4/128.
$$
The reserves remain $.025$ ppb at the grid and $10^{-7}$ for final arithmetic. The maximum over 1125 cells yields the stated result. Report SHA-256

    232c8e48d4121a07db25f439e50f6c3ed812723e2e9834f38ae3ba773b506dd6

[Retained refinement](https://github.com/Rogerhu12/math-research-public/actions/runs/49219769704). Use R3361's same 290 cells and keep the direct values below $1.040$ on all other cells. On the 290 use 1920 phase intervals and the same refined spatial mesh. With zero-based phase indices $j$ retain 360 through 1597 inclusive, i.e. $\theta_j\in[.58,2.61]$. The reference precedes the retained clocks, making 1239 rows in all, evaluated in batches of at most 160 plus the reference. The omitted positive-half-circle nodes lie in $[0,.58)$ or $(2.61,\pi]$, and all these and all reflected nodes have circular distance above $.25$ from every $\theta_0$ in R3361. Thus the identical Fejér window has cap $.39$ there. The new factor including R2686 is below $1.011$ by
$$
 \cos((\pi/24+10^{-6})175/160)^{-1}<1.01099.
$$
The R3179 shoulder grid reserve $.023$ applies with its 52-column allowance. Here there are only 44 columns, absolute clock sum below $8.933$, every added column a single shape after exact subtraction and the remaining row bounds as in R3361. Apply R3317 with $1.131$ in place of $1.32$ since
$$
 \sec(34\pi/320)\sec(294\pi/2640)<1.131.
$$
Use the same $.988$ denominator as above. With $m$ the resulting bound in ppb before the time charges, take $1.011\max\{.39(1.520),m+.000201\}+.000201$, again allowing $10^{-7}$ for final arithmetic. Report SHA-256

    e81474adff169b121e8536bd40d887ec275079063023010d7d857cd874d2f86b
