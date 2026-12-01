# A second strict whole-metric improvement on the same closed waist

Retain the original R395 metric, the 9ac3 equatorial patch, the d15d native complement, the f000 material coordinates, and the two physical fields listed in [the direct-parent certificate](2026-12-01-3f95-ee6d-fixed-metric-complete-strict-decrease.md). Add a third angular Cartesian field with 30 radial spans, angular order 11, and 945 coefficients. Its coefficient SHA-256 is `5bef209f288e9576f61d9226f3be48bc7c73f2607977a532b61fa1a6c3e2d61d`. The new field satisfies
\[
  \epsilon(5\mathrm{bef})<0.096909339849
       <0.0972224924676<\epsilon(\mathrm{ee6d}).
\]
Together with the direct-parent certificate, this gives two successive strict continuous decreases on a common material metric.

Each physical search tries three material curvature directions in a full Gram normal equation. For fixed coefficients \(a,b\), let \(T=aV+bU\) have initial length one, \(H=a^2P_{qq}+2abP_{qu}+b^2P_{uu}\), \(n=(V\times U)/|V\times U|\), and \(k=n\cdot H\). Its trial curvature is \((n\cdot H)/|T|^2\). The first variation includes the full unit-normal variation, all three second-jet variations, and \(-2k T\cdot\delta T\). Two principal directions and the direction halfway between them define a nonnegative quadratic cost on genuine Cartesian position changes. The centered physical derivative error on nine rays from three native charts was below \(9.84\times10^{-12}\). Actual acceptance compares complete positions, curvatures, diameter estimates, and the two principal curvatures of the outer flat belt on each search mesh.

The first four selected moves used 39 by 67 observations with angle offset 0.613. The cumulative additional controls at that stage hash to `ab01f8c1f7e1046a97d05f80bbef5d2c3c326d84d734eae13d4b9a25e2019ea9`. The next four selected moves used 55 by 92 with offset 0.197. All eight selections came from signed Rayleigh directions. The curvature-aware normal directions were also evaluated. The cumulative third array is added once to the original two arrays.

| Independent grid and angle offset | Parent Gram peak | New Gram peak | Largest absolute principal curvature | Twice largest observed radius |
|---|---:|---:|---:|---:|
| 98 by 154, 0.127 | 0.09712203054 | 0.09478746358 | 2.60746477392 | 3.82835063683 |
| 127 by 191, 0.743 | 0.09725543299 | 0.09480018191 | 2.60735719102 | 3.82857607921 |

For the continuous upper bound use the fourth-difference enclosure in the direct-parent certificate with 1,024 angular nodes, the original 2,048-panel Volterra reference and bare gate 0.09655. The stationary marker allowance is at most 0.000359339848213475. The 689 paid closed radial leaves exhaust the entire complement width \(13273736040497248972947137341947904/2^{112}\). Reflection, rotation, the four marked patches, and the original R443 bound on the retained band include all material points and phases.

| Level | Tested | Paid | Outstanding |
|---:|---:|---:|---:|
| 0 | 176 | 79 | 97 |
| 1 | 194 | 18 | 176 |
| 2 | 352 | 181 | 171 |
| 3 | 342 | 274 | 68 |
| 4 | 136 | 135 | 1 |
| 5 | 2 | 2 | 0 |

The direct-parent witness is at native chart 5, binary64 radius 0.13143982002249718, source angle \(3752(2\pi)/16384\), and phase zero. Its Rayleigh vector is \((1,0.48828125)\). The material meridional coordinate is between 1.7699602942151398 and 1.7699613325350783. The flat seam has coordinate below 1.630752. The new bound is for the metric on the entire surface. The sampled curvature values above are observations for this position; the normal-tube certificate for each position is a separate calculation.

From the actual input described in the parent note, the short commands are

```sh
node scripts/3f95_short_waist_d2_curvature_priced_positions.cjs INPUT bending INPUT/new-bending-position.json
node scripts/3f95_short_waist_d2_bending_position_gram.cjs INPUT 5bef-complete.json
```

The second command checks native and retained bytes, seam, full material map, sizes, and all three coefficient digests before covering a cell. The reference V8 aggregate receipt has SHA-256 `81cd6457efae22e26cfa28941b71382c1793be8feebea739335edf4f845be143`.
