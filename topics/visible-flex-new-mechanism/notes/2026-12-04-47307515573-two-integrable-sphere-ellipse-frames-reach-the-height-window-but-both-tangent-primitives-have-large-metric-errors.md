# Two integrable sphere ellipses reach the preferred height window and expose a short radial layer in the tangent primitive

The conserved-action ellipse maps on the finite registered metric `59903` gave two preferred pole heights in [1.14, 1.17] on independent 367-angle, five-Gauss-point radial quadrature. The heights were **1.155705235** and **1.152860017**. Both tangent primitives had large metric errors near $y=.029599316$. Neither frame supplies a near-isometric spatial annulus.

## Source and six new families

Run 47307515573 restored the complete periodic shear `90a51da85708da4ff83b785fcdaecd2fe88e5f5937f9049b8604ed04a2eb46c5` from run 47304800268. In each sector, an ellipse in the spherical equal-area coordinates $(\Theta,Z)$ underwent a single closed rotation at fixed normalized elliptical radius. Reflected sectors used opposite phase. The exact primitive for $Z\,d\Theta$ rotated the parallel tangent columns with the normal. Different height bands had disjoint supports, so their signed contributions to preferred height could be added. All six covers left both finite hard Gauss-height graphs inside identity neighborhoods.

The columns in the table give longitude semiaxis, central height, height semiaxis and the normalized squared radius of the flat core. A value of −1 in the fourth position selects the decreasing fourth-power profile over the entire ellipse. An independent orbit used 27 amplitudes between $-\pi$ and $\pi$. Every row included the original height 1.767496716 on the first grid.

| Cover | Ellipse parameters | Lowest sampled additive height | Distinct complete trials |
|---|---|---:|---:|
| 0 | (0.775, 0.3, 0.295, -1) | 1.288822 | 9 |
| 1 | (0.775, 0.371, 0.364, -1) | 1.189858 | 9 |
| 2 | (0.775, 0.371, 0.364, 0.14) | 0.842313 | 11 |
| 3 | (0.73, 0.325, 0.32, 0.25) | 0.997924 | 11 |
| 4 | (0.775, 0.13, 0.125, -1) and (0.775, 0.496, 0.235, -1) | 1.231261 | 9 |
| 5 | (0.76, 0.184, 0.178, 0.13) and (0.76, 0.556, 0.182, 0.13) | 0.931798 | 17 |

The 66 complete trials included roots bracketed between consecutive amplitudes. Eighteen finalists were read on another grid. Cover 2 supplied both retained definitions, at signed amplitudes 1.290770031 and −1.304738639. The map itself has a global upper bound of 1382.99 or 1397.96 on its spherical differential, respectively. Its product with the parent differential controls the new Gauss field. The position map and its principal curvatures are distinct quantities.

## Material quadratures and angular primitive

| Measurement | Positive amplitude | Negative amplitude |
|---|---:|---:|
| Height on selection quadrature | 1.155772738 | 1.153209488 |
| Height on independent quadrature | 1.155705235 | 1.152860017 |
| Horizontal centroid components on independent quadrature | (.0000721, .0005777) | (.0000631, −.0002312) |
| 193-angle peak world curl | 41311.10 | 18849.30 |
| 379-angle peak world curl | 47223.54 | 26260.86 |
| 379-angle peak $\lVert dN/P\rVert_{\mathrm{op}}$ | 86364.78 | 60555.70 |
| 193 / 379-angle maximum sampled period | .132242 / .052834 | .107223 / .028371 |
| 193 / 379-angle maximum relative Gram error of the primitive | 1134199.31 / 488150.52 | 176488.34 / 106330.61 |

For the periodic zero-mean angular primitive $I_u$, the differentiated spectral position has columns $X_u=U_u-\langle U_u\rangle$ and $X_y=U_y+I_u(\partial_yU_u-\partial_uU_y)$. The 379-angle reads gave $\max|I_u\operatorname{curl}U|/P=698.806$ and 326.352. The two peak Gram sites were $(.029599316,1.77787619)$ and $(.029599316,1.29710475)$. The 193-angle spacing changed the extrema appreciably and also located the large errors on the same radial row. These values measure the Fourier tangent primitive at the recorded material sites. A uniform bound and a clamped $C^2$ spatial position would require further work.

The two independent hard-rim comparisons retained the parent discrepancies. At the left the respective errors in $N,N_u,N_y$ were at most $.000023444,.014372,.002101$. On the right they were below $7.4\times10^{-10}$. Both finite definitions gave frame Gram error below $1.12\times10^{-15}$ and Gauss-area error below $3.9\times10^{-9}$ on both read grids. The 17 centered derivative comparisons had maximum absolute discrepancy below $4.92\times10^{-7}$. These sites do not establish an error bound at the narrow interior peak.

## Identity and cost

[Actions run 47307515573, job 144954182780](https://github.com/Rogerhu12/math-research-public/actions/runs/47307515573/job/144954182780) completed with zero parent implicit-map steps, zero parent LPs and zero parent spatial solves. Trigger `a49db07c92fe8fb7b9b67181145477341425dfda`, kernel blob `dc2b8eb34f3f7a9d00321d971642b144b82bab06`, entry `3a5f886abbdf53829e3df72c8ee7234194025a96`, config `17de02c6b3af44ae370f37092659cefac9553508`, workflow `72673a78742c86c8cbe3fd5fa2d291d413336434`. Config SHA-256 `113772f288f41c03fc340756139a63b6a0f9eb2e673e079b615c101834f23f67`. The outer timer was 14851166416 ns including the inner 14258350977 ns.

| Output | Bytes | SHA-256 |
|---|---:|---|
| Artifact 15826912384 | 37203774 | `721f46442e534d870e0dbf8c6a34f6f2f4e829f2fe2cd2d488615352213e8676` |
| summary.json | 45976 | `7471986862dc748a11c68026a7d988d7a1ff790289aee402627623635216479c` |
| complete-integrable-elliptic-gauss-frame-0.npz | 1046 | `7478e15e05f49eb4b2a2ac2afd0729f658662a3a4f9d1e6701e58745b8f9cc57` |
| held-field-integrable-sphere-ellipses-0.npz | 18620343 | `42ca317e560e0c224f8eec0e9fb9ab6a18e23227136954f6294e8e54589a759d` |
| complete-integrable-elliptic-gauss-frame-1.npz | 1046 | `52b7bb313eb6cc03c027e0c1d8f6990c6032413109a974cb4b7d990ef9c6afe9` |
| held-field-integrable-sphere-ellipses-1.npz | 18620340 | `cc214173112af87d92315ee53ce7e36cde4772f600cea3057ee7b2a2274dcfcf` |

Each definition loads through `EllipticFrame.load(original_fine_frame, periodic_shear, ellipse_definition)`. The full Cartesian tests in run 47305462651 used their originally registered two source fields.
