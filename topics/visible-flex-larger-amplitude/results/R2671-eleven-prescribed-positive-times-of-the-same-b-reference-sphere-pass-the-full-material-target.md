# R2671. Eleven prescribed positive times of the same B reference sphere pass the full-material $10^{-11}$ test

For the original B initial embedding, write $g_B=dF_0^{T}dF_0$ and $e(Y)=\sup_{p,v\ne0}|g_Y(v,v)/g_B(v,v)-1|$. R2718 certifies the ten passing members of R2634 and gives strict counterwitnesses for its remaining three. Use the five real spline directions in R2663, candidate 3, on those three members. The complete spherical bounds now are

| Original time | $e(Y)$, in ppb | Shoulder intervals | Polar intervals |
|---:|---:|---:|---:|
| .916 | $<1/100$ | 1,234 | 802 |
| .972 | $<1/52$ | 1,234 | 802 |
| 1 | $<1/62$ | 1,234 | 802 |

Thus eleven of the thirteen specified times have strict target certificates for one initial metric. The two larger ceilings and the intervals between the thirteen times remain separate obligations. R2718 gives lower bounds $.01142834,.02295347,.01895715$ ppb for the respective R2634 maxima. All three true maxima thus strictly decrease. Keeping the other ten R2634 members unchanged, the maximum on the thirteen whole spheres drops from above $.02295347$ to below $1/52$ ppb. The alternative common initial surface of R2698 plays no role in these comparisons. The positive Gram tests imply immersion. A tube estimate for each additional displacement is a separate question.

**Actual positions.** At each of the three times add the R2663 physical coefficient vector `vectors.T @ ctrl[3,:5]` in the 54-pair Cartesian space to its R2634 position. The time-zero correction is zero. The native pole, rim and reflected waist conditions identify position jets through order two. The three added vector SHA-256 values, in table order, are `84cdb20703e0ed4a081a2904a1cbe4d18997e7d7e5318df4db2e2259a3a38781`, `bcdb2f3f3d2dc7366a5e95cde5fe9cf4bb7bb1d652c71ee48769bb168a7a09b5`, and `d29ef6abbe393b1e88360ca2d94ddd399a632eb818540832eb3f491246bb80f0`.

**Verification.** On the union of the native, analytic restoration and spline breakpoints, use the two symmetric matrices $g_B\pm M(g_Y-g_B)$, with $M=(100,52,62)10^9$. Strict positive definiteness of both gives $e<1/M$ by compactness. Reconstruct the true Fourier derivatives in local radial power coordinates, with the analytic polar limit on the first disk interval. Quantize their coefficients on a $2^{-84}$ grid, enforce the native tail budget and convolve the integer polynomials before forming the signed difference. For each matrix the node minimum eigenvalue is discounted by the componentwise bilinear interpolation remainder computed from its absolute radial and angular second-derivative sums and the shared $2\cdot10^{-5}$ arithmetic allowance of R2658. All six minimum margins are positive. Material reflections cover the entire closed sphere.

[Exact workflow and all frozen inputs](https://github.com/Rogerhu12/math-research-public/blob/b0cfb738b517651213f9d6a1a5459849a3e7d904/.github/workflows/larger-6b811939-certify-three-fixed-b-spheres-after-releasing-the-waist-mark.yml) · [public run 48969341848](https://github.com/Rogerhu12/math-research-public/actions/runs/48969341848). Each artifact `r2671-directed-b-release-i` contains the per-interval proof margins in `coupled-report.json`. Their SHA-256 values are

| Part | Smallest certified margin | Report SHA-256 |
|---:|---:|---|
| 0 | 2.112321443532074e-05 | `d2a775d79d09dc97f5687efdbae2e669f22b7d7d3b69d9b973569b7fcd3c24dc` |
| 1 | 0.0042608882936341136 | `70cb12e227eddb66dc8dcc395f529296f2b29e1fb0fbb904097c823cd1beaf72` |
| 2 | 1.7572689015788062e-06 | `c5876a3c11d58de87630cb9fdee22900605cb3a08049b2039d8c3ed3f6d49eea` |
| 3 | 0.0019106246950494057 | `1d1c8523ba8657fd784a670e4f5b63c6554b687662097a5ed00ec91a3f8fa90b` |
| 4 | 9.534552430822725e-05 | `dfc72b2d05aed1be3b112836f7ea97de42419fb10bf6472dae7c6472b2c87bd9` |
| 5 | 0.002256777612249377 | `db68c5cde4fb06be7061ca17e2a8f39e85a526959a1d2007cdcc99058627e97e` |
