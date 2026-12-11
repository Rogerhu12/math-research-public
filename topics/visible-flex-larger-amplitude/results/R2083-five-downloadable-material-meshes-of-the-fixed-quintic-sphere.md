# Five downloadable material meshes of the fixed quintic sphere

**Five closed, embedded triangulated spheres have been generated and checked.** Each PLY uses the same ordered material vertices and outward triangles at $t=0,1/4,1/2,3/4,1$. The package includes exact material ring labels, per-file SHA-256 checksums, and the shared triangle-connectivity checksum. Open the PLY files directly in MeshLab or Blender. Corresponding vertex IDs can be used as shape keys. [Download the five meshes and validation](https://github.com/Rogerhu12/math-research-public/actions/runs/48834312429/artifacts/16549887307)

| Time | Binary PLY | Bytes | SHA-256 |
|---|---|---:|---|
| $0$ | `sphere-t-00-of-04.ply` | 915466 | `ba49942e1fab20491780fbbb5b513f4890e1d56d4d4539877612d9a4cbc8ad55` |
| $1/4$ | `sphere-t-01-of-04.ply` | 915466 | `6ad2e1e89860fd91ded117d600f38877d50cbc666116b565eb1ff3553e6d2fd1` |
| $1/2$ | `sphere-t-02-of-04.ply` | 915466 | `e8b138146075b324c88d60a4d1af0ec206d2002470d9fc32055adcc496d51362` |
| $3/4$ | `sphere-t-03-of-04.ply` | 915466 | `c959fb201516274fd673e0c29e9094dd6586691a08227f62e35ab1b098913705` |
| $1$ | `sphere-t-04-of-04.ply` | 915466 | `4b8b430784ab5d77cf81f7f26593775472215aec735dde1e299e12765cda1ae3` |

The inner file `r2118-five-material-meshes.zip` is 4589036 bytes, SHA-256 `647f77b5abf062452dad3ccf241273f0006f95e9e4d50794b83a72660dd37888`. The downloadable Actions archive is 4592491 bytes, SHA-256 `8f31e4cda0f40f19ab510ce74d7556537b33de446b4d81d4d57e77597c4c5624`. Unpack it once to obtain the inner ZIP and the independent `validation.json`. The latter gives the values for all five frames. With the authenticated GitHub CLI, `gh run download 48834312429 --repo Rogerhu12/math-research-public --name r2118-five-material-meshes-48834312429` retrieves the same two files. The matching R2118 state also allows regeneration after artifact retention ends.

## Material mesh and fixed input

Use [R2118's single frozen state](R2118-one-ppm-on-a-single-thick-closed-motion.md), derived from R2114 section zero. Its north chart is a physical radial disk joined to the shoulder at $x=3.2$. Each of the 352 shoulder and 224 disk cells uses true quintic Hermite positions. The angular positions contain harmonics through order 25. Homogeneous Bernstein interpolation of degree 25 uses its three original time pieces with endpoints $0,1/4,3/4,1$. The generator takes all finite coefficients and times as exact rationals. It applies the original seam rule
$$
F_x=r_x F_r,\qquad F_{xx}=r_x^2 F_{rr}+r_{xx}F_r
$$
also on the inside of the last shoulder element.

The exporter traverses the northern disk outward from one pole, then the northern shoulder down to the single waist. It reflects the rings across the horizontal plane at the same material longitude for the southern hemisphere. Each nonpolar ring has 128 vertices. The radial mesh starts with 42 shoulder and 30 disk intervals and includes the original terminal quarter-meridian witness knot. The angular seam and both chart junctions have a single copy of each material label. CSV ring $i$ starts at vertex $1+128i$, with longitude $q=2\pi j/128$ at offset $j$; the isolated pole labels are vertices zero and 18305. Each file has 18306 vertices, 54912 edges, and 36608 triangles. The common little-endian int32 face index table has SHA-256 `f092af91b14a91e3864ccdbb31b0a5cf5a1937fbc5c8f34c3b8583fc7d09a069`. The preserved waist label at $q=0$ is 9089; the terminal witness is shoulder knot 299.

The sample is evaluated in 184-bit directed Arb arithmetic. Each Cartesian coordinate on the first angular quadrant is rounded to a certified integer multiple of $2^{-44}$ with positive tie bias $2^{-30}$ of one grid step; the remaining quadrants use the exact angular reflection symmetries. The per-vertex Euclidean displacement from the R2118 position is at most $\sqrt3(1/2+2^{-30})2^{-44}$. The independent evaluator uses de Casteljau for rational time weights, Bernstein rather than power coefficients for the radial quintic, and full-circle trigonometric evaluation.

## Checks on the distributed files

Each PLY was parsed again from its actual binary bytes. Every edge has two oppositely oriented incident triangles. The vertex-edge graph is connected, the Euler characteristic is two, all face indices are valid and all vertices and faces are distinct. CGAL's exact-predicate triangle intersection check and outward-orientation check pass on all five polyhedra. Every face has positive area and points to the same side as the sum of its three independently evaluated outward material normals. The least observed cosine was 0.9985276. The maximum independent vertex-coordinate discrepancy was $2.943\,10^{-14}$. The half-distance between the fixed opposed waist marks changes from 1.37513238863 to 0.71013241262.

These files visualize the five sampled shapes. The smooth immersion, all-time metric error and normal reach belong to the underlying R2118 surface and require the corresponding continuum certificates. Individual flat triangles have edges and do not carry its smooth reach.

## Reproduction

Work from the topic root. The downloadable input archive for [run 48822680241](https://github.com/Rogerhu12/math-research-public/actions/runs/48822680241) has artifact ID 16543322183 and SHA-256 `ebbae2b69afa2132ad617b2dc6773b6df560281108322727570ef6e013d74f60`. Its `coupled-state.npz` has SHA-256 `99623fed03fa4cb0b78a59c644280d4961e297b03cecf613bbe167d6c8cd65e6`. The script accepts either file and verifies the appropriate checksum, or retrieves the archive with the authenticated GitHub CLI. To regenerate the defining state, use the R2118 conversion from the R2114 section-zero input, with those same controls and dependencies.

```sh
python -m pip install numpy==2.2.6 python-flint==0.8.0
g++ -O1 -std=c++17 -frounding-math scripts/r2083/check_ply.cpp -o check_ply -lgmp -lmpfr
python scripts/r2083/mesh.py --state coupled-state.npz --checker ./check_ply --out mesh-output
```

The initial setup attempt (run 48831310133) stopped in the runner package manager before any frame was generated. The successful invocation restricted package installation to the Ubuntu distribution sources. The C++ check requires the CGAL development headers, GMP and MPFR. The canonical Actions run used Ubuntu 24.04, Python 3.12 and `.github/workflows/larger-6b811939-export-and-validate-five-material-meshes-of-the-fixed-quintic-sphere.yml`. The output ZIP has stored entries, a fixed order, and fixed timestamps. A validated input state can be kept independently so that the same files are available after the Actions retention period.
