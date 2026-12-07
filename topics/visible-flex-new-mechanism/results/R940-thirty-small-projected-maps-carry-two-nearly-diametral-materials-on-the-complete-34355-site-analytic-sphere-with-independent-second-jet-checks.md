# Two nearly diametral materials on the complete analytic 34355-site sphere

The initial sphere is the selected compact normal-graph component of the entropy field with 34355 actual finite sites, inner and outer radius 1/2 and fixed entropy parameter 2⁻²⁷. Its reach exceeds 0.435712 and its diameter is below 4.346153. This motion keeps its image fixed. At the sampled endpoint the marked distance drops from 4.344825763345877 to 1.7196594332946642, giving the material quotient lower bound 1.3125831650256066. The largest observed relative metric error throughout the thirty steps was 122.99095189185452. The image quotient is zero. [Initial component and geometric proof](R940-a-selected-analytic-34355-center-entropy-sphere-has-a-certified-normal-graph-reach-above-0_43571-and-diameter-below-4_346153.md)

## Labels and the diameter scale

Take two integer sites maximizing their separation and the outward unit directions along the line joining them. Sites 22273 and 33697 supply the two original sphere poles at distance 1/2 from the corresponding site. The supporting plane orthogonal to the joining line touches the raw body at each pole because the body contains the site balls and is contained in their convex hull. The initial analytic labels are obtained by following the true normal-graph fibers at these poles. The fixed diameter scale gives the endpoint chord threshold 1.7371339633458773. The distance change divided by two bounds the maximum displacement after any Euclidean isometry, including orientation reversal, by the triangle inequality. This uses the same two material labels throughout.

## A motion on the whole surface

Each step has displacement field consisting of an affine map about the midpoint of the two marked sources and two Gaussian functions with actual vector coefficients. Compose this with nearest projection onto the selected analytic sphere. At fractional step a between zero and one the ambient displacement and its derivative are bounded by a times their full-step bounds d and l. The maximum bounds from the 30 stored controls are 0.12438393638031353 and 0.10478148748667471. These bounds use the actual initial diameter, the spectral norm of the affine displacement, the sum of the two coefficient norms, and the maximum of the Gaussian radial derivative. The complete formulas and controls are in the source and archive below.

Take r=0.43570. The nearest point of x+aV(x) is within 2ad of x. The two-sided tangent sphere inequalities imply that the oriented surface normal is 1/r-Lipschitz in chord distance. Consequently the orthogonal projection between the two tangent planes has smallest singular value bounded below by sqrt(1−(2ad/r)²). After adding the displacement derivative, the tangent map before the invertible normal-coordinate factor has smallest singular value at least sqrt(1−(2ad/r)²)−al. Its reported minimum across the full steps was 0.716195432939852. The bound applies across every fractional step. Projection is unique in this tube. Every resulting surface map is a local diffeomorphism of the compact connected sphere and has degree one by the continuous path from the identity. Hence every step is a global diffeomorphism. The original whole-image reach and diameter hold for the resulting isotopy.

## Whole material derivatives

Each stored label has its own original orthonormal surface chart. The two first and three second material derivatives pass through both the ambient map and the nearest projection. For the latter, the same four-dimensional KKT matrix solves each tangent and second derivative system. The second systems include both multiplier derivatives and the third derivative of the analytic entropy field contracted with the two transported tangents. The largest difference between the transported and Eulerian unit normals was 4.58e−16. A separate contraction of the implicit Eulerian Hessian with both transported tangents agreed with the material second form within 8.07e−13. The greatest observed tracking error for a guide mark was 3.74e−10.

| Time | Actual chord |
|---:|---:|
| 0.00 | 4.344825763345877 |
| 0.05 | 4.231470340862463 |
| 0.10 | 3.902825751175520 |
| 0.15 | 3.415434257330229 |
| 0.20 | 2.866606486340316 |
| 0.25 | 2.298320935000531 |
| 0.30 | 1.719659433294664 |

The two NPZ members contain the entire reference field at the 7244 Eulerian stations, all maps and controls, and true material six-jets at 1051 registered stations on seven times. The complete analytic construction uses the formulas between stored times and stations. The derivative checks and chord values reported above are numerical. The full analytic reference is available for a separate shape search with both its initial and later metrics free.

Native run 47834533362, job 146681806939, push bdf363302c96b69fd9b0a55c86d98c7025767b6d. Actual scientific section 41.7639 seconds. Artifact 16066289121 has 3307694 bytes and SHA-256 74bf1f62fe59d04251405a8915708cd32ef35f90a8c7764a7443a0e62c0e0e17. Its two arrays are `actual-diametral-normal-graph-labels-and-all-projected-map-controls.npz` and `true-canonical-sphere-first-and-second-material-jets-through-seven-diametral-pair-positions.npz`. Source blob a7ccc7dfc1219860057355f8e3acadb37dd7a7c4. [Source](../scripts/r940_carry_two_genuine_nearly_diametral_materials_across_the_analytic_34355_sphere_by_certified_small_projected_maps_with_complete_material_two_jets.py)
