# R2563. A nonlinear world-jet selection operator and its cost at the worst shoulder

Let $P=P_t$ be the actual position in an oriented smooth material chart at a label. Write $J_i=P_i,\ H_{ij}=P_{ij},\ C_{ijk}=P_{ijk},\ g=JJ^T$. Given any positive target metric two-jet $\hat g$, put $e=\hat g-g$. On the open set where both intrinsic Gauss determinants have negative sign there is a smooth, explicit selection of a Cartesian position increment of degrees one, two and three whose induced metric two-jet is **exactly** the given target. The constant position increment is freely selectable. For $e=0$ the choice with zero constant is identically zero. The estimates below keep the correction proportional to the actual metric-jet discrepancy.

**First and second derivatives.** Write $W\hat g W^T=I$, with positive Cholesky normalization, and set $T=W^{-1}(WgW^T)^{-1/2}WJ$. This preserves the native tangent plane and oriented normal $n$. With $\delta=\|WeW^T\|<1$,
$$
 |A_i|=|T_i-J_i|\le \sqrt{\hat g_{ii}}\ \delta/(1+\sqrt{1-\delta}).
$$
Let $G_{ab,i}(k)=(\partial_a k_{bi}+\partial_b k_{ai}-\partial_i k_{ab})/2$ be the Christoffel symbol of the first kind. The tangential part of the required Hessian increment $U_{ab}$ is obtained by applying $T^T\hat g^{-1}$ to the two-vector
$$
 G_{ab}(\hat g)-G_{ab}(g)-(A_i\cdot H_{ab})_{i=1,2}.
$$
Thus its norm is bounded by $\lambda_{\min}(\hat g)^{-1/2}$ times the norm of this explicit vector.

Write $b=W(n\cdot H)W^T,\ m=\|b\|_F^2,\ d=\det b$, and define the intrinsic scalar
$$
 {\cal R}(k)=\partial_{12}k_{12}-(\partial_{22}k_{11}+\partial_{11}k_{22})/2+
 G_{12}(k)^Tk^{-1}G_{12}(k)-G_{11}(k)^Tk^{-1}G_{22}(k).
$$
Gauss gives ${\cal R}(g)=\det(n\cdot H)$. Set $\Delta=({\cal R}(\hat g)-{\cal R}(g))/\det\hat g$, and replace $b$ by $b_*=b+2\Delta\,{\rm cof}(b)/(m+\sqrt{m^2+4d\Delta})$. If $d<0,\ d+\Delta<0$, the radicand equals $(\lambda_1(b)^2-\lambda_2(b)^2)^2+4d(d+\Delta)>0$. The actual normal coordinate $n\cdot U$ is $W^{-1}(b_*-b)W^{-T}$. In particular
$$
 \|n\cdot U\|_F\le\lambda_{\max}(\hat g)\,2|\Delta|/\sqrt m .
$$
This estimate uses differences of intrinsic metric jets. A possibly large change between the two embeddings' individual second forms need not be paid.

**Third derivatives.** Set $Q_{ab}=H_{ab}+U_{ab}$. The target second derivatives of all three Gram entries leave a nine-entry right side $y$ after subtracting the terms $T_b\cdot C_{acd}+T_a\cdot C_{bcd}+Q_{ac}\cdot Q_{bd}+Q_{ad}\cdot Q_{bc}$. With $A,H,U,C$ denoting the maximum Euclidean row magnitude in their respective arrays,
$$
 \|y\|_\infty\le \|\partial^2 e\|_\infty+2AC+4HU+2U^2 .
$$
Use R2471's fixed rank-eight integer matrix $M$ with rows $v_{acd,b}+v_{bcd,a}$. Its one compatibility is Gauss, already satisfied by $\det b_*=d+\Delta$. Take $v=(M^TM)^{-1}M^Ty$. For every third derivative use $T^T\hat g^{-1}(v_{abc,1},v_{abc,2})$ as the actual increment $V_{abc}$, with zero normal component. Thus $\max |V_{abc}|\le 3\lambda_{\min}(\hat g)^{-1/2}\|M^\dagger\|_2\|y\|_\infty$. This selects a Cartesian cubic, fixes the Gram two-jet, and gives actual position cost on $L=|\Delta x|+|\Delta q|$ at most $A L+U L^2/2+V L^3/6$ above the arbitrary constant.

**Original-time application.** Choose $\hat g=g_0$ at $x=1.3541385696887518,\ q=.5131268000863328$, the R2495 early shoulder. In a uniform strictly negative-curvature region for $P_t$ and $P_0$, the selection depends continuously on every real clock and its denominators have a common positive minimum. The same statements hold for nearby target two-jets by compactness. For $t=0$ all increments vanish. On a smaller common smooth material neighborhood the cubic corrections yield a positive all-time intrinsic core at any prescribed positive spectral tolerance by Taylor's theorem. R2495 gives a directed numerical radius at one clock; R2559 is the all-time numerical cost test. A fixed cutoff with unit core embeds each cubic in a global position. The metric error and normal-tube budget in the cutoff annulus require separate control.

A finite covering by such selected jets needs compatible constants and lower derivatives on overlaps. For a partition $\sum\chi_i=1$ the world-field derivative contains both $\sum\chi_i dV_i$ and $\sum d\chi_i(V_i-V_j)$. A support radius $r$ therefore prices a displacement mismatch with a factor of order $r^{-1}$. The explicit selector supplies the local jet and remainder. The boundary traction conditions in R2515 describe the additional data for joining periodic hyperbolic blocks.

[Immutable R2471 physical jet construction](https://github.com/Rogerhu12/math-research-public/blob/b04f26396719e35d6372aa299d72192b27a323ff/.github/workflows/larger-6b811939-cubic-physical-metric-jet-after-the-gauss-compatibility-condition.yml) · [R2495 rigorous intrinsic ball](https://github.com/Rogerhu12/math-research-public/actions/runs/48945099779).
