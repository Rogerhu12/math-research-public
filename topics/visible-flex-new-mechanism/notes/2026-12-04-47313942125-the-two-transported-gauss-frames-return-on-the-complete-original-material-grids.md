# Two complete transported Gauss frames return in their original material angles

The strongest of the ten transported fields now has measured normal gradients **35.5143 and 35.3951** on the two complete material grids. Its preferred height is 1.757612 and its angular-primitive Gram errors are 61.3424 and 61.3216. The reference permits pole height at most 1.17. All figures describe the frozen finite `59903` reference and the same two boundary objects as the preceding run. This continuation restored two existing parameter files. It carried out zero new wave fits, cone programs, amplitude trials or world-angle scans. [Official run 47313942125, job 144976042575](https://github.com/Rogerhu12/math-research-public/actions/runs/47313942125/job/144976042575).

## The inverse longitude

The preceding quadrature combined two arrays that included distinct floating-point numbers representing the same angular bracket to working precision. For field 6 a left-rim pair at 0.9817477042468102 and 0.9817477042468103 had computed angular masses 0.35786454228006237 and 0.35786454228006226, while its minimum evaluated density was 0.359996724877. The old guard rejected the reversed mass difference. For field 7 the smallest old angular spacing was $8.88\times10^{-16}$ and the old left-rim mass increments remained positive there. Its earlier combined guard had not recorded the station at which it failed.

The revised bracket keeps all 4,089 original source knots, adding auxiliary points only where they are separated from the original knots. The smallest new angular spacing was $7.4723\times10^{-7}$ for both stored fields. Field 7 used 1,894 inversions and had minimum sampled density 0.333160, minimum measured mass secant 0.333161 and maximum inverse residual $4.78\times10^{-13}$. The corresponding values for field 6 were 1,884 inversions, 0.329881, 0.329884 and $4.72\times10^{-13}$. The largest degree-one endpoint discrepancy was $8.35\times10^{-14}$. Neither field needed a change to its formula, modes, amplitudes, hard data or metric.

## Independent material measurements

| Wave | Grid | Maximum normal differential divided by $P$ | Maximum world curl | Curl RMS | Angular-primitive Gram error | Period quadrature |
|---:|---:|---:|---:|---:|---:|---:|
| 7 | 342 × 337 | 35.514332 | 23.757299 | 1.246774 | 61.342445 | 2.39428e-5 |
| 7 | 342 × 512 | 35.395129 | 23.676732 | 1.241245 | 61.321572 | 1.38241e-13 |
| 6 | 342 × 337 | 38.710492 | 25.908554 | 1.334635 | 76.748258 | 4.50157e-5 |
| 6 | 342 × 512 | 38.727279 | 25.919852 | 1.328644 | 76.474455 | 1.39181e-13 |

The two reconstructed pole centers were $ (5.13\times10^{-7},-4.69\times10^{-5},1.7576119142)$ and $(5.53\times10^{-7},-2.25\times10^{-5},1.7571410950)$ for fields 7 and 6. On the four material grids the auxiliary oriented area identity differed from the target by at most $8.00\times10^{-15}$. Against the independent left-rim data the deviations in $(N,N_y,N_u)$ reached $(2.345\times10^{-5},0.002101,0.014372)$. Their right-rim counterparts were below $(8.57\times10^{-13},8.21\times10^{-11},7.31\times10^{-10})$. The complete field has the finite boundary approximation inherited from the original frame. A registered period near roundoff does not supply a small radial metric error or a closed tube. The earlier world-angle scan located angular normal speeds 18.0528 and 11.8106 on these same two fields. [Preceding wave result](2026-12-04-47313292551-a-saved-cone-step-improves-physical-normal-cost-and-two-rim-transport-shifts-its-angular-peak.md).

## Receipt and recovery

The source, configuration, workflow and trigger were respectively `1e7664e54b4fcd7e186edfd365857efe3dca0227`, `68bae49af07657f01544a70b5ef89200281524ab`, `5576724182c6248db2e17046ab6dc7547759420a` and `bebcde9fc4b4c58f3a10341d46333fd97b3f061e`. `MaterialWaves.load(original, definition)` restores each complete function. The original frame SHA-256 is `1b13bcc41315943a4cec5289af61a6e53cb8af1fa70fd9e16fa12dc48c5f7eb7`. The parameter files and independent full material records follow.

| Field | Parameter file SHA-256 | Full material file | Bytes | Full material SHA-256 |
|---:|---|---|---:|---|
| 7 | `e281d0428440b4e295c7c5d501316fe2d59ebb3d6cfd33b77634468dd58da85a` | `held-moving-rims-7-whole-field.npz` | 26369510 | `9847d2903e76325ea4188e0faab70e753da30d1125dc03721597d33d3afb2bbb` |
| 6 | `f71273fbbb9b54c8d2086322c179a669c166ae74061aebee68e6b2411edecf9a` | `held-moving-rims-6-whole-field.npz` | 26335826 | `a7104edc8fa360e6da4a3ee0ece6c75965cee349ba07033b12ffee48cfb7d216` |

The summary contains 9026 bytes and has SHA-256 `78d0ea6f34aeb26825630c7aed4dcf5c0b5a72a29143fc56ff9fc520a863e2ee`. Artifact 15830471758 contains 52106039 bytes and has SHA-256 `89d2071f5437b5e2cc0065524c5709baec158fc41052eb6c8b0a48529c37f35d`. The outer measured interval was 67824802029 ns including 67384791211 ns inside the read. [Official artifact](https://github.com/Rogerhu12/math-research-public/actions/runs/47313942125/artifacts/15830471758).
