# Exchanging rather than just appending exterior magnitudes

**R634, proved on the fixed R607 field.** Replace the entire [31918 decomposition](R634-half-a-derivative-on-each-input-of-the-true-step-pair.md) by the following partition. This leaves **31779** coordinates and improves the solved inverse bounds to **32.89** weak, **263** and **290** in the two shifted fourth derivative orientations. The new exterior contains 349 previously retained magnitudes and sends 210 solved magnitudes back to the remainder. The net reduction is 139. In particular this is not a further Schur elimination on the preceding remainder.

## A single repartition of the original space

Start with the same 37380 trace magnitudes of [the twelve-group estimate](R634-twelve-angular-groups-with-both-true-polar-reactions.md). On its eleven ordinary ranges apply these new thresholds to the original shifted distance:

    3340.87554 2310.74262 1726.84297 1439.99276 822.2792 1028.30903 636.69995 427.32548 122.49133 71.39138 18.37138

All are below the original thresholds $5189,2995,2149,1864,1152,1280,951,654,385,85,26$. Thus no change in the already infinite part of that original assignment or the exceptional set is needed. The ordinary pair bounds hold for arbitrary masks in the full indicated ranges. The special off-cone and separated directional estimates are also bounds on whole ranges. The diagonal bound from the two label primitives applies on every such union. The original physical low subspaces below 16384 do not change. Thus all components of the comparison can be assembled directly on this new decomposition.

Use the [eight-wave estimate](R634-eight-and-nine-physical-directions-with-both-complete-optical-arms.md), including its charge $147hh^t$, the preceding nine half-derivative diagonal charges and the actual exceptional price with $d_{10}$ evaluated at the indicated last cut. Use the same directed rational rounding to $10^{-14}$ as in the seven-coordinate matrix proof. For the resulting real symmetric lower matrix $A$ take

| Group | $u$ | $v$ |
|---|---:|---:|
|0|13152740|333026569|
|1|14911740|372006053|
|2|15724580|391697803|
|3|15835030|394057365|
|4|23102472|574190595|
|5|9646304|240120028|
|6|12426843|309227932|
|7|53853999|1311866294|
|8|97359505|2259672234|
|9|81685589|1848763745|
|10|72358106|1218110928|
|E|2432654455|26575795909|

The componentwise lower margins are
$$
 (A-.020 I)u>995900\,\mathbf1,\qquad Av-10^{11}h>94830\,\mathbf1.
$$
Positive scaling gives $\lambda=.020$ and $A^{-1}h\le10^{-11}v$. Hence $\eta=h^tA^{-1}h<.003392$, $\|A^{-1}h\|<.268150$ and $r=(\|A^{-1}h\|+\sqrt{\eta/\lambda})/(2\sqrt3)<.196292$. Use the two-row estimates of the [seven-wave argument](R634-seven-physical-waves-with-both-true-pressure-graphs.md) with bare .434066 and $X=80.194401,\ Y=1.619987$. The Frobenius upper bound is below 32.89. Multiplying the second row by $7.727839$ and adding $(67.710/\sqrt3)$ times the exterior forcing and $10^{-199}$ times the physical response gives a bound below 263. The exchanged orientation gives less than 290. In this step the $10^{-199}$ physical response is inside the common $67.710/\sqrt3$ factor.

## Reproduction

Use the [rational roster reader](../notes/r508_physical_material_integral/r634_three_wave_first_return.py) on the original two inputs of run 48539611437 with the above eleven cuts and expected length 31784. The exact group removals are $422,211,150,145,233,35,63,885,3284,119,49$. Increasing retained and removed LF lists have SHA-256 71571037e5b1a794fa97dc0e7b9c1edb99b65a311d385bee11bbe323fa604eeb and 856d4d59af83ebe914e9786798c9012fe261d99cd7ec17971d368b0f9cce466b. The full count is $31784+3-8=31779$, including the three controls. Neither the two gauges nor the phase test is dropped. The new finite Schur inverse remains to be obtained.
