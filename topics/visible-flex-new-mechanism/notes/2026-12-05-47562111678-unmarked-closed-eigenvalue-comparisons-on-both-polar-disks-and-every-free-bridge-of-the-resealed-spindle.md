# Closed spectral comparisons on the resealed spindle

The third ordered nonconstant eigenvalue separates the initial and terminal **triangular meshes** on both spatial resolutions. On the finer mesh the initial upper value is 0.905187448 and the terminal lower value is 0.940246411. Their ratio is 1.038731164. The mode is even under the physical reflection in the waist plane. Each pencil includes the odd modes as well. The comparison uses no boundary condition and no material correspondence.

| Physical time index | Maximizing nonconstant mode | Coarse ratio | Fine ratio |
|---|---:|---:|---:|
| 4 | 1 | 1.012187923 | 1.013343785 |
| 7 | 3 | 1.030796296 | 1.033018561 |
| 8 | 3 | 1.036229001 | 1.038731164 |

For each ordered index we compared the larger of the two cross-time quotients of a corrected Crouzeix–Raviart lower value by a conforming, consistent-mass P1 upper value. The construction uses the actual lower hard collar, free annulus, polar disk and reflected physical hemisphere in [the new shared-jet definition](2026-12-05-47561453064-nine-actual-times-on-the-same-resealed-spindle-reference-and-two-new-physical-disk-clouds.md). The coarse and fine ring triangulations use different angle and radial vertices. Every edge has two incident faces and each closed complex has Euler characteristic two. The fine complex has 21,712 vertices and 43,420 faces. Its oriented triangle normals have positive dot products with all three sampled physical vertex normals on every tested frame. At the terminal time the minimum such cosine was 0.97826220 and the maximum edge length was 0.15748167.

The fine triangle areas were 33.43604297 and 33.43338663 at the ends. Their proximity does not explain away the difference of the third eigenvalues. Promoting a mesh comparison to a physical eigenvalue bound requires controlled metric and area distortion of a degree-one map to each actual closed surface and rigorous finite pencil bounds. The vertex cosine diagnostic and the reported numerical pencil residuals leave both obligations open. No impossibility claim for the smooth physical family follows from these numbers.

## Numerical record

Run 47561872090 produced the initial coarse P1 and CR solutions before a NumPy Boolean failed JSON conversion. Its retained first member was restored for run 47562111678, job 145805520025. The latter computed fourteen additional weak spectral pencils on seven new meshes using existing physical vertices, with no new surface evaluations. It took 10.356773236 scientific seconds and 10.804532574 seconds including imports. The initial coarse archive is 15950266262, 5,678,375 bytes, SHA256 `44db90d02d9f89cad7d956590e4d1fb0f4514d3ffccef5488193b947f9c11fad`. The remaining return is 15950365851, 47,902,067 bytes, SHA256 `68d4ac2619a7798da3c1e1bad4e4b18d1d33585fdeebd5bf6ff759de0403b63a`. Files `closed-spectrum-i-k.npz` preserve the vertices, vertex normals, triangles, eigenvectors, parities, both spectral endpoints and numerical residuals. The successful entry source blob is `086bc1aadca5587509a4bdacd5ebada55a7fe216`.
