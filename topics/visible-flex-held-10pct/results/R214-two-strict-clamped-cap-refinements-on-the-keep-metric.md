# R214. Two strict full-cap metric decreases with the common rim fixed

Use the R211 finite keep cap starting at 2c46e522 and its actual terminal shoulder f0c62bd8. On each cap below the exact R209 rotational kernel and its canonical thirteen-span lift are installed. The target outside the fixed microscopic marker supports is the original keep metric c9ab1417 with its original thirteen windows, physical field 7e6ea4c0 and complete geometry 80c24803. The core, the full Fourier common spatial two-jet and all these metric parameters are identical on the three levels. On the marked supports the [R212 fixed metric](R212-one-fixed-marked-metric-and-exact-exterior-error-transport.md) agrees exactly with the marked graph of the R209 kernel.

Let ε be the supremum over the entire unmarked cap of the operator norm of the difference of the first fundamental forms in the target metric. On the marked supports the same estimates apply relative to the R212 fixed target. For three successive actual cap representatives the following strictly separated comparisons hold.

| Finite outer array | Certified point lower bound | Certified whole-cap upper bound |
|---|---:|---:|
| 2c46e522 | 1.064724917414971e−7 | 1.0887412831018533e−7 |
| d2959777 | 5.543477595404552e−8 | 6.071247176586256e−8 |
| c23db53d | | 3.829658481075572e−8 |

The terminal geometry of the last cap also satisfies |κᵢ| ≤ 3.2 on the whole cap, support at least 1.2212163683904596 and radius at most 1.2564427085591552 before the four fixed microscopic marker graphs. These are cap estimates. The complete joined surface still requires the matching shoulder and its own global bounds. Two strict spatial improvements establish these finite comparisons. Convergence of the spatial approximants to an exact isometry and a full-domain upper bound near 1e−11 remain open.

## Construction and verification

For the first update use scalar quintic radial splines times even angular harmonics in the two tangent directions and the unit normal of the actual starting cap. The radial basis vanishes with its first two derivatives at its inner support endpoint and the rim. For the second update optimize the two eigenvalues of the actual quadratic relative Gram tensor, including the quadratic displacement derivatives, by successively minimizing their sampled powers 4, 8, 16, 32 and 64. The two finite control matrices have dimensions 30×32 and 43×32. Reconstruct the displacement and its shared radial two jets on the original 353 radii, project each Cartesian component to its fixed degree-176 laboratory Fourier representation, and add the displacement to the previous actual arrays. The resulting exact coefficient definitions are the new Hermite interpolants of these shared binary jets. The endpoint of the last radial span uses the exact shoulder jets divided by the exact powers of the chart derivative, following R211. The reconstruction verifies that all three rim jets and the first fourteen sets of inner jets are bitwise unchanged.

For the upper bounds compute the relative two-by-two Gram tensor of these actual functions. Take the complete signed Laurent products on each original radial Hermite span, split at all original metric atom endpoints, bound their radial Bernstein controls, and bound each angular Laurent sum on 384 boxes per quadrant. Enclose both eigenvalues after the exact physical radial and angular normalization. On the first thirteen spans add the exact rational R209 vertical polynomial to the constant height component before forming the products. Below them the true rotational kernel is exactly isometric. On the last span the complete common jet source, terminal raw words and last span widths equal the R211 data, so its uniform C¹ correction bound 1.0612648738026745e−16 applies without alteration. The two certificates have 369 and 396 leaves respectively and cover every radius and angle.

For strictness evaluate the actual predecessor polynomial on its own span at each of two rational material points. For the first use radius 0.19781069517183 and angle 21π/64. For the second use radius 0.29363359158195 and angle π/2. Rational Hermite arithmetic and interval trigonometric evaluation give the lower endpoint in each row of the table. The upper endpoint on the next row is strictly smaller. At the second-level cap, 384 angular boxes per quadrant and two radial subboxes per span give diagonal margin above 1.4844882217451356 and determinant margin above 3.833050980488255 on both signed forms 3.2 I±II of the finite macro chart. Combine its support/radius bounds with R209 on the unchanged first thirteen spans and exact inner kernel. The original unmarked second-level lower bound for the oriented area density in normalized polar coordinates is 0.9959094301976653 on the measured macro representation.

## Reproduction

Run `scripts/resume_980f70e5/replay_clamped_cap.py` with the R211 `--arc`, `--arc-proof`, `--shoulder`, R209 `--core`, the R205 `--core-base`, the original keep `--field` and `--geometry`, and an output directory. The scalar controls and their phase/component convention are in `parameters/keep-clamped-cap/controls.json`. The reconstruction checks the complete SHA-256 values d29597771810f1ed9b12e9b8ede8f52e6736e1438adc9afb04aed4932e56db78 and c23db53d8b579c39555566f9b7c6f637b2737450e7284b1d6746c7280ec4e562. It then recomputes both rational point comparisons, both full-spectrum certificates and the final finite macro shape certificate. The first and second installers use no previously generated candidate arrays.

## Source and output identities

- [cap_minimax.py](../scripts/resume_980f70e5/cap_minimax.py): SHA256 `e5fb39ac627f895718204eec5b53c86bb8b832fed83d351631f84eb27efcddb3`.
- [cap_point_gram.py](../scripts/resume_980f70e5/cap_point_gram.py): SHA256 `7b6b8eec42373c52554a42b7e522250ee471bfb257d39c795f50ef76287a5f46`.
- [clamped_cap_fit.py](../scripts/resume_980f70e5/clamped_cap_fit.py): SHA256 `2c7cb6289c38af72db30a0b71041fbfd7be90fdd5b13ff529512d835255f820b`.
- [clamped_cap_spectrum.py](../scripts/resume_980f70e5/clamped_cap_spectrum.py): SHA256 `fd0f7d1ed5695b460c27bcc3be2b28f656e3d10aecc1ed357ae235149779f9ba`.
- [install_clamped_cap.py](../scripts/resume_980f70e5/install_clamped_cap.py): SHA256 `a405b09e5b8b97018409feccfc0b2ccc01376fcd2589077cc51b9df46cdac830`.
- [replay_clamped_cap.py](../scripts/resume_980f70e5/replay_clamped_cap.py): SHA256 `296ce418bd32d0926f881cbfdb7b748a0eb8e13fb4c0b28e495d8507b84e2dc1`.

Necessary controls SHA256: `b135ef2b5a0ecfb3e69c4bdcf2fb737db6d7c78302f4df8ed9c5b10e6c23ec8f`.

Generated outputs, not repository inputs:

- `arc-point.json`: SHA256 `3a4a6cdb5d8d0885b1eec5f048468e16d3dd1350f074743788a610cda3603099`.
- `l1-certificate.json`: SHA256 `c9ef74b74b9ef1cafbee08c83b4e2467f3c4daee8e74a31b2dc8e45809abea2d`.
- `l1-point.json`: SHA256 `6f0742a43f79a4df3a19c0aecfc002c244c260c715f84905366b66b033edf31a`.
- `min1-certificate.json`: SHA256 `bedcd7506b6e5c402ba5610ce84857b10f35152d6bbedb2e4e753b41d73a4de4`.
- `min1-shape.json`: SHA256 `e2f1cd222df8886b400a50e12dce16d39b80b4ce49a6a9d25a5f6adf989ac015`.
