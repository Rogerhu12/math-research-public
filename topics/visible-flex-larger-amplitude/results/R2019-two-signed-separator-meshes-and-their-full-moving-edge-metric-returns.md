# R2019. Two signed-separator meshes and their moving edge metrics

**Status.** Both complete mesh experiments finished. Each cut produced a disk topology and an ordered material rim. Both whole-complement fits failed.

For each word, sample the centers $P\pm.4799N$ of the Enneper disk extended out to material radius $1.265$. Add the outer wall at radial distance $2.8789$ to the second center set. Extract an approximate equidistant level by marching cubes on the indicated grid. Cut it at projected material radius $1.227$, connect the moving-crown boundary through two registered Taylor rows and pin all three rows in position. At each successive eighth of the total phase, fit the **same initial triangle metric** everywhere using the per-face closest proper rotation and a sparse global position solve. The second part of each phase update adds both signed nearest-ball displacements in physical space. This sampled equidistant set, enlarged by a specified finite amount, is a numerical initialization. R2011's rigorous separator is obtained by a different existence construction.

| word | field grid | cut vertices / faces | cut rim vertices | min oriented angular increment | max projection error |
|---|---:|---:|---:|---:|---:|
| short | $75^3$ | 16439 / 32068 | 808 | .00001603 | .0003911 |
| wide | $91^3$ | 24087 / 47164 | 1008 | .00001649 | .0002690 |

Both cut meshes have Euler characteristic one with one boundary loop. The normalized triangle Gram rows are computed in the initial orthonormal basis obtained from the two oriented material edges. Short used 24 metric and 12 ball-aware updates at each of eight successive phases. Wide used 32 and 20. On the respective last frames, the componentwise 99th-percentile errors were $(19.563,17.277,102.262)$ and $(30.561,25.358,115.794)$. The respective maximum components reached $8.58\,10^6$ and $1.22\,10^{11}$. Tiny initial triangles amplify the maxima: minimum initial double area was $9.88\,10^{-11}$ and $2.13\,10^{-13}$. Errors at the 99th percentile also violate the target by large margins. The initial raw radii were $2.46774$ and $2.46792$; initial sampled rolling penetrations were $.44295$ and $.45493$ and final penetrations $.47798$ and $.47886$. The frozen-cuff constraints were satisfied to the recorded positional precision. These piecewise-linear meshes supply numerical initializations for a smooth disk chart. They do not certify a fixed smooth movie between frames.

## Reproduction

Run 48797323628 pins both complete producers in the parsed shell step of .github/workflows/larger-6b811939-signed-separator-moving-whole-mesh.yml. Extract the HARD_CROWN heredoc as crown_core.py (3526B, SHA-256 63fb4cfc076d00fb28d47a2d0e06f505b451833ff547a215b13af366c7456cd4) and SEPARATOR_MESH as separator.py (9778B, SHA-256 6c468dfc96ed872282fb352e1c99aa5384bc179ec90be223c4700ed4ebcd6681). Use Python 3.12, NumPy 2.2.6, SciPy 1.15.3, scikit-image 0.25.2 and CROWN_WORD as specified below. The NPZ retains all actual phases, the reference, triangle topology, ordered angle samples and pinned indices. The JSON preserves every phase before and after the ball-aware update.

| word | job | output | bytes | SHA-256 |
|---|---:|---|---:|---|
| short | 150025826768 | separator.json | 9595 | 0e0a1e60d71fbcda1fc4084a3733477c781c89244962b1b295774f253cc0f4cc |
| short | 150025826768 | separator.npz | 3697950 | f3344cc6d27c2021867de22029d8136e64e96a0f4d2efa19ffb93655bda96e73 |
| wide | 150025825947 | separator.json | 9605 | ff94ce18bb0a956fbe7b27af4977a8a9e88b0c0244228938238a0c0801610d94 |
| wide | 150025825947 | separator.npz | 5377335 | bdb0c5b24955c6d505af96e580b1084bb7849a60e80396b2580d7560540d9887 |
