# R3216. Principal curvatures of the original physical shoulder during the early activation

R3192 locates the limiting curvature tests for the fourteen Cartesian arrays at native shoulder roots $(4,2)$ and $(3,2)$. R3212 locates the limiting test for the averaged graph at $(3,2)$. In each case the previous estimate uses the single cap $3.02423$ inherited from the whole-time motion $P$ of R3116. Here we retain the actual shoulder coordinates and reduce the physical time range used to bound the curvature of $F$, the fixed fine position under $P$. The closed range is $0\le t\le1/16$ and covers the entire interval from knots 12 through 27. No changes are made to any position, spline coefficient or material label.

## Restricting a rational root

Start with the $20\,736$ distinct native quadruples from R2241 and the actual input, reserve tables and derivative formulas of R2245. Select every shoulder root with time index zero, independently of its previous passing status. The selected key set is checked against every consecutive pair of the original shoulder breakpoints and all twelve closed half-angle sectors. Write $\tau=4t$ on this root. Force two successive rational de Casteljau subdivisions in $\tau$ before allowing a pass, and keep the lower child in both cases. More explicitly the two first split axes are the time axis. The test discards a descendant whose lower $\tau$ endpoint is at least $1/4$. The retained child has both endpoints included. In particular the face $t=1/16$ is covered.

The old position, expressed before adding the fine correction, has positive rational weights by R2241. On every retained child the de Casteljau averages therefore remain convex in the fifteen derivative coordinates. The additional R2245 vertices use the exact same time range after transforming the full-time interpolation nodes by $\tau=4t$, and the same old half-angle and radial parameters. In each coordinate the selected node interval includes the nearest bracketing nodes in both directions, with the R2245 outward padding. Consequently the two independent convex combinations with the R2245 error boxes enclose the fine derivative jet on this restricted root. All forced steps count toward the original depth bound of sixteen.

## Repricing each root

Use the complete joint-vertex proof of R2245. For each sign test positivity of
$$
 K(n_0\cdot z)g \ \pm\ H,
$$
where $z$ is the cross product of the two coordinate derivatives and $H_{ij}=z\cdot F_{ij}$. Retain the shortened central normal, the positive support test $n_0\cdot z>0$, the first-order joint expansion with its product remainders, the original-vertex allowance $5.2\cdot10^{-8}$ and the 48-direction fallback with its $.002142$ angular reserve. All three trial coefficients $K$ are smaller than the R2245 coefficient and the arithmetic and linearization reserves are evaluated again for each trial.

In order try the binary64 numbers represented by $3.009$, $3.015$, $3.018$. Assign the passing value plus $10^{-6}$ as an upper bound on both absolute principal curvatures of $F$ only if both signs pass on every descendant. For a nonpassing root retain $3.0229$ from R2245. Independently the smaller of the assigned value and the existing R2253 bound is valid. An unsuccessful test on a tighter value makes no assertion about the actual maximum.

The records give the side, native row, time index, angular sector, counts of checks, passes and open leaves, maximum depth, smallest accepted margin, returned cap and all trials. The five quantities from counts through margin in the main record refer to the last trial. In particular a failed earlier trial never enters a positive curvature certificate.

## Transfer to the fixed 393 position

In the R3192 formula substitute the new minimum for the cap $k$ of $F$ on each such closed root. For example even without the local R2300 prices, a trial at $3.015$ passing gives the uniform comparison
$$
 \frac{3.0150011+.0044}{1-10^{-8}} < 3.019402
$$
on that root for both $P$ and $P_0=F+C_{393}$. This uses the full covariant Hessian bound of R3212 and the two original metric comparisons. The extra decimal reserve absorbs the rounding of the stored cap. The R3116 and R3128 estimates outside the active band are unchanged.

## Complete coverage and a joint full-step consequence

[Run 49095028801](https://github.com/Rogerhu12/math-research-public/actions/runs/49095028801/job/151019951735) has **4,224 passing shoulder roots** over this closed interval, with 19,382 passing leaves in the final tests and no open leaves. The first coefficient passed on 4,203 roots and the second on 21 roots. No root required the last trial. In particular both $(3,2)$ and $(157,1)$ passed at the first coefficient. A single valid curvature bound on the complete early shoulder is therefore $3.0150011$ for $F$ and $3.019402$ for each of $P,P_0$. Including the disk gives $3.022825$ for both corrected positions on the entire sphere in this time range.

This one bound already permits **every unattenuated Cartesian word from both R3144 and R3200** in the tube test. In fact take the complete arrays of R3144 and the R3200 arrays, including the two alternative knot-19 trials there. The maximum columns of the projected tests in [R3192](https://github.com/Rogerhu12/math-research-public/actions/runs/49084530540/job/150986831681) and [R3200](https://github.com/Rogerhu12/math-research-public/actions/runs/49086153513/job/150991940829) give these simultaneous bounds before applying any scale. The entries are in nanounits.

Library | Position | Full differential | Covariant Hessian | Projected differential
---|---:|---:|---:|---:
R3144 | 23 | 3429 | 755000 | 731
R3200 | 113 | 3565 | 929000 | 848

Use any continuous convex combination of these fields and zero, with coefficients depending only on time, supported on $[0,1/16]$ and zero at time zero. At any fixed label the norms of the fields, their derivatives, the projected derivatives and covariant Hessians are all convex in the field. Even though the two libraries have different radial subdivisions, the same pointwise bounds hold on the entire convex hull. With $B=3565\cdot10^{-9}$, $C=929000\cdot10^{-9}$ and $m=.99999999$ the R3124 curvature estimate is at most
$$
 \frac{3.022825+(C+6.4B/(m-B))/m^2}{(1-B/m)^2}
 <3.023802 .
$$
This direct substitution uses the common bounds on the combination itself. The change of position is below $1.14\cdot10^{-7}$ and the normal change is below $.000008$ from $P$ or $P_0$. The R3116 support and two-offset test, as used in R3192, yields reach $>.330655>D_0/10$ at all times. Outside the support use the original tube. Endpoints and both displacement witnesses are unchanged.

The projected test gives a conservative **whole clock and whole sphere** price below $1700$ ppb for the joint library. Indeed for a further factor $s$ between zero and one the price in ppb is at most
$$
 2.035+2.001\cdot1.00001\cdot848s+
             (1.00001\cdot3565s)^2/10^9 .
$$
Take $s=7/12$ to get less than $993$ ppb. For the R3144 library alone replace $848,3565$ by $731,3429$. Then $s=2/3$ gives less than $979$ ppb. In particular these two explicit large steps satisfy the $10^{-6}$ relative metric ceiling even without a spatial enclosure of the much smaller observed signed prices. The full-step curvature conclusion does not require this last attenuation. It does not prove metric convergence.

Artifact 16668624625 contains the following files.

* `early-shoulder-cap.json` — `0167bb50037cbe56cf2f726a41e7e00a378c42c7a0a9686078bcc2a70ebf33e7`
* `joint.py` — `27e536b8e66cc165842146f7d89e67a0f9a89608712b51fec5e6bf0862ca4faf`
* `joint.cpp` — `b7aae70d01cb58457b3090ffe487c0e77209f9e57ff6bdd9d6f895f1a3b1ff68`
