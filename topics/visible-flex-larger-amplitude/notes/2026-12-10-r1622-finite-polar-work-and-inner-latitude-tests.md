# Finite polar work and complete inner-latitude tests

The [finite work theorem](../results/R1622-finite-work-transmitted-by-the-true-polar-disks-and-their-adjoining-thick-collar.md) uses the frozen R1600 metric. The [source restorer](../scripts/r1622/sources.py) and [literal source map](../scripts/r1622/physical_sources.json) reproduce each full scientific program with its original Git identity. Run `python sources.py --verify` for identities or `python sources.py NAME --emit FILE` to write the frozen source. The directed calculations use python-flint 0.8.0. The Cartesian and spectral comparisons use NumPy 2.2.6 and SciPy 1.15.3.

## Directed conductivity and boundary work

The `coercivity` source evaluates regular Cartesian metric jets in the material disk. It uses the frozen Taylor-enclosed meridian, covers the full angular sector and uses the polar invariant region for the infinite ray. [Run 48600719862](https://github.com/Rogerhu12/math-research-public/actions/runs/48600719862).

| `SCIENCE_INPUT` | Job | Bound | Output SHA-256 |
|---|---:|---|---|
| compact | 149345922382 | 275 completed angle cells, $\chi>.741304$, $K\chi>.155255$ | `c1157950888a565217ff14df27ba3bf782d7b1129f9aeda7016a815a6ce42df0` |
| ray | 149345921855 | Infinite polar ray, $\chi>.991604$, $K\chi>.165780$ | `b22caed588a63b7663f396a9e4c3a4576da7abfcf1f9a759e79df196f0ac94b0` |

The `finite_work` source uses 768 full-circle angular intervals and 48 linear-height parameter intervals per angle. Its cosine normal uses the corrected **outward** R1614 convention. Its general two-coefficient normal uses the full R1610 enclosure. Both oriented projected turns enclose $2\pi$ in every case. Arb supplies bounds on the complete work divided by the squared parameter separation. The general analytic lower bound in the theorem also applies in each row. [Run 48600842342](https://github.com/Rogerhu12/math-research-public/actions/runs/48600842342).

| Input | Job | Endpoints $(a,b)$ | Directed quoted range for normalized work | Output SHA-256 |
|---|---:|---|---|---|
| original_diagonal | 149346437590 | (.332,0) to (0,.332) | `[0.1 +/- 0.0543]` | `15dc9acf2193a3af000a3ca6d49ed18d88a61a3b3bb4ae3cf9d69ca786fd63b2` |
| opposite_sin | 149346437846 | (0,−.332) to (0,.332) | `[0.1 +/- 0.0811]` | `b9f573aad8fd6ef2e78570dc9c8ef8c4219ca34d2c057dbcce7a0318260b8f2b` |
| opposite_cos | 149346437934 | (−.332,0) to (.332,0) | `[0.11 +/- 9.50e-3]` | `fb98e86fd6aaa8bbbb1e6d5d452899ed4f154d3a7a2965d1a59d065c906e6c27` |
| zero_diagonal | 149346438010 | (0,0) to (0,.332) | `[0.1 +/- 0.0646]` | `bbce64f0536b5a2f5dfaa1c7d5d13191bf6869d77692c349af5ca72956e26800` |
| zero_original | 149346438033 | (0,0) to (.332,0) | `[0.1 +/- 0.0160]` | `2feeab781055f04a6dc570a01bac5431ed1bb6e81288b08c61b62402848a9a17` |
| changed_mixture | 149346438155 | (.16,.08) to (.08,.16) | `[+/- 0.390]` | `40bb4bb00b53a74cb6785cf31c5212c23ac8d471f63faf74c4dd32c3c7a2c4b1` |
| short_cos | 149346438159 | (.16,0) to (.24,0) | `[0.1 +/- 0.0510]` | `20128ef501c07af090370110dd269a255f4005710c2b9bf6c64585b30839089c` |

The `thick_collar` source encloses the initial diameter from attainable antipodal pairs and integrates the known material speed along complete meridians on $3\le x\le4$. In each of the 128 groups of eight Taylor cells it tests all 32 angular cells of the dihedral sector. Each displayed projection lower bound follows from the cap's proved normal component and the target lower bound for reach. The scientific program produced all 4096 enclosures. The original job subsequently failed when its shell asked for a checksum under the old filename. The complete uploaded artifact is 16433345322 with zip SHA-256 `c60e29e7f9ee4e3b84d98474fa4c295decc3b1248d2b8529b1dbddce7826a94d`. The written `true_graph_collar.json` is the printed serialization followed by one newline, 9367 bytes with SHA-256 `2d9e08581853cd310fbd58f368e3c626de76ba475fb4e617b9af1bf45205a9e3`. [Run 48602850337, job 149353733751](https://github.com/Rogerhu12/math-research-public/actions/runs/48602850337).

## The three saved Cartesian annuli

The `annulus_work` source reads the original saved `join.npz` coefficients and the [R1619 literal](../scripts/r1619/rim.py) as `source.py` from [R1619 run 48599404737](https://github.com/Rogerhu12/math-research-public/actions/runs/48599404737). It checks all input identities. The cap input is the original R1604 output `0944f307262a81dc0f7d37e9eea79116b2919a82f340873f5117705b08e05db0` inside `cap.zip`. The three original Cartesian artifacts are 16430007432, 16431111611 and 16430002347 in word order. The postprocessor evaluates every saved final-degree state using $33\times96$, $65\times192$ and $129\times384$ independent nodes on $[3,4]\times S^1$, and Gauss rules of orders 12, 16 and 20 in the finite height interpolation. [Run 48601549675](https://github.com/Rogerhu12/math-research-public/actions/runs/48601549675).

| Word | Job | Number of states | Original coefficient file SHA-256 | Work output SHA-256 |
|---:|---:|---:|---|---|
| 0 | 149349245704 | 8 | `a0e9d60d27c79f93b1df3ccad42dca43bbfc9b58aac8a2bac44b317cd698d9df` | `cc1b58fafe30d1d8c4fd5977b595adcdec154550a792fcd3b0f78f1ed6060bfd` |
| 1 | 149349246033 | 7 | `a3824f9e258de47573fece7728ed78ee26d9b968c6caa8b022a726b7c7717212` | `8ff2babbb64e15874d12e6019a0f4d2cd1e343135418e6e22dec5434da5c0ca2` |
| 2 | 149349245984 | 3 | `3f35950832c250b63387d7e6b508077f82bc0d28c9f5adaaa3734e0192e77d30` | `a2a9597414360d300adc8590bcbb4d0d36be0ad4f04f2031ac3d647d5675cc11` |

All 18 stored states passed the sampled positive projection test on the entire diagnostic band. The reproduced original had relative Darboux residual below $8\times10^{-16}$. Every other state had its largest relative scalar residual within $3.9375\le x\le3.953125$ on the finest grid. At $\alpha=.28$ the respective maxima were $.891,.692,.986$. At $\alpha=0$ they were $.623,.518,.679$. All three terminal interfaces have outer work approximately $.01165123$ and inner work between $.2047$ and $.2054$. For those three states the signed integral of the difference of the two scalar residuals times the height difference was only $-.000130$ to $-.0000585$. These are quadrature and pointwise diagnostics of frozen approximations. The signed work residual can be small in the presence of a large local equation error.

## Two independently adjustable polar harmonics and Cartesian joining annuli

The `joint_cap_annulus` source takes word 0's saved `source.py` and `cap.zip` for the frozen original material, and the topic's [complete scalar disk code](../scripts/r1604/physical_normal.py), identity `4dc1019c9a4cf98053adc628f9a6421a2b07c03c`. It introduces both regular sine and cosine polar harmonics and allows the second boundary coefficient to vary jointly with all Cartesian joining coefficients at fixed first coefficient. The final cut data are reconstructed by direct nonlinear polar solves, integrating the horizontal turning and using Gauss for the second normal derivative. The original exact position and both transverse jets are reproduced at maximum discrepancy $2.8\times10^{-14}$. The latter is an algebraic calibration at the unchanged input.

Each word has three initial direct disk solves and two coupled fit stages of 22 iterations, then 20 ordinary annular iterations at the final directly solved cap boundary. An eligible intermediate minimizer uses a fresh nonlinear cap solve. All three attained the lower allowed boundary coefficient, which had already been solved directly. The last angular index pair was $(n,J)=(15,7)$ on $0\le x\le4$. All three actual final spatial annuli missed one part per million. The stored `joint.npz` gives the degrees of freedom and the directly reconstructed boundary coefficients. The complete source computes all guards and both endpoint normal and curvature information; the numerical cap interface is distinct from a directed pointwise normal certificate. [Run 48602376658](https://github.com/Rogerhu12/math-research-public/actions/runs/48602376658).

| Job | First coefficient | Allowed second interval | Selected second coefficient | Whole-annulus Gram | Maximum sampled curvature | JSON SHA-256 | NPZ SHA-256 |
|---:|---:|---|---:|---:|---:|---|---|
| 149352058849 | .25 | [.055,.205] | 0.0550 | 0.0172835 | 3.19158 | `85fd67f38700ec55e96f4bfa3b60c21eb025f1e310ee91aca59ce588b221f2a9` | `f18ef4e7ccf73df229f023dd9e124e7d85d46cfc4a790e81fe29cd1ab2c4de70` |
| 149352058793 | .12 | [.095,.292] | 0.0950 | 0.0171738 | 3.26327 | `bf5afa2409a5f6d00682e58b134245d6f63ebda4954c34d03648c5025c652589` | `f1a6ea0d48c9651a34d35d17584fdb83d3761f5183cbb9a38fe14116d0c95226` |
| 149352058424 | 0 | [.075,.332] | 0.0750 | 0.0154036 | 3.22127 | `34175ba9a9c3c1998422b5cdfa86e30ace55eb6c65899f490a2ffb9fa869afb3` | `b4e3fbc6befedef7e71fd9efe50d7d1589f24097f7b67c0fc0ac44c75858f12d` |

## Complete polar disks on the actual inner traces

The `inner_disk` source reads the same three saved Cartesian words and the original R1604 scalar disk program. The boundary is the complete finite Fourier height of the saved annulus at $x=3$ or $3.5$. Its residual relative to the pure cosine boundary is extended harmonically on the material disk, with a constant height gauge. Its regular zero-boundary corrections have radial and angular degrees $(4,4),(7,7),(10,10),(14,12)$. Radial Chebyshev derivatives use stable recurrence evaluation. The last fit has 47 radial and 128 angular samples, with an independent 65 by 176 holdout and all 768 boundary samples for the spatial conormal comparison. Set `SCIENCE_INPUT` to the saved word and `INNER_CUT` to the stated cut. The prescribed source identities match those in the saved-annulus calculation. [Run 48605783101](https://github.com/Rogerhu12/math-research-public/actions/runs/48605783101).

| Word | Cut | Job | Final amplitudes evaluated | JSON SHA-256 | NPZ SHA-256 |
|---:|---:|---:|---|---|---|
| 0 | 3 | 149364184543 | .332, .28, .16, 0 | `8f8dc9defbcec62a1490ef74463d5382aaad75290160d647809811b7f1905fd8` | `dc1d30565a5b53ecd31df157223f4f28b5ac05f6b3a55bb422b0c3862ec63069` |
| 0 | 3.5 | 149364184580 | .332, .28, .16, 0 | `9b17698ddba22ba8a0540619b600074a3ffd93f4a6380f1961175e7858743225` | `23257d4710809cfc0420d93ea904f69f5da0ef583a93e791b79c3d0d17381ffb` |
| 1 | 3 | 149364184448 | 0, .16, .28 | `ab53ad9c2dfd541883f4fa5d3858970784c596b1a6ef2832f34fe86cea834ddb` | `8805b79e119a3d21ae8e8b45e950b0e8c13a222de79866a34df7111cf7917529` |
| 1 | 3.5 | 149364183944 | 0, .16, .28 | `62a14bd74cbca392c47079901fd0bffbd90424dd97001358d872f00d82555337` | `ead5982d3cebabb01cf9260a3d8e1a62c8f40c316ec79b8876f0cb3b6b97faf7` |
| 2 | 3 | 149364184727 | 0, .16, .28 | `09aafa940c4ddd64881f2a4a699b936fa9ffca309f4f2031d3e8a22c0e62a3b3` | `0e9ac443605c83b878af734ca020efc05a12697aa06cad1d1545e66c5d0f4831` |
| 2 | 3.5 | 149364184600 | 0, .16, .28 | `19397077a253ef0a46a6343e983ebf8872a498771eb0d7af381537f2fc5cc2fe` | `dc5eda9627f865235654a6ad0e2ebea09d53d9075928968250d2df8bfae2b948` |

At each nonoriginal $x=3.5$, $\alpha=.28$ the held-out complete disk Darboux residual is below $5.61\times10^{-7}$. The three respective outward normal mismatches with the annular cut are $.0028373,.0034046,.0058629$. At $\alpha=.16$ their minimum is $.0009088$ with scalar residual $1.77\times10^{-6}$. The smallest terminal $\alpha=0$ normal difference is $.0012230$. Moving all the way to $x=3$ can reduce the sampled terminal difference to $.0004407$, but the corresponding whole-disk scalar residual is $.003871$. The original isometric reference at both cuts independently reproduces its normal to $4.7\times10^{-13}$. None of the changed interfaces yet gives a certified equal normal or a whole isometric surface.

The original long compact-polynomial calculation carried from R1614, [run 48589281203, job 149304356143](https://github.com/Rogerhu12/math-research-public/actions/runs/48589281203), ended cancelled at its original time budget with no completed $[8,10]$ polynomial output. Its independent regular Cartesian coverage in R1614 already supplies the sign there.
