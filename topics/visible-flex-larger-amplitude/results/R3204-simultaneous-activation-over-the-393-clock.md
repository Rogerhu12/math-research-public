# R3204. Simultaneous activation of the large residuals along the 393 clock

Use the spherical material scalar and projected tangent correction of R3188 on $P$ with the same fixed $g_*$. Retain its fourteen original coefficient vectors at knots 13 through 26 for the proposal stage. The former contact at knot 27 is now free and a second group of knots includes the former contact at knot 190.

## One field per knot shared by both incident intervals

Start with knots 9 through 35 and 184 through 197. Use the 377 remaining-interval records of R3188 after taking the larger recorded price wherever a refined replay is available. In descending order of this price at interval $j$, add the knots $j-1$ through $j+2$ clipped to the interior clocks. Stop when the next price is below $.60$ ppb or the set has reached at least 91 knots. Fill singleton gaps in a final pass. Assign zero to the other knots. The affected intervals are exactly those meeting at least one selected endpoint.

Solve the new static systems in successive groups starting at the first unsolved knot and including all unsolved knots no more than eight indices later. Freeze the sparse normal matrix using the central selected knot of a group and update the right hand side by the actual second-form difference as in R3188. Use the same 64 steps, tensor space, initial tangent projection and complete scalar polar jet as there.

Before saving the vectors carry out one additional size test on the level-two mesh with two shifts at phase $.782$. At each knot, including the original fourteen, record the maxima of
$$
 |V|,\quad\|dV\|_{g_*},\quad |h|,\quad\|dh\|_{g_*}
$$
in nanounits. Use the minimum of one and the ratios of $(18,94,94,20000)$ to these four measurements enlarged by $10^{-10}$, rounded down to a multiple of $2^{-24}$. This choice is made once for both incident intervals. Use the saved products as binary inputs to any subsequent geometry check. This gridded size screen is a proposal step.

## Rebuilding the entire time path

Use the exact degree-nineteen expression including both gradient squares from R3188 over each affected interval. For the direct comparison differentiate the physical normal graph and the changed label map at time fractions $0,.21,.5,.79,1$, using the latter Gram in the denominator. On all unaffected intervals the same relative metric residual has degree twelve. Their replay keeps all thirteen controls, with no subdivision in time.

For affected intervals use the shifted $(293,143,.513)$ grid and the level-two partition with three shifts at phase $.379$. For the complement use $(128,64,.349)$ and repeat the largest eighteen rows on $(391,184,.793)$. Include the two earlier control contacts $(1.8412680350122537,1.008742955178386)$ and $(.023134275446070218,.17975412537773428)$ among the added coordinates of both kinds of grids. The program checks disjoint coverage of all 392 intervals. It compares an input maximum, the maximum using the degree-nineteen controls on the affected intervals, and a maximum using the five direct samples there. Both new columns use the degree-twelve control prices on the complement.


## A finite spatial comparison over all 392 intervals

The [program](https://github.com/Rogerhu12/math-research-public/commit/974979cb10aabc97d4eed003930dfc20128c432c) ran in [job 150999332836](https://github.com/Rogerhu12/math-research-public/actions/runs/49088474297/job/150999332836). The six selected knot ranges are
$$
 9\!:\!36,\quad144\!:\!157,\quad170\!:\!180,\quad184\!:\!197,\quad
 201\!:\!211,\quad219\!:\!231,
$$
including both ends. These are 91 selected knots, **97 incident intervals** and **295 other intervals**. Selection allows the zero vector if the static search finds no improvement. The screen on the selected fields did not reduce their sizes. Its four measured maxima are below $3.344,68.221,49.406,2492$ in the order above. The maximum over the other intervals is below $.808152$ ppb after the repeat on their eighteen highest rows. The largest repeated value occurs at the common endpoint of intervals 141 and 142.

Here are the recorded maxima rounded upward in ppb. The two columns for each grid use its 97 incident intervals and the same price on the entire complement. The first column of each pair uses all Bernstein coefficients, the second the five direct comparisons on each incident interval. The first row uses the original degree-twelve controls throughout. The multipliers scale **both** the height and the tangent correction at every selected knot.

Multiplier | Shifted controls | Shifted samples | Partition controls | Partition samples
---:|---:|---:|---:|---:
0 | 1.492808 | — | 1.492808 | —
.25 | 1.238977 | 1.238430 | 1.236427 | 1.235885
.50 | 1.038971 | 1.030131 | 1.033913 | 1.026089
.75 | .931636 | .909058 | 1.070424 | 1.070424
1 | .917537 | .893847 | 1.232116 | 1.232116

The **half step** gives the smallest joint control maximum of the four positive steps here. In particular the complete set of time intervals gives a finite spatial control price below $1.038971$ ppb at this step. The larger step would be preferred on the shifted grid alone. At full amplitude on the partition grid, intervals 190 and 191 give $1.2321157585$ ppb to ten decimals in the control comparison and $1.2321157713$ ppb in the direct comparison. On those very intervals the original control prices are below $1.076095$ and $1.029127$. Thus the maximum on the tested sets can fall while some individual later intervals get worse.

These are binary64 comparisons. The Bernstein calculation includes every time on a given interval for the polynomial test at the selected spatial labels, up to numerical evaluation error. The five direct comparisons only sample time. The two spatial grids miss different large values, as the table shows. Neither supplies an enclosure between the spatial nodes. Even at a node the polynomial comparison needs the R3208 transfer and the corresponding geometric hypotheses to bound the final smoothed and relabeled motion. The table proves no whole-sphere bound at these prices, no strict decrease of the true supremum, and no claim of convergence to $.01$ ppb.

Artifact 16673600405 contains the following files with their SHA-256 values.

* `wide-393-correction.npz` — `2640ddce37106021f4db379857c104efd948d10d9ba4e3b50200e34144f6072b`
* `wide-393-held.json` — `19de9cf79145b6a7302a66617cfd3228a274dc537033055c90a9320ea4c9e1e4`
