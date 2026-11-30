# R425. A third strict whole-family refinement on the original R395 metric

Use the original R395 material torus, its four marked germs and the same tensor on all six charts and all phases as in R421, R422 and R424. Write ε for the supremum of the absolute eigenvalues of the metric error in an orthonormal frame for that fixed tensor. Thirteen physical updates of the two Cartesian bands give a closed family with
\[
 .0039881430806984 < ε(X_{e7df}) < .004467575839955854
 < .0046344908993649 < ε(X_{93a}).
\]
Its full-phase normal tube has radius at least .369, its initial diameter is less than 3.689909281, its material motion after best rigid registration exceeds .05590361 initial diameters and the two end images have positive quotient Hausdorff distance. The explicit point bound also locates this third refinement above the requested one-part-per-million tolerance.

## Position and full-domain metric proof

The shared 108-mode shoulder archive is `8f1922a2cd9526e599822677a83f1127a10264f355a454e85ec058b9da371e42`. The new archive is `5e7e9572bdd6327eb559dee0309e916fe4ab1513af03df8b36fb1203dd1fa5b4`, with position coefficient hash `e7df5e2c39b8910df612217c53884b8b932ef97e36104eaca88ca6602f37b17a`. The two 128-span quintic bands in actual original meridian arclength use angular frequencies through 33. Their clamps preserve both copies of R419's shoulder and their triple equatorial knots preserve two derivatives. In the moving frame the bands depend on the registered angle minus phase. The four static marks remain on their original material labels. The 3, 4 and 6 accepted joint updates from the R424 field change the spatial position.

The full R422 comparison of the three Gram components was rerun on this exact archive. On successive angular partitions of 384, 768, 1536, 3072 and 6144 cells it evaluated 690, 774, 1402, 1604 and 1710 radial rows. Of the last 1076 unresolved rows, 36 were in the outer transition. Subdivision in the meridian and directed evaluation at 12288 angular cells gave upper .003576480523 on these 36. The remaining 1040 were bisected into 2080 closed radial intervals. Here the R424 outer residual is the sum of its known native quadratic part, both linear contractions with the actual band derivative, and the complete squared correction. With 262144 directed arclength cells and 1536 angular nodes, the signed-Rayleigh Bernstein inequality for degree 68 gave an upper .004394483649 on these 2080 intervals. The previously accepted leaves determine the upper in the display. The final report `66e10d0f6e97ea2b6221cd455f9a2f9e375030ca1ef26435ae4cf8b988599b90` records total exact covered width 13/5 and zero pending. Both preserved shoulders have R419's independent whole-domain upper .00000001916.

The new strictly positive witness uses the lower outer chart at v=53/54 and relative angular turn −1/92. Its actual signed normalized Rayleigh value lies in [.0039881430806984015,.004002612452313898]. The comparison point of R424 lies on its own lower outer wall at v=2451/2500 and relative turn −1/90. Both enclosures use the true material map including its meridian arclength.

## Radius, diameter and two kinds of motion

The size proof for this same archive begins with 192 meridian and 384 angular cells, then doubles both resolutions twice on the remaining cells. It covers 13/5 with no pending rows. Away from the precisely preserved shoulder it gives squared position norm at most 3.4038576254426345. The R419 shoulder satisfies the smaller bound from R421. Thus the initial diameter is at most twice the square root of the displayed squared norm. The size receipt is `9dc407cde913dd3e6cd8dbc98ca94a6238456850484e1d82f54f5d2a2ad1d937`.

The two-sided normal-offset test used radius .369 on this actual field. It began with four meridian partitions of sizes 192 through 1536, then four joint angle-meridian subdivisions up to 12288 angles. The remaining curvature contacts were evaluated with the exact signed relative angular interval, a tighter directed meridian integral and independent angular batches. The final phase partitions used 49152, 98304 and 196608 angle cells. Their actual spatial cell counts were 5876160, 9088948 and 1030244. At the final level all ten angular batches closed. The exact paid width is 13/5 and the unpaid set is empty. The terminal receipt `5bbbb04273288dba59152e5ff32f84b576af29a55c77c135ac44cb0f2ec5d366` binds the physical archives, the size receipt and the preceding geometry receipt.

On the covered region both signed principal-curvature tests have Sylvester margin greater than 2.27185e−10. The support along the unit normal is greater than .37060763, the offset comparison is less than .07090979, and the homotopy to the R421 parent has cylindrical radius greater than .42602291 and squared distance to the toroidal core greater than .16793792. These bounds, the preserved shoulder and the global degree-one offset argument of R421–R422 give the full claimed tube. Together with the separate size proof this gives reach/D greater than .10000245.

The six registered equatorial labels give the rational lower bound 51569816322153642131761/250000000000000000000000 for material motion, including reflected rigid registrations. At the four identifiable Hölder centers the projected determinant exceeds .92466486. Their upper/lower endpoint chord changes by more than .01933604, proving noncongruence of the compact end images.

## Registered triangulations

The three ASCII files share the material connectivity. Integer tests on their written decimals give 6360 vertices, 19080 edges and 12720 faces in each, a single oriented link per vertex and one regular ray preimage. Each closed mesh is an embedded torus.

| Phase | Bytes | SHA-256 |
|---|---:|---|
| 0 | 3907589 | `d818b00bb6fa0626153fd7659838745c7b74437ff8f77c65a048867a8a9960bc` |
| π/6 | 3904165 | `9fc4567cb8cf68f6cb21b962ef61e1be16a5c59c2573167b1c160cc6ad0f8ecc` |
| π/3 | 3906467 | `7080d86b8d99f4b0d8b05a780efeba8f1bb76120a0c1fcc7eaf58270e6f4e88c` |

The degree-68 radial test, exact field, scalar point and mesh-generation commands are recorded in `notes/2026-12-01-3f95-rolled-e7df-third-whole-metric-reduction.md`. The normal proof uses the signed-phase, sparse-phase and tiled-frontier consumers together with the independent tight-size consumer. The companion archive includes the literal input fields, three meshes, proof receipts and their source code.
