# R3485. The whole-motion peak moves to piece 9

Take the R3469 movie with its R3433 field on piece 9. Insert R3417, row 0 of R3513 and R3373. Then change only piece 9 by R3505. On the common R2698 initial surface the old and new true full-motion spectral prices lie respectively in
$$
 (.84530155045914,.875010),\qquad (.77033049602996,.797103)
$$
in ppb. The actual decrease from R3473 to the final movie exceeds $.08006566$ ppb. At both endpoints the full peak equals the true peak on piece 9.

**Partition.** In R3469 the two degree-sixteen position pieces replace everything on $[l,r]=[.6296171888430071,.6597413646832804]$, including both central attachments. On this interval the price is below $.5557$. Outside this interval and piece 9 the price is below $.700$ by R3481 with the retained arcs and connections. In detail, the new R3417 and R3373 chords cost at most $.671$, and the left R3513 chord costs at most $.240$. Apply R3345 on its scaled right chord with the new exterior bound $.700$ in place of $.969203$. The estimate holds because
$$
 .700(1-v)+.01v+.25v(1-v)\le .700(1-.25\cdot10^{-9}v(1-v)).
$$
Thus the two ninth-piece lower witnesses from R3509 and R3505 exceed every price outside that piece. The new insertions preserve all 27 prescribed positions and accurate neighborhoods, both R3082 amplitude bounds, strict marked decrease, spatial $C^2$ continuity and reach above $.3307$.

**Accurate regions.** Delete the R3337, R3365 and R3441 extensions inside the bridge. Use the following disjoint closed intervals with price below $.01$ ppb, in chronological order.

* R3417 from zero through $.015225383132953851/64$.
* R3513, R3341 and R3301 from $.6194730862590222$ through $l$.
* R3293, R3297 and the final R3345 octic from $r$ through $14495586000629837/18014398509481984$.
* R3373 from $3804040485252279/4503599627370496$ through $7710162562058289/9007199254740992$.

Use binary64 for the decimal endpoints. The combined drop in marked half-distance exceeds
$$
 .00015627929+.00682767085+(.92652729944-.83175164)+.00709056>.10885016.
$$
This uses the R3293 lower endpoint estimate and the R3345 upper endpoint estimate separately.

**Real refinement and comparison.** R3469 uses nine original position labels on each half plus eight interlaced labels, with the original nine values fixed. Its control check uses 1278 and 834 radial cells per half, the complete angular coefficients and 80 cosine intervals for degree 32. R3433 to R3505 enlarges the shoulder field from 17 to 29 harmonics per component and one clock factor to three, including $T_6,T_{14}$. It refits the inner and outer labels on the 1125-cell partition with extra pressure points. These changes act on positions. Increasing a verification grid by itself would leave the true price unchanged.

For interpolation fraction $0<s\le1$ in the last change of positions let $P_s$ denote the true full price. R3505 gives
$$
 P_s\le\max\{.700,(1-s)P_0+s(.797103)+1.49\cdot10^{-8}s(1-s)\}
 <P_0-.04819853s .
$$
For $0\le a<b\le1$ with $a\le.35$ the R3505 lower bound $P_a>.79813437$ likewise gives $P_b<P_a-.00103(b-a)$. No interpolation between the original central motion and the two new degree-sixteen pieces is required. The full true peaks at R3389, R3397, R3473, R3469 and this movie strictly decrease by R3421, R3397, R3449, R3473, R3469 and the present comparison. There is also a strict sequence replacing R3469 in this list by the simultaneous R3501 movie. Its peak exceeds $.82149148334853$ by the surviving material label there. Keep R3505 fixed and replace the central motion to obtain a true decrease greater than $.02438848$ ppb. The two sequences share their endpoints and the ninth-piece change is counted only once in each. The $.01$ requirement on all times remains open.
