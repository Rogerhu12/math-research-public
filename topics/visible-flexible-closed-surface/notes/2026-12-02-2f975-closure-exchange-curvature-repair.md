# Physical repair of the off-endpoint contact and a tighter initial diameter

Five updates of the actual 11718 world-coordinate controls carry the field fde44f54 to fb822bd2. Both R464 13-span collars, the six closed charts and the complete four-mark metric b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db stay fixed. At the old off-endpoint witness every absolute normal curvature of the new field is at most 2.710076342758. The entire initial surface has diameter at most 3.684447467880. Their product is below 9.985135. This repairs the earlier obstruction at that point. The new field has no certified all-time reach or embedding yet.

The line search guards six complete physical grids, including 35/79/19, and two additional meridian/azimuth neighborhoods sampled at ten phases including exactly 11π/16. The first neighborhood is on lower outer chart 5 at meridian 221/256 and azimuth 835(2π)/1024. The second contains the formerly reported terminal chart 3 position. For each large trial that cannot make sufficient progress, exchange its newly exposed complete-Gram and curvature contacts into the linearized quadratic subproblem at the current field. The smooth quadratic norm uses differences of neighboring radial rows and decreasing angular and Chebyshev weights. Each search evaluates the actual new first and second forms, including both signs of the principal curvature. All five accepted fields and their step multipliers are:

| Physical SHA-256 | Multiplier |
|---|---:|
| 1988a7f23fc535537b02ed60844db718f3459dbd3b5302d30cfb6d3c8cee6005 | .20 |
| 693901a0b2e63f64ee4acf822213c15c4b5504ebd0aafa781f47caa80d0c309b | .05 |
| 401bbc344408b4f2c9c4bebeb37a0d1f9bbad7c56fe78b9152faa10a1e81c460 | .05 |
| 6ff9dccdd00fbbd89172aef1c616280e6e3f2c1191dced2d828e4cdc8f284a7f | .10 |
| fb822bd22901e38f94244cb23c633b74c4b44a8faaf31cd7c34363d0d8db9a3f | .10 |

Across all seven guard sets, the parent maxima were .2327504620018851 and 2.7379883249599337. The five-step maxima are .22366477146586258 and 2.721564293071747. The smallest observed determinant of the first form is .012287977643230192. A new independent grid of 467712 points at 39/83/21, shift .383, measures full relative Gram .22390517660372858 and absolute curvature 2.7234002259356385. The latter occurs at terminal time on chart 3, meridian .34315384615384614, azimuth 6.16077674523128. These are finite observations. The largest recorded resident set among the five accepted steps was 513952 KiB.

**Directed fixed-point evaluation of the repaired physical point.** Use the same nonterminal time, chart and material parameters as in the preceding obstruction. For the (32,6) direction the absolute normal curvature lies in [2.710037685760,2.710039973813]. Orthogonalizing the actual first form and evaluating the resulting symmetric second form gives its spectral radius in [2.710073673906,2.710076342758]. For an orthonormalized matrix with entries a,b,d, this uses abs((a+d)/2)+hypot((a-d)/2,b), with directed interval products and square roots. The new field's true initial chord at the same material pair as before lies in [3.669007315347,3.669007341559].

**Directed whole initial surface diameter.** Retain the prior full wing norm, transported base profile and seam correction enclosures. For every return position its displacement is a convex combination of the local degree-five spline control rows at the actual return arclength. At time zero each such row is a world-coordinate trigonometric polynomial C(u). Cover the azimuth with 64 cells. For every row and angular cell enclose its cylindrical components (C·er,C·eθ,Cz) by the value at the middle plus derivative bounds times 22/(7·64). The midpoint trigonometric values use outward fixed-point integer half-angle arithmetic. The derivative bound for each of the two horizontal components is the sum of the Euclidean horizontal Fourier coefficient bounds for C and for its derivative. The axial derivative has its own Fourier bound. On each outer-profile radial cell, directed integration of speed gives a range for the true normalized arclength. A free row with zero-based number i has support in [(i−2)/32,(i+4)/32] intersected with [0,1]. Include every row meeting the arclength range, as well as the zero end rows. The norm of the displaced profile is bounded above by the largest norm for these individual rows, because the actual spline weights are positive and sum to one. Apply the existing transported residual allowance once to this norm. Cells where the previous global norm already suffices retain it. For 1024 radial panels per profile piece this gives return norm at most 1.842223733940 and wing norm at most 1.773208610677. The new whole-surface upper diameter follows by the triangle inequality. The former fde44f54 diameter bound separately tightens from 3.698336888081 to 3.683968831714, with its earlier off-endpoint exclusion unchanged.

On fb822bd2 the four persistent equator labels give material displacement at least .195805168956 and normalized displacement at least .053143699472. The endpoint minimum-width reader, on this new field's own coefficients, gives initial width at most 2.457641448188 in the selected direction, terminal minimum width at least 2.600379965071 over all directions, and image separation at least .071369258442, or .019370410099 of the upper diameter. The threshold (10/D_{upper}) is greater than 2.714111162440. The independent sampled curvature is above this sufficient cutoff for a focal bound, and the global normal tube remains unresolved.

Starting from the reproduced fde44 archive and the R464 traces, use the following commands in the topic directory. The independent observer accepts a nondefault angular shift through its Python function.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python scripts/2f975-closure-bearing-exchange.py /tmp/rims/parents.json /tmp/fde44/latest.npz /tmp/fb822 --steps 5
python -c "import numpy as np; np.load('/tmp/fb822/latest.npz')['c'].tofile('/tmp/fb822.bin')"
id=fb822bd22901e38f94244cb23c633b74c4b44a8faaf31cd7c34363d0d8db9a3f
python -c "from importlib.util import spec_from_file_location,module_from_spec; s=spec_from_file_location('o','scripts/2f975-closure-bearing-observer.py'); m=module_from_spec(s); s.loader.exec_module(m);print(m.observe('/tmp/rims/parents.json','/tmp/fb822/latest.npz',[39,83,21],.383))"
node scripts/2f975-closure-bearing-offphase-successor.cjs /tmp/rims /tmp/fb822.bin 256 "$id" 32 10 5
node scripts/2f975-closure-bearing-tight-size.cjs /tmp/rims /tmp/fb822.bin "$id" 13 32 10 5
node scripts/2f975-closure-bearing-width.cjs /tmp/rims /tmp/fb822.bin "$id" 32 10 5 4096 96
~~~

Solver source SHA-256 787130aff73d43d1c354366b4d4aca226525f90d5e72e2d5822c9d3bc41e45cf. Off-endpoint successor verifier a79558a8ffe5cdcf0a746c024623b87dae8d902ba1f3271ba333535ac96f968f. Initial-size verifier dc950820b3a74384d7958bd59ae707410f2a39d7ae92f2baeebd66ca135d84f9.
