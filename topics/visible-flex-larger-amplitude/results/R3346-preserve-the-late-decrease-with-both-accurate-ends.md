# R3346. Preserve the late B decrease with both accurate end positions

On $[a,b]=[5/8,2/3]$ with the stored clocks and $g_B$ take both physical arcs $X_3,X_4$ of R3199, always in its **true R2151 rational version**. Replace both ends by the position laws prescribed in R3342, with an intervening strip at the right. Call the new motions $T_3,T_4$. They agree on neighborhoods at both ends with the corresponding live positions in the seventeen-position construction. Their actual peak errors in ppb on this whole interval satisfy
$$
 .55265660<E(T_3)<.60116688,\qquad
 .52694479<E(T_4)<.54547573.
$$
Thus they still give a strict improvement exceeding $.00718087$. Both stay embedded with reach $>.3307$, continuous in spatial $C^2$. The central position at $31/48$ is unchanged. The improved arc attaches directly to the R3342 motion after $b$. This leaves the short interval from $.622$ to $a$ to be joined at matching price on the left.

## The entrance

Let $Z_a$ be the fourth position of R3246. $X_i(a)$ is the **third** map on the same knots, the R2606 position retained by R2863, R2959 and R3019. In particular the two are separated by exactly the last Cartesian field of part 1 of the R3254 fit at $a$. Apply the R3090 test to that field **alone**, against the initial physical Gram. The second multiplier in FIELD_RATES tests this difference, whereas the first tests the entire change from $Y_*(a)$. Use the same conversion as R3246 on the common cells including the regular poles.

Chart | Cells | First multiplier | Second multiplier
---|---:|---:|---:
Shoulder | 1234 | $750\cdot10^6$ | $150\cdot10^9$
Disk | 812 | $5\cdot10^9$ | $150\cdot10^9$

[Run 49089810715 source](https://github.com/Rogerhu12/math-research-public/commit/6faa883155ad2abfde71d54b02633cad13873fdb), parts 0, 1. Report SHA-256

    2b2b119c512605eb58de656c31c99c5bed4845063584974149dfc6723eafc7f3
    f4953135982fac83e3212cb7301684398a0b631213f74aa70a3d5abf5bdb4f7f

Write $P$ for R2151. For an end $e$ write $L_e(Z)=Z+P(t)-P(e)$. In each end neighborhood use
$$
 h=\max(10^4 |t-e|,10^{16}m(t)),\qquad
 s=\min(1,(2-2h)_+)
$$
where $m$ is the maximum of the R3306 absolute position and regular jet differences from $e$ for $P,X_3,X_4$. Include any adjacent paths being joined on their own sides of $e$. At $a$ use
$$
 T_i=(1-s)X_i(t)+sL_a(Z_a).
$$
The live new term costs below $.00770$ by R3246, and the variance coefficient is below $.006668$ by the second multiplier and the live allowance. Thus for either original upper price $A_i$ the chord costs at most
$$
 (1-s)A_i+.00770s+.006668s(1-s)\le A_i.
$$
For curvature the frozen endpoints pass at $k=3.02378$ by R3083, R2987 and R3246. For the **difference** from $X_i(a)$ to $Z_a$, subtract the common $Y_R(a)$ in R3090 and R3246. The combined absolute first and second derivative costs are below $.000211,.0091$. In the segment metric use $r=.00000259$ from the second multiplier and the chord identity, since the squared stretch relative to $g_B$ exceeds $.999999$ along the frozen segment. Hence the R3363 two-sign loss, including live jets, is bounded by
$$
 \frac{2k(.000211)^2+2r(.0091)+3(401)r^2}{8}
 +3\cdot10^{-8}<.00000009.
$$
The Hessian cap 401 follows from R3090 at the third endpoint and the difference charges. The stretch above $.199$ follows from the R3246 endpoint check and the first derivative bound. Thus $k+.00010$ suffices. For the global comparison use the convex hull of the frozen positions and derivative bounds of R3090 and R3246 and the R3306 allowance for live terms. This is within the R3179 support test.

## The exit

Let $B_b=Y_R(b)=Y_*(b)$ be the first-grid endpoint and $Z_b$ the R3342 position. **Its intermediate cost** at $B_b$ is below $.334$. Indeed the disk costs below $.289$ by R3227 on piece 14. The endpoint itself is one of the phase tests. In [the shoulder report](https://github.com/Rogerhu12/math-research-public/actions/runs/49072471241/job/150948974900) of R3227, the four entries in SURFACE_SLAB for piece 14 are all below $.272636$ on the 981 cells and $k_{\rm grid}<.013412$. Thus the refined cubic inequality in R3227, applied just at the endpoint, gives
$$
 \frac{(.272636+1.563\cdot.023)/.948+.002}{1-1.32(.013412+2\cdot10^{-7})}<.334.
$$
The terminal piece of each original arc has price below $.341900$ by R2959. Put $j=\min(1,(2-4h)_+)$. Use the following two successive chords
$$
 V_i=\frac{(1-s)X_i(t)+s L_b(B_b)}
 {\sqrt{1-.635\cdot10^{-9}s(1-s)}},
 \qquad T_i=(1-j)V_i+j L_b(Z_b).
$$
On the first transition the variance coefficient lies between zero and $1.270001$ by R3218. Substitution in the Gram identity gives an absolute price below
$$
 \frac{.341900+.635001/4}{.999999999}<.501.
$$
On the second transition $s=1$. Use the frozen difference in R3342 with live allowance. Its price is below $.334(1-j)+.009902j+.020j(1-j)+.000002<.335$. For the first chord the same two frozen endpoints as in R3090 are traversed in reverse, so their frozen sign and support comparisons and the live allowance there apply. The scalar multiplier on positions is at least one and preserves the reach lower bound. For the second chord R3342 applies directly. These formulas are pointwise in time, so adjacent pieces can use any of the stated cutoffs provided they have this same inner law.

Neither end change meets the lower witnesses at local parameters $.667767$ and $.662853$ of the left half. R3199 therefore gives both lower bounds. In particular the new right join costs strictly less than the price of either arc. No part of a comparison on the original interior is being inferred from the two prescribed endpoint maps.
