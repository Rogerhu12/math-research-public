# The uncapped propagation inside a minimum over frequency partitions

**R634.** Extend the [three-rectangle calculation](R634-covering-the-repeated-action-on-49-ordered-blocks.md) to the ordered pairs of groups 0 through 6 against group 7, the magnitudes 75000 through 524287. In both orientations this keeps every cap interaction and the whole uncapped propagation. The new simultaneous Schur remainder has **30157** coordinates, a reduction by 383.

## A norm inequality for the selected partition

In these cells the [original reader](../notes/2026-12-10-e68bc6c3-R634-wider-twelve-physical-rectangles.mjs) takes the upper endpoint $P$ from the minimum implemented by [retainedArm](../notes/2026-12-09-e68bc6c3-R634-the-joint-material-and-optical-exterior.mjs). The two single-interval alternatives contain the repeated term with the lower edge 75000 as one addend. The remaining alternative is a minimum over partitions of group 7 with internal breaks chosen from $90000,131072,196608,262144$. The special branch for edges above $2^{24}$ is never taken here. Each partition prices the disjoint pieces in quadrature. On every piece the old price is the sum of a repeat upper endpoint and the three cap upper endpoints. Each minimum and square root is rounded at the upper end. In particular there exists a selected partition, possibly just one piece, with
$$
 \|a+r\|_2\le P
$$
where $r$ is the vector of its repeat prices and $a$ that of its cap subtotals. This follows inductively by following the term attaining each stored upper minimum in the recurrence, using monotonicity of addition, squaring and square root on nonnegative upper endpoints. For a single-interval alternative unrestricted on one side, restrict its cap operators to the actual finite interval.

Let $f$ be a lower bound on the **numerical price** of the first repeat, and $b\le f$ a lower bound on every subsequent repeat price in a split. On one piece $\|a\|_2\le P-f$. On two or more pieces $\|r\|_2^2\ge f^2+b^2$ and $a\cdot r\ge b\|a\|_2$. Hence
$$
 \|a\|_2\le\max(P-f,\sqrt{P^2-f^2}-b).
$$
Disjointness of the angular subspaces at the partitioned end gives the same upper bound for the combined cap operator, by Cauchy–Schwarz on either inputs or outputs. The argument does not assume that removing a term from each piece preserves the choice of partition.

The [price reader](../notes/r508_physical_material_integral/r634_dynamic_repeat_pieces.mjs) runs under Node alongside the preceding extraction code. All five possible lower edges of a piece are checked on each original low band. In order, the first upper endpoints are less than $355,355,355,355,355,126,114$. With $P$ from the 96 ordered entries of the [twelve-group calculation](R634-twelve-angular-groups-with-both-true-polar-reactions.md), the new cap subtotals below follow by checking $q+f\ge P$ and $(q+b)^2+f^2\ge P^2$ for each proposed $q$ using rational arithmetic.

|Group $i$|$f$|$b$|Caps $(i,7)$|Caps $(7,i)$|
|---|---:|---:|---:|---:|
|0|354.62|160|799.4259|15.5093|
|1|354.62|160|216.2257|7.8030|
|2|354.62|160|52.5478|4.3487|
|3|354.62|160|25.7237|2.8615|
|4|354.62|160|28.7701|12.2761|
|5|125.10|62|12.8695|10.7836|
|6|113.24|57|9.3030|8.4510|

## A disjoint cover outside the last square

Keep the preceding cap subtotals in the seven-by-seven square and use the two displayed columns against group 7. Restore the repeated action on their union by the following rectangles, following the same signed quadratic argument. The estimates at the lower corners apply to each whole rectangle. In particular row groups 6–7 against columns 0–6 only need the estimate at $(6,0)$. The original complete entry at $(7,7)$ is kept separately. All ranges below are inclusive.

|Row|Column|Bound|Young weight on row|
|---|---|---:|---:|
|0–2|0–3|3771|1.1782|
|3–5|0–3|1273|1.0132|
|0–5|4–5|857|.6403|
|0–5|6–7|366|1.4091|
|6–7|0–6|366|.7405|
|6|7|114|4.6315|

For each entry $C,t$ add $Ct/2$ to every row diagonal and $C/(2t)$ to every column diagonal. Rounding up gives
$$
 (5230,5230,5230,3653,2094,2094,777,278).
$$
These replace the seven previous repeat charges. The common first-insertion bound on groups 0 through 8 remains unchanged, as do all pairs outside the eight-by-eight square.

## The complete comparison

On the original 37380 roster take

    1847.79839 1313.94175 1081.8946 782.55573 471.00315 486.88197 245.84545 380.07932 122.29442 73.9939 17.99093

The same symmetric rational matrix with the above changes and full $83hh^t$ charge satisfies
$$
 (A-.020 I)u>999660\,\mathbf1,\qquad Av-10^{11}h>99479\,\mathbf1
$$
for these columns, by the same directed rounding to $10^{-14}$.

|Group|$u$|$v$|
|---|---:|---:|
|0|7452185|474693563|
|1|8484834|527073939|
|2|9440860|589290395|
|3|8638732|539974393|
|4|13428936|837044905|
|5|6058103|378000085|
|6|7648687|478051857|
|7|27237796|1563133699|
|8|46159957|2524169822|
|9|37226016|1979654547|
|10|35365653|1361892721|
|E|1200424745|29663131385|

The [measured switch estimates](R634-measured-switch-energies-for-the-complete-ten-physical-waves.md) give $\eta<.00483418$, $\|A^{-1}h\|<.299451$, $r<.228369$. Consequently the weak and two shifted graph bounds on the solved subsystem are below **33.13**, **263** and **291**.

Use the [roster reader](../notes/r508_physical_material_integral/r634_three_wave_first_return.py) with the original inputs of run 48539611437, these cuts and expected length 30162. The removal counts are $753,510,370,368,481,109,131,1066,3286,93,51$. Increasing retained and removed LF lists have SHA-256 e8b1ae2b057e71024e20cbafceb60aaaa266241f124d0a034e1014173775478f and 2707d91965403a1e669b09a8d29d645e07d6de720e6087720cf6f676dbc603e9. There are 409 new removals and 26 reinstatements relative to the previous partition. Including three controls and the same eight physical directions leaves $30162+3-8=30157$. The resulting remainder needs an inverse.
