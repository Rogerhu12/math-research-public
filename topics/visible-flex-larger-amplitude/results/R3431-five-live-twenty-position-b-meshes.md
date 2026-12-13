# R3431. Five material meshes of the twenty-position B motion

[Meshes](https://github.com/Rogerhu12/math-research-public/actions/runs/49125178647/artifacts/16681350413) · [Offline rebuild](https://github.com/Rogerhu12/math-research-public/actions/runs/49125178647/artifacts/16680967291) · [Source](https://github.com/Rogerhu12/math-research-public/commit/237c702aa6ba245ec71e105aea0e882f1669fce9)

Use the stronger R3387 motion with the R3306 live insertions, R3294 terminal position and R3307 on 8 and 9. Either R3350 replacement leaves all these frames unchanged. Unpack the mesh download and then `B-live.zip`. The five binary PLY files have 915479 bytes each. As in R2862 use the same vertex index across all files. There are 18306 vertices, 54912 edges and 36608 triangles in each. The pole indices are 0 and 18305. For a row of the material table add $j$ to its first index for angle $2\pi j/128$, $0\le j<128$.

* $0,1/2,3/4$ coincide byte for byte with the original B set in R2862.
* At $1/4$ use R3387's third and fourth fields from 16607883122 and group zero of 16677179975, taking the position with that exact time.
* At $1$ use R3294's two fields from 16605196770 and 16611588230, then the seed and index four of the slow-radius array of 16619601349. Add both in the last radial space with 54 angular slots. Both new frames differ from R2862. Indeed at each center $e$ the live formula is $Z+P(t)-P(e)$ with $t=e$, including at the terminal one-sided plateau.

Use the same three cardinal layers of the B metric and the R2862 quintic reconstruction, 640-bit ball evaluation and final integer addition on the R2163 mesh. Thus the vertex error bound $1.51\cdot10^{-13}$ persists. Mesh connectivity and CGAL verification were repeated on all five files, giving closed outward triangular surfaces with no self-intersection. The mesh test concerns the sampled polyhedra. The smooth motion still misses the requested tolerance at $1$ by R3294.

For an offline rebuild install Python 3.12, the packages in `requirements.txt`, a C++17 compiler and the CGAL, GMP and MPFR development packages. In the extracted rebuild directory run `bash REBUILD.sh`. It checks the inputs, compiles the checker, runs the generator and verifies all five mesh digests, the material labels and the validation report. The Actions retention setting is 90 days. SHA-256 in order of mesh download, inner ZIP and rebuild archive

    14f4f195b06be027b83bf22a1b8d70129f558220370514f7e1ab68d57ea16cb9
    01404c0ef1a7efdcb63caf72ebc9f952ace9190d20fc5add6dec77debeb72cf6
    5f8ae2b58e6fe6f6c9ea46781bbcab16b52b1247d20fcff4302a5a22b64bc206
