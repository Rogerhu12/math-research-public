# R2447. Spacetime Whitney extension of actual isometric tangent jets on the fixed R2151 movie

At time $t$ and position $P_t(p)$, write $J$ for the $2\times3$ tangent matrix whitened using the original initial metric. Prescribe zero position change and the spatial Jacobian
$$
 A=J^\top(JJ^\top)^{-1}\big[(JJ^\top)^{-1/2}-I\big]J .
$$
The matrix is symmetric, and $J(I+A)=(JJ^\top)^{-1/2}J$, so the finite corrected Gram at each site is exactly the target. Its action on the normal vanishes. Use spacetime coordinates $s=(\lambda t,P_t)$, zero time derivative, all spatial reflection orbits and signed time reflection (odd field). Take the minimum-Lipschitz scalar extension in each of the three coordinates, symmetrized with the negative-data extension as in R2443. This gives a single $C^{1,1}$ ambient field, exactly zero on the entire initial slice. Spatial $C^2$ smooth approximants can preserve this symmetry. The table evaluates the original extension.

The 6 successful experiments use nested farthest-separated sets in the original material octant and the actual physical positions at each selected time. The last two columns are real finite Gram extrema on held sites, in ppb. The gap bounds the power-center optimization error in floating arithmetic and excludes uncertainty of the native floating surface evaluation.

| Material seeds | $\lambda$ | Reflected spacetime sites | Root sum of squares $H$ of 3 Hessian bounds, $10^{-9}$ | Nominal maximum | Maximum of the pointwise gap upper bounds |
|---:|---:|---:|---:|---:|---:|
|10|.5|966|338.07949|2.7008581|32.957884|
|10|1.5|966|56.37519|2.5953080|2.595342|
|23|.5|4030|344.21339|3.0187673|3.018803|
|23|1.5|4030|56.83148|2.6813382|2.681355|
|46|.5|12218|577.18681|4.6469157|7.701852|
|46|1.5|12218|85.67718|2.7150385|2.715052|

For 23 seeds and $\lambda=1.5$, the raw early peak 2.61086254 became 2.68133816, with numerical optimization interval [2.68132132,2.68135500]. The coarse 10-seed $\lambda=1.5$ extension gives a small decrease on its own held set. The finer sets give no improving trend. Selected held clocks number 28, 36 and 41, respectively. The held materials vary by level because the farthest-site pool excludes most training sites. The three fixed shoulder/disk probes are always included.

**Costs and coverage.** With zero nodal values and spacetime gradient $g_i$, put $a_{ij}=(g_i+g_j)\cdot(s_j-s_i)/|s_j-s_i|^2,\ b_{ij}=|g_i-g_j|/|s_j-s_i|$. The coordinate budget is $\max_{ij}(|a_{ij}|+\sqrt{a_{ij}^2+b_{ij}^2})$. Nearest neighbors give a lower estimate; all pairs that can exceed it lie inside the explicit ball of radius $(1+\sqrt2)(|g_i|+\max_j|g_j|)/L$ and are then checked. The code inflates the maximum. The square sum of the three resulting coordinate values defines $H$. The power-center gradient is checked by primal and dual values, using the omitted-site quadratic bound to include every potential active site. At a held site the reported price includes the quadratic term from the actual gradient of the extension.

For $H=56.83148$ in the table units, allocating .005 in those units to gradient drift gives radius $.005/H<.0000880$ in the scaled spacetime coordinates. The largest measured nearest-site distance at that level and scale exceeds .3666. This is the radius supplied by this first-order uniform budget before accounting for variation of the native tangent or a factor from the Gram. It is not a geometric impossibility bound. The experiment motivates varying nodal positions and free gradient components and using higher-order spatial compatibility, rather than increasing zero-valued point data at this density.

The [immutable workflow](https://github.com/Rogerhu12/math-research-public/blob/0fea36fa37493546ca6ed950998ed2bf30df63ab/.github/workflows/larger-6b811939-optimal-spacetime-whitney-extension-of-real-physical-isometry-jets.yml) reconstructs the input movie, all labels, times and solvers. [Public run 48937833529](https://github.com/Rogerhu12/math-research-public/actions/runs/48937833529) archives `whitney-i.json` and `whitney-i.npz`; their SHA-256 values follow.

| i | JSON | NPZ |
|---:|---|---|
|0|`8a95bcba9be96e52c57297574aa8a7d216fe45ef0879a6e265e74a64cb15e32f`|`7b5c5d407b2dbded0ca91cd1f375950c7b1de46e8476c10810dc3dfb14385832`|
|1|`f4f58902ca7da7dd5ce0d8406838d8dfc858d1216b6f4fd5a6ee2fd2ce03980a`|`b28861ccdb4f589947f25f0878dbd9c493abcf08b3d5e707db0db5979bd13071`|
|2|`f04bc7e8888a7ad8dfd409bb8a3f454bbfede1870216afe187f9de36f1228e73`|`08c01d9514e15631d62ecdf4234df13f3c0370b87c3d8a507971c8b2efba6ae9`|
|3|`ffd6d68e65ca7fa04f0e9f727a81da3c9a4902acac4b05c3bab0663776983df9`|`b0183acdbfc148b5d556d35c54072389c3b22c72d816e22b0d8544bbd0a8efca`|
|4|`ff2af3b1c9283550be17d59b4aa1dc8f801dba8cc487c0561a314668c51502c9`|`4b0b78e4de5aaa8be7edeb96df6d73921998dfc2f934a368021428fada4d187f`|
|5|`d2971a15962ef25e4d2db33a19266d6995701b113a546091555b8b713af7a202`|`fb187d639e738210a6a399af7dbb3ba93df4a995e5b62662c91858e6654e3fa5`|
