# The integrated-longitude solve on the attained physical cap

**Numerical evidence.** The [script](../scripts/r940_move_the_actual_cartesian_parallels_with_the_material_longitude_integrated_out.py) and [parameters](../computations/20261211-entire-moving-oval-in-the-normalized-parallel-arclength-gauge.json) for run 48712438949 moves the actual Cartesian cap fields and eliminates each longitude through normalized ring arclength. The exact reduction is [the circle-primitive criterion](../results/R940-eliminate-the-longitude-by-a-single-primitive-for-the-entire-nonradial-material-metric.md). Each accepted field was retained for the following stage. The underlying analytic waist and its material quarter-turn are unchanged.

The independent tests at nine physical times gave the following maxima. Focal values are the absolute principal curvatures multiplied by the prescribed radius.

| Stage | Relative Gram defect | Ring-length defect | Shear defect | Transverse-speed defect | Focal value |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.0550571424 | 0.0036991721 | 0.0458104819 | 0.0248841039 | 1.1048607508 |
| 1 | 0.0480308143 | 0.0045650885 | 0.0396574574 | 0.0241643468 | 1.0975953328 |
| 2 | 0.0474633488 | 0.0047487028 | 0.0386923307 | 0.0212230290 | 1.0464085760 |

The last field has initial enclosing-radius test 1.4841878791015446. Its minimum normalized ring density and area density across the checks are 0.7387164000713128 and 0.7303032387513707. The largest Gram defect is at time 0, meridian coordinate 0.227965 and material coordinate 0.2578125. The largest focal value occurs at time 0, meridian coordinate 0.001 and material coordinate 1.3203125. These locations are available for a changed physical continuation.

The three finite-difference direction tests report relative discrepancies $5.21235\cdot10^{-7}$, $4.25899\cdot10^{-6}$ and $2.62483\cdot10^{-6}$. They are finite-step numerical tests. They do not constitute a bound on the exact derivative.

The returned fields fail both the common-metric target and the sampled focal inequality. The earlier whole-surface tube proof applies to its own fields. No such proof has been established for these fields. The completed run is retained as a physical input and as evidence that this particular continued finite-dimensional solve has stalled well above the requested tolerance. Further unchanged iterations have no identified benefit.

## Reproduction

The parameters name the original input artifact and its hashes. Run 48712438949 produced artifact 16492430866, whose archive SHA-256 is

`402ad5edbb5fe99be28dd959afad84c196570789f4a19cdf6de974824aad925e`.

The output arrays `parallel-0.npz`, `parallel-1.npz` and `parallel-2.npz` have SHA-256 values

- `4aff47d6e0994cd4d667e2faca9d7ae5897dbaba42e1c5a1ff229a754408d0c8`
- `e82730273f025841a6e50b8bfdb7d526a990b7edec2207f593bedf7ecf759ec6`
- `daa402d6953075392a57970e0885e94570065801c166a198d2587c056dbdb1a1`

The reproducible sources and these output identifiers satisfy the root data rule. The common exact solution remains unresolved.
