# R1083：固定判别式−16的原CM值严格非零

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**结论。** [原Chow–Heegner比较](R1083-fixed-good-cm-global-chow-heegner-comparison.md)中的固定inactive值 $z_B$ 非零；其已证明的表达式 $z_B=i(17+10i)r_B$ 因而有 $r_B\in\mathbf Q^\times$。这清除了该比较的一项固定前提，没有证明任何原Heegner首导本原，也不完成无穷研究素数的通常全Sha问题。

## 1. 原几何点，而非另选CM值

仍取 $B:y^2=x^3-x$、$B(\mathbf C)=\mathbf C/(\Omega\mathbf Z[i])$ 及其物理微分 $dz$。原非CM稳定二阶线为 $D=\langle\Omega/2\rangle$。商的解析格是
$
 \Omega$\tfrac12\mathbf Z+i\mathbf Z$,
$
同构于 $\mathbf C/(\mathbf Z+2i\mathbf Z)$。其乘子环恰为 $\mathbf Z+2i\mathbf Z$，判别式为 $-16$。原 $D$ 是有理二阶线，故 (B/D) 在 $\mathbf Q$ 上定义，其 $j$ 为有理数。此点不是尖点；其自同构仅有 $\{\pm1\}$，也不是 $j=0,1728$ 的椭圆点。

原比较指定的 $389$ 标记由 $\pi=17+10i$ 给出。对于下面排除零点的论证，整个 $j$ 纤维都被排除，所以无需替换或平均该标记。作为可直接核对的同一CM格，令
$
 \tau=\frac{-159+2i}{389}
     =\frac{-2$2i$-7}{5$2i$+17}.
$
矩阵 $\left(\begin{smallmatrix}-2&-7\\5&17\end{smallmatrix}\right)$ 的行列式为 $1$；原始二元型 $[389,318,65]$ 的判别式为 $-16$。因此 $j(\tau)=j(2i)$。在此格上
$
 $17-10i$/389=-2-5\tau,
$
这也核对了脚本中使用的水平 $389$ 线。无论取原两个共轭标记中的哪一个，下节均逐点适用。

## 2. 精确临界多项式排除整个纤维

采用 Hao Chen, *Computing the Mazur and Swinnerton-Dyer critical subgroup of elliptic curves*, [arXiv:1412.2827v2](https://arxiv.org/pdf/1412.2827)，2015-01-16版本。所用结论的位置是 Definition 1.5（印刷p.2）、Theorem 1.6(2)、§5导言（p.9）及Table 2（p.10）；Remark 4.3解释其精确计算与此前数值表的关系。

令 $\gamma:X_0(389)\to E=389a1$ 为原最优模参数化，$\omega_E$ 为任一非零不变微分，$\omega=\gamma^*\omega_E$。Definition 1.5定义的临界 $j$ 多项式包含 $\omega$ 在所有非尖点零点的 $j$ 值，并按零点重数计数。Chen 的Table 2及§5给出精确因子分解
$
 F_{389a,j}$X$=H_{-19}$X$^2 F_{60}$X$,
 \qquad F_{60}\in\mathbf Q[X]\text{不可约},\quad\deg F_{60}=60.
$
这里对 $F_{60}$ 的不可约性是§5用于Theorem 1.6(2)的已报告精确结论；不把表中多项式的省略号当作另一个未经验证的数值近似。

因 $j(B/D)\in\mathbf Q$，它不可能是 $F_{60}$ 的根。它也不是 $H_{-19}$ 的根：复椭圆曲线若有相同 $j$ 则同构，故有同一乘子环；判别式 $-16$ 与 $-19$ 的复乘环不同。于是
$
 F_{389a,j}(j(B/D))\ne0.
$
由临界多项式的定义，$\omega$ 在 $j^{-1}(j(B/D))\subset X_0(389)$ 中每一个点都不为零，特别是在原 $\pi$ 标记的点不为零。

归一化新形式 $f_{389}$ 与 $\omega$ 相差固定非零的模参数化微分常数。该点既非尖点又无额外稳定子，故 $\omega$ 非零等价于权二模形式在任一非零物理微分框上的取值非零。商同源运输的微分是非零框，原 $z_B$ 所含固定有理归一因子也非零。因此确得 $z_B\ne0$。

## 3. 返回原比较和研究素数

原比较已在同一标记与微分下证明
$
 z_B\in\mathbf Q$i$,\qquad
 \overline{z_B}=-\frac{17-10i}{17+10i}z_B.
$
故 $r_B=z_B/(i(17+10i))$ 为实有理数，并由上节为非零。排除其分子、分母及原固定归一常数所涉及的有限个素数后，原比较中的固定inactive因子为每一个研究 $p$ 处的单位。因而原比较的
$
 X_{\mathrm{mid},\rho}=$q+1$U_\rho H_\rho,
 \qquad
 X_{\mathrm{end},\rho}=a_q$E$U_\rho H_\rho
$
及其 $p$-单位结论不再需要另附“假设 $z_B\ne0$”。
[全ray自相关与整张量恒等式](R1083-full-ray-global-autocorrelation-and-original-derivative.md)的同一固定前提亦被付清。$H_\rho$ 的原整首导是否非零仍是独立问题，以上文献计算完全没有回答它。

## 4. 数值作业的实际状态

公开[run 46328398479](https://github.com/Rogerhu12/math-research-public/actions/runs/46328398479)、job 141552352658 使用源commit $1e670860bd618aa2582b5b3e795a36e24cf44c13$ 和源SHA256 $23b71e3b54539e1f1e463816fe568d557ab077a8270241cef9ee10d461e39d20$。源校验和已通过，但2026-11-30 00:22:18 UTC的Arb步骤在所选精度与截断范围未产生严格正下界并退出。它没有输出非零证书，也没有证明值为零。本结论只依赖上面的精确临界多项式，未使用该失败作业，且不原样重跑。可重算日志不存入仓库。
