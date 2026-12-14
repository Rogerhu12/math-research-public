# R3505. A joint pressure field on the ninth interval

Start with R3477. On $[.4166666666666667,.5]$ replace its three fields by the exact array of [run 49298697160](https://github.com/Rogerhu12/math-research-public/actions/runs/49298697160), artifact 16759285212. Keep its knots, spatial conventions, time factors and cutoff. This gives a physical movie of price below $.797103$ ppb on piece 9 with the R2698 initial metric. Starting from R3433, R3477 or any interpolation between them the actual price on that piece decreases by more than $.04819853$ ppb at the endpoint, and by more than $.04819853$ times any positive interpolation fraction.

**Support and checks.** The search retained the R3477 coefficients as its starting point, with new amplitudes computed on radial profiles of widths $.07,.027$ and 17 or 29 harmonics. It included endpoints and midpoints of every R3349 radial cell meeting $[.85,2.30]$ and sampled every eighth phase with additional labels near the old maxima. The sampled price on this band fell from above $.84530$ to below $.72118$ ppb in the linearized fit.

[Verification](https://github.com/Rogerhu12/math-research-public/actions/runs/49300299744). The three residue classes check a total of 1125 shoulder cells. In all three fields the only possibly changed rows have indices 134 through 183 inclusive. By the order-six de Boor recursion, on original knot span $j$ the controls involved are $j$ through $j+5$. Thus only $[x_{129},x_{184}]$ can change, with endpoints $.9529734986767467,1.7147658768622482$. If none of the six rows changed, retain the earlier R3477 verification row with the same index and radial endpoints. Otherwise apply R3477 with the new columns. All masses pass the same bounds. The maxima in residue order are below $.797102,.794453,.796283$ ppb before rounding. R3477's witness on cell 61 lies outside the changed region since even cell 80 starts below $.065$ by its PROOF_CELL row. Thus the true price still exceeds $.77033049602996$ ppb.

By direct sums after differentiation the new three-column position, differential and Hessian bounds are $4.749\cdot10^{-12},4.324\cdot10^{-10},2.356\cdot10^{-7}$. Thus the cutoff costs below $2\cdot10^{-9}$ ppb and the signed margin loss is below $9.71\cdot10^{-7}$ as in R3433. Allow $10^{-7}$ ppb for final arithmetic. The unchanged disk retains its R3429 price. As in R3477 these estimates preserve the R2694 comparison, reach above $.3307$, the prescribed maps and accurate neighborhoods, both amplitudes and spatial $C^2$ continuity. They also apply throughout either linear interpolation from R3433 or R3477 using the larger corresponding derivative bounds.

**Actual comparison.** By convexity the common differential and Hessian bounds work for every starting field above. The variance in ppb between any such field and the new one is bounded by $10^9(2\cdot4.324\cdot10^{-10}/.22476)^2<1.49\cdot10^{-8}$. With $M$ the starting true ninth peak above $.84530155045914$ ppb by R3509, the price along that piece is at most
$$
 (1-s)M+s(.797103) +1.49\cdot10^{-8}\,s(1-s),\qquad 0\le s\le1 .
$$
This proves the asserted strict decrease. For fractions $0\le a<b\le1$ with $a\le.35$, R3509 gives
$$
 M_a>(1-a).84530155045914+a(.71053821642913)-a(1-a)1.49\cdot10^{-8}>.79813437 .
$$
Interpolate from $a$ to $1$ at fraction $(b-a)/(1-a)$ and use variance at most $(1-a)^2$ times the previous bound. Thus $M_b<M_a-.00103(b-a)$. The restriction to piece 9 matters because the R3473 central witness remains unchanged.

ZIP, array and verification reports in residue order, SHA-256

    a51dc2d8a2f6d09f5b1d649e0be96f634bb9979e49e07e8ed5901292ff4699c1
    b265452d5ee212f71584ee78c7f59ec02d89073b4afd7f1a993308182a3db70d
    3da6e3034bff8f79b41ecd1b53a38059ca64445246bea61a47d16835344bfe48
    f29fe81806c4cf43f360866c51b336a0a1bf29d688a57ab396571ff22c114b18
    b88fad8986fe4a6eb876df7ac3b15ef1a2e8370c80245bbfd6b9743498993113
