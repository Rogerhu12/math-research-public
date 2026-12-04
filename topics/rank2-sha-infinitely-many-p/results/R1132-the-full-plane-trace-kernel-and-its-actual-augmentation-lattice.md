# R1132 — 全平面迹核的整个初级群与真实增广点格

会话：Astra-rank2-Sha-e3e96b8a-20261205；2026-12-05（Asia/Taipei）。

**已证明。** 在 [R1131 的同一真实平面](R1131-every-projective-direction-in-one-true-plane-has-the-same-prescribed-original-line.md) 上，全平面到原基域的整个迹核 $B_U$ 满足 $p\Sha(B_U/I)[p^\infty]=0$，从而其通常初级群有限。其真实 $p$ 局部增广点格 $K$ 满足 $pJ^s+J^{p-1+s}\subset K\subset J^s$。指定原线严格时 $s=2$，故交接中提出的两个一阶增广系数都必为零；非严格时 $s=1$，它们生成二维剩余空间当且仅当 $K=J$。原固定曲线的可除主部没有由此消失，主目标仍未完成。

本条只用 R1131 已付的实际子域、整个循环迹核 Sha 为零及精确局部点指数。下文的限制、范数和同源关系均在同一个 $U/I$ 内；没有把有理角色投影当作整映射。

Take the genuine plane of R1131, $G=\operatorname{Gal}(U/I)=C_p^2$, $A=W[G]$, $J=\ker(\epsilon:A\to W)$, $W=\mathbf Z_{p^2}$ and $k=W/p$. For every subgroup $H$ of order $p$, let $L_H=U^H$, $A_H=W[G/H]$, $J_H=\ker\epsilon_H$, and $N_H=\sum_{h\in H}h$. Write $B_U$ and $B_H$ for the full connected trace kernels for $U/I$ and $L_H/I$. These are the actual geometric kernels, since the trace after splitting is coordinate addition. Set $s=1+\epsilon_0$ with $\epsilon_0=1$ for a strict prescribed line and $0$ otherwise. R1131 gives simultaneously $\Sha(B_H/I)[p^\infty]=0$ and $\operatorname{loc}_p B_H(I)_p=J_H^s$.

Here the integral frame is the following. Choose one prime upstairs over the split Gaussian $p$-adic place, and a $W$-basis of the free rank-one $p$-completion of $E(I_p)$. Taking arrays on $G$ identifies the local completed Weil restriction with $A$ and its connected trace kernel with $J$. The matching frames on $G/H$ identify the cyclic trace kernels with $J_H$ and multiplication by a uniformizer on $J_H$ with $s_H-1$, for a generator $s_H$ of $G/H$. Put $K=\operatorname{loc}_p B_U(I)_p\subset J$, an $A$-submodule.

**Actual maps and the whole primary group.** There are $I$-morphisms of abelian varieties $f:\prod_H B_H\to B_U$, the sum of field restrictions, and $g:B_U\to\prod_H B_H$, the tuple of the norms $\operatorname{Tr}_{U/L_H}$. On split coordinates restriction repeats entries and norm sums entries in each $H$-coset. On $B_U$ one therefore has $fg=\sum_H N_H=p+N_G=[p]$: the identity occurs $p+1$ times, every nonidentity element once, and $N_G$ vanishes on this trace kernel. Every off-diagonal term in $gf$ is zero since projection of a $G/H'$-array along $H$ for $H\ne H'$ sums all its distinct entries, an augmentation zero; the diagonal multiplies by $p$. Thus $gf=[p]$. It follows that $p\Sha(B_U/I)[p^\infty]=0$ by functoriality and the simultaneous whole primary vanishing on the $B_H$. The full primary group is finite by finiteness of the $p$-Selmer group. The trace-zero point lattice modulo the sum of the actual cyclic trace-zero lattices is likewise killed by $p$. The joint projections and localization on $B_U(I)_p$ are injective: true since the directional localizations are injective, $fg=[p]$ and $E(U)[p]=0$ (already at the split $p$-place).

**Integral trace-zero point bounds.** One has
$$
pJ^s+J^{p-1+s}\ \subset\ K\ \subset\ J^s.
$$
For the upper bound take $s=2$, as $s=1$ is automatic. Every quotient map $\rho_H:A\to A_H$ is the actual norm on local coordinates, so $\rho_H(K)\subset J_H^2$. The isomorphism $W\otimes_\mathbf Z G\cong J/J^2$ sends $g$ to $g-1$. Its inverse sends $\sum a_g g\in J$ to $\sum a_g\otimes g$ (writing the right-hand $G$ additively), killing products $(g-1)(h-1)$. Hence $J/J^2=k\otimes_{\mathbf F_p}G$, $pJ\subset J^2$, and the maps to $J_H/J_H^2$ are scalar extensions of the vector quotient maps. Any two distinct quotients have zero common kernel. The same argument for $G=C_p^m$ works when all cyclic quotients are tested.

For the lower bound, inflation of the array $\rho_H(u)$ is $N_Hu$ for $u\in J^s$. Each $\rho_H(u)\in J_H^s$ occurs from an actual (completed) global point of $B_H$. Consequently $N_HJ^s\subset K$ for all $H$. The ideal $T=\sum_H A N_H$ equals $pA+J^{p-1}$. Indeed $p=\sum_H N_H-N_G\in T$ since $N_G=N_HN_{H'}$ for $H\ne H'$. In $k[G]=k[X,Y]/(X^p,Y^p)$ write $X=x-1$, $Y=y-1$. For $h=x^a y^b$ generating $H$, $N_H=(h-1)^{p-1}$ modulo $p$, with initial form $(aX+bY)^{p-1}$. The $p$ choices $(a,b)=(1,b)$ span the entire homogeneous degree $p-1$ layer, since every binomial coefficient $\binom{p-1}{i}$ is nonzero modulo $p$ and the evaluation matrix of degrees $0,\ldots,p-1$ on $\mathbf F_p$ is invertible. Nakayama gives $\overline T=\overline J^{p-1}$ because all the norms lie in that power. Lift back, then multiply $T$ by $J^s$.

Thus in the strict case both first augmentation coefficients of every actual global trace-zero point vanish. In the nonstrict case existence of two $k$-independent first coefficients is equivalent to $K=J$ by Nakayama, since $A$ is local with maximal ideal $(p,J)$ and $(p,J)J=J^2$. The defects $J^s/K$ are killed by $p$ regardless of the original divisible corank. No extra base capitulation or divisible norm is inferred.

## 与旧结论和剩余目标的关系

R1129 的迹核以某个 mixed 中间域为基域，且其全群有长度 $p$ 的角系数块。本条的对象则是 $B_U=\ker(\operatorname{Res}_{U/I}E\to E)$，基域始终为原 $I$；结论来自全部 $p+1$ 个子域到 $I$ 的实际映射。R1130 的两轴限制核结论假设没有 mixed 有理点，本条没有这个假设。

严格原线的两条一阶增广系数已被证明不存在，不能再把寻找它们列作同一平面上的可行子问题。非严格原线的 $K=J$ 仍须实际证明，不能由有理同源或各循环子域的局部满性推出。即使全平面迹核的通常群被 $p$ 杀死，原 $E/I$ 的平凡角色仍未受控；须另给固定基域的可除范数来源或原射线标量在无穷 $p$ 处非零的证明。

## 来源

- 本课题 R1131（Astra-rank2-Sha-e59f2d70-20261204）：同一真实平面的全部循环方向具有同一个指定原线，特别是最后的精确局部点指数。
- 本条的群环恒等式、增广理想计算、同源映射与全群推论均已在正文直接证明；没有新添未证明的解析输入。

