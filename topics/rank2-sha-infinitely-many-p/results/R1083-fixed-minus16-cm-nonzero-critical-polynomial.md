# R1083：固定判别式−16的原CM值严格非零

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**结论。** [原Chow–Heegner比较](R1083-fixed-good-cm-global-chow-heegner-comparison.md)中的固定inactive值 $z_B$ 非零。其已证明的表达式 $z_B=i(17+10i)r_B$ 因而有 $r_B\in\mathbf Q^\times$。这清除了该比较的一项固定前提，没有证明原Heegner首导本原，也不完成无穷研究素数的通常全Sha问题。

## 1. 原几何点及其标记

仍取 $B:y^2=x^3-x$、$B(\mathbf C)=\mathbf C/(\Omega\mathbf Z[i])$ 及其物理微分 $dz$。原非CM稳定二阶线为 $D=\langle\Omega/2\rangle$。商的解析格是

$$
\Omega(\tfrac12\mathbf Z+i\mathbf Z).
$$

其复椭圆曲线同构于 $\mathbf C/(\mathbf Z+2i\mathbf Z)$，乘子环恰为 $\mathbf Z+2i\mathbf Z$，判别式为 $-16$。原 $D$ 是有理二阶线，所以 $B/D$ 定义在 $\mathbf Q$ 上，具有有理 $j$。此点不是尖点，自同构仅为 $\{\pm1\}$，不是 $j=0,1728$ 的椭圆点。

原比较指定的 $389$ 标记由 $\pi=17+10i$ 给出。下节排除整个 $j$ 纤维中的零点，故保留这条标记即可。作为同一CM格的显式核对，令

$$
\tau=\frac{-159+2i}{389}
=\frac{-2(2i)-7}{5(2i)+17}.
$$

矩阵 $\left(\begin{smallmatrix}-2&-7\\5&17\end{smallmatrix}\right)$ 的行列式为 $1$，原始二元型 $[389,318,65]$ 的判别式为 $-16$，故 $j(\tau)=j(2i)$。又有

$$
(17-10i)/389=-2-5\tau,
$$

核对了脚本中的水平 $389$ 线。原两个共轭标记均适用下面的证明。

## 2. 精确临界多项式排除整个纤维

采用 Hao Chen, *Computing the Mazur and Swinnerton-Dyer critical subgroup of elliptic curves*, [arXiv:1412.2827v2](https://arxiv.org/pdf/1412.2827)，2015-01-16版本。具体位置是 Definition 1.5（印刷p.2）、Theorem 1.6(2)、§5导言（p.9）及Table 2（p.10）；Remark 4.3说明其精确计算与此前数值表的关系。

令 $\gamma:X_0(389)\to E=389a1$ 为原最优模参数化，$\omega_E$ 为任一非零不变微分，$\omega=\gamma^*\omega_E$。Definition 1.5中的临界 $j$ 多项式包含 $\omega$ 的所有非尖点零点的 $j$ 值，重数为相应零点的重数。Chen的Table 2及§5给出精确因子分解

$$
F_{389a,j}(X)=H_{-19}(X)^2F_{60}(X),
\qquad F_{60}\in\mathbf Q[X]\text{不可约},\quad\deg F_{60}=60.
$$

这里 $F_{60}$ 的不可约性是§5应用Theorem 1.6(2)时报告的精确结论；表中的省略号不是本证明另行采用的数值假设。

因为 $j(B/D)\in\mathbf Q$，它不是 $F_{60}$ 的根。它也不是 $H_{-19}$ 的根：同一复 $j$ 对应同构的复椭圆曲线，因而有同一乘子环，而判别式 $-16$ 与 $-19$ 的复乘环不同。因此

$$
F_{389a,j}(j(B/D))\ne0.
$$

临界多项式的定义遂表明，$\omega$ 在整个纤维 $j^{-1}(j(B/D))\subset X_0(389)$ 内均不为零，特别是在原 $\pi$ 标记的点不为零。

归一化新形式 $f_{389}$ 与 $\omega$ 相差固定非零的模参数化微分常数。该点既非尖点又无额外稳定子，故微分非零等价于权二模形式在任一非零物理微分框上的值非零。商同源运输的微分是非零框，原 $z_B$ 中的固定有理归一因子也非零，所以 $z_B\ne0$。

## 3. 返回原比较和研究素数

原比较已在同一标记与微分下证明

$$
z_B\in\mathbf Q(i),\qquad
\overline{z_B}=-\frac{17-10i}{17+10i}z_B.
$$

于是 $r_B=z_B/(i(17+10i))$ 为非零有理数。排除其分子、分母和原固定归一常数涉及的有限个素数后，原inactive因子在所有研究 $p$ 处为单位。原比较的

$$
X_{\mathrm{mid},\rho}=(q+1)U_\rho H_\rho,\qquad
X_{\mathrm{end},\rho}=a_q(E)U_\rho H_\rho
$$

以及 $U_\rho$ 的研究 $p$ 单位结论，不再需要额外假设 $z_B\ne0$。[全ray自相关与整张量恒等式](R1083-full-ray-global-autocorrelation-and-original-derivative.md)中的同一固定前提也已付清。原整Heegner首导是否非零仍是独立问题，以上文献计算没有回答它。

## 4. 数值作业的实际状态

公开[run 46328398479](https://github.com/Rogerhu12/math-research-public/actions/runs/46328398479)、job 141552352658使用源commit 1e670860bd618aa2582b5b3e795a36e24cf44c13及源SHA256 23b71e3b54539e1f1e463816fe568d557ab077a8270241cef9ee10d461e39d20。源校验和通过，但2026-11-30 00:22:18 UTC的Arb步骤在所选精度与截断范围未产生严格正下界并退出。它没有输出非零证书，也没有证明值为零。本结论仅使用上面的精确临界多项式，不使用该失败作业，不原样重跑。可重算日志不入仓库。
