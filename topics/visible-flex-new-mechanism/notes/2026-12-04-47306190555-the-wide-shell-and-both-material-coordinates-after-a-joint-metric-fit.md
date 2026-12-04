# The complete wide annulus after fitting its physical position and both material labels together

The joint update reduced the independent full-circle metric error from **0.3294433 to 0.3114952** and reduced the largest curvature across the six measured charts from **4.771570 to 4.568843**. Its two full-circle directed normal-ball penetrations were **0.00683761 and 0.00607978**. The physical area remains too small for this fixed world to realize the target by changing its material coordinates. [Official run 47306190555](https://github.com/Rogerhu12/math-research-public/actions/runs/47306190555/job/144949684904)

The input was the [returned open polar collar](2026-12-04-47303954719-the-archived-polar-collar-removes-the-proved-wide-curvature-spike.md), SHA-256 `bd43852c1d025407357a76c5e806d252dd96ff069f5ac6779d0406f85ab94cd2`. The repaired metric on the material annulus was `a6fae966e9e45c866a9935dab5b1bc10fe383365ce5a3557b0f27f4f8d1898a9`. At each of 2,050 native points the direction used the full difference $DX^tDX-D\Psi^t g(\Psi)D\Psi$ in one fixed normalized frame. The three Cartesian components supplied 352 unknowns and the two material labels supplied 110. The system eliminated the material variables by a Schur complement, and tested the recovered full direction by a central difference of the nonlinear metric. The integrated physical area had zero derivative with respect to the material labels. The open polar collar had zero final nodal change through both radial derivatives.

| New direction | Native derivative check | Shape trust before scaling | Label trust before scaling | Common scale | Finite trial scores at 1, .55, .23 | Accepted |
|---|---:|---:|---:|---:|---|---:|
| 1 | 6.317e-10 | 14.0788438 | 22.3382801 | 0.0447662 | 12.6487618, 11.9802275, 11.7285524 | 0.23 |
| 2 | 3.997e-10 | 11.3478689 | 20.6889537 | 0.0483350 | 11.3881528, 11.5415443, 11.6498796 | 1 |
| 3 | 4.813e-10 | 9.4591524 | 20.6890206 | 0.0483348 | 11.4836524, 11.2292187, 11.3124810 | 0.55 |
| 4 | 4.421e-10 | 9.8907030 | 20.8056670 | 0.0480638 | 10.8859527, 11.0367727, 11.1497045 | 1 |
| 5 | 2.868e-10 | 8.7778366 | 17.2083317 | 0.0581114 | label guard failed, label guard failed, 10.8028027 | 0.23 |

Thirteen coupled amplitudes reached both physical grids. The last direction failed the sufficient full-annulus material contraction certificate at the two larger amplitudes, which therefore incurred no new geometric measurement. The first direction was also split once at amplitude .23. Freezing the physical world gave maximum working metric error 0.3290392. Holding the old labels and changing the world gave 0.3282703. The coupled amplitude gave 0.3280421. The physical nonlinear candidates retained their own graph and origin-ball checks before acceptance. All five accepted positions and labels used the same complete rotational target.

| Grid | Coordinates | Relative metric error | Absolute curvature | Ordered phase excess | Negative ball penetration | Positive ball penetration |
|---|---|---:|---:|---:|---:|---:|
| 1 | Material | 0.3115985 | 4.5651414 | 0.7167877 | 0.0066507 | 0.0060147 |
| 1 | Native | 0.5145495 | 4.5646637 | 1.5204170 | 0.0066644 | 0.0060730 |
| 2 | Material | 0.3114925 | 4.5609961 | 0.7156335 | 0.0067726 | 0.0060499 |
| 2 | Native | 0.5138965 | 4.5644488 | 1.5207823 | 0.0067395 | 0.0059740 |
| 3 | Material | 0.3114952 | 4.5667663 | 0.7171824 | 0.0068376 | 0.0060798 |
| 3 | Native | 0.5144194 | 4.5688424 | 1.5249470 | 0.0068098 | 0.0060670 |

The native metric column compares the untransformed native coordinates to the target. The registered columns compare the intended physical map after the inverse material change. The final inverse residual was below $4.1\cdot10^{-13}$ on all three grids. The continuous canonical graph has azimuth determinant at least 0.15238744580089922, flow determinant at least 0.09261906587126094, and enclosing radius at most 1.529923080743255. The maximum change to an individual material coefficient was 0.03073501644369901.

The physical area interval is [7.587964375397416, 7.617612149052936], while the true target interval is [7.731161002743807, 7.738809793166345]. At one part per million the area shortage is at least 0.1135411. Among 528 complete radial bands the largest capacity deficit was 0.1761748. The widest empty radial coordinate interval had length 0.0812978. The area conclusion applies to this physical world and every admissible degree-one change of its labels that fixes the rims. A change of world remains available. The sampled curvature and ball checks do not establish whole-surface reach.

## Returned state

- Canonical surface and both coordinate fields, 3207050 bytes, SHA-256 `d3d5a71b7389384626c51d022f3794b64f938ca95430270c12e64916b8d3b3e7`.
- Measured native and material grid 1, 2070124 bytes, SHA-256 `6a02c790ee223ae011ab20b5ab0cc5ae794a3fbebfc495700ce95445ba1554e1`.
- Measured native and material grid 2, 2862038 bytes, SHA-256 `6521ff32b75e35eb92405640b678bb7f7759fd541a5dbf0ab9b058574e910211`.
- Measured native and material grid 3, 8447061 bytes, SHA-256 `1170b70c54711fa604ce1cdb3fa9a83c6ff6d4c8a3f84d65eedb208b093d390f`.
- Official artifact 15826348440, 16371404 bytes, SHA-256 `f5d5dd06cb1508fc21fea04f97ea872a7b8317f38d93cc14c8011fa38b99bd6a`. Summary 33247 bytes, SHA-256 `4af5d919dec28bee9b60da3ddcd82e1dbf1c4762a6d61d2c5e1f4941d6a4d836`.
- Trigger `f32ef5958712bd0c4b2ab7ed4eefe6af1b311778`. Core, main program, configuration and workflow blobs `f9d9aef72461c32a247ecc829905b7a583e1d3d9`, `2ac8684696157c6ac1b9d42c5a9b2e7813be033b`, `a9b29f0e8b4dabcf35342d91606e3a9987569a31`, `133ad532ad1efa45e87342d62f8722205f3dbc1a`. Inner time 453261052482 ns and outer time 454008085790 ns.
- Five new joint solves, thirteen coupled geometric trials and two single-block diagnostics. Earlier collar comparisons, Green integrations, geometric directions and amplitude trials were not repeated.
