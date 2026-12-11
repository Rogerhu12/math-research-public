# R2205. Three curvature-guarded local spline updates on the fixed redesigned sphere

At the three R2142 time-slab peak locations and the terminal phase, reduce the true two-sided material metric strain on the same independent spatial grid at each of three successive spatial resolutions. The worst of the four fine-grid readings is $1.7778553\times10^{-9}$. The largest independent absolute principal curvature of the twelve resulting snapshots is below 3.009740.

## Physical input

Use section 0 of R2138 as the initial surface, with its actual 17-node jointly fitted positions. Add the finest 97-node, five-update time family of R2142. Form the target metric from that same corrected initial surface before constructing the derivative matrices at any later phase. No initial coefficients or waist motion are optimized. The local Cartesian shoulder, disk and quadrant splines on the three levels have shapes $(28,18,14)$, $(42,28,21)$ and $(60,40,29)$. They satisfy the same linear polar and seam jet conditions in the position space used by R2161. The extra row setting the correction of the positive waist mark to zero is imposed in each solve.

## Two-sided spectral fit and curvature constraint

At a material sample let $F$ be the two tangent rows after whitening by the new target, and let $D(z)$ be the linear map from spatial spline coefficients to the whitened tangent change. The current strain is $R=FF^T-I$. For the linearized update, constrain both eigenvalues of $R+F D(z)^T+D(z)F^T$ to lie in $[-\tau,\tau]$ at every training point. The projection of a symmetric matrix onto this constraint in Frobenius norm clips each of its two eigenvalues. Alternate a regularized constrained normal-equation solve with these pointwise projections and the dual-variable update. The three target fractions of the current maximum are $.65,.32,.15$, with 36 iterations per target. The normal matrix has diagonal regularization; projection by its inverse enforces the marked row. The finite iterations supply candidate directions without claiming an optimal solution of the discrete minimax problem.

At the selected iterations test five damping fractions against the actual quadratic Gram error, with the unchanged position available. Repeat with regularizers $3\times10^{-10}$ and $10^{-11}$. After each proposed update, check the actual principal curvatures of the new position at the training grid for all six trial amplitudes, including zero. Accept only a candidate with both absolute principal curvatures at most 3.015, and use the smallest measured training strain among the eligible amplitudes. In the disk both the metric and shape tests use physical polar derivatives with their Cartesian pole limits. The independent grid has 151 shifted shoulder radii, 101 shifted disk radii and 103 shifted angular points, with endpoints also included. Its samples do not select the update or damping.

## Common-grid results

All strain columns below are in **parts per billion** relative to the one fixed R2138 initial form. The curvature column belongs to the fine corrected snapshot at the same time.

| Physical time | R2142 before the local step | Coarse | Middle | Fine | Fine max. absolute curvature |
|---:|---:|---:|---:|---:|---:|
| .015225383132953851 | 2.602071 | 2.450430 | 2.126454 | 1.777855 | 3.000262 |
| .2730435313490123 | 1.446571 | 1.203008 | 1.015232 | .825757 | 2.889201 |
| .7566990905482439 | 1.115787 | .763089 | .584553 | .523657 | 2.892334 |
| 1 | 1.061744 | 1.055560 | .779472 | .715679 | 3.009740 |

The three levels reduce each independent reading. The full four-phase variation remains more than two orders above $10^{-11}$. The stored local updates are four physical snapshots at each level. Their intermediate times, full continuous-space error and full normal tube still require separate verification. The numerical evaluation uses the R2142 basis implementation and its floating seam ties; applying the exact Hermite interpretation and its rounding enclosure is an additional step for a continuous certificate. The pointwise curvature constraint protects local bending on the training grid only.

## Reproduction

Restore [the two scripts](../notes/r2205-181.json), the R2161 local spatial basis, R2118 original state, section 0 of R2138 and the fine R2142 time polynomial. The fresh input SHA-256 for that last file is `49345ebbbfde43787fb829a5b826d60bd598e0c3d6b17297b9d8c816c88a93a4`. [Run 48869710470](https://github.com/Rogerhu12/math-research-public/actions/runs/48869710470) verified all three levels. Each output archive contains its coefficients, full trial history, independent strain, and curvature readings.

| Level | Job | Artifact | ZIP SHA-256 |
|---:|---:|---:|---|
| 0 | 150282567515 | 16567096800 | `8f645039ce82c7d79325eef008550f30ac7adc303b0d5db52fafb222546e37a5` |
| 1 | 150282566911 | 16567171712 | `8be71820d0bb3062a74b86c4731195139ca9e89c5a5aef6a62c800e72f9aad28` |
| 2 | 150282567609 | 16567181385 | `ce6e2837a8d5e6313018274c35ca866783abc09faf55021a66499d11cec967b1` |
