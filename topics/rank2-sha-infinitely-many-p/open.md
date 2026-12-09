# 原曲线通常主部的无穷素数问题

设 $D:y^2=x^3-648,\ D':y^2=x^3-200,\ C:y^2=x^3+225$。三条曲线的有理秩均为二。目标是证明一条固定曲线对无穷多个不同素数 $p$ 有整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。固定有限族中每次至少一条通过检验也足够。目前已证 $D$ 在 $5,7,11,13$ 处、$D'$ 在 $7,11,13$ 处满足通常有限性；另有 $C$ 在 $89$ 处的整个通常主部为零；这些仍只是有限个研究素数。[小素数证明](results/R1387-a-four-zero-bound-for-the-full-cubic-packet-and-the-usual-primary-groups-at-five-and-seven.md)

完整历史已保存于 [截至R1533的原问题页](open-through-r1533-20261209.md)。下列只列当前原构造与其尚缺的横向输入；历史中的未决命题均保留。

## R1534–R1537：原类群、固定整性与真实有理操作

### 同一原导数的类群读取

R1534 把原完整 Robert 单位真正 norm 到 $F_n=K(E[p^n])D_n$，保持旧位区分和原 $\chi,j$。原两个权在单位饱和商中给出 $\mathcal O/p^n\oplus\mathcal O/p^{h_n}$，$h_n=\min(n,v_p(d_p))$。对同一 wild 群只作 $p'$ tame Möbius 组合，真实本原类数满足 $k_n\ge2(n+h_n)$。更精确的实际评价理想在双数环上是
$$
\operatorname{Fitt}_0\!\left(A_n\otimes_\Theta
  (\mathcal O/p^n)[\varepsilon]/\varepsilon^2\right)
       =(p^{h_n}\varepsilon).
$$
这里用原 Robert/Rubin–Stark 系统的 Fitting 等号，未将单位总指数擅换成类群逐因子。

在较小的 $V_n=K(E[p^n])$ 上，物理商
$$
C_n=(\mathcal O/p^n)\otimes_{\mathbf Z[\operatorname{Gal}(V_n/K)],\psi_n}
                 \operatorname{Cl}(V_n)
 \simeq(\mathcal O/p^n)^{1+b_p}\oplus D_p[p^n]
$$
对偶于实际严格 Selmer；$b_p$ 是通常 Sha 的余秩，正时为偶数。因此存在一层的 $\operatorname{Fitt}^1(C_n)\ne0$、$\operatorname{Fitt}^2(C_n)\ne0$、或 $\operatorname{length}C_n<3n$ 均等价于整个通常主部有限。有限时稳定的一阶 Fitting 理想是 $(p^{m_p+\log_p\#\Sha})$。**继续求无穷研究素数上的实际长度或理想上界。**[R1534](results/R1534-the-original-robert-derivative-in-the-global-unit-lattice-and-the-primitive-class-group.md)

R1537 已把这些类群商与同一原辅助素数接上。对完整原条件且 Weil 配对 $b_q$ 为单位的 $q=\mathfrak l\bar{\mathfrak l}$，删去一轨恰剥去 $C_n$ 的最长自由因子；充分深层
$$
\operatorname{Fitt}_0 C_n(\mathfrak l)
 =\operatorname{Fitt}_1 C_n=(p^{m_p}d_q^2).
$$
反向尺度来自 R1452 原 Robert 系统的 Fitting 等号，未使用 R1521 必要下界代替。设 $a_1\ge a_2\ge\cdots$ 为原 elementary-divisor 长度，则保留全部旧位、Weil 标记后，两轨的实际最小剩余长度为 $\sum_{i\ge3}a_i$，且每个固定 $p,n$ 都有正密度 $q$ 达成。**尚须无穷研究 $p$ 使某层该最小值小于 $n$；辅助 $q$ 的正密度没有证明这件事。**[R1537](results/R1537-the-original-horizontal-symbol-and-the-largest-division-field-class-group-factors.md)

### 去掉生成假设的固定方程

R1535 用同一原 $G$ 建立固定的两变量 Gauss 方程，特征值为
$$
\tau_n(Z,W)=\sum_{a\ge1,b\ge0} Z^aW^b
 ((a+b\delta)^n-1)^4((a+1+b\delta)^n-1)^4.
$$
在每个充分大的 ordinary $p$，其原 Néron 解整当且仅当 $C_p(X)\in X^4I[[X]]$；不需 Artin 生成或非 Wieferich 假设。inert 位的半径损失为 $O(p^{-2})$，可求和。固定参数邻域中，复加法解是 $1/8$ 阶整函数。另一个固定 Bernoulli 标量解也有同一原整性等价，但为四阶 Gevrey，复半径为零。

真实水平分母已经量化：$W=0$ 后本原分子的 Mahler 高度是 $8n\log n+O(n)$；有理特化后至少 $7n\log n$ 不能被原系数分子吸收。在 $Z=1/2$ 的同一原 Néron 解中，确已证明无穷不同的非整素数，但未限定 ordinary 或原 tame 指数，仍不能算作 Sha 的无穷证书。泛参数竖直整性加复低阶增长本身不足：$\sum z^n/\prod_{j=1}^n(Z-j)^8$ 是明确反例。**继续去除移动水平分母、保留原 ordinary 四阶零，并证明原检测的非整素数无穷。**[R1535及补证](results/R1535-two-fixed-tests-for-the-fourth-order-zero-of-the-original-ordinary-mellin-transform.md)

### 固定三曲线操作的完整边界

R1536 在 $\pi_{1296}$ 上保留 $(-648,-2592)$、$(2500,225)$、$(-200,-180000)$ 的实际三条线，取 $q=(1+j(4+\delta))\delta$，$q^2=-60$。两条原投影平方权分别 $1/240,1/720$。所有 $2,3,5$ 位互补角色及正规化子的 $19$ 位真轴均已保留；六维算子空间满足 $W^\dagger W=I-T^2$，加正规化子后是十二维。某些固定 old 射线上移动质量和未中心化一阶对数确实非零，但其中心化右端为零；任意三条互补读数仍能延拓到这套完整关系。**该有理对合与正规化子不强制三条 native 导数之一非零；继续换全局输入，勿再次删去参考项重复此路线。**[R1536](results/R1536-a-rational-involution-and-its-full-centered-system-on-three-native-toric-lines.md)

## 此前仍可继续的原输入

此前所有入口、精确公式与未证处逐字保存在 [截至R1533的完整问题页](open-through-r1533-20261209.md)，并沿其归档链读取更早记录。当前还可直接推进：

- R1532 的同一四次 CM 表示及超奇异完整角系数恒等式：已支付全部 Euler、旧位和换坐标项；非零移动质量之外的混合项尚未控制。
- R1524、R1528 的三个固定四次有理映射和六种固定有理函数，读取原 $T_p\bmod p^4$；截断 Abel 对数的三层边界仍待无穷 $p$ 非消。
- R1531 的原完整角权 Fourier 自对偶与固定 Kronecker 加法矩阵：低层修正已精确消去，不能把其首层常数亏直接当作原深层导数非零。
- R1527、R1529 的两个固定 Mordell–Weil 端点与完整原 Robert 数组：联合除点域及真高阶 Kummer 商已构造，非挠端点的额外 ramification 尚须接回原纯挠判据。
- R1518、R1521 的深层原有限符号：任何有限非零估值足够，但须在无穷不同 study primes 上找到实际违反强迫整除的读数。
- R1494 的真实全局 Robert 导数及原严格 Mordell–Weil 线，其系数仍待跨 $p$ 非零。R1484 已证每个充分大 ordinary $p$ 的原 Mordell–Weil 混合高度非退化；这没有排除整个 compact Selmer 中额外的 Sha 方向，勿重复证明该较小高度结论。

所有结论以整个通常主部为准；固定有限个已证素数、固定 $p$ 的辅助素数无穷、别的端点或别的角色非零，均未满足主题完成标准。原结果及全部证明见 [结果索引](results.md)；更细的未证命题见 [GAPS](GAPS.md)。
