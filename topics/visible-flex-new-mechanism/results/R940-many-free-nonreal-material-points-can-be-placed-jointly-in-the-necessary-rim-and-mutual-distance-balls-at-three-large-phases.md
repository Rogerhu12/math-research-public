# Many free cap material points pass a coupled necessary spatial test at three phases

Fix 176 separated free material points of the registered smooth nonreal cap and 256 genuine hard-rim stations. Each phase carries **60,456 simultaneous constraints**, including every one of the 15,400 free–free pairs. On all three phase inputs the necessary outer system admits an exact finite primal placement at a distance factor below one. The stronger sufficient systems from the stored lower intrinsic distances require factors larger than one. The bounds for the two finite systems leave the exact one-Lipschitz placement question open.

| Phase | Necessary outer dual lower | Necessary outer primal upper | Sufficient inner dual lower | Sufficient inner primal upper |
|---|---:|---:|---:|---:|
| \(\pi/8\) | .96838537 | .97450498 | 1.00928094 | 1.00929147 |
| \(3\pi/16\) | .96944874 | .97120980 | 1.07699830 | 1.07700669 |
| \(\pi/4\) | .97006566 | .97278159 | 1.09563336 | 1.09564205 |

These factors govern the edges incident to the selected free points. Distances among the prescribed hard points were covered in the [complete hard-pair result](R940-the-entire-smooth-nonreal-initial-sphere-passes-the-necessary-intrinsic-length-test-for-every-hard-disk-material-pair-through-the-whole-motion.md). The new placement enforces the free–free edges jointly, beyond [individual intersections with rim balls](R940-every-sampled-free-nonreal-material-point-admits-a-simultaneous-world-position-in-all-256-necessary-moving-rim-balls.md).

## Distance bounds and spatial witnesses

All free-to-hard lower and upper distances are recovered from the original true smooth-surface archive. A free-to-free upper bound follows from either two previously verified routes meeting a hard vertex, or the short-chord reach estimate. The latter uses the integer-position errors at both actual initial endpoints, reach .814 rounded inward, and a directed arcsine before outward price rounding. Finite shortest-path closure improves the resulting matrix without changing its upper-bound direction. Lower bounds use the initial world chord and the distance triangle inequality through every available rim vertex.

For a hard edge with material length in \([l,u]\), hard world center \(C\) and uncertainty \(e\), the outer constraint is \(|y-C|\le ku+e\). The inner constraint is \(|y-C|\le kl-e\). A free–free edge uses the same upper or lower rule with both unknown endpoints and no fixed-position error. The cone optimizer proposes positions and edge stresses. Each primal upper bound checks all 60,456 edges using rounded integer world coordinates. A dual edge force is rounded to a three-dimensional integer vector. Adding an exact compensating load to one registered hard edge at each free vertex makes its vector divergence zero. Summing the load work cancels every free coordinate. The remaining known boundary work divided by the conservatively priced sum of load norms times intrinsic lengths gives the reported lower bound. All final positions, edge forces, source material indices, coordinates, price tables and complete constraints are stored.

The necessary outer system has the larger radii. Its feasible primal is a witness that this particular necessary screen passes, and its dual is a genuine lower bound for the actual unknown-distance problem. The inner primal, with the smaller radii, bounds the factor needed for the actual finite points from above. The inner dual describes only its own stricter system. No continuum extension or common-metric immersion is asserted.

Run `47794155846`, job `146543582436`, source `851e90e57c21e7c5b8e264f18ee6abe342518190`, configuration `670d7c6d33ea56b7fa6b492d8101b55b63a62380`. Artifact `16048027505` contains 638,990 bytes, SHA-256 `883e84c9b724a3bd36491ab1c2f142dd0d9ad897ad674c45ff1773ff8d544875`. The outer job duration including imports was 2.429459415 seconds.
