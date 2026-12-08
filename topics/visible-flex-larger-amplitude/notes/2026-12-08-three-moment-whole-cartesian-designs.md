# Four complete Cartesian designs with a protected three-moment waist

The four runs start with zero external position coefficients and use the fixed configurations in `sg_three_cold.js`. Run `node sg_three_cold.js 4 runtime.json` in `computations/reverse_6b811939/three_moment_21/`. Run `node sg_inner_support.js runtime.json` there for the separate normal-offset samples. The only file outside this directory is the R1405 reader `../d2_sg_three_moment_waist.js`, Git blob `0c53322254ded79ffa1c0e8447c5d7676c533ee9`.

The homothety has factor 0.32. The scaled hard belt has waist radius 0.88, intrinsic Gaussian curvature −1 and proper half-width 0.025. Each entire Cartesian map has two reflected hemispheres. The protected belt starts from the actual turning-angle waist with amplitude zero and marches the periodic sine-Gordon solution in its Fermi chart. The external coordinate has proper speed 1.72 on this belt. The input continues the Fermi data with a smooth stop in proper distance across width 0.08, a rigid displacement and an axial Cartesian blend up to proper distance 0.49. The two-reflection Fourier field uses spatial Cartesian components and clamped quintic radial splines. Changes in the external field vanish through second order at the protected boundary and at the start of the flat polar patch. The two poles are regular planar disks on the underlying map. The theoretical sine-Gordon belt and numerical development have separate errors. Phase motion and reach require a common first fundamental form and further verification.

The first and second designs use the R1405 width 0.05. The third changes it to 0.09. The fourth keeps 0.09, doubles the 13 radial knot intervals to 26 by exact quintic knot insertion, and enlarges the Cartesian angular basis. The external metric in each design has squared radial and angular lengths given by the quarter-circle trapezoidal mean of the actual squared individual derivatives. The mathematical definition uses the reported fixed angular rule as a function of the radial coordinate. The cross term is zero and the hard belt retains its prescribed exact metric. The independent grid increases the number of locations where the actual metric is compared with the same chosen rule. Each change in design can choose a new metric. These are four designs with four separate outcomes. The stages spent the full 22, 28, 28 and 28 update budgets. The source uses both eigenvalues of the normalized metric error in the fourth objective. Every stage measures the full two-by-two metric, the true shape operator calculated from the six Cartesian jets, and the maximum centered radius. The diameter formula uses central symmetry of the whole set. The listed maxima are finite-grid observations.

| Input | Radius and angle controls | Design rule | Independent grid | Metric error | Maximum absolute curvature | Diameter | Curvature times diameter | Four-point lower bound divided by diameter |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| Width 0.05, first | 8, 4 | 26 | 280 × 72 | .06101729 | 3.577845 | 2.846768 | 10.185294 | .24092428 |
| Width 0.05, second | 8, 4 | 38 | 380 × 104 | .04108498 | 3.561184 | 2.907577 | 10.354414 | .23588561 |
| Width 0.09, first | 8, 4 | 38 | 480 × 144 | .04171204 | 3.500396 | 2.787139 | 9.756092 | .24539924 |
| Width 0.09, second | 21, 6 | 45 | 522 × 160 | .02604386 | 3.549348 | 2.795066 | 9.920663 | .24470327 |

Grid sizes omit supplemental points at true knots and releases. The last radial proxy field has RMS metric error .00793883 and minimum sampled area ratio .98320357. The fourth-stage axial witness comes from this width's actual waist gap .6839618593. The R723 sample at radius .2803 on a separate 420 × 124 grid uses a single matrix with diagonal (.68589445,1.53228218,.78182336). Its minimum sampled signed inner support is .185920706. A global bound for both curvature and signed support is still needed to certify reach. Four-point material motion, together with any additional exact grip specified by R1405, applies to an accepted isometric movie only after the common-metric requirement is met. The four data sets are intermediate.

The five sources for the last actual world occupy 27,781 bytes. The separate support diagnostic adds 2,011. The complete paths are relative to the directory above.

| Source | Git blob | Bytes |
| --- | --- | ---: |
| d2_sg_lightcone.js | 1ff51b9227fd0db8914cecc23e7a06a3fdc72bcf | 7974 |
| ellipse_closed_xyz.js | 54078be52a4f20de18268907d9713bdb7f07e82d | 10870 |
| d2_sg_closed.js | 0de0eb7df2a4bea52367b152ae764ce5b58e936e | 3502 |
| sg_three_world.js | c8c75cc42df40fb8b3adf88b4ada00edc1d95cbc | 2296 |
| sg_three_cold.js | 558966acb28227555ef467e16a89497ed7581ba3 | 3139 |
| sg_inner_support.js | 1add798204f289691332b50683cc0020f87e4ab3 | 2011 |

A second, independent cold execution used the six published source words and the published R1405 reader. It reproduced all 525 final Cartesian controls bit for bit and reproduced every listed final audit value.

Three SHA-256 values identify the actual output. The final control vector as `JSON.stringify(result.x)` has 11,732 ASCII bytes and digest `7c5ce7e5731c61023201c875a57a044b7dc740b82605c525730bff92ad0ee896`. The final audit line on standard output includes one trailing LF, has 398 bytes and digest `4bb964fad52a9fa954b35571783d47cc7e9f13cf2a33c6de8570b0822ffe534d`. The full compact runtime object in the CLI's key order has 23,762 bytes without a final LF and digest `4491372e1e4362b4b6ea90d8361043068dcd3d57c046fc8472a34f3f4c9590cb`.
