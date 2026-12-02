# A canonical exact periodic deck for a returned positive harmonic annulus

**已证明：下述有限判据给PL圆柱同胚；实际返回是否满足它必须另行计算。**

Let an oriented finite simplicial annulus A have exactly two simple, disjoint boundary cycles. Let a cut disk carry a known integral deck for A. A continuous circle-valued piecewise affine function is specified by local real lifts p_i, of one fixed period L>0, and a real piecewise affine height H. Each physical vertex has one chosen representative p. Every duplicate in the cut is assigned this representative plus its recorded integer multiple of L. The data and L may all be exact dyadic rationals.

Suppose that the following finite tests pass.

1. Every oriented occurrence of a physical edge gives the same increment of p and H after its local deck is applied. Each interior edge occurs twice with opposite incidence, and the two recorded boundary cycles account for all other edges.
2. H=0 on the lower boundary and H=1 on the upper boundary, with 0<H<1 at all other vertices.
3. Along each boundary cycle in its positive circular direction, all lifted p increments are positive and their sum is exactly L.
4. Each oriented physical face has positive determinant for its two columns (p,H); the sum of its signed double areas is exactly 2L.

Then (p mod L,H) is a piecewise linear homeomorphism from A onto the cylinder (R/LZ)×[0,1].

To prove this, edge consistency first makes the map continuous on the actual annulus, independent of disk-copy choices. The two boundary maps are homeomorphisms by their strictly positive increments and degree one. The height bounds keep all interior vertices, edges and open faces away from the target boundary.

Double A along its two boundary cycles and reflect the second copy in the height coordinate. This produces an oriented torus mapped piecewise affinely to the flat torus with periods L and 2. The reflected domain and target orientations agree, so all doubled faces still have positive determinant. At an edge interior the two opposite simplicial incidences and the positive determinants put the adjacent face images on opposite sides of their common image edge. At a vertex, successive images of the incident nondegenerate sectors rotate positively. In a sufficiently small local lift, the total winding is an integer at least one; hence the local topological degree is positive. The same conclusion at a former boundary vertex follows in the doubled complex. There are no collapsed edges because every incident triangle has nonzero determinant.

The total integral of dp∧dH on the double is 2L, by the last area test; the target area is also 2L. Thus the map has global degree one. At every point of the target, the sum of local degrees of its finitely many preimages is one: the map is piecewise affine with nondegenerate faces and positive local degree at edges and vertices, so every fiber is discrete and finite. Every local degree is a positive integer. There is therefore exactly one preimage, of local degree one. Compactness now makes the map a homeomorphism. Restricting it to either closed half proves the claim for A.

For the actual saved harmonic field, use the exact p value at one existing disk representative for each physical vertex. Use the original verified cut to determine every duplicate's integer deck. This keeps the physical representative and H fixed; it restores only the period of duplicate copies. It is not legitimate to assume that independent binary64 additions already differ by exact L. All four tests must be run anew after the restoration; a positive determinant before this change is not transferred without verification.

The [reproducible verifier](../scripts/torsion_helix_canonical_pinned_harmonic_deck.py) checks every incidence, boundary increment, vertex height and integer face determinant. Its [first input](../computations/run-canonical-pinned-harmonic-deck-20261202.json) is the actually returned pinned state1d419030 and its original marked diskbcfd6eb2, without solving either potential or repeating any spatial update. A finite positive cylinder does not certify conformality, equality of the complete metric, smooth collar regularity or any reach bound. The measured density and rim errors remain those separately reported.
