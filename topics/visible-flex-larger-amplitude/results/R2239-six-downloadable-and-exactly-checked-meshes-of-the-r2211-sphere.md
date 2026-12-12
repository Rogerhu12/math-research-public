# R2239. Six downloadable and exactly checked meshes of the R2211 sphere

The fixed object is R2211's **continuous mixture** on the R2167 sphere, with R2151's initial metric and physical interval $[0,1]$. Each binary little-endian PLY has 14,498 vertices, 28,992 triangles and 725,066 bytes. Vertex indices correspond to the same material points across all six times. Each download contains the stated PLY and a short JSON manifest.

| Physical time | Download | SHA-256 of the uncompressed PLY |
|---|---|---|
| 0 | [R2211-t0-of-256.ply](https://github.com/Rogerhu12/math-research-public/actions/runs/48902705795/artifacts/16584543198) | `2e50ad9a43c0cd44f1f4e970ee7a6e9e66a5cdc33805cd03f5bb49aa4aa0236f` |
| 5/256 | [R2211-t5-of-256.ply](https://github.com/Rogerhu12/math-research-public/actions/runs/48902705795/artifacts/16585135391) | `ed3905740115691e18ef8dd0ad21f0b50e2faa826573bdad7a3f67d7a593742f` |
| 1/4 | [R2211-t64-of-256.ply](https://github.com/Rogerhu12/math-research-public/actions/runs/48902705795/artifacts/16584987383) | `b7679a46eeaf6f480a702e457e731b515e463d3284dc5d8a7675e548d5338515` |
| 1/2 | [R2211-t128-of-256.ply](https://github.com/Rogerhu12/math-research-public/actions/runs/48902705795/artifacts/16583074787) | `f3ed3bcd20ed8bba824ba7b716ab1134e44ab9567c18644cecaf6ba0681665b3` |
| 3/4 | [R2211-t192-of-256.ply](https://github.com/Rogerhu12/math-research-public/actions/runs/48902705795/artifacts/16584078350) | `2f7f5aa39687fca0b137f823e3ac6cdcedf46020da29a10cbfc5c1dccf9055d6` |
| 1 | [R2211-t256-of-256.ply](https://github.com/Rogerhu12/math-research-public/actions/runs/48902705795/artifacts/16584393229) | `19faa3a1a2bcbac2cb315f358948e8620f7d35e5dd70d51fc3c03fc56659a9a6` |

The exporter evaluates the actual R2195 Fourier positions and four R2211 cardinal-cubic displacement levels. For mixture weights $w_k$ and accepted total-correction amplitudes $\alpha_k$, the $j$th cubic enters with coefficient $\sum_{k\ge j}w_k\alpha_k$. It evaluates 45 shoulder and 33 disk radii and all 96 longitudes. It welds the coincident shoulder/disk ring, collapses the pole and reflects across the waist. The script verifies all seam and pole discrepancies below $2\cdot10^{-10}$ before welding. Each emitted mesh has one connected component, two oppositely directed incident faces per edge and Euler characteristic two.

**Self-intersections.** A separate C++ program reads each emitted PLY from disk. With CGAL 5.6's exact-predicate, exact-construction kernel it interprets each stored binary64 coordinate exactly, rejects every collinear triangle, rebuilds the closed triangle mesh and calls its polygon-mesh self-intersection test. Six of six pass, with zero degenerate triangles and zero self-intersections. These are tests on the piecewise-linear exports. R2211 supplies the all-time normal tube of the underlying smooth movie, its displacement witnesses and whole-material Gram error below $.998$ ppm. Its finite sampled error of $1.426946757$ ppb still leaves the fixed-metric refinement and exact-existence question open.

**Download and regeneration.** With GitHub CLI access to Actions artifacts, download all six archives or rerun the pinned exporter:

```sh
gh run download 48902705795 --repo Rogerhu12/math-research-public --pattern 'r2239-physical-mesh-*'
gh run rerun 48902705795 --repo Rogerhu12/math-research-public
```

The default exporter uses the R2265 `common-fifth-input` artifact 16573371695 from run 48884905410 (ZIP SHA-256 `9e1bbb54f8152dc06a75755d63ac57544fc6e10575482c0aaf9bf767c3431d1b`) and the eight R2195 Fourier archives from run 48892142824. Actions archives have finite retention. To regenerate expired inputs, use the pinned R2265 preparation job and its explicit upstream runs, then the pinned R2195 fit against that common input. If an upstream archive has expired, regenerate its producing run in dependency order, using the input names and output paths from that run's pinned workflow. In replay copies of downstream workflows replace only the restored run/artifact locators with their fresh IDs. Preserve the original time list, meshes, train grids, R2211 acceptance and mixture parameters. The fixed programs and original locators below remain available in Git history. Rebuilt floating-point fits can vary slightly with runner architecture; the hashes above identify the six released files.

[Exporter, exact checker and original inputs](https://github.com/Rogerhu12/math-research-public/blob/a6fc466b18bd428ef17138153046bafd10d078fe/.github/workflows/larger-6b811939-full-r2211-material-meshes.yml) · [Six successful jobs and archives](https://github.com/Rogerhu12/math-research-public/actions/runs/48902705795) · [R2265 geometry, upstream public inputs and hashes](https://github.com/Rogerhu12/math-research-public/blob/402d25ef1f3f441aeca79dd6e201d8ffb8d7ab81/.github/workflows/larger-6b811939-spatial-four-fans-1661.yml) · [R2195 physical Fourier fit](https://github.com/Rogerhu12/math-research-public/blob/e16a1c0f873d3a21cd4b42745a579ce096ab440d/.github/workflows/larger-6b811939-continuous-spatial-fourier-updates.yml) · [R2211 continuous mixture](R2211-a-second-order-material-net-for-nonlinear-corrections-to-the-complete-fixed-sphere.md).
