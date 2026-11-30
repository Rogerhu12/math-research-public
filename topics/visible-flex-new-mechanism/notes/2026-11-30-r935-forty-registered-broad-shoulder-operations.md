# R935. One accepted spatial correction on the fixed broad shoulder

The full-Jacobian run accepted one change to the surface. It moved a pair of points along a source normal to improve the rolling-ball clearance. The source state had 37 spatial changes and two changes of material coordinates. The saved state now has **38 spatial changes and two coordinate changes**. The fixed metric retains SHA-256 `5c34bc481cb0e49d647619d1a2c44b82974a53a7c1f94f913509ceef1daa0f04`. The separate five-field transport run started from the shared 39-operation state.

| Final grid | Maximum relative Gram error | Curvature times required radius | Minimum signed squared ball clearance | Diameter of the phase-zero mesh | Opposite-phase separation / required separation |
| --- | ---: | ---: | ---: | ---: | ---: |
| Work | 0.6008938937 | 0.9981018567 | −2.2551243e−8 | 3.269574755 | 1.007644222 / 0.980872426 |
| Check | 0.6008959936 | 0.9977847943 | +7.4872261e−12 | 3.267121039 | 1.008041645 / 0.980136312 |
| Independent | 0.5624968302 | 0.9993803419 | +5.0101659e−12 | 3.272354191 | 1.008307627 / 0.981706257 |

The work-grid peak occurs at material radius parameter 0.289375 and angle 5.5839529483 radians. In radial, mixed and circumferential order the measured metric entries are 17.504602478, −1.096949941 and 1.320629158. The target entries at that point are 20.379574438, zero and 0.8746410534. The relative eigenvalues are 0.7679447284 and 1.6008938937. The work grid still has a rolling-ball violation. All three grids remain far from the requested relative metric accuracy of $10^{-6}$.

At the final level the Gram derivative had 120,162 rows and 360 columns with 9,521,820 nonzero entries. The curvature and contact derivative blocks had 945 and 512 rows respectively, each with the same 360 columns. Two fixed-seed signed perturbations of size $10^{-6}$ gave relative Gram, curvature and contact discrepancies of (6.0470e−9, 2.4169e−8, 1.9464e−7) and (7.3661e−9, 9.0089e−8, 1.6696e−7). The diameter pair remained the same in both checks. The candidate and its marked grip disks still require a continuous full-family certificate.

The saved ledger records **210,982 new operand evaluations** and **4,340,782,118,506 exclusive nanoseconds**. The source-normal repair produced six eligible and six ineligible trials. One eligible repair was committed. The two finite original-derivative projections, three finite polar proposals and thirty projected Cartesian trials were ineligible. The native summary is 350,400 bytes with SHA-256 `c84e74f7df6c3cbc293e1cae9f51ef9eac6b5e377004aef3372e0eb7a143175c`. A four-second [read-only reporting job](https://github.com/Rogerhu12/math-research-public/actions/runs/46365158887/job/141669050754) checked the original archive size and SHA-256 before reading these totals.

The solver finished at 06:06:52 UTC on 2026-11-30. The job finished successfully at 06:06:55 UTC. The code commit is `9ed393415358e48d2cfb323e6065c138f6f592c2`. Run 46356017449, job 141640168751, produced artifact 15351626875, with 1,096,603 bytes and SHA-256 `06e28d48339a0e54ad97caeee53d34b849751f7c9cdebe6d6e5a8e1736974770`. [Public run](https://github.com/Rogerhu12/math-research-public/actions/runs/46356017449)
