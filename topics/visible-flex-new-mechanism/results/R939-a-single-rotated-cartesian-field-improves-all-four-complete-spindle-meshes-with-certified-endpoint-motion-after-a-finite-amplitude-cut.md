# A finite rotated Cartesian field improves four complete spindle meshes while preserving certified endpoint motion

This calculation starts from the analytic material sphere of runs 47503768811 and 47505094706. It changes the actual three Cartesian coordinates on every frame, including the middle frame. Each candidate uses its own **one middle-frame induced tensor**, evaluated on the same material sphere at every time. Two true polar disks have zero correction on open neighborhoods.

## Results on four meshes

| Complete layout | Parent maximum relative Gram error | Accepted maximum relative Gram error | Accepted maximum absolute principal curvature |
|---|---:|---:|---:|
| First | .11879845 | .11739554 | 1.347642 |
| Second | .11924079 | .11744240 | 1.312820 |
| Third | .12235087 | .11952141 | 1.344227 |
| Fourth | .12339562 | .12054615 | 1.379605 |

The accepted frame family passes all sampled ordinary, both-sign and opposed-center rolling-ball tests at radius .716 on all four layouts. The fourth layout has maximum opposed residual below −7.68·10⁻⁹. These are finite curvature, metric and contact statements.

Run 47506765323 compared 18 rigid clocks and used a 741-coefficient integrable spatial field with the chosen clock. Seven linear programs and eight true amplitudes led to a .68 step on direction six. Its four metric errors were .1163182/.1162480/.1174041/.1187393, but on the fourth layout its curvature reached 1.4087797 and the ordinary and opposed residuals reached +.000001863 and +.000001937 respectively. Run 47507312233 recovered exactly that saved direction and read ten new amplitudes, performing no new linear solve. Among the tested numerators 3, 6, …, 30 over 32, the largest passing its finite curvature cutoff 1.3815 was **18/32 of the .68 step**. Tests at 21/32 and 24/32 gave maximum curvatures 1.385846 and 1.392093. The table uses 18/32 throughout.

## Endpoint bounds on the continuous surface

The material field is a nonnegative spline combination of three-dimensional control vectors, with total weight at most one. Its clock is a rigid rotation. Arb bounds the Euclidean norm of each accepted three-component vector, including the applied amplitude, and gives a uniform spatial displacement below .0024512538. Applied to the directed diameter bounds of the actual parent sphere, this gives
\[
D_0<7.151795023,\qquad D_1>8.226760757.
\]
The unaltered material pole-pair chords and the difference of diameters of the complete unmarked images give the simultaneous bounds
\[
\delta_{\rm mat}>2.288903162,\qquad \delta_E>.537482867 .
\]
Thus the registered endpoint pair passes the material threshold, and .716 exceeds one tenth of the initial diameter by more than .0008204977. These endpoint statements hold on the whole continuous surface. A uniform tube over the complete new family and a common tensor at the required tolerance are still open.

## Reproducibility

- 47506765323, job 145632701502. Kernel blob fa07b3df3407016b10b79669021372acc1b0966c, trigger 672151d4a33bc4489a984f3d1e66ea0dfc835851, config SHA-256 5c52e8a6d243a7ceb46b8104feaef2f047f1da365a6a3f9c4d9e4ad04aa47635. The 13201-byte summary has SHA-256 2868ac0bb2dade2a324386278bbc1c57ab3a5422dc16f95745284d6a630933f1. Outer elapsed 123.830888409 s. Archive 15927281488 has 221413421 bytes, SHA-256 75016ee14235377f6eb6f0c1068b9a708717e6fe093d971c5aed671de44c89b0.
- 47507312233, job 145634431350. Kernel blob ced533a7c701bf2716cbca619248bc39e8f36c1a, trigger 82e659fd958014619d0d0c915385a415cc88f7c0, config SHA-256 f4c3e8175a3e0d38bedf6ad6245ecebad9134ddcbf00ce873d227c7da8aa80dd. The 25682-byte summary has SHA-256 0ddde968f40b2f216aeca2ebad31699f56f704bba14e08010583904b98207612. Outer elapsed 67.962777704 s. Archive 15927555939 has 221378679 bytes, SHA-256 df0ea7d04e451fc31fdd0e4b97964f439b81c2ac2f8f2b24b993f11ab4846944.
