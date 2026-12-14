# R3976. Overlap of the true material cells in sixty exterior pressure tests

Apply R3972 on R3732's fixed pressure sequence at its final value. On the closed moving pieces other than 36 and 37, excluding the two frozen transitions, the entire true price is below $.91543$ ppb. This uses the same maps as R3848.

In [49272260832](https://github.com/Rogerhu12/math-research-public/actions/runs/49272260832) read the 42 signed archive and report pairs. For the shoulder of each piece take the zero-based maximum over $7,11,12,13$ separately on **each** background radial interval. On the original 57 shoulders use R3972's formula. For pieces 20 and 21 apply R3446 and R3454 to each such interval with $.006$ at the nodes, and on 61 take the four consecutive stronger R3454 reports and their own formula. These four archives contain only the cells through the final recorded progress point in each batch. On cells absent from the corresponding archive use the complete SURFACE_SLAB readings from [49141461531](https://github.com/Rogerhu12/math-research-public/actions/runs/49141461531), rounded up by batch to $.425252,.216370,.065886,.009677$. Take cell endpoints from the original R3438 grid, checked identical wherever both records are present. All three tests norm over the remaining material coordinate and time for each radial interval, including its ends. Round the observed maximum up by $10^{-7}$ ppb before taking the estimate and add the same afterwards.

Take the pressure strips of R3692, R3696, R3684 and R3664, replacing the high transfers by R3740 and R3768 on precisely their respective lists. Keep the other time sections on every strip. Take the largest retained transfer plus $10^{-7}$, and add the largest background estimate over all overlapping intervals, including gaps of at most $10^{-12}$ between exported endpoints. Their binary64 endpoint errors are smaller than $10^{-14}$ by construction. Also retain the background estimates past the last pressure strip. On strips tested in R3824 we may instead keep its joint price before division plus $10^{-7}$. Apply the common R3580 divisor $1-2.2\cdot10^{-9}$.

The final readings on $61,20,34,33,38,19$ are below $.915425,.890192,.749701,.739129,.654010,.568440$ respectively. The remaining 54 pieces have readings below $.526529$. For 21 the four filtered readings are priced by R3446's 20 formula, using the same mesh and R3972's arithmetic. On 61 the largest retained reading comes from pressure strip 318 with background below $.491373$ and transfer below $.424053$.

The entire disks have zero added pressure and satisfy R3972. This is an upper estimate and does not count a new refinement.

SHA-256

    c6d7ecbd9af2038b042b8b7acbf3605da3ab1237d40d8bddbd0579e4992a24c1
