# Four frame and chord tests exclude the fixed wide-mirror radius

The two registered mirror meridians and their specified reflected copies force a physical diameter of at least $3.05335557$. At the resulting necessary normal radius $r=0.305335557$, their prescribed positions and frames contradict the rational middle metric from run 47236295396. The positive-curvature frame matrix alone gives a strictly positive defect exceeding $1.84466949$ at $107/256$ of the physical bridge length. Its Gauss curvature there is approximately $5.89376245$ and the first mirror's signed meridian curvature is approximately $-1.98491799$. This rules out a thick exact bridge preserving these two meridians, their registration and this radius function. The earlier 18,892 scalar, sign and shape constraints on that function continue to hold.

The computations use the 513 saved stations on each physical meridian. For each test the table gives the greatest **lower bound on its signed defect** among the tested stations, rounded for display. The units depend on the row. The second radius imposes a stricter design requirement. A positive lower bound supplies a witness on its own. A negative value only reports the outcome of these finite probes.

| Test | Material station | Required $r=0.305335557$ | Design $r=0.306$ |
| --- | ---: | ---: | ---: |
| Positive-curvature two-column operator | 214/512 | +1.84466949 | +1.85394422 |
| Registered quarter-frame lift | 214/512 | +0.75657829 | +0.75923963 |
| Quarter-frame rotation with either lift | 222/512 | +0.70218539 | +0.70737125 |
| Quarter-chord prediction from both true ends | 215/512 | +0.55153043 | +0.55679894 |
| Absolute intrinsic curvature | 214/512 | −4.83242140 | −4.78589068 |
| Nonpositive-curvature two-column operator | 498/512 | −0.35739873 | −0.35642529 |
| Full-circle odd spin | 214/512 | −0.51742722 | −0.51959654 |
| Midpoint chord with intrinsic distance lower bound | 461/512 | −0.36211326 | −0.36164816 |

The first matrix compares the changes of both physical normal and meridian tangent over the same quarter latitude. In the positive-curvature chamber it tests $\|[\Delta N+h\Delta Q,\Delta T-(p'/p)\Delta Q]\|_{\rm op}\le d\pi p/2$, with $h=\operatorname{sgn}(f_0)(B+K/B)/2$, $d=(B-K/B)/2$ and $B=1/r$. The two-ended chord uses the independently registered positions and both endpoint frames. The unsigned rotation permits either spin lift. Each of these three witnesses survives without selecting a lift at the pole.

The signed quarter test adds the hypothesis that the specified two vertical Cartesian mirrors extend all the way to the regular upper pole. Symmetry then fixes the two outward radial directions exactly on the horizontal coordinate axes. The archived finite columns equal $(1,0,0)$ and $(0,1,0)$ in the specified gauge. The $10^{-3}$ comparison selects the discrete signs. The remaining meridian length is exactly $136692104945101/281474976710656$ in the registered input, so its normal rate budget is less than $1.591$ radians at both radii. Both recovered winding offsets are zero. The full-latitude odd-spin condition was nonvacuous at 29 stations per radius. The midpoint-chord row reports its greatest defect at angular separation $\pi/4$.

The preceding directed comparisons of the mirror and hard-rim subsets, including signed normal balls, remain in the receipt for run 47242844786. They gave the diameter bound used here. They need no repetition to exclude the combined radius and meridians. This conclusion addresses the exact registered completion. A finite relative-Gram tolerance without matching control of connection data requires a separate stability argument.

## Reproducibility

The public calculation used run [47245300808, job 144746942915](https://github.com/Rogerhu12/math-research-public/actions/runs/47245300808/job/144746942915) at main commit `def2e9b8825f6b42b1ec76c84d7a909d7428cc29`. The source blob is `46794720d4252cc6ad02642dc2588ce97b7ddc2e` (SHA-256 `db56e751ac0020bc42bf09a7443bfe541e22bc8cbe586a3353e71fb02c7bf711`), the configuration blob is `494947cfb133cd21c57747ab6c93ad07ff4b16d8` (SHA-256 `1f8c806f1c667e213746390dbe4b5168c791ec2cec6371aaaca9709dc4297d2d`), and the workflow blob is `cc21863da675d97830a0d57d462a901bd68b5dff`.

| Input or result | Bytes | SHA-256 |
| --- | ---: | --- |
| 513 fixed mirror and radius boxes from run 47242844786 | 1,236,832 | `d6c2817a1d7c41c81aac5d0a5c26a9e7be69fc10a89769e9fad8076b8f392049` |
| Fixed rational radius from run 47236295396 | 228,745 | `fd36893fbaa6747f800d323d0ae85a16894c828bbdcc2886b2135a4bd3bcdb56` |
| Original mirror controls from run 47233858372 | 30,059 | `771968177787c0fe446eb7610766fa2dbae512dce8223c39cbf3c2ad119b0a86` |
| Registered upper disk from run 47154827256 | 1,079,267 | `513f84137059c0f13b0f19187e972829a5ca4520fdfa8efe1fe71db35c7524bb` |
| New summary | 7,169 | `d5e1af7732414ba811965871261ada3897bc4cdfc643a0afa6ccda67816b660b` |
| Artifact 15793807252 | 4,823 | `b90e154274e90c9c4232e4ded7d493c7580a275a28ca53f4c28143d9dbf9c4bd` |

The outer calculation took 714,523,317 ns, including 501,045,954 ns inside the scientific reader. It evaluated the cubic heading integrals by exact rational arithmetic and checked both recovered angles against their archived normal boxes. It performed zero mirror-position integrations, prior direction optimizations, prior ball comparisons or prior radius solves.
