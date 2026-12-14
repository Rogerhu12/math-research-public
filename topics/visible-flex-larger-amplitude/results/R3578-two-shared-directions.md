# R3578. Strict peak decreases for every fixed intermediate initial map

Fix $s$ as in R3558. Its sequence through R3514 can always be continued to R3530, with the last two drops greater than $.00347$ and $.00130$ ppb respectively. Thus the four simultaneous-resolution levels and two following improvements have five strict comparisons for **every** $s$. The same two drops finish a twelve-level sequence with eleven strict comparisons if one takes the six levels through $Y_R$ of R3526, then $Y_*,Y_{**},W,W_4$ and the two improvements. In both cases start with R3558's reversal to B, then retain the full B motions, without the new late replacements. The initial embedding, material labels, reference and time interval are fixed across levels.

Here is the sharper transfer. At a fixed material direction let $P_i$ be the signed excess over $g_i$ in ppb divided throughout by $g_0$ on that direction. Write $h=.0088s(1-s)$ and $\epsilon=10^{-9}$. Then the maximum on $g_s$ is at least
$$
 \frac{(1-s)P_0+sP_1-h}{1+\epsilon\beta},\qquad \beta=1/39.2
$$
when the numerator is positive. Conversely a common motion with absolute bounds $U_0,U_1$ on the two metrics has price at most
$$
 \frac{(1-s)U_0+s(1+\epsilon\beta)U_1+h}{1-\epsilon\beta}
$$
by R3558 and the triangle inequality on each ray. The initial reversal costs less than $.052$.

For piece 36 use [49184009331](https://github.com/Rogerhu12/math-research-public/actions/runs/49184009331), rows 1 and 4 counting from one. In the R3526 directed evaluation take $(u,r+2^{-40},q)$ and the two multipliers as follows, using the binary inputs of the script.

|law|$u$|$r+2^{-40}$|$q$|multipliers|sign|$P_0>$|$P_1>$|
|---|---|---|---|---|---|---|---|
|$X_4$|.662853|1.4032653837426687|1.04251587182182|0,0|+|.52664598|.51554525|
|R3514|.6500423175001703|1.761566788766789|1.0979134018316468|.985,0|−|.48368944|.49691976|

For clarity, pull both references back by the **same** material map $T$ at that row. Take the extremal generalized eigenvector in absolute value for the excess of the physical Gram over the mean of the pulled references, relative to that mean. Use its image by $dT$ for the fixed direction above. The discriminant and the denominator are positive in both interval calculations. The first law occurs unchanged at both fourth-level and $W_4$ witnesses.

Use $(.486563,.512074)$ for R3514 and $(.476451,.492511)$ for R3530 by R3514, R3526, R3530 and R3574. Indeed the bounds on $g_1$ cover the retained B part before adding the short joins. Subtraction gives strict lower bounds
$$
 \begin{aligned}
 .04008298(1-s)+.00347125s-.0176s(1-s)-10^{-8},\\
 .00723844(1-s)+.00440876s-.0176s(1-s)-10^{-8}.
 \end{aligned}
$$
The common deduction covers all denominator effects. The first polynomial decreases, and completing the square in the second gives the claimed uniform margins.

The earlier comparisons use R3558, or the old brackets in R3526 with $d\le\beta$ throughout in place of $\beta$. Use R3558 for the geometry and displacements. Only the six-level claim here uses the one ppm bound on all its levels. No transfer of individual accurate poses is required.

Report SHA-256

    bf241873a51904ad211114dd2ae0809b0f6d78eb3c4ddbbdaa6deeb67c4b6eb0
