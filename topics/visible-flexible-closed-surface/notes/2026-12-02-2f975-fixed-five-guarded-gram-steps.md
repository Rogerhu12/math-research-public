# Five fixed-metric nonlinear steps preserving the two repaired elliptic circles

**Numerical evidence for the six-grid Gram change, directed proof for the endpoint circles.**
Starting from [the actual a925 repair](2026-12-02-2f975-fixed-restored-two-complete-latitudes.md),
keep the entire R435 53d metric, material coordinates, motion and four static marks.
Allow 476 independent XYZ coefficients in the D3 quintic/Fourier representation,
with compact supports in the two outer collar intervals of radial control space.
The local increment has 128 radial spans and angular degree 13. Knot insertion
adds it to the entire literal 512-span, degree-97 parent without discarding the
parent's higher angular or radial components. The six actual equatorial labels
retain their positions.

The objective is the largest nonlinear spectral discrepancy on the union of
all six inherited meshes, under their original geometry ceilings. Three grids
generate the complete weighted banded normal step. At each step we evaluate
the normalized $2\times2$ second form on two bands of 19 material radii and
194 sector nodes. We differentiate its minimum Rayleigh direction in the
currently fixed tangent frame. For $N=-V\times U$ and a second derivative $T$,
the normal variation in $N\cdot T$ is
$\delta V\cdot(-U\times T)+\delta U\cdot(-T\times V)$.
This supplies finite half-space constraints on the correction. The Gram
normal inverse projects the step toward their intersection using a priced
nonnegative dual. A separate 35-radius, 264-sector-node test measures the
actual minimum eigenvalues on both bands after each trial. The acceptance
floor is .0007, with all six original nonlinear spectral and physical observations
recomputed. These discrete band tests do not cover the intervening radii.

| Accepted step | Largest six-grid error (ppm) | Largest sampled curvature | Chart 4 band minimum | Chart 1 band minimum | Physical coefficient SHA-256 |
|---:|---:|---:|---:|---:|---|
| 1 | 4121.61453943 | 2.699299569 | 0.0016144903 | 0.0018415242 | `dc50ed064f8daea4c3612e2bab996b7c5c090267e264ac4258f1ebcd43f67800` |
| 2 | 4040.70974395 | 2.692414411 | 0.0009008169 | 0.0009653337 | `ed46e52970e7f742c042d94118d9b6a3dc3516dcefedeaa53afc61cc661b22ee` |
| 3 | 3961.13452516 | 2.697995921 | 0.0008903749 | 0.0009921786 | `b8eacf7e4490e5ce9edd1d9d7055056a9733d040bfeb68b2ed8c1cb88832def5` |
| 4 | 3957.20087745 | 2.698268286 | 0.0008898802 | 0.0009936063 | `7e1f8a1634e0dcd5e93ca2b4ae8d4bd808c118a699c131e5759c9ffd041516a3` |
| 5 | 3953.27109895 | 2.699552173 | 0.0008893862 | 0.0009950347 | `0a81cd15b1dded014371ad9dc04b1f14ec28f011324da01a9c46876d0a2433f9` |

The initial six-grid peak was 5018.112503 ppm. The proposed sixth iteration
did not pass. The actual final all-Euclidean material lower bound exceeds
.19600892910. Its six-grid curvature reaches 2.69955218, close to the
2.700 search wall. The complete surface's tube, diameter, image separation
and supremum of the fixed-Gram error remain unverified for this field.

At the original $v=3/10$ latitude on each flat chart we reran the directed
single-radius Bernstein consumer on the literal fifth field, using 12,288
full angles and the 8192-panel arclength enclosure. Rotation transfers the
full angular bounds to all phases. The computed global lower bounds, rounded
down, are

| Chart | Meridional second form | Unnormalized second-form determinant |
|---:|---:|---:|
| 4 | .0011284960 | .00000102119383 |
| 1 | .0010917711 | .00000015530756 |

Both leading principal minors remain strictly positive on both *entire circles*.
The [directed two-circle proof](2026-12-02-2f975-fixed-restored-two-complete-latitudes.md)
applies verbatim to these new outward enclosures.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -u scripts/2026-12-02-2f975-fixed-branch-gram.py \
  axis-walls/field.npz R435/positions/waist-design.npz axial-fit --steps 6
python -u scripts/2026-12-02-2f975-fixed-directed-flat-ring.py \
  axial-fit/step-5.npz R435/positions/waist-design.npz axial-fit-ring.json \
  --arc 8192 --n 12288
```

The final position archive SHA-256 is `f43ea43441d64ca68fdb9d4914c9b002f1baf92512fd28e1f5e2e358becf94d1`,
solver `6d26f2cfd1e31eeab37f67c40817a5d31c3fec27f419169d354230a9f4d0b006`,
stdout `8ebd2939234e35977f5a40571e4a53b9e6ddb2d5cf81db15fa56977da2a92d70` and
directed receipt `7b68080fb063b6771c95c2afc339669c992241c61ef8057232e13d3f4e7b633c`.
