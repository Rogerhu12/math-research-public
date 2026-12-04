# 原问题的剩余命题

设 $A_{d,p}=\Sha(E_d/\mathbf Q)[p^\infty]$，$d\in\{137,219\}$，取通常 Kummer 局部条件。令 $s_{d,p}=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E_d/\mathbf Q)$。由通常 Kummer 正合列及已知秩二，$A_{d,p}$ 有限当且仅当 $s_{d,p}=2$。

1. **主命题（未证）**：对每个有限素集 $S$，存在 $p\notin S$ 及 $d\in\{137,219\}$ 使 $s_{d,p}=2$。若成立，两条固定曲线中的某一条在无穷多个 $p$ 成功。
2. **同一曲线的余有限消失（未证）**：存在上述同一 $d$ 与有限素集 $T$，使 $p\notin T$ 时 $\Sha(E_d/\mathbf Q)[p]=0$。一个 $p$ 主挠群若非零必有 $p$ 阶元，故此式等价于 $T$ 外 $A_{d,p}=0$。
3. **整个群的剩余条件（未证）**：对第 2 项的同一 $d$ 与每个 $p\in T$，仍须证明 $A_{d,p}$ 有限。整个 $\Sha$ 为挠群，第 2、3 项合起来才推出它有限。

## 当前优先处理的同调类

令 $A=137\cdot219=30003$，$n_q=(q-1)/2$。对良素数 $q\equiv3\pmod 8$，记 $k_q(a)$ 为 $a$ 在 $\mathbf F_q^\times/\{\pm1\}$ 对某生成元的指标。固定两个原始二次特征的判别式 $137,-219$。真正的绝对类为

$$
C_q=\sum_{a\in(\mathbf Z/Aq)^\times}
\bigl(\chi_{137}(a)+\chi_{-219}(a)\bigr)
\binom{k_q(a)}2\{\infty,a/(Aq)\}
\in H_1(X_0(32)(\mathbf C),\mathbf Z/n_q).
$$

**已证输入。** #52 R31、R37、R39 已处理绝对边界、复共轭正负分量、旧导子 Euler 因子与有限层通常 Selmer 的比较。除固定素集 $S_0$ 外，对分裂的 $p^j\Vert n_q$，若 $C_q$ 的 $p$ 分量阶为 $p^e$、$e>0$，则某条原曲线有 $A_{d,p}$ 有限且 $v_p(\#A_{d,p})\le j-e$。[原绝对比较](../Astra-ShaPair-94578025-20261204/results/R39-sifted-inert-auxiliaries-and-the-full-odd-modulus-cycle.md) · [通常 Selmer 的 Fitting 理想](../Astra-ShaPair-94578025-20261204/results/R37-original-finite-mazur-tate-and-the-usual-selmer-fitting-ideal.md)

**一条仍开放的充分命题。** 对每个有限 $S\supset S_0$，存在 $q=1+x^2+y^2$，$(x,y)=1$，且 $q\equiv-1\pmod{\prod_{r\in S,\ r\text{ 奇}}r}$，使 $C_q\ne0$。#52 R39 已给这个筛族 $\gg_S X/(\log X)^{3/2}$ 的计数。这一命题可以在得到一个非零同调类之后再选研究素数。

**可在单一固定族上攻阶数问题。** 固定 $S=S_0$，上族中还可取 $n_q$ 无平方因子，仍有同阶数量下界。Fuchs–Hsu–Rickards–Schindler–Stange，*Primes represented by shifted quadratic forms: on primitivity and congruence classes*，2026，§3.1 的 $S_{\rm sq}$ 及 Proposition 3.8，取 $A=B=1$、形式 $x^2+y^2$、判别式 $-4$，模数为 $S_0$ 中奇素数之积、剩余类 $-1$。原文条件 $(A,B)=1$、$(m,2DB)=(l,m)=(l-A,m)=1$ 及 $D\not\equiv5\pmod 8$ 均成立。该属只有此一个类，故原始表示给 $(x,y)=1$；$x,y$ 同奇，且 $3\nmid x^2+y^2$。$q-1$ 在 $2,3$ 外无平方因子且 $v_2(q-1)=1$，故 $n_q$ 无平方因子，其每个素因子均在 $S_0$ 外且为 $1\bmod4$。在这一固定族上，若 $\operatorname{ord}(C_q)$ 无界，则这些阶拥有无穷多个不同素因子。反之，若只有有限多个因子，各阶均整除它们的乘积。此族任一非零 $p$ 分量都满足 $j=e=1$，可得某条原曲线的 $A_{d,p}=0$。无界性尚未证明，且这里不声称它是主命题的必要条件。[筛法原文](https://www.math.ucdavis.edu/~efuchs/PrimitiveShiftedPrimes.pdf)

## 从其他路线能够使用什么

- #52 R36 对每个固定 $p$ 构造辅助素数，使真迹核的通常 Selmer 长度恰为 $t_d=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q)$，原实范数达到由 $t_d$ 决定的最小值。两条曲线的 $t_d$ 仍未知。即使所有阶 $p$ 特征中央值非零，也不能凭此判定增广理想 $I^2/I^3$ 中的原类。
- #53 R28、R31 给出真正的 Shimizu、Brandt 配权系数；完整回退项有精确抵消，局部非零样本不足以控制全投影。#55 R35–R37 给原 Selmer 上界接口和伴随整基上的平方恒等式，原增广一次坐标仍未掌握。这些模型没有给第 1 项的新无限素集。
- #14、#16 的已登记结果区分固定导子与变动权、普通与超奇异支以及给定特征处的真读数。母题 R1122 的变动辅助簇可有有限主群，其大小仍依赖 $\dim_{\mathbf F_p}\Sha(E_{137}/\mathbf Q)[p]$。私有课题 19 份交接主要研究正负号 $E_{34}$ 与正号 $E_{39}$；其原有标量和有限素数证书不移植到两条原曲线。
- 逐个模符号的剩余等分布、中心扭曲值非零、变导子高层非零，都不直接检验 $C_q$。例如 Constantinescu–Nordentoft，*Residual distribution of modular symbols*，研究对分母取平均时各分数的模符号分布；此处每个 $q$ 先要把所有 $a$ 用随 $q$ 改变的离散对数二次权求和，再确定其剩余类。一个真进展应控制此加权和的阶，或独立给出第 1 项的通常余秩上界。[等分布原文](https://petruconstantinescu.github.io/Residual_Distribution.pdf)
