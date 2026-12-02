# Six fixed-53d nonlinear refinements of the R435 closed family

**Numerical evidence.** The starting position is the literal R435 contact256 field
`2117465492947440a44832401980f6aac3fb2ea481d4039fb8cec9e3f60c9101`
(archive `480121af50b3558c8ec1f4859a3cd09f252cf7f941366ca10d5ca2d8dccfccaf`).
Hold fixed the R434 complete angular-mean reference `53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d`
(archive `275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5`).
World rotation and body angle use the R435 law on the full original interval.
The six charts and four material markers stay in their original positions or
move according to their original chart prescription. The two static chart interiors retain their original Gram tensor.

The R435 archive supplies the two files in the following local command. NumPy 2.3.5,
SciPy 1.17.0, Python 3.12.16. To regenerate the 53d reference independently, the first
three entries of `3f95_r262_waist_material_archives.py:PRODUCERS` run using ancestor
`8f8b860e7158eb6816fb7bb905f89090819f41d4` reproduced both its coefficient and
archive hashes. Entry four likewise reproduced the literal 9a7f ancestor.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -u scripts/2026-12-02-2f975-fixed-spectral-split.py \
  R435/positions/contact256.npz R435/positions/waist-design.npz proj256 \
  --degree 91 --angles 103 --observer-radial 521 --observer-angles 129 --observer-shift .7291 \
  --steps 6 --inner 32 --target .82 --damping 8e-7
```

The 256-span native quintic space has a triple equator knot and 91 real Cartesian angular
orders after the D3 constraints, giving 23,644 independent coefficients. In each outer
step the linearized three-component Gram tensor is split into a physical Jacobian term
and its nearest symmetric matrix in a two-sided spectral ball, with both eigenvalues clipped.
Alternating band solves and dual updates use all training points. The diagonal positive
damping regularizes the Cartesian step. The material triangle's horizontal radius change
adds a half-space restriction. The independent rational six-label test is applied to the actual
nonlinear candidate. A damped step must reduce all four nonlinear mesh peaks and
retain the sampled absolute curvature, support, normal offset, horizontal radius and size inequalities.

The following entries are finite-grid maxima in ppm. The first three grids have nominal
(radii, sector bins, shift) (256,103,0), (256,106,.5), (268,109,.217).
The fourth grid (521,129,.7291) participates in acceptance but never in training.
All include the chart joins and angular sector endpoints. The R435 starting fourth
observation is 48.757515861252 ppm. The nominal degree-85-to-91 transfer introduces
six new angular orders and does not introduce time coefficients in this run.

| Step | Grid 1 | Grid 2 | Grid 3 | Grid 4 | Six-label lower bound | Coefficient SHA-256 |
|---|---:|---:|---:|---:|---:|---|
| 1 | 46.60509194 | 48.39662731 | 46.91242817 | 48.03043551 | 0.195977220356 | `36bc94bc371b73ae16dc415b6c805d3a4ee915649ded744ad41e2f3770ed1279` |
| 2 | 45.97802414 | 47.61807601 | 46.19185327 | 47.30425300 | 0.195980429645 | `87f45957cb5a4c084cd1927e511dd999075359883424cb12fe48d1c535e1ac19` |
| 3 | 45.32532729 | 46.85085301 | 45.53042520 | 46.58136310 | 0.195981836484 | `a7b0c4ceb4485de90c5f62b15b8711cae95d380f6875a75dd578b00f8348f6f2` |
| 4 | 45.05433848 | 45.33304928 | 45.22777373 | 45.28968094 | 0.195989103630 | `478e346ba0f278caa8ec2aa359109b7dbd95a91b7cd32e4a0120137c8831f26f` |
| 5 | 44.84556898 | 45.11460810 | 45.01779018 | 45.09234299 | 0.195989484404 | `8232d495d02667a92b664fb444a368d0960d58b399cc6d5760528a351667ee9f` |
| 6 | 44.63752482 | 44.91221514 | 44.80872812 | 44.95857315 | 0.195989857349 | `707d7b491b947f2e9b62bd5058b78718b06fbf4a40e5f5223625f5bfabd2a8e6` |

The sixth archive SHA-256 is `4c43a8515520335c075a6c41a56e00cb29ddf0faa6acbf31678e6084d6ffdc2d`.
The executed solver SHA-256 before exposing the unchanged observer parameters was `f3e7bc5d2eb1a187142c239fa92707d746cfd2182e870f528cefa264d60442b1`;
the independently configurable source with identical defaults has SHA-256 `888a0c6953fd5411fd863f213daa590af148ad9723e2ca098a1fed891bdd7e29`.
The complete stdout SHA-256 for this invocation is `59835baee0ca047d33e1e252b0835032a3b9c0d05e20dc835114465747f6b2a4`.
The sixth field has sampled maximum absolute curvature below 2.574, sampled
diameter upper surrogate below 3.688 (twice the largest sampled radius), support
above .42789 and offset below .05133. Its six-label absolute bound applies to all
Euclidean alignments including reflections. Its whole diameter and normal tube
require their own estimates. Its image noncongruence and its full spatiotemporal
Gram error have not been certified here.

The same R435 field in the 256-span, degree-91 native ordinary Gauss–Newton solver,
with 113 sector bins, powers 2 and 10 and damping 2e−8, accepted no first step.
No global, fixed-g 1 ppm or limiting exactness statement follows from the six
finite improvements.
