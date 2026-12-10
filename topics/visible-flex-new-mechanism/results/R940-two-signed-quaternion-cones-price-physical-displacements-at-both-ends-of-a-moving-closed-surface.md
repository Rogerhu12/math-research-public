# Two signed quaternion cones for simultaneous physical changes of both marked endpoints

Choose weighted material marks with nonnegative weights of sum one. Subtract the weighted mean of each point configuration and of each displacement. Denote the original initial and terminal configurations by $X_i,Y_i$ and their physical increments by $U_i,V_i$. For the component of $O(3)$ with determinant $s=\pm1$, set $S_s=\operatorname{diag}(1,1,s)$. For $q=(q_0,v)\in\mathbb R^4$ write
$$
R(q)=(q_0^2-|v|^2)I+2vv^T+2q_0[v]_\times .
$$
On the unit sphere these are all proper rotations. The two sheets $R(q)S_s$ cover $O(3)$. Lists of marks and weights may differ between the sheets as long as each list compares the same material labels at the two times.

The exact weighted centered squared distance for a unit quaternion is $\sum_i w_i|Y_i+V_i-R(q)S_s(X_i+U_i)|^2$. For every unit $q$ it is at least
$$
  \sum_i w_i\left[
  |X_i|^2+|Y_i|^2+2X_i\cdot U_i+2Y_i\cdot V_i
  -2 Y_i\cdot R(q)S_s X_i-2 V_i\cdot R(q)S_s X_i-2Y_i\cdot R(q)S_s U_i\right].
$$
The omitted expression is $\sum_iw_i|V_i-R(q)S_sU_i|^2\ge0$ for this *same* $q$. Multiply the terms without $R$ by $|q|^2$ to obtain a homogeneous quadratic $q^T K_s(U,V)q$. The real symmetric $4\times4$ matrix $K_s$ is affine in any coefficients entering the actual displacements linearly. The single matrix inequality $K_s(U,V)\succeq d^2 I_4$ suffices for the whole sign component. It is valid at singular cross covariances and at repeated extremal rotations. Compute its entries by evaluation on $e_i$ and $e_i+e_j$. For final certification one can instead form $K_s$ from the changed positions with the displacements set to zero; its lowest eigenvalue is exactly the squared least marked error. Interval enclosures of the positions and a positive-definite test for $K_s-d^2 I$ give a strict lower bound without choosing an extremal rotation.

For the [odd supports on the verified torus](R940-anisotropic-affine-world-changes-and-odd-normal-supports-preserve-a-global-separation-of-all-opposite-normal-sheets.md), the two marked displacement arrays are linear in actual spherical supports at the two endpoints. The same coefficients give the two complete physical metrics. If $T_t$ is the tangent matrix and $Z_t$ its support increment, write $G'_t=(T_t+Z_t)(T_t+Z_t)^T$ and $L_t=T_tT_t^T+T_t Z_t^T+Z_tT_t^T$. For fixed $0\le\epsilon<1$ the two sufficient constraints
$$
 G'_t\preceq(1+\epsilon)L_0,\qquad (1-\epsilon)G'_0\preceq L_t
$$
are convex Schur complements in the single global initial support and all later supports. Since $L_t\preceq G'_t$, both relative bounds hold for the *same realized metric* $G'_0$. This permits simultaneous changes to the physical initial geometry and to both signed macro margins. Elliptic radius constraints, the nonlocal radius and the first diameter are still priced on the resulting actual body.

## Joint initial and later physical support test

Run 48517547142, job 149051447161, restored the verified 332-slab parent that run 48508192714 retained. The directed endpoint reconstruction and direct quaternion checks ran on both sheets. The six working defect thresholds were .829803065, .884803065, .912303065, .926053065, .932928065 and .936365565. The first stopped after one exchange. The other five used all 18 exchanges. The closest final constraint excess was $1.77723821\times10^{-6}$ at the fifth threshold, against an internal feasibility tolerance $2\times10^{-7}$. The feasibility solver saved its original zero coefficient bank. The independent original lower and upper defects were .477280078 and .951139375, with marked-period log span .138001132. The run supplies no infeasibility certificate at the five exchange limits. The existing continuous geometry belongs to the retained parent.

Source and configuration are pinned by `fe687cd48e77263a888f522129b76420be4fb4af`. Artifact 16392650855 has 2,575 bytes and ZIP SHA-256 `2b14c729f3b7fc30e86a78557e50dea22d4c6bf7779603d9d846a587560f4e2b`.
