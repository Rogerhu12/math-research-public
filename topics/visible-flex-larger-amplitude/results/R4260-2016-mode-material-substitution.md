# R4260. A 2016-mode material substitution

On R4164's three pieces the angular cutoffs can instead be
$$
 n=96d,\qquad d=21,23,25
$$
in order of activation. The price cost relative to each untruncated graph is below $.0016$ ppb. In particular R4216 holds as stated with $n=2016$ on 33, including its strict comparison through $.005$. This is an alternative implementation at the same refinement level.

For any component or vector $f$ of the new graph fields let $D=\partial_x^a\partial_q^b$, $a+b\le2$, $s=6-b$. The uniform error in $Df$ from truncation is bounded by
$$
 \|Df\|_\infty\sqrt{1+192/(2s+1)}
 \left(d^{-s}+d^{1-s}/(s-1)\right).
$$
Indeed group the aliases of R4164 by $-96<r\le96$, writing $m=r+192j$. The omitted terms have $|j|\ge(d+1)/2$. Each contributes at most $|\widehat{Df}_r|\,|r/m|^s$. For a pair of opposite $j$, after factoring $(|r|/96)^s$, the weight is at most $(2|j|-1)^{-s}+(2|j|+1)^{-s}$ by convexity and symmetry. Sum this starting at $|j|=(d+1)/2$ and majorize the terms after the first by integration on intervals of length two. This gives the parentheses. Cauchy and Parseval finish the estimate, since summing $(|r|/96)^{2s}$ costs at most $1+192/(2s+1)$ by upper integration of the increasing powers on the positive grid.

The factors for $b=0,1,2$ are below $2.5\cdot10^{-7},6.7\cdot10^{-6},.0002$. Thus R3924 gives the errors
$$
 (|\Delta V|,|D\Delta V|)<(10^{-16},6.8\cdot10^{-14}),\quad
 (|\Delta h|,|D\Delta h|,|D^2\Delta h|)
 <(9.1\cdot10^{-16},2\cdot10^{-12},8.3\cdot10^{-9})
$$
where $D$ now denotes the full differential. Count the mixed entry twice. Thus the signed curvature test before composition costs less than $10^{-8}$ extra since the perturbation of $hN$ changes the first two jets by less than $2.02\cdot10^{-12},8.4\cdot10^{-9}$ using $|dN|<10,|D^2N|<50000$. Charge the first bound divided by $.209$ times nine for the unit normal change against the second derivative, plus $3.0238(6.1)$ times that first bound for the metric. The global and endpoint bounds of R3924 persist. The new velocity is smooth in angle and $C^2$ spatially, and requires no uniform second derivative budget for the inverse. The support and reflection conditions are unchanged.

At a source point test in a $g_X$-unit direction $e$. By R4192, changing $T=I+V$ changes $dX(T)DT e$ by less than
$$
 (2.41\cdot6.8\cdot10^{-14}+5.61\cdot10^{-16}(1+10^{-8}))/.21
 <7.84\cdot10^{-13}.
$$
Its original length differs from one by less than $1.24\cdot10^{-7}$. For the numerator before smoothing use the exact Gram of the normal graph. The change is below
$$
 2(3.024)|\Delta h|+
 (5.85\cdot10^{-7})|D\Delta h|/.21^2+
 3.024^2(7.25\cdot10^{-9})|\Delta h|<6\cdot10^{-15}
$$
by R3848 and curvature. With the fixed smoothing cost of R4208 on both sides and original ratio below $1.000001$ by R3924, subtraction proves the price claim. At the fixed radius the R4208 second derivative and normal estimates still apply.

The coefficient at 96 used for the radial and temporal jumps is unchanged. At $m=n$ there is the corresponding nonzero mixed jump multiplied by $d^{-6}$. The injectivity argument of R4164 applies after deleting this pair as well, since its separate derivative contribution is at most $2d^{-s}\|Df\|_\infty$ by the alias formula. For R4000 take $a=9.801\cdot10^{-9}$, $b=3.951\cdot10^{-10}$, still giving the denominator interpolation constant below $6\cdot10^{-15}$ and squared numerator differential below $8.67\cdot10^{-14}$. The $.00212$ allowance suffices. The new price of 33 is below $.249917+.0048+.0016<.257$ by R4068, proving the stated application.

In fact both implementations of R4216 have **the same true full price**, equal to the price $M_{38}$ on 38. All other moving pieces and the first chord are below $.422021$ by R4216 and the calculation above. For the second chord use $.367014$ at the left and $M_{38}>.427308$ at the right by R4136. Their difference exceeds $4(.011677)$, so every point of this chord except its right end is strictly below $M_{38}$ by R4116. Piece 38 is unchanged between the two implementations. No further descent level is counted.
