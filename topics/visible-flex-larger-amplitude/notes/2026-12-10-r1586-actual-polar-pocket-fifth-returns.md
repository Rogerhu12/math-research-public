# Complete inhomogeneous polar-pocket fifth-order budgets

All calculations in these two original native matrices finished on 10 December 2026. Inputs b and c are the real positive-radius polar deformations defined by the literal [pocket program](../scripts/r1586/pocket.py). Both have the same cylindrical waist as the reference and different physical meridians. Their fifth-order scalar is a mirror compatibility equation for the full axial and circumferential system. The [R1586 geometric supplement](../results/R1586-supplement-one-closed-thick-movie-with-the-prescribed-fourth-jet-and-finite-hard-motion.md) concerns the independently specified original short sphere.

## Original specifications

Run 48534288232, trigger 76fc36a80c5ac8a6eb89a26e6aa0f1f2b0fa5e10, used [matched.py](../scripts/r1586/matched.py), git blob 1c320509aa2a643bcbbd34961a55df04935f56c9 (5944 bytes). For each of b and c, the regular homogeneous sixth-mode mismatch targets were -0.17, -0.015, -0.0015, 0.0015, 0.015 and 0.17. Each was evaluated on three meridian grids of sizes 76, 150 and 260 and polar cutoffs 3.6, 4.7 and 5.5. All 36 cases returned. The discretized Neumann response under refinement is unresolved close to resonance. At target -0.0015, for b the cubic sixth-mode amplitude progresses about 40.6, 155.6, 464.3 while the fifth equation is about 0.905, 2.96, 8.47. For c the respective triples are 172, 665, 1993 and 3.53, 13.2, 39.3. These results cannot identify a fifth-order root.

Run 48537070265, trigger 81682224219a383164fcda18ef08a7481df9015e, used [regular.py](../scripts/r1586/regular.py), git blob 9eee3c9628fb24cb06fdc1e90d34507a857e81ae (7875 bytes). It retains the source, forcing, waist normalization, numerical cubic solve, grids and all pole cutoffs while imposing the known pole-regular sixth solution by a scalar correction to a Dirichlet particular solution. It uses the same coordinate as R1585, $d\lambda=dz/(Lr^2)$ with $L=H/R^2$ and the forced operators of R1586. Each real pocket is tested at offsets $\pm0.04,\pm0.005,\pm0.0001,\pm0.000001$ in its physical height multiplier from its computed sixth resonance. All 48 cases returned, including the stiff closest offsets. At c offset +0.0001, beta=2.3178505927799558, the fifth scalar on successive grids is -0.23258, -0.19798, -0.19071. At +0.005, beta=2.3227505927799554, it is +0.15168, +0.15194, +0.15196. Each physical meridian has its own cubic-matching axial parameter. The fine-grid sampled diameter and curvature-diameter product are near 2.944 and 8.40. For b the corresponding fine-grid fifth returns are approximately -0.0078 and +0.1732. The opposite sampled signs on one side of the same physical resonance give a new search interval. The estimates do not bound the continuum error or prove common-metric continuation.

## Independent return records

The read column gives the actual three-README check on each native worker, all unchanged. SHA-256 and length refer to that job's complete matched.json, available from its original uploaded artifact. Each artifact includes that job's original scripts and parameters. No scientific calculation was repeated for publication.

Run / input|Job|Read UTC and head|matched.json bytes / SHA-256|Artifact ID
-|-:|-|-|-:
48534288232 / b|149109435496|2026-12-10T11:20:04Z @ 2ed561aac47fea49936758ae23bf30ae3c19666a|9221 / 0cf207eae1588a48ab345c130273d371c11eea439739554eecf91aaa2aa84afe|16398813689
48534288232 / c|149109436236|2026-12-10T11:20:04Z @ 2ed561aac47fea49936758ae23bf30ae3c19666a|9194 / 5b93c38f8609850b61b72e06ea98009a68926c3f31e8027191bfbf01127ec636|16399817837
48537070265 / b|149119090846|2026-12-10T11:36:29Z @ 714a1d52f4173a3ffe9e35747265a5ae2f130e4b|13770 / 40c7e90a76a8f0f045a413317f0d248979a7a8d476bad700ce1d7b77d5d85583|16402780469
48537070265 / c|149119091341|2026-12-10T11:36:27Z @ 714a1d52f4173a3ffe9e35747265a5ae2f130e4b|13812 / 802253d3eada5100230fdb4e4eeb0e50230a1f9dc3477c3ced29480241c65e82|16402095523
