# Simultaneous placement against 256 hard-rim balls on the fixed nonreal cap

At each of the nine phase nodes, all **24,335** registered free material points have a verified individual world position inside the simultaneous system of 256 necessary outer balls. The centers are the actual moving hard-rim points with their directed uncertainties, and the radii use existing upper bounds on the true intrinsic distances of the smooth initial cap. Every one of the 219,015 finite outer systems returned an integer primal witness. No four-site contradiction was found.

A stronger test uses the lower distance bounds with the hard-point uncertainty charged inward. At the terminal phase it certifies a world position inside all 256 actual unexpanded distance balls for 10,458 points. For 6,201 of them the same conclusion covers the entire terminal rim. For 1,490 registered free points it covers every rim angle and every phase. These statements concern individual free points. Different points must still be positioned compatibly with their mutual distances, a separate constraint for any complete short or isometric map.

## Directed tests

The source recovers the previously established true intrinsic distance brackets \(\ell_{ij}\le d_0(p_i,q_j)\le u_{ij}\) and the directed world centers \(C_j\) with errors \(e_j\). The brackets include the original nominal endpoint errors, admissible short-chord path prices and the transfer to the registered fixed relative smoothing. For a common reference metric at one ppm, lengths compared with the initial metric can increase by at most \(\sqrt{(1+10^{-6})/(1-10^{-6})}<1.000001000002\). The necessary outer ball about \(C_j\) uses radius \(k u_{ij}+e_j\) with this outward rational multiplier and outward lattice rounding. An integer candidate in all these outer balls is an exact feasibility certificate for that relaxation. For the sufficient individual test an integer candidate satisfies \(|y-C_j|+e_j\le\ell_{ij}\) for every \(j\). Both tests check integer squared distances or their outward square roots.

For the continuous rim, nearest angular sampling costs at most \(2P\pi/256\) with \(P=3.999\), once for changing the material distance and once for changing the world center. Moving from any phase to the nearest saved fitting time costs at most another \(P\pi/64\). These charged allowances imply pointwise existence at every intermediate time. They do not select one time-continuous realization of all free points.

For a possible obstruction the solver minimizes \(\max_j(|y-C_j|^2-r_j^2)\). A probability vector \(w\) on at most four sites yields the lower bound
\[
 \sum_{j<k}w_jw_k|C_j-C_k|^2-\sum_j w_j r_j^2.
\]
The minimum is attained. At an optimum the center lies in the convex hull of its active sites. In three dimensions Carathéodory's theorem permits four. Each potential exclusion is independently checked using nonnegative integer weights of sum \(10^7\). Axis-wise scalar interval intersection alone does not yield this vector condition.

## Exact finite scope

| Phase index in units of \(\pi/512\) | Points passing all 256 inner balls | Points passing the complete actual rim |
|---:|---:|---:|
| 0 | 23,480 | 21,682 |
| 16 | 23,185 | 18,724 |
| 32 | 22,591 | 17,537 |
| 48 | 21,543 | 16,185 |
| 64 | 19,708 | 13,180 |
| 80 | 16,038 | 10,710 |
| 96 | 12,588 | 7,788 |
| 112 | 10,952 | 6,344 |
| 128 | 10,458 | 6,201 |

Run `47792681862`, job `146538588680`, used the original intrinsic-distance archive without rebuilding a graph or evaluating new geometry. The spatial center solver is `a116607505f4b3fa97ce2ff8b46d3004d27c73ab`, the directed checker is `9e0dace9dccb2c39e7a9029f0d4fd971eeb99717`, and the configuration is `b5d5447484187778000b3dc44e710edfb8738b19`. Artifact `16048505264` has 30,344,615 bytes and SHA-256 `d687e21f4582cd084fab2bee68d8d5a7ccf8047da54b7cb7805b13231b24c9b3`. The scientific calculation took 6.653373338 seconds.
