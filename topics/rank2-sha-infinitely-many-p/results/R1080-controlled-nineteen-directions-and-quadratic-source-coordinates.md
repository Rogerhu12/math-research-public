# R1080：十九真实regular方向与原单轴双轴二次坐标

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**本条结论已核清，主目标未完成。** d=3时正strict H²维4、负维≤1且加acyclic regular素不增维；两线性及八二次障碍在19方向由CW给有两个strict R₃ lifts的非零真商，因此该商b₂0。整push e_h↦e_ρh保所有双轴项，明确原加权二次式，无p¹⁸除法；存在零方向不等于所需非零。

Use the original $-43$ system, the rational strict residual space $W$, and the actual cyclic quotient and full length-three criterion of [the undivided tester pairing](R1080-full-length-three-tester-pairing.md). In the remaining case $d=\dim W=3$ fix two independent rational strict classes. Take all cochains and obstructions over $\mathbf F_p$ for $E[p]$ and the genuine ring class quotients. Scalar extension recovers the original coefficient field $k$.

## The obstruction dimensions do not grow with the number of regular primes

Fix $m$ mutually split regular starters with independent additive ring characters $\chi_i:G_K\to\mathbf F_p$. Independence follows from total ramification at the corresponding primes and unramifiedness of the other characters there. The residual local cohomology is zero in degrees $0,1,2$ at each such prime. The short unipotent modules remain acyclic. Thus the added places change neither old residual strict obstruction group. One may take the entire local complex there, with both its unramified and singular parts acyclic. The Gysin comparison of global supported cohomology has vanishing added residue groups for $V(-1)$ since $q_i=1\bmod p$ and Frobenius has no fixed line. Consequently the dimensions below are independent of $m$.

The negative part of the strict obstruction space has dimension at most one by the previously established vanishing of the usual negative-twist Selmer group. Strict Poitou–Tate identifies its positive part with the dual of the relaxed rational space. If the usual rational localization at $p$ has rank $r$, that usual space has dimension $d+r$. The dimension of the relaxed/ordinary quotient is $1-r$ by the local/global comparison sequence and self-duality of the ordinary finite condition. Thus the positive obstruction dimension is exactly $d+1=4$.

## Actual finite coefficient deformations

For $\mathbf a=(a_i)\in\mathbf F_p^m$, put $\chi=\sum a_i\chi_i$. The actual ring action modulo $T^3$ is $1+\chi T+\chi^2T^2/2$; use $-\chi$ for the inverse action, with $T=(\sigma-\sigma^{-1})/2$. For $\mathbf a\ne0$ this comes from an order-$p$ quotient. Each of the two even classes gives a first obstruction linear in $\mathbf a$ and valued in the negative strict obstruction space. On the common kernel of those at most two linear equations choose the degree-one cochain corrections linearly. This is possible because their defining coboundary equations are linear in $\chi$: apply a linear section on the subspace of coboundaries occurring from this finite-dimensional parameter space. Use conjugation averaging for even coefficient-ring lifts and make the same selection in the strict Selmer cone, including local null cochains. The second obstruction for each class is then a homogeneous quadratic in $\mathbf a$, from $\chi^2/2$ multiplying the old cochain and $\chi$ multiplying its first correction. Its values lie in the positive strict obstruction space, so four scalar components for each class suffice. Vanishing supplies a second cochain correction and hence a genuine strict $R_3$ lift. This uses only the actual finite coefficient deformation.

With $m=19$, the common linear kernel has dimension at least $17$ and the eight homogeneous quadratics have total degree at most $16$. Chevalley–Warning over $\mathbf F_p$ gives a number of common zeros divisible by $p$; the origin is only one. Thus there exists a nonzero direction with two independent strict length-three lifts. The full length-three tester criterion forces vanishing of its full actual $b_2$ under $d=3$. Every other direction with two lifts has the same consequence. Existence of a nonzero original coefficient in such a direction or of the specified quadratic toric moment with its primitive integral periods is separate.

## Actual one- and two-prime coordinates

Let $H=\prod_iC_i$, $J$ its augmentation ideal, and $T_i=(\sigma_i-\sigma_i^{-1})/2$. All the one-prime first coefficients vanish under $d\ge3$. Hence the entire original $Z_S$ is zero in $H^1(K,V\otimes k[H]/J^2)$: its augmentation is zero, its degree-one class is in $H^1(K,V)\otimes J/J^2$, and projection to each axis detects each coordinate. Injectivity of this socle inclusion follows from $H^0(K,V)=0$. The same long exact sequence modulo $J^3$ yields a unique quadratic class in $H^1(K,V)\otimes J^2/J^3$, since $H^0(K,V\otimes k[H]/J^2)=0$ by successive filtration.

Its $T_i^2$ coordinate is $(\prod_{j\ne i}L_j)b_{i,2}$. Its $T_iT_j$ coordinate is $(\prod_{h\ne i,j}L_h)b_{ij;11}$, where $b_{ij;11}$ is the actual coefficient of the two-prime family. Indeed corestrict to the indicated factor or factors, kill the other variables, then apply every omitted norm relation with Frobenius trivial in those factors by mutual splitting. Under $\sigma_i\mapsto\sigma^{a_i}$, $T_i\mapsto a_iT\bmod T^3$. Consequently the quotient coefficient is exactly
$$
 \sum_i a_i^2\left(\prod_{j\ne i}L_j\right)b_{i,2}
 +\sum_{i<j}a_ia_j\left(\prod_{h\ne i,j}L_h\right)b_{ij;11}.
$$
This formula keeps every off-diagonal coefficient and never divides by the degree of a coset fibre. The actual quotient map is the integral sum $e_h\mapsto e_{\rho(h)}$, as proved in the length-three pairing. No nonzero value of this quadratic expression is supplied by the Chevalley–Warning argument.
