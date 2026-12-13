# R3182. Nine accurate B positions on three simultaneous spatial and time refinements

**Same B initial sphere and metric.** Keep eleven prescribed positive positions on every level, all from the fourth column of R2718. The following nine have whole-sphere price below $.01$ ppb:
$$
 .015225383132953851,\quad81/256,\quad133/256,\quad
 .622,\quad .697,\quad .703125,\quad .776,\quad .856,\quad .951 .
$$
As in R3134 the other two, $.972,1$, lie between $.01$ and $.025$ ppb. Use stored binary64 times throughout. For the three joint refinements the maxima in ppb satisfy

Time | Coarse | Middle | Fine
---|---:|---:|---:
$[0,1]$ | $(7619.779,11750)$ | $(321.785,520)$ | $<34.39$
$[1/3,3/8]$ | $>7619.779$ | $(37.9289,81)$ | $<9.86$
$[5/8,2/3]$ | $>3134.692$ | $(321.785,520)$ | $<.54684$

All three have the R2694 displacement bounds and whole-time reach above $.3307$. Separately the same eleven positions can be used in **all six** time levels of R3134 with exactly the same six actual global prices as that result, in particular five strict decreases to a peak between $3.10349449$ and $12.19$ ppb. Levels $1,2,16,R$ have the full tube in this second sequence. No common change of initial metric is used.

## Three new insertions

Add the R3134 cutoffs at $81/256,133/256,.951$. On each support use the difference $D_i$ between the specified fourth map and the first-grid map at the knot. R2678 and R2718 give the prices of the three new maps. Apply R3134's difference and focal tests on the same $784+520$ and $1234+815$ cells. Here are upper bounds on the differential in millionths, a common upper bound for both Hessian charges combined, and lower bounds for the two R2710 signed margins at $k=3.02378$ before undoing the disk factors.

Knot | Shoulder | Disk | Hessian | Shoulder margin | Disk margin
---|---:|---:|---:|---:|---:
$81/256$ | 3.30 | 9.78 | .00816 | .00111 | .452
$133/256$ | 3.76 | 8.73 | .00522 | .0000221 | .572
$.951$ | 1.71 | 9.50 | .00393 | .0000387 | .000841

Use quadrature for the two first derivatives and addition for the last two charges as before. The stretch tests give $>.20766,.81784$. Thus R3134 applies to the entire segment and live support. In detail use $p=.000010$, $q=.00816$, $b=.20$, $h=400$. The interpolation loss $(2kp^2+2pq/b+3h(p/b)^2)/8$ is less than $.00000049$, with live loss below $3\cdot10^{-8}$. The increase of $.00010$ in $k$ covers both even at stretch $.199$. The R3134 convex coefficient argument applies without any change for the embedding budget. This also gives spatial $C^2$ continuity in time.

## What changes in the true maxima

The three knots are the right endpoints of pieces 6, 10 and 23 of R3111. At each, **every** unmodified time level agrees with $Y_R$. Hence the price at the knot is below $.84$ ppb by R3203. The R3134 live cutoff makes it less than $.86$ on the whole support at every level. By R2159 and R2506,
$$
 \|dD_i\|_{g_B}<.000017,\qquad
 10^9\|dD_i\|_{g_B}^2<.29 .
$$
The new price there is bounded by $.86(1-s)+.04s+.29s(1-s)\le .86$ ppb. The eight previous supports miss these three. The R3134 maxima all exceed $3.10349449$ by R2874 and R3107 and are therefore unchanged by the insertions.

Finally take exactly the three B paths in the construction of R3178 before its change of initial sphere. Use all eleven cutoffs. They miss the closed refined windows and the four external strips by the clock separations and the $10^{-4},10^{-6}$ cutoff widths. The coarse level is the modified $Y_2$ covered above. Both other levels on these supports are modifications of $Y_R$, so the R3166 cost of the old eight and the new $.86$ estimate fit inside both global bounds. The unchanged witnesses in R3178 prove both strict drops on each of the three time sets. The initial and terminal maps are common to these modified paths. The large intervening errors remain to be reduced.

[Run 49060829450 source](https://github.com/Rogerhu12/math-research-public/commit/14600ae994636429450846de94dceb9343d38d0c), part 2, indices $1,2,11$ of the B table. Report SHA-256

    f1bff045484da74d7271efc6ad258cdcb4dd850e9a65141662942e018be98131
