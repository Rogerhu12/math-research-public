# Closing both meridian endpoint equations reduces the northern bend and the twelve-layout metric maximum

**Numerical result on the explicit moving spindle sphere, with separate global displacement bounds.** The material domain, chart and fixed middle induced metric are those of 47516713727. The new unknowns move the actual surface. Eleven full layouts and three local regions controlled the step. A twelfth complete layout was evaluated independently. The combined maximum relative Gram error changed from .110428094028 to .109909533951. On the independent layout alone it increased from .109563354530 to .109890295723.

At each of ten nonmiddle times and 51 angular nodes, we solved two three-component physical endpoint equations, for radial speed and for radial speed together with the transverse projection on the original physical latitude tangent. The middle time retains its exact reference positions. For the radial equation the full input strength worked at all ten times. For the two constraints together the ten accepted strengths were .32, .32, .60, 1, 1, .60, .32, .32, .16 and .16. The largest stored endpoint residual after angular cubic conversion was below 3.18e−10. These residuals concern the finite physical quadrature. The integrated moving surface has its own latitude derivatives and metric, which were evaluated from its position field. The continuous endpoint equation and exact residual identity are in the [companion result](../results/R939-a-convex-endpoint-equation-prescribes-meridian-speed-and-its-projection-on-the-current-latitude-tangent.md).

The two resulting position fields were projected to clamped quartic radial splines with periodic cubic angular coefficients. There are twelve signed fields from the two spatial choices, two affine time factors and three angular factors. Five compact normal quadratics were added from the observed principal directions. Four successively separated finite strain and focal models led to a finite combination accepted at full amplitude. The source retains the signed coefficients, all four matrices, five bump descriptors, whole meridian controls and actual six spatial jets. At time zero, the whole-meridian control trust factors for the initial scalar and mixed fields were .01426674 and .00087684. The unscaled two modes separately generated large metric errors. Matching a speed before integration does not control the actual transverse jet after integration.

| Layout | Initial metric error | Final metric error | Initial max abs curvature | Final max abs curvature |
|---|---:|---:|---:|---:|
| Complete 1 | 0.109311275 | 0.109311275 | 1.35562131 | 1.35562131 |
| Complete 2 | 0.109332145 | 0.109332145 | 1.35592515 | 1.35592515 |
| Complete 3 | 0.109626735 | 0.109752059 | 1.35684441 | 1.35684441 |
| Complete 4 | 0.109924470 | 0.109909534 | 1.39892388 | 1.38691134 |
| Complete 5 | 0.109640506 | 0.109602135 | 1.35693358 | 1.35693358 |
| Complete 6 | 0.109111238 | 0.109111238 | 1.36488731 | 1.36488731 |
| Complete 7 | 0.109429554 | 0.109429554 | 1.38348202 | 1.38348202 |
| Complete 8 | 0.109709722 | 0.109909534 | 1.37286767 | 1.37286767 |
| Complete 9 | 0.109609159 | 0.109909442 | 1.37407059 | 1.37407059 |
| Complete 10 | 0.110121279 | 0.109909309 | 1.39218568 | 1.38700000 |
| Complete 11 | 0.110428094 | 0.109909534 | 1.36642033 | 1.36642033 |
| South, transferred | 0.098640213 | 0.098640263 | 1.39113645 | 1.38638914 |
| South, shifted | 0.103277757 | 0.103277757 | 1.39184155 | 1.38700000 |
| North, new | 0.099412534 | 0.099412534 | 1.41144644 | 1.38700001 |
| Complete 12, independent | 0.109563355 | 0.109890296 | 1.38715050 | 1.38715050 |

The new northern sector used five actual times on a perturbed 41 by 51 grid. Its initial peak 1.411446439 was missed by the prior complete layouts. All twelve final full-layout opposed normal-ball maxima at radius .716 are negative, with the closest old-layout margin only about 3.8e−9. There is no continuous global curvature or normal-tube certificate for this new body. The cap centers and registrations stay fixed. The new physical displacements are strictly below .002509375175 initially and .000006480107 finally. With the [certified initial supports](../results/R939-certified-directional-supports-bound-the-initial-spindle-and-leave-a-large-ball-for-changing-its-physical-surface.md) these give D0<7.156447802, D1>8.18243924378, unmarked displacement>.512995720 and material displacement>2.288903162.

Run 47517950221 failed during module initialization before any new scientific field was evaluated. The correction changes the imported owner of the shared core. The successful run 47518114109 / job 145668117480, trigger `39d42ec1f6c72e05a451f798d64312bba903788e`, took 223.220728961 seconds including imports. The source blobs are `8f823863f892552abc2fe9b17e2d5479ffa53dd4` and `f0d61e85735c46065189d293e3895c3b48f5409b`. Artifact 15932121423, 527,657,911 bytes, SHA-256 `0c0951b66ca4ffe3628cf6dd2ae53383ec995545fd5e5a639cf49ba5c3ea7308`, includes twelve complete world archives and all three sector files. The 35,811-byte summary SHA-256 is `00ea7e5296555652b0b1107c7807d691fc45454649e96c3fb2629c9181ece395`.
