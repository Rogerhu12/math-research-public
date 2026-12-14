# R3329. Affine scale coefficient on the left chord

In R3309 replace the left chord's $c=4.749$ by
$$
 c(v)=4.36545(1-v)+5.15165v
$$
where $v$ goes from $L(f)$ to $F(h)$ as in R3309. Retain all other maps, both accurate arcs, prescribed positions and neighborhoods, and the geometry of R3309. The chord's true maximum against R2698 drops by more than $.004424$ ppb to below $1.424046$ ppb.

**Signed cubic test.** With $U=g'$, $L,F$ the two unscaled endpoint Grams and $V$ the Gram of the difference of the endpoint maps, form
$$
 B(v)=10^9((1-v)(L-U)+v(F-U)-v(1-v)V)+c(v)v(1-v)U.
$$
The actual strain tensor in ppb is $B(v)/(1-10^{-9}c(v)v(1-v))$. The four cubic Bernstein controls of $3B$ have index $i=0,1,2,3$ and are
$$
 10^9((3-i)(L-U)+i(F-U)-[0<i<3]V)+a_i U,
 \qquad a=(0,4.36545,5.15165,0).
$$
[Run 49207349884](https://github.com/Rogerhu12/math-research-public/actions/runs/49207349884) chooses the two numbers using R3313 candidate labels for both signs. The following independent test uses only their displayed rational values. Over each of R3309's 1378 shoulder cells pack $L,U,V,F$ separately by the R3309 method, adding the position difference to the starting position before forming $F$. Combine the packed Grams in integers with denominator $3\cdot10^5$ to obtain the controls of $B$. Bisect as needed by de Casteljau, increasing the common denominator by a factor eight at every level. For each control $B_*$ require
$$
 U\pm10^{-9}\left\lceil 10^{15}/r\right\rceil B_*>0.
$$
Here $r$ is the recorded integer allowance in millionths of a ppb. End controls at the global endpoints are covered directly by R3301. Apply R3309's angular and radial tests with the same $2\cdot10^{-5}$ arithmetic reserve, since the sum of absolute Gram multipliers is below $4\cdot10^9$ and all subdivision steps are exact. Among 4370 visited subintervals the final covering controls pass with margins above $.00000184$, using $r\le1424045$. Report SHA-256

    5764c9d6418f5b1031ad1d3db9bf938893fdad2272124c3473e019eb6e9a7bc1

On the disk R3301 bounds the numerator by $.08+.010+5.15165/4$. Divide both estimates by $1-5.15165\cdot10^{-9}/4$ for the claim. Dilation preserves reach and the marked decrease persists since $|(c(v)v(1-v))'|\le5.15165+.78620/4$, costing less than $.121$ at R3301's speed scale. The R3313 witness at $v=91/200$ still exceeds $1.42847$ ppb at $c=4.749$, by decrementing its displayed value by at most $.501v(1-v)(1+2\cdot10^{-9})$.

**Every positive step away from the preceding chord.** Interpolate the two scale coefficients by fraction $s$ toward the new one. Write $M_s$ for the chord peak. For each fixed label, the numerator before absolute value and its positive denominator $D_s$ are both affine in $s$. Thus
$$
 M_s\le M_0-s\inf(D_1/D_s)(M_0-M_1)<M_0-.0044239s
 \qquad(0<s\le1)
$$
since $D_1>1-2\cdot10^{-9}$ and $D_s\le1$. The same geometric argument works throughout. This statement compares with the original motion at $s=0$.
