# R8. 原 tame 全投影的最小代数群维数

**已证明。** 本结论仅针对完整局部解析函数以“代数群上的有理函数沿局部群同态拉回”的方式实现。它不限制有限阶 Mellin 系数，不排除固定普遍向量扩张上的分点迹极限，也不提供无穷素数非消失。

令 $I=\mathbf Q(i)$，$E=E_1:y^2=x^3-x$，保留 [R6](R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md) 的原有理单位 $R_*$、不变参数 $Z$ 及 $b=d\log R_*/dZ$。固定充分大的惰素数 $p$，置 $N=p^2-1$。每个 $\zeta\in\mu_N\subset\mathcal O_{\mathbf Q_{p^2}}^\times$ 给出原形式群的自同态 $[\zeta]$。完整 weight-one tame 标量投影是
$$
b_\Delta(w)=\frac1N\sum_{\zeta\in\mu_N}b([\zeta]w). \tag{1}
$$
对 $b\,dZ$ 作 weight-one 投影时，微分拉回的 $\zeta$ 与投影因子 $\zeta^{-1}$ 抵消，故得到 (1)。

## 1. 结论

令 $H_p$ 是 $w\mapsto([\zeta]w)_{\zeta\in\mu_N}$ 在 $E^N$ 中的 Zariski 闭包。则：

1. $H_p$ 为连通阿贝尔子簇，$\dim H_p=[I(\mu_N):I]=\varphi(N)/2$。
2. 式 (1) 来自 $H_p$ 上的有理函数 $F_p$，其平移稳定子有限。
3. $b_\Delta$ 超越于原曲线函数域 $\mathbf C_p(E)$。
4. 若交换代数群 $A/\mathbf C_p$、局部解析群同态 $a:\widehat E\to\widehat A$ 及有理函数 $f$ 实现 $b_\Delta=f\circ a$，且该拉回在形式图像上有定义，则
   $$
   \dim A\ge\varphi(p^2-1)/2. \tag{2}
   $$
   $H_p,F_p$ 达到等号。

这类完整函数模型的最小维数因而随 $p$ 无界。

## 2. 形式闭包与维数

形式图像的约化 Zariski 闭包是连通代数子群。具体地，其局部坐标环嵌入 $\mathbf C_p[[w]]$，所以闭包不可约。两个独立形式参数给张量积到 $\mathbf C_p[[w_1,w_2]]$ 的单射：对一个有限和，先选第一变量函数的线性无关基，再选使其系数矩阵满秩的有限多个系数即可。故形式图像的二重积在闭包的二重积中稠密。形式群律及逆元恒等式遂延伸为闭包上的群律。特征零下约化代数群光滑；在 proper 的 $E^N$ 中闭合，故为阿贝尔子簇。这也是母题 [R23 §1.2](../../../rank2-sha-infinitely-many-p/results/R23-multiplicative-coordinate-transcendence.md) 的形式闭包论证。

$\operatorname{End}^0(E)=I$。由 Poincaré 完全可约性，$E^N$ 的阿贝尔子簇由消于它的全部 $I$ 线性关系决定，其余维就是该关系空间的维数。确实，在同源范畴中商仍为 $E$ 的某个幂，商映射的坐标给出所需关系。

对 $(c_\zeta)\in I^N$，乘公共整数使其成为实际 CM 自同态，所得群同态在形式图像上的微分是 $\sum_\zeta c_\zeta\zeta$。特征零形式对数表明复合映射为零当且仅当这个标量为零。因此关系空间的余维是 $\mu_N$ 的 $I$ 线性包维数。因 $4\mid N$，$I\subset\mathbf Q(\mu_N)$，全部 $N$ 次单位根张成此圆分域，故维数为 $\varphi(N)/2$。

记坐标投影为 $\pi_\zeta:H_p\to E$。每个投影满射；且若 $\zeta/\xi\notin\mu_4$，这两个根在 $I$ 上线性无关，因为 $I$ 的全部单位根就是 $\mu_4$。同一关系论证给
$$
(\pi_\zeta,\pi_\xi):H_p\longrightarrow E^2
\quad\text{满射}. \tag{3}
$$

## 3. 极点与稳定子

先合并四个全局 CM 自同态：
$$
B(P)=\sum_{\epsilon\in\mu_4}b([\epsilon]P),\qquad
F_p=\frac1N\sum_{\zeta\in\mu_N/\mu_4}B\circ\pi_\zeta. \tag{4}
$$
其沿形式图像的拉回就是 (1)。

$B$ 非常数。R6 式 (11) 给原 $h_{p^2}(R_*)=-4J_{p^2}\ne0$：各原最高临界值由绝对收敛的 Hecke Euler 乘积非零，联合固定二次标记及 $1+i$ 组合不相消。因此 $b$ 的 $Z^{p^2-1}$ 系数非零，不论采用系数或导数的阶乘记号。四项平均在这次数将它乘四，仍非零。故 $B$ 在 proper 的 $E$ 上有极点。

不同 $\mu_4$ 陪集对应的两个拉回极点除子没有共同不可约分支。若共同，则一个余维一分支被包含于 (3) 的点纤维，而阿贝尔簇满射的纤维纯余维二，矛盾。于是各项的每个极点都在 $F_p$ 中保留。

令 $S$ 为 $F_p$ 的平移稳定子的单位连通分支。稳定子是闭代数子群，可由 $F_p(X+s)-F_p(X)$ 的分子各系数恒零描述。$S$ 连通，故逐个固定有限多个极点除子分支。对 $\pi_\zeta^{-1}(P)$ 的任一分支，这迫使 $\pi_\zeta(S)=0$。每个 $\zeta$ 都有极点，所有投影在 $S$ 上为零，故由 $H_p\subset E^N$ 得 $S=0$。零维代数群有限，证明结论 2。

## 4. 相对原曲线的超越性

取 $\zeta\notin\mu_4$，以及 $B\circ\pi_\zeta$ 的一个极点分支 $D$。由 (3)，$D$ 在 $\pi_1:H_p\to E$ 下占优：纤维 $\pi_\zeta^{-1}(P)$ 的分支均为同一连通核的平移，因而其到第一坐标的像维数相同；有限个真闭子集不能覆盖 $E$，故每个分支都满射。

$D$ 的离散赋值在 $\mathbf C_p(E)^\times$ 上为零，但 $v_D(F_p)<0$。这不可能发生在代数于 $\mathbf C_p(E)$ 的非零元素上：其最小多项式的最高次项会成为唯一最低赋值项，无法相消。所以 $F_p$ 超越于 $\mathbf C_p(E)$。沿形式图像的函数域拉回是单射，正是稠密性的定义，故超越性传给 $b_\Delta$。

## 5. 任意交换代数群模型的下界

设有结论 4 的模型。取联合形式图像
$$
w\longmapsto\bigl(([\zeta]w)_\zeta,a(w)\bigr)
$$
在 $H_p\times A$ 中的 Zariski 闭包 $Z$。§2 的同一证明表明它为连通代数子群，而且 $Z\to H_p$ 满射。在函数域中有
$$
F_p\circ\operatorname{pr}_{H_p}=f\circ\operatorname{pr}_A. \tag{5}
$$
令 $K$ 为 $\ker(Z\to A)$ 的单位连通分支。由 (5) 及到 $H_p$ 的满射，$\operatorname{pr}_{H_p}(K)$ 平移稳定 $F_p$；由 §3，该连通像为零。两个投影都为零的点只有单位点，故 $K=0$。所以 $Z\to A$ 核有限，$\dim A\ge\dim Z\ge\dim H_p$，证明 (2)。式 (4) 给达到下界的模型。

## 6. 来源和范围

- 母题 R23，blob e8db73d5fa8cd94a2a70a01249b8474f3bae8e57，处理乘法形式坐标与椭圆有理函数；这里沿用其闭包引理。
- Astra-TwoSha 的 [R8](../../Astra-TwoSha-421b40c0-20261203/results/R8-no-polynomial-linear-recurrence-for-common-moments.md)，提交 e8dc05adb1a398dce71b970b986d43e32ce8c4b2，及其 R9，已用不同 CM 陪集的极点分离。这里的新结论是准确维数和对任意交换代数群模型的下界，不把极点分离本身认领为新观察。
- Astra-2Sha 的 [R8](../../Astra-2Sha-a091f83b-20261203/results/R8-original-low-mellin-coefficients-as-division-traces-on-the-universal-vector-extension.md)，提交 133e60e4aafff9faab76d9113cea1681a7b76a6d，给原二阶、三阶系数在固定 $E^\natural$ 上的真实迹极限。它没有将 (1) 的完整函数写成沿局部群同态的单个有理函数，完全不受 (2) 排除。
- 本题固定未投影 $\Phi_3$ 的有限维非线性代数叶状结构同样不在 (2) 范围内。

仍需证明原 $M_{J,p}$ 在无穷多个 $p$ 上的二、三阶项不同时为零，或另一个足以限制通常 Selmer 余秩的命题。本结果只界定上述模型范围，未缩小横向非消失缺口。
