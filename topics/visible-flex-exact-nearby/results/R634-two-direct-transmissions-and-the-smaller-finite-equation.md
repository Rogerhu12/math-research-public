# A smaller finite matching problem after the two direct transmissions

At the same R607 state, eliminate **1361 additional actual trace magnitudes** from the [three-wave reduction](R634-the-three-wave-return-inside-the-twelve-group-estimate.md), with each old assignment preserved. The remaining dimension is **33299**, including the mean and control rows. The weak bound for the entire solved block in physical Wronskian units is **34.66** in both orientations. The corresponding two shifted fourth derivative bounds are **258** and **301**.

Use the same groups, exceptional set, actual three physical directions and all the same symbols as there. In both orientations between group 8 and groups 0 through 6 replace the non-first part of the rectangle price by $10^{-6}$ by [direct complete two-wing transmission](R634-full-transmission-past-the-first-seven-groups.md). No change applies to group 7. In particular the joint 822 first-insertion allowance is still present. Keep $217hh^t$ as the entire three-wave return in the comparison. In increasing order the thresholds are
$$
 3698.237,\ 2307.9112,\ 1726.84297,\ 1519.57977,\ 880.20133,\ 1028.30903,
 \quad671.85373,\ 503.26027,\ 219.57794,\ 53.20484,\ 18.37138 .
$$
All are at most the previous ones. Start from the original 37380 slow trace indices; the eleven disjoint removals now have sizes
$$
 342,\ 212,\ 150,\ 119,\ 192,\ 35,\ 56,\ 589,\ 2072,\ 265,\ 49.
$$
This gives $37380-4081+3-3=33299$. There is no change in the physical bases on the initial 16384 orders or in the reconstruction of any of the other rows.

The symmetric lower matrix $A$ in the preceding theorem has nonpositive off-diagonal entries. Here are two positive integer comparison vectors:

| Group | $u$ | $v$ |
|---:|---:|---:|
| 0 | 18722149 | 173995861 |
| 1 | 23760579 | 215035670 |
| 2 | 25420411 | 229476599 |
| 3 | 24398367 | 219888242 |
| 4 | 36496909 | 328244859 |
| 5 | 16188596 | 145969627 |
| 6 | 20627198 | 185886582 |
| 7 | 79287126 | 688263731 |
| 8 | 132839007 | 1044359804 |
| 9 | 166884920 | 1262484155 |
| 10 | 148923600 | 831837603 |
| E | 5045186336 | 18148992317 |

Rational substitution gives the strict componentwise inequalities
$$
 (A-.0205 I)u>997000\,\mathbf1,\qquad
 Av-10^{11}h>94700\,\mathbf1.
$$
For instance one may round the ordinary diagonal polynomial down in units $10^{-14}$, each price upward in these units and the mixed radical terms upward with the next integer square root. In the last mixed term use the upper endpoint for $d_{10}$, namely the rounded lower endpoint plus $10^{-14}$. The first vector proves positive definiteness by scaling rows and columns by $u$: the resulting symmetric matrix is strictly diagonally dominant with positive diagonal. The inverse of $A$ is entrywise nonnegative, since a negative minimum of $x_i/u_i$ would force $(Ax)_i<0$ there. Consequently $0\le A^{-1}h\le10^{-11}v$. This gives
$$
 h^tA^{-1}h<.001776,\quad\|A^{-1}h\|<.183,\quad
 r<(.183+\sqrt{.001776/.0205})/(2\sqrt3)<.1378 .
$$
In the previous two-row reconstruction substitute these values before taking the Frobenius norm. The unweighted rows and the $7.727839,\ 67.710/\sqrt3$ graph estimate give the claimed bounds, including both orientations with $146$ and $3.146$ interchanged. All visits to the infinite exterior remain in the simultaneous solve. This leaves the entire indicated finite equation and the uniform nonlinear inverse to prove.

Run [the exact comparison](../notes/r508_physical_material_integral/r634_direct_seven_return.py) as `python3 r634_direct_seven_return.py wider-ten-directional-arms.json small-retained.txt` with the two original inputs and hashes in the linked three-wave proof. The checker includes SHA-256 values for the final roster, all 4081 removals and the 1361 additions to the solved set.
