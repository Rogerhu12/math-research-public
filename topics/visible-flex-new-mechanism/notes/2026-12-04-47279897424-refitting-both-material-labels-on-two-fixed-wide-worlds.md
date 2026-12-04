# Refitting the two material coordinates on each complete obstacle-avoiding annulus

The two world positions from public run 47278062915 retained different curvature and normal-ball defects. Registering each against the same prescribed metric reduced both material errors. On the fine ordinary grid, the lower-penetration world went from Gram and ordered phase errors **2.202968 and 7.010541** to **0.762196 and 3.648872**. The combined selection went from **0.840406 and 3.350765** to **0.633750 and 1.742277**. The fixed-world position and all five of its first- and second-derivative arrays compared identically on both complete held grids. The positive ball penetrations and curvature excess persist on each world. [Public run 47279897424, job 144862646955](https://github.com/Rogerhu12/math-research-public/actions/runs/47279897424)

The method fixed all three physical radius fields and changed the two labels underneath them. For the physical coordinate map $\Psi$ and its variation, set $q=(D\Psi)^{-1}\delta\Psi$. The two actual Cartesian tangent variations are $\delta X_i=X_{ij}q^j+DX(D\Psi)^{-1}(\partial_i\delta\Psi-D^2\Psi[e_i,q])$. This differentiates the complete retained physical shape. Separate centered differences on each branch checked the position and tangents, the height and the azimuth, including the dependence of the meridian label on azimuth. The largest relative discrepancy was $3.27\,10^{-9}$. New windows covered the portions of the meridian changed by the two earlier guide constructions. Each branch had 294 independent radial and angular label coefficients. All radial and angular coordinate-derivative certificates used the cumulative field on common subdivisions.

The ordinary material errors and curvatures below use the registered points. The world curvature and ball columns use the supplementary fixed-azimuth grid associated with the same hold. Each positive penetration is the distance by which a sampled target entered a normal ball of radius $1/B$, where $B=3.2658393207$. The hard-positive column restricts the sphere center to a fixed rim or pole.

| World | Register | Hold | Ordinary Gram | Ordinary phase | Ordinary material curvature | Supplementary world curvature | Negative ball | Positive ball | Hard-positive |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| low-balls | Initial | 0 | 2.200871 | 7.014429 | 14.299950 | 14.482477 | 0.012209 | 0.018273 | 0.001320 |
| low-balls | Initial | 1 | 2.202968 | 7.010541 | 14.355254 | 14.482477 | 0.011996 | 0.018273 | 0.001320 |
| low-balls | Final | 0 | 0.762234 | 3.641372 | 14.078051 | 14.482477 | 0.012209 | 0.018273 | 0.001320 |
| low-balls | Final | 1 | 0.762196 | 3.648872 | 13.909512 | 14.482477 | 0.011996 | 0.018273 | 0.001320 |
| combined | Initial | 0 | 0.839425 | 3.349496 | 11.356722 | 11.373019 | 0.016414 | 0.047072 | 0.040161 |
| combined | Initial | 1 | 0.840406 | 3.350765 | 11.342492 | 11.372873 | 0.016385 | 0.047072 | 0.040185 |
| combined | Final | 0 | 0.633498 | 1.743409 | 11.279709 | 11.373019 | 0.016414 | 0.047072 | 0.040161 |
| combined | Final | 1 | 0.633750 | 1.742277 | 11.300781 | 11.372873 | 0.016385 | 0.047072 | 0.040185 |

Six full least-squares directions were computed. For each direction six amplitudes were tested against the continuous coordinate-order certificate. Twenty-seven of the 36 amplitudes passed that gate and received both nonlinear working-grid evaluations. All six directions had an accepted amplitude. Each listed score is the larger of the two working-grid objectives, combining the actual Gram and ordered phase errors with the allowed-radius discrepancy.

| World | Stage | Columns | Equations | Accepted amplitude | 1.32 | 1.00 | 0.72 | 0.46 | 0.23 | 0.095 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| low-balls | 0 | 294 | 17113 | 0.46 | Gate | 4.716355 | 3.173275 | 2.335948 | 2.389265 | 2.661881 |
| low-balls | 1 | 294 | 17121 | 0.23 | Gate | Gate | 3.978154 | 2.686943 | 2.182310 | 2.188032 |
| low-balls | 2 | 294 | 17128 | 0.095 | Gate | Gate | Gate | 3.414858 | 2.138720 | 2.014783 |
| combined | 0 | 294 | 17113 | 0.23 | 3.749176 | 2.880120 | 2.298096 | 1.804038 | 1.622307 | 1.740158 |
| combined | 1 | 294 | 17115 | 0.095 | Gate | Gate | 3.515382 | 2.230219 | 1.652783 | 1.510917 |
| combined | 2 | 294 | 17120 | 0.095 | Gate | 5.011679 | 3.156354 | 2.288655 | 1.615064 | 1.443884 |

The incoming world controls were `4617d3c68af42a56b00f7387d2bddacb7eeab95705726402361342da3cd4d145` and `5144e13593a5e16d96cf32097d3f9b3355df9ecf608482b18beec572837d4180`. For the combined branch the original two dense maps were matched directly against their archived material and world jets. The separately retained lower-penetration field matched its original guide coefficients and its recorded work and guard peaks.

- low-balls selected labels, 7549 bytes, SHA-256 `9b3c27fcb76fb29ef5ed6dca22c156f18b953f8a3e8de245ec398f71e20314c1`. Final nonzero lower bounds on the meridian derivative, azimuth derivative and fixed-azimuth height speed are 0.623030, 0.278046, 0.199765 respectively. The two final complete held files have SHA-256 `947271eef605ea1b6c484e6dd18672704e8baabffda22707e24c875b16982882` and `c6f313e4c630f2f3a7e45717fad9cc8d0ab715ccd14cf260621b981d8d4f423a`.
- combined selected labels, 7536 bytes, SHA-256 `9bff9cbf0137ad9f389a610e8134be730682a0ffd7c01c8b7002cec31d551588`. Final nonzero lower bounds on the meridian derivative, azimuth derivative and fixed-azimuth height speed are 0.755030, 0.355923, 0.242089 respectively. The two final complete held files have SHA-256 `200efdb94de7f1cd87a215ab49473603fa9f0980cb88a8295f0ce082c2ffd4cd` and `1e126934ed1b56f72257f9acf705de25e0d60c01ef7ddbbf711fc71efd2fd56b`.

Artifact 15816236930 has 25,792,968 bytes and SHA-256 `7c4bf72a030535789b309c4a0522e23e06f209b6c33652cacc3b70dc8c63f9e3`. The 240,787-byte summary has SHA-256 `6fd8017564e63763a0c006aa1b5371e50bf4f9864bdba1219d4e8cc769f567b3`. Inner and outer elapsed times were 741,125,297,446 and 741,934,661,556 nanoseconds. The calculation reused the previous physical fits, guides and trust directions. The full angular common metric, a normal tube meeting the diameter requirement, and transfer to all phases remain open.
