# R1548 supplement production records and continuous material reference

**Status: directed proof for the support competition. All metric fits below are completed numerical experiments.**

The [support supplement](../results/R1548-frozen-cloud-dominance-on-the-whole-receiving-rectangle.md) and [previous physical-word inventory](2026-12-10-r1548-frozen-shoulder-budgets.md) concern the same initial receiver. The projection angle is the recorded finite IEEE word. The 401408-center raw array has SHA256 af2bca7ecc79ff6614f97b3056b11dd8e57f339e5232f0150b0f9288736f420e. The original word-zero receiver NPZ, R1545 parent, central deformation and all previous failed budgets retain their own identities.

## The earlier cap calculations

The first four complete ambient fits used a smooth normal displacement field and an independent rigid receiver pose. Their best independent whole-cap Gram error was .0022054. Four finite SO(3) developments tested curl and position periods on the material sampling graph; their best independent reconstructed error was .0017164. Four further finite rotation-field developments used anisotropic Gauss potentials and actual spatial radial inversion. In the independently evaluated set that inversion added 480 points, with no unresolved ray and maximum horizontal residual below 4e-7. The old sampled surface missed these positions by as much as .34393 in Euclidean distance. The third scheme's smallest independent Gram error was .00345535 with curvature 5.11783. Each of these three experiments used a radial join described by separately stored position, frame and curvature samples. Zero strain at zero step measured in those same frames does not give a continuous reference pullback across that join.

## One specified material position

Write $u$ for outward geodesic distance at the original oblique hard cut. At $u=0$ obtain $J_0,J_1,J_2$ from the actual R1524 analytical branch: position, outward unit conormal and the hard-band geodesic acceleration. All angular and mixed derivatives refer to those same functions. The finite shaping data consist of 57 radial positions at each of 192 angles, plus clamped radial derivatives at both ends. The first eight nonzero radial layers come from the originally specified signed RK4 development, followed by the 48 subsequent positive increments. Both input and output include the radial endpoints. For the 192-point trigonometric shaping polynomials take the unique degree-five, spatially $C^4$ radial interpolating spline with the stated clamped first and second derivatives. To its position add the sum of the differences between the actual and shaping hard jets, times the three clamped cardinal splines for value and its first two radial derivatives at zero. These cardinals vanish at all positive position nodes and have zero clamped outer derivatives. This formula retains the true analytical hard two-jet and all stored nonzero position controls.

The signed/early positive region uses this position $P$. In the positive joining interval define normal $n$ and all its derivatives from $P$; the physical variable for the candidate Gauss join is $u$ in that normal chart. Blend its support with the actual finite parent support using a $C^4$ cutoff and take its support position. After the join use the finite parent and R1548 receiver. Where the Gauss chart is a regular injection, this defines a single position with matching material jets. The archived differential formulas differentiate that same position to obtain $g$, the normal and the principal curvatures. Continuous regularity and global injectivity of the full joining charts, the actual complete tube, and a certified physical fixed-metric motion all remain due. The 1536- or 3072-angle numerical evaluation of the analytical hard functions is not a change to the 192-angle physical shaping controls.

The independent one-reference samples gave initial maximum curvature 5.076154, support above .4976635, minimum sleeve Jacobian singular value .1584886 and consistent orientation. The largest discrepancy when independently differencing positions to recover the coordinate Gram tensor was .000072013 on stiff finite-parent/join cells. The second radial derivative of the clamped spline at its left end incurred binary64 cancellation up to 1.42e-7. These are measured evaluation errors. No machine-zero frame identity is used as an accuracy certificate.

The first four fits against this reference used step 1/4096 or 1/1024, two global spatial bases and an optimized nonnegative initial clock slope with a quadratic endpoint interpolation. For the finer spatial basis at the smaller step, the independently checked errors were hard edge 1.05e-10, signed collar 9.90e-10, receiver 4.15e-13, complete cap .00248615. The worst point was on the shoulder. The corresponding larger-step complete error was .01021930. All four quadratic-clock fits reached the chosen parametrization's upper slope 21.81818. A distinct subsequent input used the same original reference controls and the increasing rational endpoint clock $\lambda=1+7.5at/(1+(a-1)t)$, $t=(h-3/16)/(11/16)$. The actual finite graph Darboux condition was imposed only on the signed shoulder's regular horizontal graph, together with all three Gram entries on the cap. Four unshortened original combinations included a zero-Darboux-weight spatial control. Smallest-step independent complete Gram maxima were .0481515, .105118 and .664320. The larger-step result was .298991. The rational-clock fits reached the chosen positive lower cutoff .001 in physical entry speed. These outcomes do not determine the required physical clock slope. The largest remaining errors were on the convex remainder, where angular normal sampling can leave substantial holes in physical coordinates.

## Frozen reference controls

Each of the four initial metric artifacts contained the very same member `one-reference-controls.npz` with 208740 bytes and SHA256 `b33cdc6b83d8265a7e181d8193e579de4e9593762c37a92e9c2d146f6460fdc5`. An independent metadata-only native read verified all four original archive and member identities. No physical producer was run to obtain these hashes.

| Member | Dimensions | Little-endian bytes | SHA256 |
|---|---|---:|---|
| position | 57 x 192 x 3 | 262656 | 5cbd7e5545843b42f53ddcada1745aca87f3405d5db4adb2a744c8bbe983991b |
| left | 3 x 192 x 3 | 13824 | 6ca61c0bd9ac6aabb032085c20f8cc527f861ef6629f80f24cf485ad816d6d12 |
| right | 2 x 192 x 3 | 9216 | 88a44d422071c0d1c6e02b5dfe0ec19784e2cd11c537631985d6f46a696623c6 |
| u | 57 | 456 | 7dd622cfedb1d2f265fb2a6d6e28b1ce99639478b0a3434469f5b8298d1a714a |

Concatenated in this order the raw SHA256 is `5193ecdd63d2439cbc74a4a452e9b67ca4d1c3a65003d38999ef5b369e4adaac`. The four rational-clock tests loaded the exact archived initial arrays and checked this identity before solving. The analytical hard two-jet remains part of the reference specification.

## Source, job and artifact identities

All following literal source packages are retained under `scripts/r1548/`. Each contains the actual modules used for its original budget. The ten shared imports are the exact world, oblique world, rolling support, selected R1545 seed, R1546 polar, translation, integrated profiles, R1548 two physical shoulder generators and R1546 actual-cap-step packages. Their Git identities and byte lengths are in the `parents` arrays and preceding inventories. The original issuer used Python 3.12, numpy 2.2.6, scipy 1.15.3 and, for directed checking, python-flint 0.8.0. Obtain the native workflow at the stated trigger in `.github/workflows/larger-6b811939-osc-frozen-metric.yml`. The scientific output remains in the original artifacts. This publication also archives the original complete small scalar receipts in native Actions without launching any scientific producer.

| Literal source | Git blob | Bytes | Original run | Full scalar receipt Git blob | Receipt bytes |
|---|---|---:|---:|---|---:|
| cloud-dominance-source.json | 558eec689c07099c016e99c91f6d9ba3b76b1bc8 | 8047 | 48468325198 | ee05902cb8266a3a3a3cafc5b4580c04a8dc943b | 2759 |
| full-metric-source.json | 4755df3c7d4eae4f99c19621ff62c2deeabdadb8 | 12226 | 48465943438 | 6f45f0814a081a4fe28b7d5e5b286c748338088d | 11698 |
| rotation-development-source.json | 9ec51a4f82a8245d9a6f66978f3fd6ace4f1caae | 12646 | 48466522414 | 927c03fd3991285e47c75c4b2b2a78ca5196615d | 11772 |
| gauss-potential-source.json | 4c31478e2917062216793240283f3df7d611487a | 12505 | 48467400088 | 8f8f3715c11e97c9963c1d9beca23bd5b5a900e3 | 13266 |
| one-reference-source.json | 8f72fa65e94991ba60ef7c5920dc0b773ed8d9b8 | 16136 | 48470070324 | f198779595bb43871ae1d0f678bba9054742da57 | 46330 |
| reference-array-identity-source.json | 4d4b5fd7300152cd0f86ddc0fb770c586745b1b3 | 1662 | 48470458438 | 9712016e8adebbedf5a02f21e0b708da392e69dd | 3901 |
| mixed-shoulder-darboux-source.json | 0af633f6f56934d06aa3eb13713ba6237c26d9dd | 9589 | 48471086561 | 1653291c7d40a246028225f297405d0dbc14c70e | 12234 |

| Run | Trigger commit | Workflow Git blob | Workflow bytes |
|---:|---|---|---:|
| 48468325198 | 837b7f9e3d24a6d4f02fe2d8ce42d6621580336f | 28b97b5debfe7133f3f57d0e9cd379e026e61644 | 3692 |
| 48465943438 | 3e630de884a7b51727fad77fd495498392896316 | 5a5c980342f0a4c3d042ab237abdd553e6d072c2 | 4929 |
| 48466522414 | 0919dda6c1812c6489c308cab95375b35c36d601 | f7fa379b7e4736d0522a0d5dfb9f1e121e995ca3 | 4995 |
| 48467400088 | 882eb6d486dd3cb98dc3cc23acd2c0e7dfbe2ab9 | f551b8094ce681ab9f3fea828a50cbeadd924203 | 5068 |
| 48470070324 | 71b84e8b4edef46d3603621db97ded982f3d0baa | 8c8df4ef8ff2031518acdc9b3a54647a2b344aaf | 5970 |
| 48470458438 | 86287a1e0b608153976d184b584a0c36a4efc93a | e1aa0e177b1ee5ebae59fc9820b99f3fe7105bc8 | 2900 |
| 48471086561 | 7512d33d5882f535c53bf63026f18fb9b97846ea | 586bb3db3848fc4baa2188d070c6ea0c64fc65ef | 7010 |

| Run | Original job and parameters | Actual UTC pull of main | Main commit |
|---:|---|---|---|
| 48468325198 | 148885921802, single original job | 2026-12-10T03:57:54.903939598Z | 01ea50fdc97443aec7796db6c3bf33500dee1c05 |
| 48465943438 | 148877872253, (176 260, 0.000244140625) | 2026-12-10T03:38:59.879975492Z | bb80ca81fceab571de8d47403a6c7e955f1b7809 |
| 48465943438 | 148877872584, (176 260, 0.00390625) | 2026-12-10T03:38:55.380575075Z | bb80ca81fceab571de8d47403a6c7e955f1b7809 |
| 48465943438 | 148877872585, (96 140, 0.00390625) | 2026-12-10T03:38:55.888231106Z | bb80ca81fceab571de8d47403a6c7e955f1b7809 |
| 48465943438 | 148877872596, (96 140, 0.000244140625) | 2026-12-10T03:38:56.142220212Z | bb80ca81fceab571de8d47403a6c7e955f1b7809 |
| 48466522414 | 148879831410, (1, 0.00390625) | 2026-12-10T03:43:38.737596870Z | ece3e4740d87d76d4fb6547f1ac06ab03305a628 |
| 48466522414 | 148879831839, (2, 0.000244140625) | 2026-12-10T03:43:33.147687069Z | 3955224a059e1a62f8ed3187aca2b4d1ec9c7171 |
| 48466522414 | 148879831865, (1, 0.000244140625) | 2026-12-10T03:43:34.553094689Z | 3955224a059e1a62f8ed3187aca2b4d1ec9c7171 |
| 48466522414 | 148879831905, (2, 0.00390625) | 2026-12-10T03:43:37.898588194Z | ece3e4740d87d76d4fb6547f1ac06ab03305a628 |
| 48467400088 | 148882805009, (1, period) | 2026-12-10T03:50:28.844868795Z | 7c72a3df63493bdf2923e48d84bc05a6e21c2059 |
| 48467400088 | 148882805251, (1, potential) | 2026-12-10T03:50:31.072851912Z | 7c72a3df63493bdf2923e48d84bc05a6e21c2059 |
| 48467400088 | 148882805279, (2, period) | 2026-12-10T03:50:30.429994033Z | 7c72a3df63493bdf2923e48d84bc05a6e21c2059 |
| 48467400088 | 148882805415, (2, potential) | 2026-12-10T03:50:30.047844441Z | 7c72a3df63493bdf2923e48d84bc05a6e21c2059 |
| 48470070324 | 148891759886, (0.0009765625, 1) | 2026-12-10T04:11:34.153408794Z | 85f9377e52e2dfa934cda0ef6d50504cc2dc0e3c |
| 48470070324 | 148891760334, (0.000244140625, 0) | 2026-12-10T04:11:34.745736342Z | 85f9377e52e2dfa934cda0ef6d50504cc2dc0e3c |
| 48470070324 | 148891760368, (0.000244140625, 1) | 2026-12-10T04:11:39.741105414Z | 85f9377e52e2dfa934cda0ef6d50504cc2dc0e3c |
| 48470070324 | 148891760520, (0.0009765625, 0) | 2026-12-10T04:11:39.163991483Z | 85f9377e52e2dfa934cda0ef6d50504cc2dc0e3c |
| 48470458438 | 148893066618, single original job | 2026-12-10T04:14:39.456630256Z | fa7766289894fd1b5831b18e1d08dae736ae4683 |
| 48471086561 | 148895177543, (0.000244140625, 1, 0.012) | 2026-12-10T04:19:35.990474778Z | 037f0e710c599fa669eefd0cb6b086ebcafcb725 |
| 48471086561 | 148895177912, (0.0009765625, 1, 0.012) | 2026-12-10T04:19:37.341960304Z | 037f0e710c599fa669eefd0cb6b086ebcafcb725 |
| 48471086561 | 148895177961, (0.000244140625, 0, 0.004) | 2026-12-10T04:19:35.747955819Z | 037f0e710c599fa669eefd0cb6b086ebcafcb725 |
| 48471086561 | 148895177981, (0.000244140625, 1, 0.0) | 2026-12-10T04:19:36.000620063Z | 037f0e710c599fa669eefd0cb6b086ebcafcb725 |

Every listed pull compared the root, topic and sister README documents to baseline 399122ec09e684825d76d850988b2650ded6e9c2, with all three diffs empty. The native issuer used the existing dedicated branch. Original artifacts are identified by their immutable IDs and full ZIP digests.

| Original run | Artifact ID and name | Bytes | ZIP SHA256 |
|---:|---|---:|---|
| 48468325198 | 16364651171, osc-s4-exact-cloud-rectangle-48468325198 | 7373658 | 0b9ddf82d2bc01ef6abb6182a2a7dbac608f7916abf09c7f474f174e4fff676e |
| 48465943438 | 16364276054, osc-s4-frozen-metric-2-0.000244140625-48465943438 | 18106 | 8a0765266f00eea484dbd49eb9e7f4b62ee6134fe273e280346a3c37be425bba |
| 48465943438 | 16363770602, osc-s4-frozen-metric-0-0.000244140625-48465943438 | 10775 | 111b70502377cfe8f5cefd2d05de6a8a72e03e1492d9d44882475a713e330958 |
| 48465943438 | 16363402795, osc-s4-frozen-metric-3-0.00390625-48465943438 | 18105 | 8a242d3750668e8528ad14e24a90b9f8359324859ef4d5aa090d7951c1022cdd |
| 48465943438 | 16362907873, osc-s4-frozen-metric-1-0.00390625-48465943438 | 10782 | 2c50c9478d04d3fefccf50786db545359f557a459d536c91031c0bbd4ad35b0b |
| 48466522414 | 16364121038, osc-s4-material-development-2-0.000244140625-48466522414 | 120347 | 746cbd5d151e4788151e91fa11f02e94cd665d486b6d9f8b62dc3c6a454fbfdd |
| 48466522414 | 16363937738, osc-s4-material-development-2-0.00390625-48466522414 | 120373 | a2b1840e9b936633858a5f09b9c234cb16c180846e0a7a13a6718cc13cd0f3a1 |
| 48466522414 | 16363463283, osc-s4-material-development-1-0.00390625-48466522414 | 120436 | f1969b63136579a529716bbce2df416c88f2d95956082a822c5a26d40805c26c |
| 48466522414 | 16362594016, osc-s4-material-development-1-0.000244140625-48466522414 | 120469 | ae4bdac9de0e0a39f75181c6664a042fe97464c7881fbb18109ea483fdbd23ad |
| 48467400088 | 16366286130, osc-s4-gauss-potential-2-period-48467400088 | 140584 | 0da6af979748e985146bb28b3b6649a1d93608897bbc82c903f72ebde92825f8 |
| 48467400088 | 16365765583, osc-s4-gauss-potential-2-potential-48467400088 | 141418 | aef0ae2ed488a36d033e164632a98033f49aea1c35ec7ea6b7810d8bedfb8edc |
| 48467400088 | 16365642769, osc-s4-gauss-potential-1-potential-48467400088 | 141447 | d6e864eb16a5dc34a100af9105fd58a220670674968bf86638a423fdbd10b2d5 |
| 48467400088 | 16365371809, osc-s4-gauss-potential-1-period-48467400088 | 140515 | 5e1e3e6be3e7ca7da334152ec918ea74ad01a5337570939784b609923fc38efa |
| 48470070324 | 16365659218, osc-s4-continuous-free-clock-0.000244140625-1-48470070324 | 223731 | c7b96da325a9e66bc9a107ff1bf09f1a13051573a71b00caeb4e63619ca6c05e |
| 48470070324 | 16365659131, osc-s4-continuous-free-clock-0.000244140625-0-48470070324 | 219886 | a1b1f6b9f1f049e581531e289855afabfae16c59fac5d02fe9abae7119582642 |
| 48470070324 | 16365032000, osc-s4-continuous-free-clock-0.0009765625-1-48470070324 | 223738 | a76ad2f206fe23b10208dd70582350990c0f88cb96a4437d7ee27c735830388c |
| 48470070324 | 16363894201, osc-s4-continuous-free-clock-0.0009765625-0-48470070324 | 219877 | c459da4e6337fc4cf087ca904c00011af139a66936770860761bc006af65df9f |
| 48470458438 | 16366065717, osc-s4-reference-control-identities-48470458438 | 581 | f8de1320e806923ed134c9dfc704ce2389425941e806f3de451a46e241f07c9e |
| 48471086561 | 16366750510, osc-s4-signed-darboux-0.0009765625-1-0.012-48471086561 | 14839 | 54865dab42b53f9bd40c6471f5d828bd9180e2bb72bbece57afc4d7c6629e270 |
| 48471086561 | 16366610825, osc-s4-signed-darboux-0.000244140625-0-0.004-48471086561 | 12984 | e551785ca1470ddac3a0eff58da38f45f76b96bcf7d29c3cdd687f7fbbd305c0 |
| 48471086561 | 16366121022, osc-s4-signed-darboux-0.000244140625-1-0.012-48471086561 | 14828 | 53227617fcc5570fbe3c23046a33f20b24adfd956f4d3c5210dc828762947b50 |
| 48471086561 | 16365707382, osc-s4-signed-darboux-0.000244140625-1-0.0-48471086561 | 14822 | 2f909cdf3f70c5eb1ea8ddcdea33dedf2b8ccff3c7c8995a4e293f7186898dd6 |

The two exact finite-parent archive members are canonical-center-half.npz (4479062 bytes, SHA256 8aa7d8be2fdcf42bcd8b83f4676f1e41cb136ab8fee83398966d1b53fec7e518) and canonical-logweights.npz (2891217 bytes, SHA256 780d4ee4c61c6b67720b607a8c82509cef40786a7c92bcd8890cc587b8e4da7d). They stay in original artifact 16364651171. The main scientific question requires the complete physical connector and a common metric. Every inequality about the earlier R1537 qualitative body and every response above keeps its own material input.
