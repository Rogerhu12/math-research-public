# Three joint operator bounds for the repeated terms in 49 ordered entries

**R634.** At the original R607 lock the [measured switch comparison](R634-measured-switch-energies-for-the-complete-ten-physical-waves.md) admits **1237** further eliminations, leaving **30540** coordinates.

## Isolating one physical action

Number the ordinary groups from zero. Let $T$ denote all repeated interactions without an exterior cap insertion, of degrees two and above in the raw physical dephasing. Only the first seven groups change, ranging from 24576 to 74999. For both input indices $i+1,j+1$ between 1 and 7 the [original ordered reader](../notes/2026-12-10-e68bc6c3-R634-wider-twelve-physical-rectangles.mjs) computes the price by addition of four terms. The third is the upper endpoint of the repeat routine, alongside the two single arms and a double arm. There is no further minimum on this sum in these 49 cells. The third term prices $T$ on the entire angular rectangle from the two specified lower cutoffs through infinity. Neither upper cutoff is an argument. Both estimates entering the minimum in [the two midpoint estimates](../notes/2026-12-09-e68bc6c3-R634-complete-eight-group-midpoint-exterior.md) use these containing spaces. All intermediate orders, time histories and the mean are included.

The integer parts of these dyadic upper endpoints in raw units are

    3770 2731 1767 1272 856 502 365
    2731 2573 1764 1272 856 502 365
    1767 1764 1685 1263 856 502 365
    1272 1272 1263 1256 851 502 365
    856 856 856 851 849 502 365
    502 502 502 502 502 211 165
    365 365 365 365 365 165 149

Subtract this array from the seven-by-seven square of ordered upper prices. Since the additions are exact at the common scale $2^{160}$, the remaining allowances still bound the two single arms and the double arm. The subtraction concerns the old upper estimates only. Keep all other rectangles, including the dynamic high-arm partition, unchanged.

[The extraction code](../notes/r508_physical_material_integral/r634_cover_repeated_rectangles.mjs) runs under Node with no external input. It takes the original edge routine, the same complex costs and cutoff proposals. The point edges use the actual lower bounds. The flat lattice rounds 27500 down to 27000 and retains the other six values. Both dyadic upper endpoints are computed before taking their minimum.

## One cover of the entire interaction

Write $z_I$ for the Euclidean norm of the group norms with indices in $I$, using inclusive endpoints. The signed row test retains these norms. Take the following disjoint cover of the ordered square.

|Row groups $I$|Column groups $J$|Bound $C$|Weight $t$|
|---|---|---:|---:|
|0–3|0–2|3771|.8489|
|0–3|3–6|1273|1.0602|
|4–6|0–6|857|1.4779|

The bounds follow from the upper endpoints at the three lower corners $(0,0),(0,3),(4,0)$. On each rectangle the entire contribution to the quadratic test is bounded by $C z_I z_J\le (C/2)(t z_I^2+z_J^2/t)$. Summing gives diagonal charges bounded above by

    4787 4787 4787 3166 1524 1524 1524

This also bounds the reversed action by transposing the cover. This step only uses equality of the input and signed test group norms in the quadratic comparison. No independent entry bounds are inferred from this cover.

## Full inverse on the new exterior

Add these seven charges to the [joint first-insertion charges](R634-half-a-derivative-on-each-input-of-the-true-step-pair.md) on the same groups. On the original 37380 list take the eleven cuts

    2020.84346 1416.36066 1174.88152 916.36036 511.41579 532.10602 486.32586 427.32548 122.49133 71.39138 18.37138

Use the same symmetric lower comparison $A$ with the price changes above, the original exceptional mixing and the measured eight-wave charge $83hh^t$. The [directed rational rounding](R634-exchanging-actual-magnitudes-in-the-signed-return.md) to $10^{-14}$ gives
$$
 (A-.020 I)u>999300\,\mathbf1,\qquad Av-10^{11}h>99420\,\mathbf1
$$
for these columns.

|Group|$u$|$v$|
|---|---:|---:|
|0|16941148|326799795|
|1|20480441|379014271|
|2|23309927|429328194|
|3|19509954|358353572|
|4|30939357|567475842|
|5|11953510|220246206|
|6|13101203|241598598|
|7|71311270|1293724535|
|8|128848095|2228423225|
|9|108075751|1823197160|
|10|95483193|1201265404|
|E|3201734401|26208262518|

The remaining prices are nonnegative, so the same positive scaling and two-row estimates apply. They give $\eta<.00333075$, $\|A^{-1}h\|<.264438$, $r<.194143$. With $X=71.056940$, $Y=1.030773$ and the bare bound .434066 the weak inverse costs less than **32.01** and the shifted fourth-order inverses cost less than **263** and **284**.

On the two original inputs of run 48539611437 the [roster reader](../notes/r508_physical_material_integral/r634_three_wave_first_return.py) with the new cuts and expected length 30545 removes $715,480,338,323,451,103,88,885,3284,119,49$. The increasing retained and eliminated lists with final LF have SHA-256 67454d12cf97db11697311f7028fd8cb02efd917c5b1a579fd6a9f2719ffe4cf and 49d86801862e7a47e1d39d149dc6c786245231d0b9dde05658f28c21f6ff0046. All cuts are at most those of the 31777 estimate. With three controls and eight physical directions the remaining dimension is $30545+3-8=30540$. Its full inverse and the nonlinear realization remain open.
