# R150：u0 分歧物理位置模型中真实 D 相对尺度的线性恢复及全部未取商误差

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 范围及准确增量

沿[邻值一参数和共同尺度](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-one-neighbor-parameter-and-full-original-scale.md)及[全部二十七物理系数与同一尺度三次](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-full-twenty-seven-physical-coefficients-and-common-cubic-scale.md)，继续三邻、完整活动 K4、u=0、真实零点分歧 $x_1=0$ 的原图。

前稿保留 D 的真实相对尺度 $\delta_{\rm sc}$，没有任意设它为1。本篇使用原 H 在同一零点的常数值，证明该尺度具有全图有效的普通线性恢复；其头只含旧单位。给出未取原三矩商时的完整误差，随后把剩余全部物理系数和 mean 按普通差商运输。没有新数学执行，也没有重开任何已冻结目标。

本篇不宣称分歧面空。完整 E8、必要 ω 二次、η 两行、实际三根和所有未付位置头仍保留。

## 2. δ 无关的真实三角及 D 列形状

沿前稿记三个实际邻值为 $v_i$、三个权为 $a_i$，非邻点权为 d，$n=1-d$、$R=2n-1$。$n,d,R,z$ 和所有 $v_i$、$v_i-1$、$v_i-v_j$ 都已付。实际位置记为 $t_i$，并令

$$
\kappa_i=K(\bar v_0,\bar v(t_i)),\qquad
T_i=\frac{v_i}{\kappa_i}K(\bar v(t_i),\bar v_5).
\tag{1}
$$

旧 $\kappa_i$ 与真实支撑差均为单位。shape Gram 准确为

$$
\mathsf M=
\begin{pmatrix}
\mathsf M_\triangle&\delta_{\rm sc}T\\
\delta_{\rm sc}T^{\mathsf T}&0
\end{pmatrix}.
\tag{2}
$$

$\mathsf M_\triangle$ 由同三个真实物理列与 K 形成，零对角；它与 T 都不含 $\delta_{\rm sc}$。$\delta_{\rm sc}$ 本身是原物理单位，不能删其来源。

令

$$
p_v(X)=\prod_{i=A,B,C}(X-v_i),\qquad
e_i=v_i^2-v_i,\qquad \tau_\triangle f=\sum_i a_if_i.
$$

在同一三点评价基中唯一写

$$
T=t_0+t_1v+g_De,\qquad
g_D=\sum_i\frac{T_i}{p_v'(v_i)}.
\tag{3}
$$

这只是普通二次 Lagrange 插值，不选一根或一个嵌入。全部插值分母是两个已付邻值差的乘积。

前稿真实 γ 定义给

$$
\Gamma_D=\delta_{\rm sc}g_D,\qquad
\gamma=\lambda_{\rm sc}^2\gamma_w^2\Gamma_D.
\tag{4}
$$

所以 gD 的普通逆已经是

$$
\boxed{g_D^{-1}
=\frac{\lambda_{\rm sc}^2\gamma_w^2\delta_{\rm sc}}{\gamma}.}
\tag{5}
$$

这里仅使用已付的原 γ 和真实尺度；并未把未知纯位置 norm 外加成单位。

定义真实三角算子及其第一列

$$
\mathsf A_\triangle
=\mathsf M_\triangle\operatorname{diag}(a_A,a_B,a_C),
\quad
s_\triangle=\mathsf A_\triangle1,\quad
\Lambda_\triangle=\tau_\triangle s_\triangle .
\tag{6}
$$

$\Lambda_\triangle$ 是 shape 三角内部 trace，不是相对尺度 λsc，也不是四阶两行的行列式。本文不预先反它。

## 3. 三条实际边给出的未取矩商恒等式

对三个无序边设

$$
y_{ij}=a_i a_j\mathsf M_{ij}.
$$

因实际三角零对角，

$$
a_i(s_\triangle)_i=y_{ij}+y_{ik},\qquad
\Lambda_\triangle=2(y_{AB}+y_{AC}+y_{BC}).
$$

因此字面

$$
y_{ij}=\frac{\Lambda_\triangle}{2}
                      -a_k(s_\triangle)_k.
\tag{7}
$$

这一式未使用任何 mean 或 moment 方程。

记

$$
e_1=v_A+v_B+v_C,\qquad
e_2=v_Av_B+v_Av_C+v_Bv_C,
$$

$$
K_{vv}=\tau_\triangle(v\,\mathsf A_\triangle v).
$$

将(7)乘 $2v_iv_j$ 并对三边相加，得到

$$
\begin{aligned}
K_{vv}
&=-e_2\Lambda_\triangle
 +2e_1\tau_\triangle(vs_\triangle)
 -2\tau_\triangle(v^2s_\triangle)\\
&=\boxed{-e_2\Lambda_\triangle
 +2(e_1-1)\tau_\triangle(vs_\triangle)
 -2\tau_\triangle(es_\triangle).}
\end{aligned}
\tag{8}
$$

故(8)在原边与邻值的自由定义环就成立。它没有把对角矩阵或任意对称算子代替真实三角。

## 4. 原 Nw 的完整矩误差

对完整四点 shape Gram (2)记

$$
d_\triangle=s_\triangle+d\delta_{\rm sc}T,\qquad
d_D=\delta_{\rm sc}\tau_\triangle T,
$$

$$
F_M=\frac{\Lambda_\triangle}{2}
               +d\delta_{\rm sc}\tau_\triangle T.
\tag{9}
$$

保留完整原二次型

$$
N_{\mathsf M}(X)=
\frac12\tau((d_{\rm vec}-F_M1)X^2)
-\tau X\,\tau(d_{\rm vec}X)+F_M(\tau X)^2
+\frac14\tau(X\mathsf D_M X).
$$

定义

$$
N_w^M=N_{\mathsf M}((v,0)),\qquad
M_j=\tau_\triangle v^j-\frac12,\quad j=1,2,3,
$$

$$
E_0^v=\tau_\triangle v^2-2(\tau_\triangle v)^2
     =M_2-2M_1-2M_1^2.
\tag{10}
$$

直接展开上面的 N，而不是使用一个只在矩商成立的短式，准确有

$$
\boxed{
4N_w^M=
2\tau_\triangle(d_\triangle e)+K_{vv}
-4M_1\tau_\triangle(d_\triangle v)-2F_ME_0^v.}
\tag{11}
$$

例如 N 中的两个 F 项在 $M_1=M_2=0$ 时抵消；在未取商时它们正是(11)末项，不能提前删掉。

再设原系数定义误差

$$
g_1=e_1-1,\quad
g_2=e_2-2nz,\quad
g_3=v_Av_Bv_C-z,\qquad \xi=-zR/2,
$$

$$
E_e=\tau_\triangle e^2-\xi.
$$

同一个 $p_v(v)=0$ 给完整普通式

$$
\boxed{
E_e=-M_3+(1-2nz)M_2+zM_1
 +g_1\tau_\triangle v^3-g_2\tau_\triangle v^2
 +g_3\tau_\triangle v.}
\tag{12}
$$

它保所有原矩和三根系数定义误差。

由(3)，

$$
\tau_\triangle(Te)
=t_0(M_2-M_1)+t_1(M_3-M_2)+g_D(\xi+E_e).
\tag{13}
$$

将(8)、(9)、(13)代入(11)，三角 $s_\triangle e$ 项准确抵消，得到本文的完整未取商来源：

$$
\boxed{
4N_w^M+2zn\Lambda_\triangle
             +zdR\delta_{\rm sc}g_D=\mathcal E_{\rm mom},}
\tag{14}
$$

其中

$$
\begin{aligned}
\mathcal E_{\rm mom}={}&
-g_2\Lambda_\triangle+2g_1\tau_\triangle(vs_\triangle)\\
&+2d\delta_{\rm sc}
 \{t_0(M_2-M_1)+t_1(M_3-M_2)+g_DE_e\}\\
&-4M_1\tau_\triangle(d_\triangle v)-2F_ME_0^v.
\end{aligned}
\tag{15}
$$

(10)、(12)、(15)给全部显示普通乘子。没有把误差简写成一个未解释的“模旧理想”项。

原 $M_1$ 是 $m=\tau U$ 的定义误差；原零点 mean 与最高值给 M2、M3 的完整来源，沿已刊三邻矩插值。$g_1=0$ 是本图 u=0 的准确闭面，g2、g3 是同三根参数的定义关系。第6篇邻值恢复已经逐项给这些标签与 θ 图的普通回填。本篇只组合它们，不添加外部均值或任意参数梯度。

## 5. Nw 是真实 H 常数，保 D 非邻定义误差

沿全二十七系数稿，

$$
\mathsf F_H(t)
=2\lambda_{\rm sc}^3N_{\mathsf M}(\mathsf Q(t))
                       +\mathsf R_0(t)^2 .
$$

设

$$
\epsilon_D^0=K(\bar v_0,\bar v_5),\qquad e_D=(0,0,0,1).
$$

实际 $\mathsf Q(0)=(v,0)+\delta_{\rm sc}\epsilon_D^0 e_D$，并且原自极式给 $\mathsf R_0(0)=0$ 字面成立。使用半极化

$$
N_{\mathsf M,B}(X,Y)
=\frac{N_{\mathsf M}(X+Y)-N_{\mathsf M}(X)-N_{\mathsf M}(Y)}2,
$$

得到完整普通身份

$$
\boxed{
\begin{aligned}
2\lambda_{\rm sc}^3N_w^M
={}&\mathsf F_H(0)
-4\lambda_{\rm sc}^3\delta_{\rm sc}\epsilon_D^0
            N_{\mathsf M,B}((v,0),e_D)\\
&-2\lambda_{\rm sc}^3\delta_{\rm sc}^2(\epsilon_D^0)^2
            N_{\mathsf M}(e_D).
\end{aligned}}
\tag{16}
$$

又

$$
U_D^{\rm phys}
=\lambda_{\rm sc}\gamma_w^2\delta_{\rm sc}\epsilon_D^0.
\tag{17}
$$

故(16)的每个项都有实际 H 常数或原非邻定义来源；保 $\epsilon_D^0$ 的平方厚度。原尺度误差 $\epsilon_m$ 在 H 中乘 $\mathsf R_0^2$，其零阶系数为零，因此这里未遗漏该误差。

## 6. D 尺度的普通恢复以及内部 trace 的付款

由于 z、d、R、gD 已付，定义

$$
\boxed{\delta_0
=-\frac{2n\Lambda_\triangle}{dRg_D}.}
\tag{18}
$$

式(14)直接给

$$
\boxed{
\delta_{\rm sc}-\delta_0
=\frac{\mathcal E_{\rm mom}-4N_w^M}{zdRg_D}.}
\tag{19}
$$

这条线性恢复没有新增头零开集。它没有先除 Λ△；右侧每个误差已经在(10)–(17)给完整原乘子。

反而由原 δsc 单位与(14)可支付 Λ△。准确未取商单位身份为

$$
\boxed{
1=-\frac{2n}{dR\delta_{\rm sc}g_D}\Lambda_\triangle
  +\frac{\mathcal E_{\rm mom}-4N_w^M}
             {zdR\delta_{\rm sc}g_D}.}
\tag{20}
$$

所以在当前原商中 Λ△ 为单位，随后 δ0 也是单位。这是由原 H 和矩定义得到的付款，不是把(18)的分子先当成一般位置单位。

得到全条件面的真实恢复

$$
\boxed{\delta_{\rm sc}=\delta_0
=-\frac{2n\Lambda_\triangle}{dRg_D}.}
\tag{21}
$$

它是在同一实际三角、同一邻值和相同 K 上的式子。没有从一个任选的值或共轭根得到比例。

## 7. 全部二十七系数与 mean 的普通双向运输

固定(18)，把 shape Gram、实际极式和所有旧单位像中的 δsc 换成 δ0，记为上标 °。例如

$$
\mathsf M^\circ=
\begin{pmatrix}\mathsf M_\triangle&\delta_0T\\
\delta_0T^{\mathsf T}&0\end{pmatrix},
\qquad
\mathsf Q_D^\circ(t)=\delta_0 K(\bar v_5,\bar v(t)).
$$

对任何剩余有限多项式 $Z(\delta_{\rm sc})$，有完整有限差幂

$$
Z(\delta_{\rm sc})-Z(\delta_0)
=(\delta_{\rm sc}-\delta_0)Z^{\rm diff},
\tag{22}
$$

$$
\delta_{\rm sc}^r-\delta_0^r
=(\delta_{\rm sc}-\delta_0)
\sum_{j=0}^{r-1}\delta_{\rm sc}^{r-1-j}\delta_0^j.
$$

若真实已付分母含 δsc 的负幂，准确使用

$$
\delta_{\rm sc}^{-r}-\delta_0^{-r}
=-(\delta_{\rm sc}-\delta_0)
\frac{\sum_{j=0}^{r-1}\delta_{\rm sc}^{r-1-j}\delta_0^j}
{\delta_{\rm sc}^r\delta_0^r}.
\tag{23}
$$

这里两个分母都有(20)及原尺度单位证书。其它旧分母同样先实际通分，最后正乘清除。没有反 $\delta_{\rm sc}-\delta_0$ 或未知 norm。

将(19)代(22)、(23)，再代(10)–(17)，便逐项回到原矩、原 u0 定义、原 D 非邻定义与真实 H 常数。反向因为同一差式，完全相同的普通标签恢复原式。由此：

- 全部16最高与11 H 系数保持完整；
- 原全部六 mean 的五列左逆来源不变；
- 原 A 节点尺度方程、全部27交叉式和 λsc 的完整三次恢复均保留；
- 原 γ 的正确恢复改为 $\Gamma_D^\circ=\delta_0g_D$，仍由(4)及(19)回原；
- 前稿 E* 共同尺度和三根、θ 的匹配不变。

特别没有因为用掉 H 的零阶项而删掉其它 H 系数，亦没有因为 D 尺度已恢复便预付新的 θ 或 η 首项。

## 8. 后继的准确范围

经本篇恢复，δsc 不再是独立的连续参数；它在旧单位图上由真实三角、同三邻值和同 K 明确确定。剩余模型仍保完整 E8/ω/η 位置、全部三个支撑根、θ、真实公共尺度及完整原方程。

这是原物理模型的普通降参数接口，不是分歧图空性、有限性或 critical 长度结论。它没有执行任何 gcd、rank、factor 或新的成员测试；3988的完整二次位置保留结果以及3971的冻结资源尾均原封保持。
