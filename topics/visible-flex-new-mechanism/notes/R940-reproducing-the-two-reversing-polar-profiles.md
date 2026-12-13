# Reproducing the two reversing polar profiles

**Numerical implementation.** The [analytic construction](../results/R940-two-reversing-polar-profiles-on-a-closed-thick-sphere-with-exactly-isometric-endpoints.md) gives the smooth motion and the all-time tube proof. The [Node generator](../scripts/r940_generate_the_closed_sphere_with_two_reversing_polar_profiles_and_exactly_isometric_endpoints.js) at `93ba29166730f61a0863e7698bd7bb38abd0d7b2` samples each of its two choices. It has no external dependencies.

From the topic directory run

```sh
node scripts/r940_generate_the_closed_sphere_with_two_reversing_polar_profiles_and_exactly_isometric_endpoints.js .436 0 first.obj 1 direct
node scripts/r940_generate_the_closed_sphere_with_two_reversing_polar_profiles_and_exactly_isometric_endpoints.js .436 .375 mid.obj 1 area
node scripts/r940_generate_the_closed_sphere_with_two_reversing_polar_profiles_and_exactly_isometric_endpoints.js .436 1 last.obj 1 direct
```

Use `.640` to select the larger displacement. The second argument can be any phase in $[0,1]$. Use the same last argument at all intermediate phases to keep the selected correspondence. Both correspondences have identical endpoints. The integer after the output file refines each direction. Without any arguments the script prints a summary of the first choice at the halfway pose and writes no mesh.

The meridian angle uses the affine compression and convolution of the proof with $10^{-5}$ end padding, using a tabulation of the bump integral and first moment. The fixed quarter turn uses the same smoothing. Each cap is integrated by Gauss quadrature with the panels split at both ends of every smoothed transition. The transverse base has quarter perimeter $.006$. Its normal angle on a unit quarter of arclength is the linear ramp from zero to $\pi/2$ between $.25$ and $.75$, constant on the outer parts, convolved with the unit bump scaled to support $[-.01,.01]$. This gives four positive straight-side lengths. The area correspondence inverts the cumulative radial integral independently on each longitudinal line.

All default-resolution OBJ files below contain 10,306 vertices and 20,608 triangles with a common indexing. Their sizes are below 784,000 bytes. The generator checks each undirected edge has two incidences of opposite orientation, Euler characteristic two, positive total oriented volume and nondegenerate triangles. These are checks of the sampled mesh. The smooth normal tube, including the very small smooth transition intervals, is treated in the linked proof. The numerical settings do not certify an independent interval bound for these finite quadratures.

| Angle | Phase and correspondence | V8 OBJ SHA-256 |
|---|---|---|
| .436 | 0 direct | `53c14aa076e417f1c32c16eb26d28d27e5a6f3c9db5824baf31a1c872725e1bf` |
| .436 | .375 area | `7882950bfa500f7209ebce3f6d72c837c5f60bdbff7c2d4059288504a7ef4a20` |
| .436 | 1 direct | `4e7b9081378f464bce4827bd7a7c12da3b94a0594af7d31a9b3b2b8eeafd59c2` |
| .640 | 0 direct | `8be28ea842820cacab17fab03ca6a6bf4e9000bb3c83183a6d3a63da4e2926c9` |
| .640 | .375 area | `50d5c49ff4937498fbaca4aabbe1801d0c51127c13dad86e2de55e942be5c6d3` |
| .640 | 1 direct | `6f3a1bbeb802d827eefe98123eaafd1bcab66b3fc85603f59445f15de30a395e` |

Here the V8 check used the generated ASCII string before file output. The pole-center displacements were 3.00281901629 and 4.02095513100. Before OBJ decimal rounding, the largest absolute change of corresponding triangle edge lengths between the first and last meshes, computed by looping over all three sides of every face, was below $1.4\cdot10^{-15}$ for both choices. The endpoint mesh congruence of each individual triangle is expected from the cap reflection and the stationary connecting part. Spatial refinement improves sampling of the motion. The residual deformation between endpoints is still present on the smooth surfaces.
