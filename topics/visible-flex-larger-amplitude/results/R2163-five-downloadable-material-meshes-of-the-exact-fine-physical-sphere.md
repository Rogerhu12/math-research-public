# R2163. Five downloadable material meshes of the exact fine physical sphere

**The five sampled meshes of the R2151/R2155 sphere are available.** They use the same ordered material vertices at $t=0,1/4,1/2,3/4,1$. Each binary PLY is 915,479 bytes, with 18,306 vertices, 54,912 edges and 36,608 outward triangles. The distance from each distributed vertex to the corresponding point of the locked, exactly seam-repaired smooth surface is less than $10^{-13}$. CGAL checked every distributed polyhedron for closedness, consistent outward orientation and self-intersection. [Download all five meshes and the validation](https://github.com/Rogerhu12/math-research-public/actions/runs/48875212129/artifacts/16568602711) · [Download the offline inputs and regeneration program](https://github.com/Rogerhu12/math-research-public/actions/runs/48875212129/artifacts/16568862332)

| Time | Binary PLY | SHA-256 |
|---:|---|---|
| 0 | `fine-sphere-t-00-of-04.ply` | `f88bce84fef4bbf8317857ae9d05cef2a1be7b6e3b355b4fa729a3c27cc91936` |
| 1/4 | `fine-sphere-t-01-of-04.ply` | `336833b36672d6ba0cf4ded680d11d437cdcda93a4e5faa17cedc39425360c26` |
| 1/2 | `fine-sphere-t-02-of-04.ply` | `4ac9cccb148f2a654c6e48a30fb96cb066faf944ad85575c3ef615cede1a77e4` |
| 3/4 | `fine-sphere-t-03-of-04.ply` | `079d9b79a27b7ded7050de586f6e9a4fb78cf0ab98382f335ebbfd3bbdcec22e` |
| 1 | `fine-sphere-t-04-of-04.ply` | `f1a2775f6c01bfd00b5ad5a1c341758a3d0227aaf50f50f51a77cfe3f3043d15` |

Unpack the Actions download, then open the inner file `r2138-five-fine-material-meshes.zip`. It contains the five PLYs, the exact material coordinates of each ring, and `validation.json`. The vertex at longitude $2\pi j/128$ has index equal to the start index in the ring table plus $j$, for $0\le j<128$. Vertices 0 and 18305 are the north and south poles. Corresponding IDs can be compared directly across the five frames. The inner ZIP has 4,589,740 bytes and SHA-256 `194210528ca864f41bfd60aad4abf14589bc435fb5a18c8915766fb2ad343e41`.

## Identification with the exact smooth map

Start from the five certified same-label original position files of [R2083](R2083-five-downloadable-material-meshes-of-the-fixed-quintic-sphere.md). They supply dyadic vertex coordinates on the original R2118 movie with a certified coordinate error of $(1/2+2^{-30})2^{-44}$. Add the positional difference prescribed by [R2151](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md). The three stored basis matrices for each angular harmonic and the initial, design and fine coefficients are interpreted as the exact supplied dyadics. For the 17- and 97-node clocks the code forms the barycentric weights from the actual binary nodes, with rational evaluation at the five prescribed times. It contracts the time rows, coefficient matrices and frozen position bases with 384-bit Arb. This fixes the precise R2142 fine representative throughout the export.

The shoulder uses its Chebyshev expansion, and the regular polar disk uses $y^mP_j^{(0,m)}(2y^2-1)$ with the true physical disk scale. For each angular coefficient subtract the entire quintic shoulder Hermite correction prescribed by the waist parity conditions and the actual disk-to-shoulder position, first derivative and second derivative at the junction. Evaluate the quintic by de Casteljau. The disk, the waist and the two hemispheres use single identified material vertices across these joins. This includes the physical endpoint jets and uses the waist coordinate of the locked map.

After evaluating the correction in the first quadrant, enclose its nearest dyadic word on the $2^{-44}$ grid, with the same $2^{-30}$-step tie bias as R2083, then apply the exact axis and equatorial symmetries. The base and correction words are added as integers; their Cartesian representation at mesh scale is exact. The total position error for each vertex is therefore bounded by
$$
 \sqrt{3}\,(1+2^{-29})\,2^{-44}<10^{-13}.
$$
The original and the corrected meshes have the same face-index table, SHA-256 `f092af91b14a91e3864ccdbb31b0a5cf5a1937fbc5c8f34c3b8583fc7d09a069`.

## Checks on the distributed triangles

The generator parsed the written binary64 vertices and integer face lists again. It verified that vertices and faces are distinct, that every edge has two oppositely oriented incident triangles, that the vertex-edge graph is connected, and that the Euler characteristic is two. CGAL's filtered exact predicates on the actual binary PLY coordinates verified that the five meshes are embedded and outward oriented.

The five frames visualize the same smooth movie for which [R2155](R2155-the-full-time-tangent-rank-and-focal-test-on-the-fine-physical-sphere.md) proves whole-time embedding and identifies the truncated reach with the focal radius. A bound on both curvatures at every time and material point still determines the required reach. The smooth fixed-metric error on all of spacetime and its decrease to the solver tolerance remain separate from the triangle checks. [R2142](R2142-full-interval-refinement-on-one-curvature-controlled-initial-sphere.md) · [R2146](R2146-a-time-interpolation-loss-after-a-fourth-spatial-refinement.md)

## Reproduction

The offline download supplies the five original fixed-label meshes, all three frozen basis arrays by mode, the exact source states of the two clocks, the four binary chart constants, the complete exporter and the C++ mesh checker. From its unpacked directory, with CGAL headers, GMP and MPFR installed, run the following in the repository's public Actions environment:

```sh
sha256sum -c SHA256SUMS
python -m pip install numpy==2.2.6 python-flint==0.8.0
g++ -std=c++17 -O1 -g0 -frounding-math check_ply.cpp -o check_ply -lgmp -lmpfr
python fine_mesh.py
```

The supplied inputs allow the evaluation step to run offline. Outputs appear under `mesh-output/`. The public run used Python 3.12 on Ubuntu 24.04. Mesh download SHA-256 `111348f53411fe3e1df8c5ef38bc27eb2d4ee771507081eca303b960ae11998a`; offline-regeneration download SHA-256 `3196f1509e93cd0119778b8ad5117160b32011bba423c0776a8e9b756059d546`. [Pinned exporter and validation workflow](https://github.com/Rogerhu12/math-research-public/blob/c957eceb0c70ec3d49e24397aed015c6118121a6/.github/workflows/larger-6b811939-export-five-fine-physical-material-meshes.yml) · [Public run 48875212129](https://github.com/Rogerhu12/math-research-public/actions/runs/48875212129)
