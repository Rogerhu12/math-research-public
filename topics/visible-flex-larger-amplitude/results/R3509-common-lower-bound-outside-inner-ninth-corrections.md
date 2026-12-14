# R3509. A common lower bound outside the two inner ninth corrections

On piece 9 of R3433 and R3477, and on every linear interpolation of positions between them, the true R2698 price is above $.84530155045914$ ppb. The same lower bound holds on this piece before the corrections. In particular the smaller price on cells $0$ through $40$ in R3477 does not resolve the maximum of the piece.

[Exact label](https://github.com/Rogerhu12/math-research-public/actions/runs/49300299450). Use the midpoint of R3349 cell 513, angle $.20248546400090464$ and time $.4319002798265148$, with the last two taken exactly in binary64. This is on original shoulder knot interval 161. Its six contributing controls with indices 161 through 166 vanish in R3433's field and in all three R3477 fields, by inspection of the exact arrays in the check. The waist resets do not affect these indices. Hence the same position and both tangents are used on the whole cell.

With $g$ the true reference Gram at that label, write $H=10^9g^{-1}(G-g)$ and $m,r$ for half the trace and the positive half-gap as in R3421. The 640-bit enclosures give
$$
 .44331995178242154<m<.44331995178242155,\qquad
 .40198159867672740<r<.40198159867672741 .
$$
Use $m+r$ itself, without the discount used for ordering candidates.

**Direction after a further change.** Use the coefficients of [run 49298697160](https://github.com/Rogerhu12/math-research-public/actions/runs/49298697160), artifact 16759285212, in R3477's three-field convention. At the same label the cutoff equals one. For the corresponding matrix $B$, let $z$ and $w$ be its analogous half-trace and half-gap. R3449's projection formula gives
$$
 .71053821642913 < z+\frac{\operatorname{tr}((H-mI)B)}{2r}
 < .71053821642914,\qquad |z|+w<.711189276 .
$$
Indeed $(I+(H-mI)/r)/2$ is the $g$-orthogonal rank-one projection onto the old positive maximizing direction. The expression in the middle is the signed new price on that same direction. This comparison uses one label only.

For any starting position field in the first paragraph, interpolate to the further field at fraction $s$. If the difference of the tangent maps has squared operator norm at most $10^{-9}V$ in $g$ at that point, the true price on this piece exceeds
$$
 (1-s).84530155045914+s(.71053821642913)-s(1-s)V.
$$
This follows by the squared-length identity on the fixed direction.

SHA-256 of new field ZIP, array and material report

    a51dc2d8a2f6d09f5b1d649e0be96f634bb9979e49e07e8ed5901292ff4699c1
    b265452d5ee212f71584ee78c7f59ec02d89073b4afd7f1a993308182a3db70d
    20991c8ef1dc259e3f738e69158d56e0f282cbd48de732fec2d7e5ae40c61f38
