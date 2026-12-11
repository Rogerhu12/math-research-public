# Moving-metric fits to the wide saddle disks with two-sided rolling tests

**Status.** The four finite calculations completed. Their three Gram rows, radius and rolling-ball tests fail. An outer extrapolation also crosses a sector seam beyond the true mathematical belt; the reported values are sectorwise diagnostics.

The physical boundary data are those of [R1799](R1799-two-wide-isometric-saddle-disks-on-a-closed-four-turn-sphere.md). Two radius-$6/5$ saddle disks have a genuine common metric for $k=1/36$, $a=1/8+(2/9-1/8)t$, $b=-k/a$. Their centers have heights $\pm(4.35+.77t)$. The four-turn belt provides both outer rims. One unknown annulus and its quarter-turn reflection connect the three prescribed pieces. Each tested annulus imposed both hard material two-jets, including the disk's horizontal rotation as an unknown function of time. The high terminal centers come from this particular word.

## A moving common metric and the rolling derivative

At every spatial fitting point write $A_i$ for the $2\times3$ matrix of the two physical material tangents at time sample $i$, $G_i=A_iA_i^T$, $\bar G=\sum_iG_i/T$ and $C=\operatorname{chol}(\bar G)^{-1}$, with a lower triangular Cholesky factor. The four entries of $R_i=CG_iC^T-I$ were fitted together. For an actual position variation put $H_i=C\,dG_i\,C^T$. If $\Phi$ takes the strict lower triangle and half the diagonal and $P=\Phi(\sum_iH_i/T)$, then
$$
 dR_i=H_i-P(I+R_i)-(I+R_i)P^T .
$$
This includes motion of the fitted common metric. Both principal curvature penalties used the world tangents and spatial second derivatives. An independent radius penalty saw only the initial image. The initial radius allowance was $4.981$.

Each phase combined sampled points of both free annuli, both genuine disks and the complete belt. For every cloud point $p$ and sign $\sigma$ the code found the nearest cloud point $q$ to $p+\sigma N(p)$ and penalized the positive part of $1-|q-p-\sigma N(p)|$. On a fixed nearest-point branch with positive gap and nonzero distance put $w=(q-p-\sigma N(p))/|q-p-\sigma N(p)|$. Its derivative is $w\cdot(dp+\sigma\,dN(p)-dq)$, with
$$
 dN=(I-NN^T)(dF_s\times F_q+F_s\times dF_q)/|F_s\times F_q| .
$$
Both hard disks and all their reflected copies were differentiated with their actual fitted rigid yaw. The eight native test inner products for the forward and adjoint maps had relative discrepancy below $2.3\cdot10^{-15}$. These are finite tests on the active nearest-point branches. A positive debt gives an actual violating pair among the evaluated points; a small finite cloud debt would still need a continuous extension estimate.

## Four completed words

The angular carrier contained the true disk and belt rim data, a smoothed periodic continuation of the belt tangent, and radial cubic splines with odd horizontal and even vertical angular harmonics. Five cubic time controls moved the physical Cartesian coefficients. Each word ran ten steps on $13\times32\times5$ followed by fourteen on $19\times48\times9$; independent spatial/time checks used $25\times64\times9$ and $37\times96\times17$. The curvature/rolling weights were $.26/.42$ in the short and long words and $.12/.16$ in the two metric-weighted words. The lengths were $5.2$ and $6.4$.

| Word | Final independent relative $ss,sq,qq$ errors | Peak sampled $|\kappa_i|$ | Largest rolling debt | Initial radius |
| --- | --- | ---: | ---: | ---: |
| short | .232754, .154602, .242683 | 3.279 | .52720 | 6.25055 |
| short metric | .226768, .180255, .239173 | 13.355 | .96306 | 5.59971 |
| long | .278157, .176242, .257351 | 2.350 | .55711 | 6.27435 |
| long metric | .267320, .183559, .252384 | 7.145 | .98676 | 5.81770 |

Across the four final independent grids the maximum three-row mismatch at either material rim was below $1.3\cdot10^{-15}$. All interior Gram rows missed the requirement; the sampled unit-offset balls also intersected other test points. The initial fitted shoulders exceeded the prescribed radius allowance. None gave a full-rank, thick, quantitatively isometric closed movie.

The extrapolated outer seed used $Y=1.04+.12\tanh(s/.12)$ in the sectorwise belt evaluator. The true hard belt with its guaranteed extension only reaches $1.043$. At the final phase, for $Y>b$ in the overlapping adjacent turns, the opposite one-sided derivatives $-c\cos\phi(u_*)$ and $+c\cos\phi(u_*)$ at a sector junction are distinct, as shown in [R1795](R1795-saddle-port-annuli-on-the-four-turn-belt-and-a-wider-exact-disk-collar.md). Adding the periodic tangent extension does not change that jump. These source words therefore fail even the global $C^1$ test; their bounded sampled principal curvatures away from that jump cannot certify a full surface. The independently constructed smooth closed family of R1799 is unaffected.

The [solver](../scripts/r1803/wide_saddles.py) uses [physical_word.py](../scripts/r1795/physical_word.py) and [four_turn_rim.py](../scripts/r1789/four_turn_rim.py). Put all three modules on the Python import path, set the environment variable WIDE_SADDLES to the desired literal word and run the solver. The [reproduction ledger](../notes/2026-12-11-r1803-wide-saddle-words.json) gives the versions, native run and job identifiers, serialized byte counts, and SHA-256 for every word's history and control archive.
