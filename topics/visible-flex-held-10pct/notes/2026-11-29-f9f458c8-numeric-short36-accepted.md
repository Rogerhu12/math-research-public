# Accepted tall-column finite prefix at λ = 0.3754538333421505

The original material design BVP accepted the complete short-window field at (S=0.36), λ = 0.3754538333421505, with the linear Dirichlet-to-Neumann port. The raw return has status zero. The original `material_design_secant_predictor.accepted_original` independently re-opened the result, checked every recorded mathematical source and input, and accepted the complete raw and audited field.

| Check on the returned field | Value | Original limit |
| --- | ---: | ---: |
| Maximum five-point collocation RMS, 1,716 intervals | 1.9916980070261443e-7 | 2e-7 |
| Physical boundary maximum | 5.193672271321817e-15 | 2e-9 |
| Maximum finite Fourier metric error | 4.231501576191741e-8 | 1e-6 |
| Actual radial and angular audit points | 3,582 × 2,320 | 2,320 angles at M48 |

The largest metric component was `G/a²−1` at radial sample 2,566, physical `s=0.8390377986486185`. Its largest Fourier coefficient was at signed frequency −144. The metric audit returned maxima 1.4563723461284308e-8 for `E−1` and 1.4496316546759366e-8 for `F/a`. The sampled Darboux Fourier error was 0.00019913404754724642, and the minimum sampled Frenet margin was 0.0030734648309329593.

The complete 145-component nodal field, 48 parameters, and 1,717 nodes were carried forward from the literal λ = 0.256 field. The new physical support coefficients and new model were those of the tall-window initializer. The initial 249,013-dimensional Jacobian contained 78,606,304 nonzeros after exact zero elimination. Its data SHA-256 was `996183bf10d88e613ac7f536b9a88258335f567b33617f13d530d1264d269afe`. The native 1,715-pair factorization and endpoint LU returned. The LU packed array had SHA-256 `b4ef75b50e9cdc34f12ca658ab504304eae1f98a6dda74b0690aa2bd797a7933`. The native Newton solver accepted two full steps with this factor, with zero merit and zero domain rejections. Their full nodal checkpoint SHA-256 values were `29e6cdeb9e26a2404d0d8e30e54e7f16028717816b5829cd5dca94ac75306a9d` and `92dee1edaa96a59cbafecd6d336166e6f1fedabdf7a3c579c0937d8aff12fe5d`. The final physical δ is 0.06810713680013404. The direct owner returned code zero in 792.842707652002 seconds with maximum resident size 1,197,436 KiB.

The accepted result directory relative to the ordinary execution root is `f9f458c8-M48-short36-real-field-stage-run/original-prefix`. It supplies the initial field for same-window continuation.

| File | SHA-256 |
| --- | --- |
| `run.json` | `a3e2d2576546df393fd0c0f4ded32790cc2e8bef00d94c21134c0d56ae0d1b5a` |
| `inner-00.npz` | `138139cd2c0281a59fa55b6220c9c41f7f032cd9de934dabfeb33a50a5646246` |
| `physical.npz` | `1c49d6ecd4e13588b83f8b1f5804a4baf1a633e4d69bc9c73fd28f2afcf211ce` |

The terminal circle at λ = 1, the nonlinear tail and the closed fixed-metric family remain open.
