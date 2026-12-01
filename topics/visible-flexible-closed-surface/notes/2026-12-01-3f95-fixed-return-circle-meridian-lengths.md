# Material length between two fixed return circles of the b11c waist

The two outer charts have the same prescribed meridian length. For the named material parameters the directed integer calculation gives

| Material interval | Lower bound on length | Upper bound on length |
|---|---:|---:|
| [.902,.973] | .1645866264558132 | .1645953574173890 |
| [.902,1] | .2297155730498599 | .2297260150640773 |
| [.640,.973] | .6705815954696401 | .6706229831649776 |
| [.550,.973] | .8007298166003584 | .8007767211366591 |

The metric is `b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db`. On these charts R447 retains the unmarked outer R395 tensor. Writing $p_0=(28/25)^4$, $z'=-(5/4)f'$, and $P$ for the original Volterra solution, its radial coefficient is
$$
E=r'^2+z'^2+ \frac{p_0^2 P^2}{320000}(10z'^2+9r'^2).
$$
The calculation includes the original shooting root in the closed bracket $[-.3883029695,-.3883029692]$. It uses the true continuous $P$ on every panel, with the original positive weight $f'$ and running mean $B=(\int_0^v f' P)/f(v)$.

For a panel of width $h$ on which $|A|\le M$ and $hM<1$, $P'=AB$ gives a simultaneous bound for $|P|,|B|$ of $\max(|P_l|,|B_l|)/(1-hM)$. The running weight $f(l)/f(v)$ lies between its right-end value and one. The code therefore encloses $B(v)$ in $B_l+[0,1-f(l)/f(r)](\operatorname{range}(P)-B_l)$, shrinks the two interval enclosures three times, and integrates $P'=AB$. This treats either sign of $A$. Every endpoint operation uses directed integer arithmetic with scale $2^{112}$. The reported lengths sum the product of the exact rational panel width with the complete interval for $\sqrt E$. Run `node scripts/3f95_strong_waist_full_meridian_chord_lengths.cjs 65536` at source commit `ba0d5738eb4b5acb63a709665b1835ca1efd9d38`.

For a deformation with relative first-form error at most $\epsilon$, every pair of material endpoints on this meridian satisfies $|Q_1-Q_0|\le L\sqrt{1+\epsilon}$. For old endpoints $P_i$ and moved endpoints $Q_i$ the triangle inequality further implies
$$
 |P_1-Q_1|+|P_0-Q_0|\ge |P_1-P_0|-L\sqrt{1+\epsilon}.
$$
The numerical experiment on the closed field `5fb676265c78158b4eca8dc3d444900bdc68f121fe6e2a9ec7d86cd998aa67b5` evaluated 23 times and 79 azimuths. On [.902,.973], the upper and lower walls attained chord-square divided by numerically integrated length-square minus one of .00639226126296788 and .006221922496312926. On [.902,1] these observations were .004255864368741813 and .004121663680278331. The full raw numerical report has SHA-256 `55ba4b1f62f19f0d9408bb8452be3725dc5aad191c49fa605f32e239e9d1fb12`. Its endpoint coordinates come from floating-point evaluation. A directed enclosure of the actual endpoint positions is still needed to certify these measured lower bounds. The length enclosures above apply independently of any boundary constraint imposed on the position solver.
