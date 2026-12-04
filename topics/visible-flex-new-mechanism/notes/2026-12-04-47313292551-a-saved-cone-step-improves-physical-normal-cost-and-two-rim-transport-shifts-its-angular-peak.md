# The stored physical cone step improves on two independent grids, and the first two-rim waves reduce the radial normal spike

The unselected fourth direction from run 47311674529 improves the actual material normal gradient from 162.10 and 162.67 to **62.3861 and 60.2846** on two fresh grids of 261 × 337 and 261 × 512. Its amplitude is 0.6523634709613291, exactly the saved finite trial. The earlier sufficient matrix constraint had rejected this trial. This read reconstructed the complete field from its original coefficients and direction and performed zero linear programs. It also produced ten new, two-ended characteristic fields of the Gauss direction on the same finite `59903` metric. Their best independent world-angle normal gradient was 35.9659. The material inverse diagnostic stopped all ten before their independent material-field summary could be written. [Official run 47313292551, job 144973844294](https://github.com/Rogerhu12/math-research-public/actions/runs/47313292551/job/144973844294).

## The restored direction in the original material angles

| Observable | 337 angles with shift | 512 registered angles |
|---|---:|---:|
| Maximum normal operator divided by $P$ | 62.386059 | 60.284631 |
| Maximum world curl | 36.421591 | 36.362829 |
| Curl RMS | 1.939359 | 1.924820 |
| Maximum relative Gram error of the angular primitive | 182.460699 | 181.136574 |
| Period quadrature | 2.59100e−5 | 1.38241e−13 |
| Smallest density | 0.330203 | 0.330166 |

The preferred pole height is 1.7646300374. The permitted interval for this receiver is [1.14, 1.17]. The Gram error was previously 371.45 and 370.61. Its new maximum occurs at $y=0.0037986514$ on both grids. These finite improvements preserve the large gap to an isometric closed surface. The complete restored field is `restored-physical-cone-trial.npz`, 3376 bytes, SHA-256 `3acaca301cc86a30af1f5b7e768f2832ba5e971df3953bb812e480ece8bd083c`. Its material sample contains 20294972 bytes, SHA-256 `add9503942ecaedae074dbff94d0970f725b11805ec9446473e3368fa9564bd9`. The source controls, the field and the receiving pose all refer to the same fixed metric and original angular registration. [Original positive control and cone exchange](2026-12-04-47311674529-an-explicit-positive-control-net-restores-the-gauss-density-but-leaves-large-normal-differentials.md).

## Two ends with transported angular traces

For each selected even Fourier mode the computation carried the two combinations $V\pm a W$ from each boundary as functions of $\Theta\pm a(t-t_i)$. It used the physical hard endpoint values and first radial rates of the projected modes. One central angular function restores the terminal moment when the left and right traces are blended. The remainder of the original finite hard spectrum stays in the complete field. Ten parameter choices and four chart-admissible amplitudes per choice were tested. The selected amplitude for each distinct parameter choice then received a new independent world-angle scan. The two radial quadrature orders for the final correction agree within $1.39\times10^{-16}$ in maximum coefficient norm.

| Wave index | Amplitude | Minimum density | Maximum $\lVert dN\rVert/P$ in conformal coordinates | Maximum $|N_u|$ | Maximum world curl | Definition SHA-256 |
|---:|---:|---:|---:|---:|---:|---|
| 7 | 0.418520109 | 0.33310 | 35.96585 | 18.05281 | 24.05969 | `e281d0428440b4e295c7c5d501316fe2d59ebb3d6cfd33b77634468dd58da85a` |
| 8 | 0.358794953 | 0.16574 | 38.97208 | 25.89306 | 26.08310 | `d9bc9960bac5b4be01d621bcd9b34990d297ff731fa85b99acb8a1e108c36d10` |
| 6 | 0.354416131 | 0.32983 | 39.28004 | 11.81056 | 26.29017 | `f71273fbbb9b54c8d2086322c179a669c166ae74061aebee68e6b2411edecf9a` |
| 3 | 0.338161265 | 0.28956 | 39.87106 | 19.31868 | 26.68698 | `a1cfc9ce4166ee0fcc3dea0729fc7c66a72e9e39d2fe41da6637c25c8d9c5b4a` |
| 2 | 0.336930537 | 0.32902 | 40.14051 | 15.94394 | 26.86942 | `32b4d134d0224b4e371fc471eb75729f92bd194d1fd281bfc8eb9b186061f01d` |
| 1 | 0.336040524 | 0.32917 | 40.52309 | 14.40794 | 26.85787 | `7de42eca915914a0fbf5f9d557a00a36f8dcdb359c8d7886f705ee5bd319e94a` |
| 4 | 0.335872466 | 0.26677 | 40.62154 | 25.00474 | 26.86415 | `7c65af177c47779c6dfa9490bdd47199192b3c5bb2e9fda501b8e69cb39ab8e0` |
| 5 | 0.352727928 | 0.32998 | 41.33760 | 12.03602 | 26.30877 | `01360aace968e9680711973ddc86f9534000fae217a8de9c855c19c87d24f250` |
| 9 | 0.368467926 | 0.33072 | 41.69238 | 12.17923 | 25.78068 | `33ee3dbcf7cb36c3ffc433b48e6bbca81b4d42f389bd06b0407ceb36c18d94bb` |
| 0 | 0.334083927 | 0.32922 | 42.48388 | 13.57442 | 26.87752 | `86a798304da2baaa6185b0b605580c96127b4ad74b257599005f63e6a06c1626` |

For wave 7 the worst world-angle normal operator is at $y=0.0036295868$, $\Theta=5.0468485$, with $j=0.475693$ and fixed-longitude radial material velocity −13.97795. Its angular normal speed stays below 3.002 on the observed first $0.004$ and below 4.280 on the observed interval from $0.004$ to $0.035$. It reaches 18.0528 at $y=0.1309023$, $\Theta=1.5793734$, where $Z=0.971370$ and $N_y\cdot e=0.0184282$. Wave 6 has the smallest maximum angular normal speed of the ten, 11.81056, at $y=1.308995$. These finite samples lie above the full tube-area limit of 6.65 for a field that is to be the true normal with any radial speed under the stated symmetry and diameter assumptions. No directed interval exclusion was computed in this run. The spatial immersion's actual normal can differ from the auxiliary one. [Whole-area and angular-speed inequality](../results/R938-one-free-meridian-speed-selects-a-rotational-metric-and-the-complete-physical-position-from-registered-gauss-directions.md).

Every independent material attempt reported the same combined guard for a nonpositive mass increment, a nonpositive sampled density, or a failed degree-one endpoint check. The stored output does not distinguish the three causes. In particular the positive minima in the table concern the separate world-angle grids. Material curl, preferred height, primitive Gram and independent endpoint errors for the transported fields did not return in this run. The ten parameterized definitions were saved before inversion.

## Receipt

The trigger was `06d0f295017aa7e7521dd175e329c4709e66d889`. Source blobs for the wave, entry, configuration and workflow were `300641e73698876613ca223c6d2d1cb3698a3856`, `fbbc510fb7b30e0737a84e2b8d98db9d3c8ddc6c`, `5105d833fa393ebaf1db9f06bb22f32af6969bc4` and `0811a0b3f2d52527c39ce9be012e047a8652aa66`. The saved original complete frame has SHA-256 `1b13bcc41315943a4cec5289af61a6e53cb8af1fa70fd9e16fa12dc48c5f7eb7`. The summary has 33980 bytes, SHA-256 `95fc6253858a4b87f0da99c54c065811e58386eafb18752a5b4b67faeef658af`. Artifact 15828284642 has 20191304 bytes, SHA-256 `57d6b9e694c6759f8edb0c73311f66d10c3897970d1da20958fe77af58c1baa4`. The outer time was 73848282001 ns including 73407530928 ns measured inside the scientific entry. [Official artifact](https://github.com/Rogerhu12/math-research-public/actions/runs/47313292551/artifacts/15828284642).
