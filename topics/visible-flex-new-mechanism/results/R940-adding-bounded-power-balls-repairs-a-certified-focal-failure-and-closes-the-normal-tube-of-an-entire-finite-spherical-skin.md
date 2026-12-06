# Exact normal radius and topology after repairing a focal trough of an entire spherical skin

The stages below use the same displaced hemisphere setup with radius \(S=1.22\), work radius \(R=1.03\), and the compact implicit body defined in [the skin construction](R940-prescribed-interior-and-exterior-ball-centers-give-an-explicit-skin-with-exact-hard-contact-and-a-variance-price-for-every-free-normal.md). The finite arrays of centers and their radii specify the whole body. Its boundary is a continuum. The smooth translation of prescribed caps or a common metric in time is a separate problem.

## Original and repaired inputs

On the first actual 7,422-site initial skin a triangle of three sites has an interior mixed-cell point of the zero level. The other 7,419 sites satisfy their power conditions. Exact rational and quadratic arithmetic gives the squared normal factor there as
\[
 27492113174780255958589983022216023839337943405/
 45671926166590716193865151022383844364247891968.
\]
Its square root is below .776. The computation certifies a failure of the prescribed gradient margin. In this triangle's open mixed cell the Hessian has both signs with absolute eigenvalues \(1/R\). The simplex has dimension two, so its two-dimensional eigenspace contains a tangent to the two-dimensional level. In that direction the absolute principal curvature is exactly the reciprocal normal factor. Hence the original reach is below .776. The signed test uses commit ebdfc27942998419b12d136ccfcc06fe74e5fefd and run 47673297269, job 146157230143, artifact 15997846075 (517 bytes, SHA256 e346eedbc17d3725a2a20f683bc14ebfc32e9f80c72b0a6beac18f7cbc757018).

The revised construction adds centers near the active barycentric means of low-gradient regions and assigns compatible squared radii. The exterior-center inequalities and convex-envelope budget are checked before each update. The retained mode 1 added 2,502 proposals in its first stage, 108 in its second, and 12 in its third. After geometric filtering and deduplication the final set has 9,955 sites. The approximate sample minima of \(|x-c|\) at the three stages were .9609312, 1.0079557 and 1.0150966. Some hard-center clearances were evaluated in floating point, with residuals up to \(2.83\,10^{-11}\). The result below applies directly to the stored site coordinates and weights and does not rely on those residuals.

The source is commit 6db69983e718ef7f048778ab776870b93cb6a0c2. Run 47670368951 retained the final centers and weights in `whole-weighted-closed-skin-2.npz`, artifact `active-spherical-skin-weighted-true-initial-radii-1` (15996916212, 4,359,874 bytes, SHA256 8e502d121cbae5ef34ac3bf6c32b1ec7dc77dd519c491cd522f551016649fd4e). The other weighting used the same true base, artifact 15995644398 (4,316,341 bytes, SHA256 1bdb19d455b7973aa2d730151cb1dac1d266583c7622cb0d2ea241bf9fb53cb8).

## Every point on the repaired implicit surface

Input coordinates and weights are the exact dyadics stored in the arrays. The verifier squares the weights after conversion to an exact kernel. It forms the regular triangulation with lifted weights \(2w_i^2\), visits all primal simplices and their orthogonal power duals, and uses the intersection of two scalar squared-radius intervals in the linked construction. At a face with weighted circumcenter \(o\), its minimum dual power is the power at \(o\) when \(o\) belongs to that dual. Otherwise it is the least minimum on its cofaces. Maximum dual power occurs at a vertex, or is unbounded on a hull dual. These recurrences include the simplex boundary and ties. They give the minimum of the actual \(|x-c|^2\) over the zero set with no sampling of points on that level.

| Dimension | Regular simplices | Meeting the zero level | In the weight-zero alpha complex |
|---|---:|---:|---:|
| 0 | 8,270 | 6,840 | 7,242 |
| 1 | 61,097 | 21,203 | 34,744 |
| 2 | 103,961 | 15,329 | 48,525 |
| 3 | 51,133 | 984 | 21,022 |

The attained whole-surface minimum lies in \([1.0108392885026787,1.0108392885026789]\) in squared units. A tetrahedron attains it. The verified global gradient margin and \(1/R\) Lipschitz bound give **reach greater than 1.0054**. The alpha complex has Betti numbers \((1,0,0)\), determined by its edge graph, complement chambers and Euler characteristic. The compact skin body has the same cohomology as the union of its enlarged balls. Its regular boundary is a connected closed orientable surface of Euler characteristic two, hence a sphere. Indeed a bounded complementary chamber would give a second homology class, and for a connected compact orientable three-body with connected boundary, \(\chi(\partial K)=2\chi(K)\).

The all-cell verifier is `scripts/r940_certify_the_whole_weighted_skin_level_and_its_topology_on_every_exact_regular_cell_of_a_true_initial_center_set.cpp`, commit b8aa31ec95202130ea4befa1ea61b15785ff7cd0. Run 47673461465, job 146157741122, processed the final unchanged 9,955 sites. Artifact 15997094375 (406 bytes, SHA256 624a6cc8c15f81bbf5d5de651840c607c2b6b81347cf0b4158125d8de5c44f6e) contains the exact-kernel enclosure and counts. The stored samples, both shape stages and the original failing witness remain independent recovery inputs.

The stored diameter budget estimates the repaired body at 9.855062 or below. The two material-route diagnostics stayed near 4.221 and 6.136. The entire finite implicit sphere now has the stated strict normal tube. Extending the data to the complete prescribed continuous caps and obtaining one metric throughout a motion would require additional arguments.