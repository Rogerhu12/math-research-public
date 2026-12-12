# R2263. Whole-domain whitened Gram bounds for the complete fourth-level position simplex

**Computer-assisted theorem.** Let $P$ be the R2151 fine sphere and $V_1,V_2,V_3$ the repaired R2167 physical directions. For every time and material label and all material-constant convex weights $w_0,\ldots,w_3$, the induced metric of $P_t+\sum_{i=1}^3 w_i V_i$ differs from $g_0=P_0^*e$ in relative operator norm by at most 43.458869 ppb. The all-domain estimates by chart are:

| Physical time | Shoulder (ppb) | Disk (ppb) |
|---|---:|---:|
| $[0,.25]$ | 32.824941 | 6.090077 |
| $[.25,.75]$ | 43.458869 | 8.319947 |
| $[.75,1]$ | 37.458619 | 7.092765 |

**Position convexity.** In the R2259 dyadic trigonometric frame $W$ of each native subcell, write $A=DP_tW$, $A_0=DP_0W$, $B_i=DV_iW$, $B_0=0$. Denote $J=A^TA-A_0^TA_0$, $L_i=A^TB_i+B_i^TA$, and $Q_i=B_i^TB_i$. The tensor for the mixed positions lies in quadratic-form order between $\sum w_i(J+L_i)$ and $\sum w_i(J+L_i+Q_i)$, since the omitted quadratic is positive and its difference from the averaged quadratics is negative semidefinite. Thus it suffices to bound $J$ and both signed endpoints at all vertices in operator norm, and to divide by $1-k$, where $k$ bounds $\|W^T g_0W-I\|$. The largest certified $k$ is $<.083544$. This covers the actual R2167 selection without assuming its weights are polynomial.

**Native enclosures.** Use R2171's exact dyadic fourth bases, exact endpoint repairs and cardinal denominators in 320-bit Arb. Fit $W$ as in R2259; the unweighted longitude degree $142$ grows by at most 32. With 224 angular intervals per quadrant and 128 radial cosine intervals the two norming factors multiply to $\sec(174\pi/896)\sec(74\pi/256)<2.04$. R2171 bounds each unwhitened entry by $10^{52}$ on the radius ellipse of parameter 10. The factor from conjugation is below $2\cdot32^2$. Truncation through degree 74 then costs less than $10^{-13}$ after norming. For time with 1100 cosine intervals per slab the positive denominator flattening and polynomial degree 578 give $1.022\sec(578\pi/2200)<1.52$. Only the numerator pays the time factor. Both the numerator and initial test use the regularized disk radial weight and undo it at cost at most $(9/8)^2$, as in R2259.

For the frame coefficient mass $b<32$, the sampled whitened tangent errors are bounded by $e_A=1.72\cdot10^{-11}b+2\cdot10^{-13}(1+b)$ and $e_B=1.23\cdot10^{-11}b+2\cdot10^{-13}(1+b)$. They use the $7\cdot10^{-12}$ and $5\cdot10^{-12}$ Cartesian allowances of R2150 and R2171, and R2259's short frame products. The sampled initial discrepancy is below one. R2171 therefore bounds both $A$ and every $A+B_i$ in this frame below 1.5 at the grid, and the real fourth-column bounds of R2171 imply $\|B_i\|<.01\sqrt6\,b<.79$. Compare the two Gram products in $J+L_i+Q_i$, then subtract $Q_i$ for $J+L_i$. The first comparison costs at most $6.1e_A+3.1e_B$; subtracting a fourth quadratic costs at most $1.59e_B$. Since $e_A\ge e_B$, the combined allowance below dominates both. The code adds $8.3e_A+4.4e_B+5\cdot10^{-13}(1+b^2)$ before norming, including the three-term dot products, frame conjugation and symmetric spectral formula.

**Consequence for further physical updates.** The R2195 Fourier update has $\|DU_t\|\le55\cdot10^{-9}$ at all times. Its full relative Gram bound on the same fixed initial sphere is therefore $<153.459$ ppb. For the R2279 architecture the new initial and positive-time ambient derivative caps are $120$ and $210$ ppb. Applying these ratios on top of the Fourier estimate gives $<813.461$ ppb against the actual redesigned initial metric. The R2317 contact lower bound still applies to the unmodified twelve-direction simplex.

[Immutable calculation](https://github.com/Rogerhu12/math-research-public/blob/80a9f92dbe6b7909e0a75e112a75ee722d2c25f8/.github/workflows/larger-6b811939-whitened-whole-fourth-simplex.yml) · [Run 48909234537](https://github.com/Rogerhu12/math-research-public/actions/runs/48909234537) · [R2171 vertex identity, exact tables and ellipse bounds](R2171-a-common-one-ppm-bound-for-all-convex-fourth-level-motions-on-the-fixed-sphere.md). SHA-256 of the uncompressed convex JSONs in section order:

```
3ed7a7e8deecb850bee7104f7b62fbfb30f2779258852e0435eca10ddc576453
ef1502d9fedebdae6df335d4150074b1577a72d7de609122d3a2c25d3c817833
390202d84384b5fb67dff606d3c5f7fb9d549c62dbfa2c24ff6ce5b857d40613
ffe603a4e976f39665f58155ec04535349b74c4d90444c75f12b913cd5940126
ec22febcc52cd4667c4711f09c7bc0431e06448ae5f396c62abfc2ee1c111e47
04d3de76e7741d18770a1a73bb631c0ff9c59219b417d40a083159d819cba719
c30acce349f4cf12200653df082b50a394c00a0bb30a2a588a2e13e6d0f960f7
3fc3518532b0141c401570267460346681386cea2abccb8db05f655fd627b458
c413fa22c41d6097958aad6d1af6b138a333e7fb089383cddcf141aecfa11de7
3fcb5c1212b5cc8047dbec4fc79c32c544fcc5640b758b41fbaa90b31bd731c5
4bc577f28c2b052214080215293594498e20c82f9c1866657c8370f626a6e9c6
7c4ca9c9d4d657491a6a5205bb7a6d52c465cc7c7a6fb343e8bd35635f59b1a2
```
