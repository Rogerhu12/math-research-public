# R3236. A complete two-chart price for the recovered fifteen physical intervals

Use the physical Cartesian path of R3220 with the unscaled $P$ of R3116. Write $I=[t_{12},t_{27}]$ and $U$ for the added position, vanishing at both ends of $I$ and off $I$. The fourteen unattenuated arrays have the same archive digest as R3144. At each knot use the product of its certified R3220 dyadic multiplier and the chosen numerator divided by eight. The products with the original array entries are interpreted exactly. This common multiplier is used in both incident intervals. Neither the initial metric nor the two terminal maps are changed.

## Coverage

Apply R3196 over the full common subdivision. On the shoulder the closed strips include the native breakpoints, the three correction knot sets, every tensor breakpoint and the two waist cutoff faces. On the disk the entire inverse construction is repeated, including the regularized polar row, all 497 verified inverse strips and the clamped meridian supplement. The disk and the shoulder meet on their entire common boundary. Each strip includes every one of the 72 longitude spans with their reflections. Each temporal interval is treated separately using the actual degree-six spatial coframe and degree-twelve Gram. Keep both signs of the latter over all tangent directions.

The arithmetic allowances are as in R3196. In the verification of the added field the same physical coefficient, derivative contraction and polar factor size tests are required anew. Every coefficient test therefore includes the new larger multipliers. The modal reconstruction uses radial order $2d$, time order 12 and angular order 28, with respectively $2d+5$, 17 and 37 nodes. Each order here is the degree reproduced by the filter, not the number of modes retained. The fixed reference multiple in the normalized comparison is $1.38$ ppb.

For the final subdivision let $A$ be the greatest evaluated signed eigenvalue over the initial modal grid on a box, $e$ the uniform reconstruction allowance, and $c$ its stopping threshold. Inconclusive boxes use the larger of $c$ and $A+e+.0005$ to choose the list of cells for subdivision. This does not discard the values on the other cells. We retain the maximum of all unsplit interpolation estimates and the new estimates on each refined block. Each block can stop as soon as the old upper estimate lies below the larger of the updated threshold and the current grid price plus $.0003$. All such early exits return an actual upper estimate, regardless of the threshold. Refinement uses factors 2, 4, 8 and 16 in the modal variables. Finally take the better of this upper estimate and the unsplit whole bound, and return to the original metric by R3148.

## Simultaneous price for all smaller amplitudes

Write $E_I(Q)$ for the supremum of both signs of the relative Gram error of $Q$ over $I$ and all labels and directions in ppb. For $g_*$-unit $\xi$ write $G_s$ for the signed expansion error of $P+sU$. Then
$$
 G_s=(1-s)G_0+sG_1-s(1-s)10^9|dU(\xi)|^2.
$$
Since the R3216 unscaled R3144 library has differential at most $3429$ in nanounits in the $F$ metric, the coefficient of the last term is bounded by
$$
 J=(1.00001\cdot3429)^2/10^9<.01177 .
$$
This applies to every physical time using convexity of the norm. The R2300 witness at knot 19 gives $E_I(P)>1.49281027626$. Hence an upper price $u$ of $E_I(P+U)$ gives the uniform comparison
$$
 E_I(P+sU)<E_I(P)-s(1.49281027626-u-.01177)
 \qquad(0<s\le1).
$$
The signed expansion direction needs no variance charge. The positive contraction direction uses the displayed allowance. The verification computes the difference on the right using exact rational conversions and downward rounding.

Outside $I$ the new motion is identical to the old one. If $w$ is an upper bound on this common exterior price, then $E(P+U)\le\max(u,w)$ on the entire motion. In particular an exterior bound below the old witness converts the regional comparison to a global one, using the smaller of the displayed gain and $1.49281027626-w$ as the coefficient. The update has the reach and terminal witnesses from R3216 throughout, independently of this comparison.


## Complete comparison

The first [run 49103891532](https://github.com/Rogerhu12/math-research-public/actions/runs/49103891532) at `3a9d064d6ac55b1e4526bd7572cbe083bdc36f33` completed both disk workers and the even shoulder worker. The odd shoulder worker stopped at a containment check. On strip 401 the floating midpoint of two successive breakpoints near $1.6$ leads to the index 176, whereas the entire closed strip belongs to interval 175. The recovery uses comparisons with the left endpoint and checks both closed ends. It verifies all odd shoulder memberships, including those in the 191 retained rows, and completes the remaining 209. The retained file from artifact 16680501763 has SHA-256 `af0ec630af3c76f551b2cb4ee92152bfa46cc0ac82a1dc2c3efede17e0f8f675`.

The [reduction](https://github.com/Rogerhu12/math-research-public/actions/runs/49125180160/job/151140843578) at `237c702aa6ba245ec71e105aea0e882f1669fce9` verifies that both parity classes partition each chart, including every interval on each strip. The resulting upper estimates in ppb, rounded upwards, are

Chart | Strips | Contraction | Expansion
---|---:|---:|---:
Shoulder | 800 | 1.380489 | 1.380495
Disk | 497 | .959369 | .799812
Whole sphere | 1297 | 1.380489 | 1.380495

The shoulder contraction estimate comes from interval 21, the expansion estimate from interval 23. This order of estimates depends on the stopping rule. It does not locate the actual maximizing direction.

The actual restricted supremum falls by more than $.10054536s$ ppb for every positive step by the preceding variance comparison. For the whole motion use $w=1.405964$ from R3184. In particular,
$$
 \begin{aligned}
 E(P+U)&<1.405964,\\
 E(P)-E(P+sU)&>.086846s,\qquad 0<s\le1 .
 \end{aligned}
$$
These statements cover physical time, both material charts and every initial unit direction. R3104 also gives $E(P_0+U)<1.406130$ for the native background. The price is still much larger than the requested tolerance as an upper estimate.

[Artifact 16683454619](https://github.com/Rogerhu12/math-research-public/actions/runs/49125180160/artifacts/16683454619) contains `early-signed-prices.json` with SHA-256 `c0ccbfebc05c4f525533d0816b006b8342973bb3381dee402f9159a391b625d7`. The four input SHA-256 values indexed by chart and parity are

* Shoulder even — `0e22f320fa16a09843560d28cb1cbad38c9dc95c974d31eed4c45cf19c570250`
* Shoulder odd — `fde48a1ca6d475906debd34c6a8289187ac3fef323cf7a1b692ced9a18bb4dba`
* Disk even — `420ff760c0f198f6a211f828f21e1061f944094decf1a27631d7da7c466ce52c`
* Disk odd — `d81bd19b8e77229d3692f6bf161dc4a05427ba6fbb825725099726f47c71867e`
