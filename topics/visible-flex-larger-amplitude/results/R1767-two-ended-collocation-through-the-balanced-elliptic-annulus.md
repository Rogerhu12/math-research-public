# Two-ended collocation through the balanced elliptic annulus

**Status: numerical.** On the larger distortion of [R1759](R1759-an-affine-balanced-thick-pair-and-its-exact-moving-equatorial-belt.md), all four trials reached the requested outer material cut $y=2$. Their reconstructed positions failed the whole-metric tolerance, with final maximum errors between $.3891$ and $1.337$. The archives include the actual numerical outer positions and frames.

Use the phase $.785921669176776$, the common metric and the Cartesian convention of [R1763](R1763-developing-the-balanced-nonplanar-waist-toward-the-outer-collar.md). Across the 401 sampled reference latitudes from zero to $2.4$, neither exact endpoint crossed the $.009$ angular normal-curvature guard. The chosen outer cut therefore stayed at $2.0$ in all trials. The inner curve is the true nonplanar projected waist at the specified $\beta$. All its positions and both tangent vectors are prescribed there, including its zero mixed second form.

On the full cylinder use $m=\mathrm{II}_{yq}$ and $b=\mathrm{II}_{qq}<0$, with $\mathrm{II}_{yy}=(K\det g+m^2)/b$ throughout. Logarithmic $-b$ and scaled $m$ have free angular and meridional corrections outside the waist. Their baselines blend the two true endpoint tensors, with a localized correction of the initial traces to match the actual waist. Chebyshev differentiation in $y$ and periodic spectral differentiation in $q$ produce both Codazzi equations on all collocation nodes. A damped sparse Gauss–Newton solve uses their analytic Jacobian. Two words leave the outer trace free and two add the indicated weak quadratic cost on the outer corrections. The search does not impose an outer cap position. The three grids are $13\times28$, $21\times44$ and $29\times56$, with $15,20,24$ nonlinear iterations. The last Cartesian checks use 112 angles and 348 meridian integration steps, independent of the Codazzi collocation.

| Word | $\beta$ | Outer weight | Final largest weighted Codazzi residual | Actual $(yy,yq,qq)$ maxima on the complete interval | Outer area ratio |
|---|---:|---:|---:|---|---:|
| middle_free | 0 | 0 | .68196 | $1.49\,10^{-8}$,.67628,1.33629 | .8160 |
| middle_soft | 0 | .065 | .68440 | $7.74\,10^{-9}$,.66653,1.29054 | .8130 |
| quarter_free | .5 | 0 | .74099 | $5.74\,10^{-8}$,.58915,.43631 | .7583 |
| outer_phase | .75 | .025 | .42606 | $3.80\,10^{-8}$,.32045,.38919 | .7137 |

The frame transport along $y$ nearly preserves its $yy$ entry. It leaves sizeable discrepancies between the transported angular tangent and the independent angular derivative of the actual position, consistent with the nonzero Codazzi residual. These boundary values can be reproduced and compared with a polar computation, but neither the free nor softly anchored outer edge is a demonstrated common-metric interface.

Reproduce [balanced_elliptic_transfer.py](../scripts/r1767/balanced_elliptic_transfer.py) with the R1763 and R1739 producers on the Python path. Run 48709464436. The NPZ arrays edge_0 through edge_2 store a full period of $q,P,P_y,V,N,\mathrm{II}_{yy},\mathrm{II}_{yq},\mathrm{II}_{qq}$ at $y=2$ for each refinement. Here $V$ is the transported angular tangent. The JSON contains independent actual-position checks, all termination histories and all stage settings.

| ELLIPTIC_TRANSFER | Job | elliptic_transfer.json SHA-256 | elliptic_transfer.npz SHA-256 |
|---|---:|---|---|
| middle_free | 149728806219 | b50390c9178779a746f2b0fd4c0ec25adfd5348715f7928ccf283f90085fd32c | 9ca7fbc9599f87d3ed9068718529fba70e8b2240746988a8f9cd5c61168ca690 |
| middle_soft | 149728806283 | fdeb58d2c43480169c0b701a64ed29a04758e43a976504851e6d2669ffac17fd | 4745afbcb05bc7cdedef46c83b0aaa75365b512b237deec034322cf3bdb4cf06 |
| quarter_free | 149728805888 | 4fa8603a9c40677f73b6fca118afe4db6bd20b8e22854c8453df89b377d20676 | 7ed17fcc2bdb610dd20343c59710414b851b81bb460b409395011e3fea537c22 |
| outer_phase | 149728806232 | b5f7fec19d5a227fd6bfa9093acff1700a05c2c57146e842a0fde5cccee7064c | dcb814d6afbab3ea06a29732474f8970bd7fd3bd2cd211011b266976a3f2dbb6 |
