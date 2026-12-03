# A fixed positive J9 material meets the nodal Gauss determinant while the developed positions fail closure and metric accuracy

**状态：数值证据，实际兼容与闭合检查失败。** 节点 Gauss 小残差不替代完整 Codazzi 或实际位置的 Gram。

The returned sphere metric was kept fixed throughout this run. The determinant calibration drove the Gauss residual below $2.5\times10^{-13}$ on the final material nodes over the time-polynomial envelope. The two Codazzi equations remained large, with a reported final envelope of 75,403 and a central-region value of 35.86. Independently differentiated developed positions have relative Gram errors of order $10^{11}$ in the polar regions and order $10^3$ even in the center. These physical fields do not give a closed isometric family.

## Input material and calibration

The positive metric is the degree-three, J9 field in `positive-frozen-3.npz`, SHA256 `00bc93d1f89d653fc9d78c0078a7e88a9800ebc483bc08e6528bae87998527df`. Its Levi–Civita curvature archive is `24630e5fa6cc3206278919d55b93defc0538ad27e2b19ca7f08b93356c16e92e`. The positive-metric parent is run [46997806643](https://github.com/Rogerhu12/math-research-public/actions/runs/46997806643), job `143881875910`, artifact `15669048344`, 12,634,178 bytes, ZIP SHA256 `87a9e3a7a8e0a514c80da7907877a9624965e7ae1c7f5856b489a5efb9cff9b8`, summary SHA256 `506ff68259c2b61c43ee734c61d3bed43c988000485e6780f8b6824e6902cc77`. The affine reference and material chart came from run [46983700859](https://github.com/Rogerhu12/math-research-public/actions/runs/46983700859), job `143831506589`, artifact `15667172983`, 64,954,351 bytes, ZIP SHA256 `9619d5dbd06db3f58fe7d3d14f17559a3ddef6b27b1819ea324e1a11f3920c12`, summary SHA256 `f071170c135e41de9ed72aeaab9ad3d4e7b34ecb96b0ecee3a0fd1ba278f70ab`. The two input member SHA256 values are `11226bb040b86846cba4aee5216af45519790f078d9acd867756aa28a1271dc4` and `9b1e23329fff1fd6af1d10fa907df4c4c49a1342c77659d8dc0b43d7949ca435`. This run restored those four members without refitting their metrics.

On the $481\times88$ reference the uncorrected determinant discrepancy reached 6.97268. The minimum cofactor discriminant was −14.18059. The source therefore used its positive-cap shear calibration with angular radius 0.24, amplitude 0.3 and center axis approximately $(0,-0.666629,-0.745390)$. The minimum curvature on the selected sampled patch was 0.93238, and the held post-calibration determinant discrepancy was $7.99\times10^{-15}$. Positivity on that particular entire selected patch was not certified by this measurement. The subsequent six determinant-one shear factors preserved the calibrated determinant algebraically throughout time. The reported global-time envelopes use discrete spatial nodes.

## Corrections and independent physical readings

The two training levels used 24 and 36 weak tests, respectively, with four chord rows, coefficient limit 0.4, chord weight 4 and respective targets 0.12 and 0.30. The final level increased the weak tests to 51 and time samples to nine, and froze every one of the 96 controls. Chord 1 and initial scale chord 3 were selected at all levels.

| Level | Spatial stride, time samples, requested updates | Combined residual before and after | Whole nodal Codazzi envelope | Reported registered two-point lower value | Reported registered RMS |
|---|---|---|---:|---:|---:|
| 0 | (6,2), 3, 7 | 2.26406 → 0.224798 | 82,507.86 | 0.258876 | 0.496705 |
| 1 | (4,2), 5, 10 | 3.20684 → 0.598284 | 75,403.22 | 0.531076 | 0.554516 |
| 2 | (2,1), 9, 0 | 0.606300 → 0.606300 | 75,403.22 | 0.531076 | 0.554516 |

The initial calibrated field had whole nodal Codazzi envelope 2,134.06. At the frozen read the central, ring and tip Codazzi envelopes were 35.8634, 70,352.97 and 75,403.22. All 96 tested Jacobian singular values exceeded $10^{-8}$ relative to the largest. The largest was 68.7783 and the smallest returned was $4.85634\times10^{-5}$; the centered directional-Jacobian discrepancy was $5.49\times10^{-10}$. The nodal lower bound for the entire-time rational denominator was 0.99394. These numbers concern the tested finite system. The two Codazzi residuals enter the curvature of the adapted three-dimensional frame connection formed from this Levi–Civita connection and the selected second form.

| Time | Whole independently differentiated Gram maxima (three entries in source order) | Equatorial rotation, translation residuals | Two polar-ring spreads |
|---|---|---|---|
| 0 | 0.002273, 522,586, $3.33110\times10^{11}$ | 2.02045, 3.00026 | 1.88630, 2.36538 |
| 1/2 | 0.002273, 456,171, $2.84978\times10^{11}$ | 2.08218, 2.52536 | 1.67533, 2.28312 |
| 1 | 0.002270, 452,724, $2.95380\times10^{11}$ | 2.02242, 2.17990 | 1.63746, 2.29658 |

At time 1 the central relative Gram maxima were 0.002270, 45.535 and 3,239.88. The equator has nonidentity monodromy and the polar rings do not collapse to two physical points. The developed chord and RMS values in the first table apply to the path-dependent position samples. They cannot certify the motion of an embedded closed material sphere. The full-surface diameter, the distinct-image displacement and the all-time reach remain open.

A successor on this material can restore the frozen level-2 state. It must decrease the full spatial Codazzi residual of the same Levi–Civita connection, including polar and equatorial compatibility, and check actual developed $X_t$, its differentiated Gram and its closed position traces. Enlarging this same weak/chord residual reading without such a decrease would leave the observed failure in place.

## Reproduction and retained states

The public run is [47004863786, job 143907123128](https://github.com/Rogerhu12/math-research-public/actions/runs/47004863786/job/143907123128) at commit `76b5d15e955f3f4144262e268e0bb708bd06f9da`. The entry `scripts/r935_the_actual_calibrated_j9_metric_with_four_material_chord_rows.py` has git blob `18472fdb8326ade3753b958b5e9b8402f6be8ffc` and SHA256 `68f22c387d499f114228cebf96e7dc2630fe1ac4a590359ddab521e93a32ba9a`. The literal configuration `computations/run-calibrate-the-returned-positive-j9-material-before-the-Codazzi-and-chord-fit-20261203.json` is git blob `f542c3f11e8f48559568bcf00d76683021b93a66`.

| Saved state | Bytes | SHA256 |
|---|---:|---|
| `gauss-calibrated-shears-0.npz` | 6,727,216 | `b81303a1ec9ebe2a82d62c762d4ea588428dc70f75bea55e61cc6ec7d456745f` |
| `gauss-calibrated-shears-1.npz` | 6,730,185 | `da88d74a049b14416687bbdf70b6ee532aa3862f412b5e811fa9b7868348d246` |
| `gauss-calibrated-shears-2.npz` | 6,730,185 | `da88d74a049b14416687bbdf70b6ee532aa3862f412b5e811fa9b7868348d246` |

[Official artifact 15679891119](https://github.com/Rogerhu12/math-research-public/actions/runs/47004863786/artifacts/15679891119) has ZIP size 26,694,504 bytes and SHA256 `7a9ae41a711cdc9fdbf6ea62bde799980a4c1862d878c06c82d0def593cbd099`. The 22,564-byte summary has SHA256 `69db7111eaea1f49e31b4b9eb150b8b7e6380edf89c113f0ecf57698666d0034`. The new scientific entry used **29,832,302,176 ns**, including imports and output; the internal 28,851,903,901 ns are contained in that figure. Parent costs and restores are excluded.