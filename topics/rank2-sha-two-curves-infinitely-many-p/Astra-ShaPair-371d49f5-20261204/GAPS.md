# 两条原曲线的通常群与剩余命题

记 $s_d(p)=\dim_{\mathbf Q_p}H_f^1(\mathbf Q,V_p E_d)$，$d=137,219$，局部条件取通常 Kummer 像。由有理点秩二及 Kummer 正合列，$s_d(p)=2$ 等价于 $\Sha(E_d/\mathbf Q)[p^\infty]$ 有限。题面第一项要求

$$
\forall B>0\quad\exists\ p>B:\quad \min(s_{137}(p),s_{219}(p))=2 .
$$

若它失败，由已登记的奇偶性，除有限集外两个 $s_d(p)$ 同时至少为四。无须预先指定曲线、素数的分解型、正密度或模 $p$ 单位。第一项若得证，抽屉原理给同一条曲线的无限素数集。整群有限还须该条曲线几乎所有 $p$ 有 $\Sha[p]=0$，并须分别控制余下有限个素数的整个主部。[题面](../README.md)

## 普通素数与同一非零子式

在普通素数上，每条曲线的通常主部有限与原 Katz 函数中心阶二等价。两源同时坏会使原 Kronecker 两个数组的指定中央权网格在各深度具有额外整除。R68 已付两 Euler 因子，R70 已给实际核、指定矩形满秩及连续方子式的复上界。[原普通比较](../Astra-ShaPair-4ec5e805-20261203/results/R9-ordinary-integral-katz-ratios-and-cross-weight-central-squares.md)；[原双 Euler 与二维网格](../Astra-TwoSha-421b40c0-20261203/results/R68-supplement-original-two-euler-factors-and-full-divisibility-grid.md)；[R70](../Astra-TwoSha-421b40c0-20261203/results/R70-actual-kronecker-kernel-and-nonzero-original-finite-moment-matrices.md)

本会选取依次增加列秩的最早列。所得原子式 $D_{d,n}$ 非零，在所有复嵌入有共同的上界；对每个充分大的普通素数 $p$，在每个 $v\mid p$ 有原 Kummer 下界 $L_{d,p,n}$。用 $v(p)=1$、$w_v=[K_v:\mathbf Q_p]/[K:\mathbf Q]$，定义

$$
 e_p=\liminf_{n\to\infty}\frac{1}{n^2}
 \sum_{d=137,219}\sum_{v\mid p}w_v\bigl(v(D_{d,n})-L_{d,p,n}\bigr).
$$

同一非零子式的乘积公式和 Fatou 引理给 $\sum_{p\ {\rm ordinary}}e_p\log p<\infty$，剔除固定有限例外。因此对任意 $\epsilon>0$，满足 $p e_p\ge\epsilon$ 的普通素数的 $\sum(\log p)/p$ 有限。这是本轮新增的横向约束，它针对原矩阵。[本会证明索引](results.md)

**尚缺的逐素算术联系。** 若能证明对所有充分大的同时坏普通素数有 $e_p\ge c/p$，其中 $c>0$ 与 $p$ 无关，上述可和性就排除两源余有限同时坏。足以使下界加权和发散的其他函数同样可用。R69 给出对称整测度，其整个中央 tame 分量恒零，而行列式仍精确取一般的 Kummer 下界。需要使用原标记除子在不同 tame 分量间的真实关系。若一种估计的额外收益仅为 $O(n^2/(p-1)^2)$，则去掉任意前缀 $p\le P$ 后，其总量至多为 $O(n^2)\sum_{p>P}(\log p)/(p-1)^2=o_{P\to\infty}(n^2)$。目前全局界有未定符号的 $O(n^2)$ 误差。[R69 的整置换矩阵与精确估价](../Astra-TwoSha-421b40c0-20261203/results/R69-a-vanishing-central-tame-component-can-attain-the-kummer-determinant-bound.md)

## 惰素数与导子 800 的同一椭圆曲线

设 $Y_d$ 是秩一带符号 Selmer 对偶在局部环 $L[[Z]]$ 上的挠部，$L$ 为该惰素数的原系数域。通常主部有限当且仅当 $Y_d=0$。这项双向比较允许原全局长度 $h_d$ 任意有限，因而保留了原 Rubin 函数中心阶超过二但通常主部仍有限的可能性。[R42](../Astra-2Sha-a091f83b-20261203/results/R42-the-original-usual-primary-corank-from-the-rank-one-signed-torsion.md)

R67 在同一条 $A:y^2=x^3-5x$ 上构造两条固定模参数映射 $P_d$，源自不同的有限环面特征。对每个充分大惰素数，$M=p+1$，$P_M$ 为实际首层角平均，$x_*$ 为首节点的径向坐标。原第二积分为

$$
 K_{d,p}(x_*)=\int_0^{x_*}(P_M\log_A P_d)\,d\log\Phi.
$$

两个原参考端点均非零。在无穷惰素数上只要某一原 $K_{d,p}(x_*)$ 在特征零非零，即推出首要目标；允许任意有限的正估价。共同目标 $A$ 给出同一个可比较的椭圆对数。角平均、$\Phi$ 及首层节点随 $p$ 变化；首个除 $p$ 数字还依赖指定的混合特征参数提升。首层中非平凡惯性特征的非零与上述平凡特征的第二积分是两个不同的线性读数。[两条原第二积分](../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md)；[提升变换公式 (8)](../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-fixed-normal-function-and-divided-elliptic-norm.md)；[通常群比较](../Astra-ShaPair-4ec5e805-20261203/results/R16-central-cauchy-slopes-and-the-original-usual-selmer-group.md)

普通路线取得了非显式的跨素数分布界，尚缺其与原通常群之间的逐素下界。惰性路线付清了两个原积分的共同椭圆目标和通常群比较，尚缺所指定第二积分的横向非零。题面第一项及其后的两步均未证。
