# R267 附录：原字符的双向交换单位费用与增长阶相位根列的完整排除

日期：2026-11-29（Asia/Taipei）。会话：Astra-ISP-8542378f-20261127，stable_kernel_return。AI-assisted，GPT-6 Astra Pro。

**状态：已证明。** 本文为每个原有限 dyadic 字符构造实际有界交换单位，并支付两个方向的范数。对明确的低频 primitive 字符，该费用与字符阶数无关。因此前稿增长阶字符所留下的平方根复交叉项，可以由同一个实际单位整体控制。另给原正族的最后一列、最后三叶下界，扩大可支付的字符深度。没有把任意 primitive 奇次幂认作同一低频常数。

## 1. 原有限字符的实际单位

固定原 Haar 尾 $C=A^{(m_0)}$。沿用原权 $a_j$、$\beta_n=\|C^n\|$，置

$$
N_j=C^{2^j}/\beta_{2^j},\qquad \eta_j=a_{j+1}/a_j.
$$

[R13 的无进位乘法](R13-all-normalized-powers-and-binary-cluster-set.md) 与一个整周期直接给

$$
\beta_{\sum_{j\in S}2^j}=\prod_{j\in S}\beta_{2^j},\qquad
N_j^2=\eta_jN_{j+1},\qquad
\|N_j\|\le1.
\tag{1}
$$

原权还给 $\eta_j\le e^{-770\,16^j}$。特别 $\eta_j<1/3$ 且
$6\sum_j\eta_j<1$。

固定 $L\ge1$、$D=2^L$ 和 $\zeta^D=1$，令
$\chi_\zeta(y)=\zeta^{-(y\bmod D)}$。定义原多项式

$$
J_L(z)=\sum_{i=0}^{D-1}z^i/\beta_i,\qquad
J_{L,\zeta}(z)=\sum_{i=0}^{D-1}\zeta^{-i}z^i/\beta_i.
$$

(1) 使它们准确分解为

$$
J_L(C)=\prod_{j<L}(I+N_j),\qquad
J_{L,\zeta}(C)=\prod_{j<L}(I+z_jN_j),
\quad z_j=\zeta^{-2^j}.
\tag{2}
$$

所有因子均为实际可逆元。置

$$
H_{L,\zeta}=J_{L,\zeta}(C)J_L(C)^{-1}\in
\overline{\mathbb C[I,C]}^{\|\cdot\|}.
\tag{3}
$$

原标准柱 $e_i^{(L)}=\sqrt D\,\mathbf1_{\{y\bmod D=i\}}$ 满足
$C^ie_0^{(L)}=\beta_i e_i^{(L)}$（$i<D$）。因此

$$
J_L(C)e_0^{(L)}=\sqrt D\,\Omega,\qquad
J_{L,\zeta}(C)e_0^{(L)}=\sqrt D\,\chi_\zeta,
\qquad
\boxed{H_{L,\zeta}\Omega=\chi_\zeta.}
\tag{4}
$$

这不是仅由循环性选取一个未计费用的近似多项式。

## 2. 双向费用及低频 primitive 的统一常数

对 $|z|=1$，(1) 给

$$
(I+zN_j)^{-1}=(I-zN_j)(I-z^2N_j^2)^{-1},
$$

$$
\|N_j(I+zN_j)^{-1}\|
\le1+\frac{2\eta_j}{1-\eta_j}
\le1+3\eta_j.
\tag{5}
$$

(3) 的逐因子及其逆准确为

$$
(I+z_jN_j)(I+N_j)^{-1}
=I+(z_j-1)N_j(I+N_j)^{-1},
$$

$$
(I+N_j)(I+z_jN_j)^{-1}
=I+(1-z_j)N_j(I+z_jN_j)^{-1}.
$$

故同一真实单位的两个方向都满足

$$
\boxed{\displaystyle
\|H_{L,\zeta}^{\pm1}\|
\le \exp\!\left(\sum_{j<L}|1-\zeta^{2^j}|(1+3\eta_j)\right).}
\tag{6}
$$

另一个方便的全字符粗界由
$\|(I+zN_j)^{-1}\|\le2/(1-\eta_j)$ 得到：

$$
\boxed{\|H_{L,\zeta}^{\pm1}\|\le2\,4^L.}
\tag{7}
$$

这里用 $\prod_j(1-\eta_j)\ge1-\sum_j\eta_j>1/2$。

对于明确的低频 primitive 选择
$\zeta=\exp(2\pi i/2^L)$，或其共轭，

$$
\sum_{j<L}|1-\zeta^{2^j}|
\le2\pi\sum_{j<L}2^{j-L}<2\pi.
$$

于是有与 $L$ 无关的两向界

$$
\boxed{\|H_{L,\zeta}^{\pm1}\|<e^{2\pi+1}.}
\tag{8}
$$

不能把 (8) 直接扩大到任意随 $L$ 变化的奇次幂
$\exp(2\pi i k_L/2^L)$；一般情形应保留 (6) 或 (7)。

每个 $X\in C'$ 都与 (3) 及其逆交换。因此 (4) 给实际列的双向比较

$$
\boxed{\displaystyle
\|H_{L,\zeta}^{-1}\|^{-1}\|X\Omega\|
\le\|X\chi_\zeta\|
\le\|H_{L,\zeta}\|\|X\Omega\|.}
\tag{9}
$$

(9) 同样适用于随 $L$ 变化、范数没有统一界的 $X$。

## 3. 当前 primitive $2D_n$ 来源的根列已完整关闭

取[正族原平方因子稿](R267-appendix-moving-inverse-cost-and-variable-odd-square-factor-column-divergence.md)的

$$
F_n=\frac2{q_n+2}\sum_{j=m_n}^{m_n+q_n-1}N_j,\qquad
D_n=2^{m_n},\qquad v_n=2r_n+1<D_n,
$$

$$
Z_n=(1-\delta_n)F_n+\delta_n C^{v_n}/\beta_{v_n},
\qquad
Y_n=C^{r_n+1}\bigl(C^{-v_n}Z_n\bigr)^{1/2},
\tag{10}
$$

其中 $m_n\ge1$、$q_n\to\infty$、$0<\delta_n\to0$，平方根取准确解析单位芽。$F_n$ 是真实收缩且强*趋 $I$。若 $m_n$ 没有趋无穷，对任意固定低位柱，先删至多固定个低位项，其范数费用为 $O(1/q_n)$；余下高位的原列估计仍给强*收敛。因此这些假设也允许固定起点、不断加长的重叠块。

前稿已证明 $\|Y_n\Omega\|\to\infty$。对
$\zeta_n=\exp(\pi i/D_n)$、$\chi_n(y)=\zeta_n^{-(y\bmod2D_n)}$，取
$L=m_n+1$ 代入 (8)–(9)，立即得到

$$
\boxed{\|Y_n\chi_n\|
\ge e^{-(2\pi+1)}\|Y_n\Omega\|\longrightarrow\infty.}
\tag{11}
$$

[增长阶字符稿](R267-appendix-modulus-convergent-inverse-cost-and-growing-character-square-source.md) 的准确共轭来源为

$$
\widetilde F_n=F_n-\frac4{q_n+2}N_{m_n},\qquad
\widetilde Z_n=Z_n(\zeta_n C),
\qquad
\widetilde Y_n=\zeta_n^{-1/2}Y_n(\zeta_n C).
$$

它满足 $\|\widetilde Z_n\|\le1$、
$\widetilde Y_n^2=C\widetilde Z_n\to C$ 强*，并且
$\|\widetilde Y_n\Omega\|=\|Y_n\chi_n\|$。所以

$$
\boxed{\|\widetilde Y_n\Omega\|\longrightarrow\infty.}
\tag{12}
$$

这次根列结论来自 (9) 的同一有界单位，不是把前稿的
$\|C^{-r_n}F_n\chi_n\|$ 下界误传给平方根级数。

## 4. 原最后列与三叶的明确下界

以下补充使一般字符的非统一费用也可支付。记
$J=m+q-1$、$D=2^m$、$v=2r+1<D$、$c=a_0$，并省去下标 $n$。
令 $e_+=\sqrt2\,\mathbf1_{\{y\bmod2=0\}}$，固定

$$
F_+=\sqrt2(I+C/c)^{-1},\qquad F_+\Omega=e_+,\qquad
C_0=\|F_+\|<\infty.
\tag{13}
$$

### 4.1 $r\ge1$ 的真实最后列

正族奇项投影给

$$
\|Ye_+\|\ge
\frac{1-\delta}{2\sqrt\delta}\sqrt{\beta_v}\,
\|C^{-r}Fe_+\|.
$$

$F$ 的系数非负，故可只保最后一项
$2N_J/(q+2)$。在实际输出柱
$y\bmod2^J=2^J-r$ 上，$C^{2^J-r}e_+$ 的值为
$\sqrt2\,\beta_{2^J-r}$。这个路径在低 $J$ 位内，完全保留尾坐标。
最后 $r$ 个权包含 $a_J$、其余均不超过一，因而

$$
\frac{\beta_{2^J-r}}{\beta_{2^J}}\ge a_J^{-1}.
$$

忽略一个有利的 $\sqrt2$ 后得到

$$
\boxed{\displaystyle
\|Y\Omega\|\ge
\frac{1-\delta}{C_0\sqrt\delta(q+2)}
\sqrt{\beta_v}\,a_J^{-1}\,2^{-J/2}
\quad(r\ge1).}
\tag{14}
$$

### 4.2 $r=0$ 的真实三叶

此时 $v=1$。奇项投影内还可保留 $k=3$ 项，其准确系数为

$$
\frac{c^{5/2}(1-\delta)^3}{16\delta^{5/2}}\,C^{-2}F^3.
$$

对 $q\ge3$，用三个不同的末位
$i=J-2,j=J-1,k=J$。正系数展开给

$$
F^3\ge_{\mathrm{cone}}
6\left(\frac2{q+2}\right)^3N_iN_jN_k.
$$

置 $b=2^{J-2}+2^{J-1}+2^J<2^{J+1}$。无进位公式与最后两个实际权给

$$
N_iN_jN_k=C^b/\beta_b,\qquad
\frac{\beta_{b-2}}{\beta_b}=\frac1{c\,a_{J-2}}.
$$

在柱 $y\bmod2^{J+1}=b-2$ 上，输入仍为首位偶柱；实际范数至少为
$\beta_{b-2}2^{-(J+1)/2}$。因此

$$
\boxed{\displaystyle
\|Y\Omega\|\ge
\frac{3(1-\delta)^3c^{3/2}}
{C_0\delta^{5/2}(q+2)^3}
a_{J-2}^{-1}\,2^{-(J+1)/2}
\quad(r=0,\ q\ge3).}
\tag{15}
$$

所有逆均是已经整除的有限多项式；没有取三个相同末位而漏掉 carry，也没有把物理柱的测度因子删掉。

## 5. 更宽但仍明确的相位深度

对原权，$\log a_j^{-1}=(280/3)16^{m_0+j}+O_{m_0}(8^j)$。又有
$-\log\beta_v\le500\,16^{m_0}v^4\le500\,16^{m_0+m}$。
令 $q_n\to\infty$，则 (14)、(15) 给一个只依赖 $m_0$ 的常数 $b>0$，使全部充分大的 $n$ 满足

$$
\log\|Y_n\Omega\|\ge b\,16^{J_n-2},
\qquad J_n=m_n+q_n-1.
\tag{16}
$$

这里 $\delta_n\to0$ 的负幂只改善下界；最终 $1-\delta_n\ge1/2$。在 $r_n\ge1$ 的支上，$16^{m_n}$ 损失因
$J_n-m_n=q_n-1\to\infty$ 而被主项吸收；$r_n=0$ 用 (15)。

因此，对于任意 dyadic 字符 $\chi_n$，若可取其深度 $L_n$ 使

$$
L_n=o(16^{J_n-2}),
\tag{17}
$$

则 (7)、(9)、(16) 给 $\|Y_n\chi_n\|\to\infty$。若相应共轭的
$Z_n(\zeta_n C)$ 还满足所需强*趋 $I$，其真实根真空列同样发散。对任意相位并不自动附加这个强*断言。

## 6. 剩余范围

当前低频 primitive 增长阶字符及其准确一项翻号平方族已全闭；不再把它列为待付的复交叉项。更一般字符保留 (6)、(7)、(17) 的实际费用条件。

本文没有排掉超出这些预算的相位选择、不能由这种有限字符单位控制的无限耦合来源，或一般带符号的非共轭因子。既有 R16 的复杂无限乘积向量循环性，也不自动给它们的根列费用。普通 ISP 及原真正稳定闭根来源继续开放。
