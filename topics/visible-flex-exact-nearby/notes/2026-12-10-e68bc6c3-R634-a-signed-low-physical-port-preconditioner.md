# A signed 358-dimensional physical change of coordinates for the low turning data

Use the 357-dimensional reference port matrix $C_4^0$ of R611. It acts between the northern and southern meridional reads in orthonormal physical cosines, with two scalar slots on each side. Let $p$ be the original R618 positive-pulse P6 trial and $z$ its uncalibrated transposed phase trial. Their signed reference phase pivot is $s_0=-.006243694404824093$ as stored in the two-sided calculation. With the same half-cosine conversion as R611 construct
$$
 M=\operatorname{diag}(C_4^0,0)+u v^*/s_0,\qquad
 u=(-p_S,-p_{16\eta},-p_\kappa,1),\quad
 v=(-z_N,-z_{G_1},-z_{G_2},1).
$$
Here $C_4^0$ is the fixed stored matrix, including its original root-center choices. The new reads $p_S,z_N$ range over the actual turning brackets. The resulting entire family satisfies
$$
    \sigma_{\min}(M)>.0017129694023,\qquad
    \|M^{-1}\|<583.781590 .
$$
This supplies an invertible choice of finite coordinates for the low-block test. To use trial fields in (8) of [the actual meridional trace correction](2026-12-10-e68bc6c3-R634-the-actual-material-trace-correction-in-the-finite-weak-row.md), impose their actual launch values accordingly or price their trace discrepancies. The center $C_4^0$ uses the original reference coefficients and reference polar graphs.

For each complete turning cell (1216 south, 3159 north) enclose the two endpoint and five bubble shapes throughout its root bracket using the signed seven R611 shape intervals. Multiply by the original nodal and interior coefficients of both trial fields before taking an absolute bound. The coefficient at $j>0$ is multiplied by $1/\sqrt2$; the mean is unchanged. The two southern pulse parameters are $8.860492687696134\,10^{-6},5.634053794318613\,10^{-11}$, and the northern phase multipliers are $6.884134683812727\,10^{-5},-.014669611352384874$. The fitted field heights have angular two-norms less than $5.08112\,10^{-7}$ and $.704861$, respectively. Their two bracket radii are below $2.210\,10^{-16}$ and $2.6930\,10^{-9}$. If $u_0,v_0$ are the chosen column centers and $e_u,e_v$ their radii, then the matrix radius is at most
$$
 (e_u\|v_0\|+e_v\|u_0\|+e_ue_v)/|s_0|+10^{-10}<4.31403\,10^{-7}.
$$
The last allowance covers the three binary64 operations per entry. Indeed the dimension is 358, $\max |(C_4^0)_{ij}|\le128$, both vector norms are below 2 and $|s_0|>.006$.

For each of the two numeric centers $C$, round both singular-vector matrices and the singular values to the lattice $2^{-50}\mathbb Z$, denoting the rounded factors by $U,V^*,D$. Integer matrix multiplication bounds $\|U^*U-I\|$, $\|V^*V-I\|$ and $\|U^* C-DV^*\|$. Only for the last product round $C$ to the same lattice and add $n\|U\|2^{-51}$. The induced Euclidean norm of each error is bounded by the geometric mean of its maximum absolute row and column sums. Thus
$$
 \sigma_{\min}(C)\ge
 [\min_i D_{ii}\,(1-\|V^*V-I\|)-\|U^*C-DV^*\|]/\|U\|.
$$
Each integer product is evaluated in signed base-$8192$ digits; a dot product of at most 358 integer digits is exact in binary64, and the different digit positions are combined as integers. The old stored matrix gives $\sigma_{\min}(C_4^0)>.0017134008099$; subtraction of the full turning radius gives the stated new bound.

The two actual meridional vectors in the phase update also admit rigorous ellipsoids about these signed fields. Relative to the **uncalibrated** trials the full pulse error in the meridional product norm is below $.034791436$, by adding both calibration terms $3.358096\,10^{-11}(31.433103)+1.002192\,10^{-11}(95.329815)$, the residual $3.479143\,10^{-6}/\sqrt{10^{-8}}$, and its remaining gauge error $3.074358\,10^{-18}/10^{-8}$. The adjoint error is below $3\,459\,537$, from $.029194208(532.702421)+345.951078/\sqrt{10^{-8}}+1.012397\,10^{-7}/10^{-8}$. These are the original R633 true field/parameter estimates, with their complete radial complements and both polar cuts. A bound $\epsilon$ of this kind maps to one joint trace ellipsoid: in the orthonormal physical cosine basis take the squared semiaxes $\epsilon^2(.657/\sqrt{1+9j^2})$, and $\epsilon^2$ in the two scalar slots. Both original turns have a unit material interval on either side. The sharp free-end trace estimate on the two intervals is $\coth(\sqrt{1+9j^2})/(2\sqrt{1+9j^2})$. This explains the covariance and preserves the mean. The actual signed Schur scalar remains the one in the meridional proof; its value is not set to $s_0$.

The reader [r634_meridian_turn_columns.py](r508_physical_material_integral/r634_meridian_turn_columns.py) uses the R611 matrix from run 48083754035, the paired nodal fields and scalar multipliers from run 48071506968, and pieces 2 and 6 of the paired interiors from run 48078019200. The generated physical coefficient interval array has SHA-256 `f3ed659fb656829a58f59262abcd52d8b1d67fe09d126b1b783a35ca2808e5dc`.
