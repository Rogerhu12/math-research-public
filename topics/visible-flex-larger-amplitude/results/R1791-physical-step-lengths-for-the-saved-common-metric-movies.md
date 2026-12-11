# Physical step lengths for the saved common-metric movies

**Status.** Four continuations from the original R1787 coefficients accepted all 46 new steps and reduced both remaining metric errors. Their final independent position checks still miss the target. The resulting maximum sampled principal curvatures are incompatible with the desired tube at these sampled shapes.

In [R1787](R1787-a-common-metric-in-normalized-arclength-with-fixed-endpoint-chords.md) the linearized coordinate correction was divided by a global factor derived from the largest raw direction, angular registration and circumference coefficients. These coordinates admit weakly observed combinations, including changes removed by normalizing the directions and by proper pose. A large coefficient is therefore not itself evidence of a large material displacement. The previous calculation supplied final coefficient arrays and the two original material marks.

This continuation starts at each actual saved final array and keeps the same physical parameterization and marked chord constraints. For every candidate step it integrates the proper pose and reconstructs the Cartesian positions $P$ and both material tangents $U,V$. It aligns the trial positions to the previous positions by one least-squares proper rigid motion for each time. Under that same alignment the three pointwise step sizes are $|\delta P|/3.2$, $|\delta U|/|U|$ and $|\delta V|/|V|$. A backtracking trust region bounds their aggregate RMS and maximum. The code retains the coefficient-based divisor as a diagnostic only. Levenberg damping controls small singular values, and the merit includes the upper tail of the two centered metric invariants.

The first new grid fits nine times with $25\times48$ spatial points for 20 steps. The second fits thirteen times with $33\times64$ for 26 steps. Independent checks integrate the actual pose and differentiate the reconstructed Cartesian positions at seventeen and twenty-five times, respectively. Both use twice the angular resolution and twice the number of radial intervals. Relative Gram errors are measured against the initial frame, with denominators $E,\sqrt{EG},G$.

| Word | Largest old divisor on the new directions | First new stage $yy,yu$ | Second stage $yy,yu,uu$ | Largest final band curvature |
|---|---:|---|---|---:|
| Linear, fixed $H$ | 736.29 | .07786, .03422 | .13658, .03058, $5.81\,10^{-10}$ | 23.946 |
| Linear, free $H$ | 852.78 | .08628, .05386 | .07208, .02669, $1.59\,10^{-10}$ | 13.012 |
| Rotating, fixed $H$ | 920.76 | .11647, .03948 | .16609, .03523, $1.04\,10^{-10}$ | 30.322 |
| Rotating, free $H$ | 823.75 | .08536, .05690 | .07054, .02761, $4.28\,10^{-10}$ | 14.880 |

Every new grid accepted every scheduled iteration. For the linear free-circumference word the first-stage merit fell from .0036611 to .000015169. With the new spatial and temporal sampling, its second-stage merit fell from .000046718 to .000006999. All four words retain a marked half-chord difference of $.6456773069$. The upper bounds imposed on first spatial derivatives during one optimizer step do not bound the second derivatives of the resulting physical surface. Large curvature developed even in the best metric words. The results concern the central band, with the same measured polar input as R1787.

## Reproduction

Use [physical_trust_arclength.py](../scripts/r1791/physical_trust_arclength.py) and the R1787 producer with its existing dependencies. Set `TRUST_ARC` to the table word, `WORLD_CAP` to the completed case 2 polar archive from run 48711041092, and `CHECKPOINT` to the corresponding completed `common_arc.npz` from run 48714314491. The code checks each original file SHA-256 and loads its last coefficient key `x1`. The 27 previously completed fitting steps are not repeated. All new trial scales, physical displacements, damping and merit values are retained in the JSON. Use Python 3.12, NumPy 2.2.6, SciPy 1.15.3 and single-thread BLAS. Run 48715728156 completed all four new jobs.

| Word | Job | JSON bytes | JSON SHA-256 | NPZ bytes | NPZ SHA-256 |
|---|---:|---:|---|---:|---|
| rotating_fixedH | 149749647159 | 52157 | `947c27e080c7c9e21bdc86435ed3f57c5b7b4365e57a88fd8978912fe399774d` | 207964 | `e30e5a51da641e7d8fb4d71e747db89eac60dee4d332c235af88d54cb869a3ee` |
| linear_fixedH | 149749647432 | 52271 | `2fb0ad5930fd976169334b94bf51b0f5ea23a9a44fc9a9affe8ff50244be9a79` | 208097 | `4b99a4c3edd6b5f2612c97ca2619df8b488568908d67ff0edcf19a1f6e91fa33` |
| linear_freeH | 149749647458 | 52333 | `00b5a832f4f7a1d4a250676529516c048fba05a64774414cea79fa5c2121fdc2` | 207988 | `d2ba3ce9e1b310a1065b6561871e769489d9ef0939b15720e87043dfcde5a931` |
| rotating_freeH | 149749647574 | 52248 | `95d1c53eae2ca768ae21d406c61548b9813975a61012355aa4a8bba30a894de4` | 207988 | `a2dc2a9ae1b514885dfd0b3e7620b9e030f18240b9de0fb37adc86c1788fab0f` |
