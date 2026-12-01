# R439. A third strict refinement with the retained R433 annulus

Let \(\mathcal E(X)\) denote the supremum of the normalized Gram operator error over every material point of the closed R395 torus and every phase \(0\le h\le\pi/3\). For the actual new position \(X_{08c}\) and its R438 parent \(X_{6fd}\), the enclosures give

\[
 .02122807745847<\mathcal E(X_{08c})<.02268837544663
 <.02412799557948<\mathcal E(X_{6fd}).
\]

For \(X_{08c}\) the complete normal tube has radius at least .36798 and its diameter is at most 3.679765601225181. Thus \(\operatorname{reach}/D>.10000093480\), \(\delta_{\rm mat}/D>.05176960\), and \(\delta_E>0\). The retained equatorial annulus has error below \(5.755678\cdot10^{-7}\). The global error still exceeds one part per million.

## Actual complete field

The parent's 37-span Cartesian control was elevated by dyadic knot insertion to 74 spans and extended from eight to twelve angular harmonics numbered in multiples of three. The two endpoint derivative constraints were preserved. Eight accepted physical steps generated control file 2af3d6a0f2c71496c1f79fe2159144653da1edb299f3def7e5de5a1f7720673c with coefficient SHA-256 cc299923bbcf0495f6e84dfeacb439077e22ff85dcb40cd010715c9aea397eea. Evaluation and quintic interpolation in each original chart produces the final position archive 08c583100c13f979fc3db02b9511fbd28d48f0ae3ca0ab6e3a1c1f90d50810ad. The R438 parent archive is 6fd9526efc6ececf25ac4ed7736716e52ba9a0aaf58decf331d4fe918ee637ad.

The lower charts 3, 4 and 5 occupy the inner wall, flat annulus and outer wall up to the exact cut \(v_0=1261007895663739/2251799813685248\). Reflection supplies the upper half. The opening and remaining annulus use the original archive 47883f0db8a8f90b9e303420b9a5cfc98cab0d9d58f7a3acf0579a3b6df4f596 and its terminal vertical acceleration adjustment \(-311/880453727150931968\). The two flat seams share all six physical jets with the coordinate factors \(25\sqrt2/4\) and \(625/8\). The inner equator uses the same vertical second-jet relation \(-400/391\). The bare motion is \(R_hP(v,u-h)\), with the four cusp heights added at their original material coordinates. The complete metric includes their original contribution. [R437](R437-closed-complement-retaining-the-sub-ppm-equatorial-annulus.md) [R438](R438-two-further-closed-refinements-with-the-retained-annulus.md)

The directed Gram computation used 1770 radial cells and 3072 angular nodes. It enclosed each of the three center Gram differences and its true radial derivative before division by the frozen metric. For a fixed radial parameter each signed unit Rayleigh numerator has angular degree at most 330. The angular maximum is enclosed using its vanishing first derivative and the trigonometric Bernstein second-derivative inequality. Original mark intersections receive the phase-uniform height-gradient allowance. Twelve disjoint chart groups cover meridian coordinate width \(5764607523034235/2251799813685248\). The terminal Gram receipt is 6a979f9ccb3ffd164d5fc09e7beeb0147ab0ce3d2461bb4604a4392183f14dcb. The parent point enclosure is recorded in e788bf927802171d6fa14091eff98cdb5f619c469069bb7a1bb1a1df50b04838.

## Diameter from nested support directions

The enclosure used 301056 physical nodes with 384 angular divisions and two radial subintervals per native panel. Piecewise bilinear interpolation on each chart gives a convex combination of four node positions with Euclidean error at most \(h_v^2\sup|P_{vv}|/8+h_u^2\sup|P_{uu}|/8\). Outward-rounded evaluation, the positional intervals of all nodes and the original mark heights give a combined one-point allowance \(p\le.00014651161014106608\). Rotating the bare image through any phase preserves its diameter, and the mark-height allowance applies at every phase.

Choose the unit direction of a diameter-realizing pair. After possibly reversing its sign, this direction has the form \(q/|q|\) on one of the three positive cube faces, with \(q_k=1\). Let \(a\) be its nearest face node in a mesh of spacing \(1/m\). The segment from \(q\) to \(a\) has norm at least one everywhere, so normalization is 1-Lipschitz there. Therefore the angle between the two unit vectors satisfies \(\cos\theta\ge1-1/(4m^2)\). With \(W_a\) the directed width of the numerical node cloud including its reflected half, this bounds the diameter by \((W_a+2p)/(1-1/(4m^2))\) whenever the maximizing direction is in that node's nearest-point region.

Every nearest node on the refined grid above a parent \((i,j)\) is in \((2i+e,2j+d)\), \(e,d\in\{-1,0,1\}\), on the same cube face. Testing the union of such nodes for every unpaid parent covers all remaining directions, including ties and face boundaries. The final upper bound is the maximum over all paid nodes on all levels.

| Face grid parameter | Nodes tested | Regions requiring refinement | Largest bound on this level |
| ---: | ---: | ---: | ---: |
| 12 | 1875 | 64 | 3.6852123759412443 |
| 24 | 362 | 42 | 3.6806323682634967 |
| 48 | 254 | 0 | 3.679471464392796 |

The resulting bound \(D\le3.679765601225181\) exceeds the finest level's maximum because it includes the bounds of previously paid directions. Receipt 9aae7608e4b1c9147a625399dd942be29d03c02521122eb4454656811423611f binds the physical position and both sampling and directional consumers.

## Complete normal tube

The initial 884 radial cells covered all three changed charts and every angular coordinate. The two-sided offset transversality at normal distances up to .37 was paid over every one of these cells. Across their union the cylindrical radius exceeds .42880974, the support \((p-(69/80)e_\rho)\cdot n\) exceeds .37514699 and the offset margin exceeds .00514699. The sign of the lower half's height, including the vertical tangent test at the inner equator, was also paid on all cells. The original retained annulus keeps its own full curvature and offset bounds.

For a requested normal radius \(r\), curvature is certified by both positive-definiteness tests \(I/r+II\) and \(I/r-II\). For unresolved curvature cells the directed consumer uses the center tests and radial and angular derivative enclosures for the diagonal and determinant. Scaling all actual jets by \(m=.37/r\) applies the original .37 test to the matrices \(m(I/r\pm II)\). A positive curvature test at a larger radius covers every smaller radius. The normal-offset transversality remains valid on the shorter normal segments.

| Radius | Angular divisions | Radial subdivision | Cells tested | Cells requiring refinement |
| ---: | ---: | ---: | ---: | ---: |
| .37 | 1152 | 3 | 884 | 263 |
| .36865 | 1536 | 3 | 789 | 49 |
| .36865 | 4096 | 5 | 245 | 13 |
| .36865 | 12288 | 4 | 52 | 44 |
| .36798 | 6144 | 2 | 88 | 0 |

The larger fourth-level count represents four children per previously unresolved cell. A direct check of the finite physical surface near outer chart coordinate .55565449 and angular coordinate \(\pi/3\) found curvature approximately 2.716868. The tight diameter bound permits the final radius. Each row inherits only the paid regions of that same physical field. Its exact rational paid width plus the widths of its remaining cells equals the full complement width. The terminal paid numerator and denominator are 5764607523034235 and 2251799813685248, with zero outstanding width. Every retained or newly proved final cell is valid at \(r=.36798\). The terminal curvature receipt is 1a4392040bbcc8027fa449ba95fd3f22439d3700b48907e7cb48e51979097ee8.

This field's inner equator has radius below .45101016 and its outer equator has radius above 1.33494778, with outer annular vertical speed above 1.31591845. The horizontal ray beyond \(69/80\) meets only the outer equator, whose first harmonic gives winding number one. Every parallel surface has the same degree on the torus of cylindrical-ray directions. The offset and curvature bounds make this projection a local diffeomorphism at all normal distances in the tube. Degree one gives a single point on each ray at a fixed normal distance. Along the ray the radial coordinate is strictly increasing with that distance, which proves injectivity of the entire tube. The degree receipt is 34bfb8a12e4e60bdbb70aadbfff755d12c6ba09023b98bd22460081383a0e075.

## Material displacement, image separation and meshes

The three retained equatorial material labels give centered-radius difference greater than .19049999961489 under every Euclidean registration, including orientation reversal. It follows that \(\delta_{\rm mat}/D>.05176960\). The four geometrically distinguished cusp centers have actual endpoint \(|n_z|>.99866325\). Their different noninteger curvature regularities force every endpoint congruence to preserve their labels, but a true pairwise chord changes by more than .01849578203. The endpoint images have \(\delta_E>0\). The cusp receipt is 543608dbe746af9eed7958fef066a8916b226c4344a6a18b721cd1d63b491b47.

| Phase | ASCII STL bytes | SHA-256 |
| --- | ---: | --- |
| 0 | 3744350 | 74abe4207837b4213988b446616757d9a233ece36aa08ccac6fe345794a2fcc4 |
| \(\pi/6\) | 3737880 | d38d49afc4b03aa256b90ac72b76284d61617b96f70da353eddf6ce8c8578e59 |
| \(\pi/3\) | 3742971 | bceaeda5711e5e3541ac5180a3c0825db0421e80d720d0a74956612627708a70 |

Reparsing each emitted mesh gives 6120 vertices, 18360 undirected edges, 12240 faces, two opposed faces at every edge and Euler characteristic zero. The mesh receipt is c265f34a708309b5c6c42e705e267d5c97fe2412d3537156dbcda41578898e2e.
