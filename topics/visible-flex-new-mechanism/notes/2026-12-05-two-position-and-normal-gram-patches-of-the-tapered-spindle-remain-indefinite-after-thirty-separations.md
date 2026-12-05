# Two joint position and normal Gram patches remain indefinite after thirty separations

**Numerical result.** Two seven-point patches on the actual $t=1/4$ tapered-shoulder and moving-screw-cap input were tested against 136 prescribed positions and oriented normals, from both halves of the closed spindle. Each patch uses a $17\times17$ symmetric Gram matrix. The leading three directions are fixed world axes. Each free site contributes a position vector and a unit normal. No rank-three constraint was imposed. The input references and real sites are in the [configuration](../computations/test_the_combined_gram_matrices_at_the_true_free_normal_contacts_of_the_tapered_spindle_annulus_20261205.json).

The necessary inequalities include the true initial-distance graph upper estimates, the terminal short-chord lower test at $r=.29627$, the curvature bound on normal change, both orders and signs of each touching sphere, separation of the opposite-side ball centers, and endpoint turning losses for fixed world directions. A positive semidefinite Gram gives the common scalar products in these tests. Each step solved the current linear relaxation, then inserted cuts from negative Gram eigenvectors and new endpoint directions. The proof of necessity and the treatment of the unknown free data are in [the joint Gram bound](../scripts/r939_test_joint_gram_matrices_of_free_material_positions_and_oriented_normals_at_real_two_ball_contacts_of_the_tapered_annulus.py).

| Patch | Linear rows at last solve | First and last minimum eigenvalues | Last maximum directional violation | Rechecked linear violation |
|---|---:|---:|---:|---:|
| 0 | 9479 | $-1.9134593,\ -0.06483987$ | $.0061268$ | $4.55\cdot10^{-13}$ |
| 1 | 9453 | $-1.4727319,\ -0.14632841$ | $.0008746$ | $9.10\cdot10^{-13}$ |

All 60 completed linear programs had zero reported slack. Both final matrices violate positive semidefiniteness. These results leave feasibility of the two full relaxations open and give no exclusion of a physical surface. The 87-minute computation limit stopped the run before another patch was completed. The two final matrices, actual free and hard data, and all 60 iterations are archived. No previous shoulder integration or cap-pose search was repeated.

Run [47572728578](https://github.com/Rogerhu12/math-research-public/actions/runs/47572728578), job 145839021697, exit 124, elapsed 5220031222115 ns. Artifact 15957549361, 38101 bytes, SHA-256 `f92be5403ca92f9f86a32fc0844ced8fcacd24df23efab4c5b0dd2e830bd3e7f`. Partial summary 9586 bytes, SHA-256 `fd74e94e3fedf5c9991494ac81fc09bf77ac3ec34e1bda038fa9c6f11ff070d0`. Input commit `b4dc648b5eee7a2d2c67762d71e3a5e4c21578b8`.
