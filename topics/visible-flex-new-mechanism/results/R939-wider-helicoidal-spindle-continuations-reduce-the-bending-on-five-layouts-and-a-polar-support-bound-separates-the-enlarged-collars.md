# Wider physical continuations and separation of the enlarged helicoidal caps

Run [47566222954](https://github.com/Rogerhu12/math-research-public/actions/runs/47566222954), job 145818470013, developed the short prototype from [the registered initial surface](R939-two-larger-registered-helicoidal-collars-carry-one-exact-metric-on-a-genuinely-reshaped-initial-sphere-with-a-uniform-displacement-bound.md). It kept the same initial positions, true induced metric and both endpoint poles. The two solid cap donors in this run have spherical material radii 0.73 and 0.65. A manufactured collar occupies only its registered part of each solid donor disk.

## A bound independent of the pole normal

Let a unit speed geodesic of length at most \(L\) join a pole \(P\) to \(X\) on an actual disk. Assume the magnitude of the shape operator is at most \(B>0\) on the geodesic, and write \(N\) for the unit normal at its endpoint. For any unit vector \(e\), put \(\sin\alpha=|e\cdot N|\). The final tangent has projection at most \(\cos\alpha\) on \(e\). Its angle from \(e\) can decrease backwards by at most \(Bs\) over length \(s\). Thus
\[
 e\cdot(X\pm r N-P)\le r\sin\alpha+\int_0^L \cos[(\alpha-Bs)_+]\,ds .
\]
The integral is nonnegative on the full range \(0\le\alpha\le\pi/2\). Maximizing yields the following polar radius with \(a=\arccos(1/(1+rB))\).
\[
 M_B(L)=
 \begin{cases}
 \sqrt{r^2+2(1+rB)(1-\cos BL)/B^2}, &BL\le a,\\
 L+[\sqrt{(1+rB)^2-1}-a]/B, &BL\ge a .
 \end{cases}
\]
Indeed, on \(\alpha\ge BL\) the objective is \([r+(1-\cos BL)/B]\sin\alpha+(\sin BL/B)\cos\alpha\). Its unconstrained maximizing angle belongs to this range precisely when \((1+rB)\cos BL\ge1\) and \(BL\le\pi/2\). On \(\alpha\le BL\), the derivative vanishes at \(a\). These maxima agree at the join. For \(B=0\) the corresponding radius is \(\sqrt{r^2+L^2}\). For two disks, every center on disk \(i\) has distance greater than \(r\) to every point on disk \(j\) as soon as the pole chord exceeds \(r+M_{B_i}(L_i)+L_j\), where \(L_i=S\beta_i\).

The directed calculation uses the stored exact dyadic disk radii, the previous outward-rounded curvature bounds and \(r=.718\). The two curvature upper bounds are below 1.390109 and 1.388262. The two signed-center polar radii are below 1.225130 and 1.144900. Both orders clear once the pole chord exceeds 2.596550. Its lower bound is the linear interpolation from 2.54599835729628685 to 7.30. In particular **all times from 0.010633472 through 1 clear on the two entire enlarged disks**, both normal signs and both source choices. The earlier four-history result concerns the original smaller disks. This calculation leaves the early enlarged-disk interval and the physical exterior bridge to be examined separately.

## Nine complete physical comparisons

For each half the actual continuation blends its current position with \(H_t+L_t(X_0-H_0)\). The common cap foot comes from the saved, injective registration and a smooth saturating radial clock. The plateau starts outside the true opening and extends over a positive width. Product differentiation gives all material two-jets, including derivatives of the physical frame. The calculation formed three actual donor directions of widths 0.87, 1.46 and 2.38 per half and evaluated six amplitudes per direction. The original frozen metric was evaluated at every source site at every saved time. Half-supports are disjoint, so taking the larger of their measured complete peak values gives the combined metric and curvature peak. Nine combinations were then evaluated as actual surfaces on all five layouts, including their opposed normal balls. Opposed balls can couple the two halves.

| Physical amplitudes | Relative metric peak | Absolute principal curvature peak | Opposed-ball excess at .718 |
| --- | ---: | ---: | ---: |
| Frozen new initial model and its existing family | .200256154 | 2.882249 | +.030920960 |
| South width 1.46 at .14, north retained | .200256154 | 2.639992 | +.030920960 |
| South width .87 at .53, north width .87 at .31 | .234359472 | 2.222546 | +.033979323 |
| South width .87 at .74, north width 1.46 at .53 | .261380317 | 1.909988 | +.050943354 |

The weighted objective selected the third row. The second row preserves the observed metric and ball peaks and reduces curvature. All directions vanish at the initial time. The unchanged initial frame itself has a sampled curvature of 1.6249659 on the fifth layout, exceeding \(1/.718\), so this family cannot have the required radius .718 while retaining that same initial geometry. This numerical witness suggests changing the actual initial surface. It gives no obstruction to other isometric realizations of its metric. The analytic diameter and endpoint displacement estimates from the registered initial model continue to apply through the unchanged initial surface and two endpoint poles.

The program is [the physical continuation and support calculation](../scripts/r939_continue_the_two_actual_registered_helicoidal_collars_through_wide_disjoint_spindle_strips_on_their_frozen_new_initial_metric.py). Trigger `f711d16daa0d7831901e6c07f79229c255562212`, source blob `0741692f1fcd30c24e2a2fe71d57f84d3a3fb261`, configuration SHA-256 `51fbd528898b0e2055f1dc678fc4025530cd3cb0226870b120ee18501f989e35`. Artifact 15952118468 has 207440768 bytes, SHA-256 `5f76df1f51f1b7aac32c0cf2ad48223cd1fb229c2337bbcebd70306eda0cb255`. The 28078-byte summary has SHA-256 `833cdfa6e0293d82b5f68bf721e494ddd62d074d377db0c6084b00d35bbe8348`. Saved fields include every new physical two-jet direction and all five selected full surfaces. The complete scientific step took 110.603 seconds including import.
