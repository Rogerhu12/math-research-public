# The long flat part reverses two rulings, while a short ruled collar gives a smoother complete polar annulus

The [saved signed polar clock](2026-12-04-47399163237-the-full-sign-schedule-clears-the-independent-quarter-gates-and-saves-the-joint-metric-before-the-spatial-entry-stops.md) has identically zero weights on eleven consecutive spans from $x_0=0.00218197187276$ to $x=0.41666666666667$. Its curvature is zero throughout that positive-length interval. The true radial normal rulings computed from both [saved finite Cauchy inlets](2026-12-04-47409868952-the-first-negative-cauchy-collar-on-the-signed-polar-radius-is-accurate-before-its-first-flat-rim-and-the-continuation-bends-too-sharply.md) reverse the order of nearby material labels well before the flat interval ends. A short accepted part of the ruling and a frequency-dependent extension of both spatial rims give a distinct complete annulus. Its maximum absolute principal curvatures on the two independent grids are $7.23017$ and $7.24366$, down from the $84.34$ and $90.40$ seen in the prior constant-acceleration join. Its actual metric and normal tube still fail.

## The finite ruling data

Let $P=P_0+vs$, where $s=L(x-x_0)$, let $\alpha$ be the original material label, and write $\beta=m_0/\ell_0$. Develop the straight generator $X_0+\sigma(T_0-\beta e_0)$. Put $a=P_0/P$ and $d=\sqrt{1+\beta^2(1-a^2)}$. The generator and the material longitude $U$ at its new radius satisfy
$$
 \sigma=\frac{s(P+P_0)}{P d+P_0},\qquad
 U=\alpha+v^{-1}\arctan\frac{-v\beta\sigma}{P_0+v\sigma}.
$$
Two distinct incoming labels may not reverse their order on a regular continuation with nonzero circumferential second form. Non-reversal at every intervening station is necessary. A second check compares the Euclidean chord of the two transported unit normals with $P\Delta U/.344$.

| Read at $x=.16$ | 4,096 native labels | 8,192 native labels |
| --- | ---: | ---: |
| Minimum sampled $U_\alpha$ | $-1.70969$ | $-5.50700$ |
| Original native index and stride of the reported pair (zero based) | 3041, 8 | 2094, 16 |
| Final oriented material separation $\Delta U$ | $-0.14157654$ | $-0.14146158$ |
| True normal chord of the stored data | 0.01973950 | 0.01974010 |

The finer grid first reported a negative Jacobian at $x=0.02728939$ on the scanned stations. The coarser grid already had a positive two-normal excess at $x=0.05777696$ while its sampled minimum Jacobian there was $0.04007$. The finite original states, interpolated ratios and straight generator formulas define these observations. They do not by themselves enclose the analytic shoulder's evolved second form or imply failure for fixed nonzero metric error.

## The complete short-ruling trial

The fine resolution satisfied the preliminary positive-Jacobian and two-normal thresholds through $x=0.02011584$. The selected complete definition uses the native Cauchy primitive at the start, the short ruled piece, and a two-ended spatial extension from $x=0.01365965$. At each receiving and departing circle the position and its two radial derivatives are evaluated in the original material angle. Each real Fourier pair decays away from its boundary with three Taylor coefficients restoring the exact radial two-jet of that mode. Short residual collars restore the omitted angular content of the actual end functions. The original body is recovered beyond the join. Four continuations were measured with right endpoints $0.080,0.103,0.130,0.162$ and factors $0.38,0.78,1.28,0.75$. The selected one is the second. Full rim jets, normal probes and both independent arrays were recomputed from this same spatial function.

| Selected complete graph | $108\times211$ | $136\times255$ |
| --- | ---: | ---: |
| Relative Gram spectrum | $[0.638924,1.439862]$ | $[0.638671,1.451286]$ |
| Maximum absolute curvature on the retained inner part | 2.69799 | 2.69830 |
| Maximum absolute curvature in the joining part | 6.26780 | 6.26958 |
| Maximum absolute curvature on the whole annulus | 7.23017 | 7.24366 |
| Minimum horizontal support margin at $r=.344$ | 0.1283043 | 0.1283043 |
| Maximum origin radius | 1.719196 | 1.719194 |
| Inward ball penetration | 0.054325 | 0.055712 |
| Outward ball penetration | 0.010306 | 0.010270 |

The peak of the finer grid is in the unchanged part at $(x,u)=(0.35064935,3.45841167)$. Its inner unblended Gram error reaches $1.90\,10^{-6}$. The fixed common reference, the old full material control and all material second derivatives are saved. The eleven-span flat clock poses a distinct obstruction for the stored rim geometry, even though short ruled continuation improves the explicitly attached surface.

## Reproduction

[Run 47411210265](https://github.com/Rogerhu12/math-research-public/actions/runs/47411210265), job 145314898278, attempt 1, trigger `8763f3625ddae01c8e456efbeb8edf19cf73a479`. [Ruling and spatial source](../scripts/r938_follow_the_flat_normal_rulings_from_the_saved_signed_cauchy_rim_and_restore_an_angularly_regular_full_polar_annulus.py) blob `436fc21df7e3648a825019393573aae2d424d588`. [Complete evaluator](../scripts/r938_measure_the_native_flat_ruling_contacts_and_the_complete_two_rim_spectral_join_on_the_signed_polar_material.py) blob `88066432e82c9c9f20eb8ebfe3e8d721a1f73f9e`. [Configuration](../computations/20261204-first-signed-flat-rulings-and-an-entire-frequency-resolved-cartesian-world.json) blob `df4d1add3d48dac17f5064c7edf15281f18673ef`. Workflow blob `20368d93eec82dc8a40415aacc05611f380d2b7d`. Both earlier Cauchy trajectories were recovered with zero additional steps on their paid domains.

[Artifact 15880708401](https://github.com/Rogerhu12/math-research-public/actions/runs/47411210265/artifacts/15880708401), 8,260,236 bytes, SHA-256 `b370f8d398fafb46012fac4422e8a11db0525e4ffca93286ab320a556aa50b56`.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `complete-frequency-resolved-flat-ruling-polar-annulus-0.npz` | 3228093 | `b2d1304931d591c02c4b3cccaf71b8fb4fddab0e5f3b7a3fdbec866b2fe41480` |
| `complete-frequency-resolved-flat-ruling-polar-annulus-1.npz` | 5024378 | `71ba0255b3504ffde077631e28d8989bbe61e802b01bd5cdefcd42594ee2e5fb` |
| `summary.json` | 44097 | `f3c280cd2fad5691a61249bcf0978831be3dd28aafe81d5b8645ad6b603b11d1` |

Contained computation took 20720640492 ns and the full elapsed timer recorded 21336332285 ns.
