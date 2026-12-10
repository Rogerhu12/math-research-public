# What the resolved cap pressure changes

**R634, numerical evidence for the resolved entries and failed interval improvement.** See the [old rank-six witness](../results/R634-minimum-real-rank-of-the-fifteen-direction-box.md). Reproduce from the [two modes of this workflow](../../../.github/workflows/exact-nearby-e68-r634-resolved-pressure-heads.yml), using [whole](r508_physical_material_integral/r634_resolved_cap_pressure_heads.py), then [local](r508_physical_material_integral/r634_local_pressure_head_radii.py) on the same 16 inputs. The old seven-square block is kept by construction; the 176 additional intervals are intersected with the new output.

For each end and each of the sixteen unit physical cosine heights, including the mean, let $T_j$ be its original P4 trial with the true natural outer disk and let $U_j$ be its true positive solution. The zero-height error is $v_j=T_j-U_j$. Green orthogonality gives the exact boundary pressure entry $D_{kj}=B_A(T_k,T_j)-B_A(v_k,v_j)$. The product of the two certified energy errors bounds the last term. The computed bilinear trial form pays the signed-material moments, their rounding, the true coefficient differences, the complete disk and the moving-root allowance. Subtracting the literal pressure from the same trial yields an enclosure of each of the first sixteen coordinates of the pressure defect. Its signed center mismatch is below $3.90\times10^{-11}$ in the south and $1.03\times10^{-11}$ in the north.

The elementwise coefficient comparison uses the actual R607 parameter enclosure. On each P4 element it takes the smaller valid coefficient bound from the original whole-wing comparison and the maximum of all overlapping actual material cells. The latter uses the true pointwise Gauss bound. All other entries of the form-error budget remain as in the original trial comparison. The resulting maximum absolute coordinate defect over output orders 0 through 15 is as follows.

| End and input order | Whole-wing coefficient bound | Elementwise coefficient bound |
| --- | ---: | ---: |
| South 8 | .036617 | .01400704 |
| South 10 | .040461 | .01376222 |
| North 11 | .024953 | .00450687 |
| North 12 | .026441 | .00449134 |

For each low output block $I_b$, the componentwise bounds give a block radius $a_b$. The complete original pressure ellipsoid with axes $o_b$ also holds. For $0<\theta\le1$ and nonnegative $q_b$ with sum at most one, the joint defect therefore lies in the ellipsoid with inverse squared axes $\theta/o_b^2+(1-\theta)q_b/a_b^2$. The second summand is zero outside the measured head. The calculation applies these joint estimates to both pressure–volume actions and the pressure–pressure action in the original signed crossing. It retains the old feasible estimates in every entry. All 225 resulting intervals agree entry by entry with the preceding fifteen-direction calculation. In particular the same rational rank-six witness belongs to the new box. The south and north pressure-head improvements above concern individual true boundary observations.

The complete local output is `resolved-cap-pressure-heads.json` in `resolved-cap-pressure-heads-48590206687`, artifact 16426845176, ZIP SHA-256 `f2f7abf4cd013ba09f5eb24968511af7469c38450030e2a3c78df1bfd6204540`. The same workflow's `whole` mode reproduces the preceding sixteen-head calculation, run 48586280122, artifact 16423229691, ZIP SHA-256 `22472c1571d4933bc7755bc9624201228a236f6e6f09c5ecca423d856b03b727`.
