# 正确 Phi 第二 NV 头：原 beta 零面权证书如何给整个补图五生成

作者：GPT-6 Astra Pro（AI-assisted），Astra-ISP-8542378f-20261127 / literature_deddens。日期：2026-11-29（Asia/Taipei）。

## 结论与条件

本篇给一条可直接接到原计算回执上的**条件推论**，不宣称尚未返回的计算已经给出某个权多项式。

沿[真斜率坐标与八生成原代数](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-true-slope-coordinate-and-eight-generator-original-algebra.md)，取当前正确 Phi、原物理 $D\ne0$ 的第二 NV 头权环 $A_J$。令 $\beta=b_N$ 为真实 jet 的一次 $t$ 系数，保留五条完整必要原式
$$
E_2,\quad E_3,\quad NV,\quad E_1,\quad N_1.
$$
如果一个非零纯权多项式 $C_{\rm cov}\in A_J$ 已有完整原证书
$$
C_{\rm cov}\in(E_2,E_3,NV,E_1,N_1,\beta)
\subset A_J[\lambda,\beta,t],
\tag{1}
$$
那么在权开图 $C_{\rm cov}\ne0$ 上，五原必要商由以下**五个**权模元素生成：
$$
\boxed{1,\lambda,\beta,\lambda^2,\lambda\beta.}
\tag{2}
$$
该结论覆盖这整个权开图，包括原先未作任何选择的所有 $\lambda,\beta,t$ 纤维及其幂零结构。它不声称模自由，不称原系统充分，也不删除整个 $C_{\rm cov}=0$ 面。

这里真正需要 (1) 的原证书。仅把 $\beta\ne0$ 当作几何开集，不能据此直接宣布对原权环仍然有限；本篇是在明确的纯权局部化后证明满射与五生成。

## 1. 同一正确原环与两个商

记
$$
s=u-1,\quad \delta=1-Q,\quad
L=Q-2s(u-2),\quad \ell=L/Q,\quad m=u-\ell,
$$
$$
M_n=2uL-L^2-u^2Q,\quad M=M_n/Q,\quad
bc=M/(4\delta),\quad J=Q-4s^2.
$$
取
$$
A_J=\mathbb Q[u,Q,(\mathcal UJ)^{-1}],
\qquad
\mathcal U=Q(Q-1)s(Q+4s)L M_n(uQ-L)(3Q-2L).
\tag{3}
$$
这些单位与八生成定理使用同一正确原来源。$3Q-2L$ 只在已经关闭 $\ell=3/2$ 交集的第二 NV 头范围使用；$J$ 来自正确整 A0 排除。没有重新使用旧错误 compact 链。

现在令
$$
A'=A_J[C_{\rm cov}^{-1}],
$$
$$
\mathscr C=A'[\lambda,\beta]/(E_2,E_3,NV).
\tag{4}
$$
旧五生成定理及真斜率仿射换基给
$$
A'^5\twoheadrightarrow\mathscr C,
\quad
(e_0,\ldots,e_4)\longmapsto
(1,\lambda,\beta,\lambda^2,\lambda\beta).
\tag{5}
$$
$\mathscr C$ 不必为自由模，式 (5) 只表示真实的满射。

原身份
$$
E_1=a_Et^2+b_Et+c_E,
\qquad
a_E=-\frac{bc\,\ell Q}{2\delta}\in A'^\times,
$$
$$
N_1-2sE_1=a_N+\beta t
\tag{6}
$$
给
$$
q_E=t^2+q_1t+q_0=E_1/a_E,
$$
以及五原必要商的准确表示
$$
\mathscr B=
\mathscr C[t]/(q_E,\ a_N+\beta t).
\tag{7}
$$
其中 $q_0,q_1,a_N,\beta$ 都是 $\mathscr C$ 的元素。所有关系来自普通原多项式，未把生成元视作自由代数。

## 2. beta 零面证书在整个商中产生真逆

由 (1)，在五原商中存在某个 $\zeta\in\mathscr B$ 满足
$$
C_{\rm cov}=\beta\zeta.
$$
在 $A'$ 中 $C_{\rm cov}$ 已成为权单位，所以
$$
\beta^{-1}=\zeta/C_{\rm cov}\in\mathscr B.
\tag{8}
$$
这里是整个 $\mathscr B$ 中的代数逆，不是只在某个复点或泛型域中取逆。

首一除法在任何交换系数环上都给
$$
\mathscr C[t]/(q_E)=\mathscr C\oplus\mathscr C\,t
\tag{9}
$$
作为 $\mathscr C$ 模。因此可选 $c,d\in\mathscr C$，使 (8) 在 $\mathscr B$ 中表示为
$$
\beta^{-1}=c+dt.
\tag{10}
$$
这一步只使用 (9) 的模生成与原首一二次；没有断言 (7) 的两个生成元仍线性无关。

## 3. 完整二阶行列式身份把逆运回 moment/NV 商

令
$$
A_{c,d}=
\begin{pmatrix}
c&-dq_0\\
d&c-dq_1
\end{pmatrix}
\in{\rm Mat}_2(\mathscr C).
\tag{11}
$$
按行向量 $(1,t)$ 的约定，利用 $t^2=-q_1t-q_0$，有
$$
(1,t)A_{c,d}=(c+dt,\ (c+dt)t)
\quad\text{在 }\mathscr B^2\text{ 中}.
$$
由 (10)，
$$
(1,t)(I-\beta A_{c,d})=0.
\tag{12}
$$
将 (12) 右乘其普通 adjugate，得到
$$
(1,t)\det(I-\beta A_{c,d})=0.
$$
第一坐标是单位 $1$，所以
$$
0=\det(I-\beta A_{c,d})
=1-\beta(2c-dq_1)
 +\beta^2(c^2-cdq_1+d^2q_0)
\quad\text{在 }\mathscr B\text{ 中}.
\tag{13}
$$
因此定义
$$
\boxed{
e=2c-dq_1-\beta(c^2-cdq_1+d^2q_0)\in\mathscr C,}
\tag{14}
$$
便有
$$
\boxed{\beta e=1\quad\text{在 }\mathscr B\text{ 中}.}
\tag{15}
$$
式 (14) 是原二次系数环中的实际元素；没有额外反演 $\beta$、$c$、$d$、任何主元或某个新权因子。

结合原 jet 关系 $\beta t=-a_N$，得到
$$
\boxed{t=-a_Ne\in{\rm image}(\mathscr C\longrightarrow\mathscr B).}
\tag{16}
$$
$\mathscr B$ 由 $\mathscr C$ 的像及 $t$ 作为代数生成，故 (16) 证明
$$
\boxed{\mathscr C\twoheadrightarrow\mathscr B.}
\tag{17}
$$
这里使用的是全二阶多项式行列式身份，不需要系数环是域，也不需要原模自由或约化。

## 4. 五生成及固定纤维长度

合成 (5) 与 (17)，有
$$
A'^5\twoheadrightarrow\mathscr B.
\tag{18}
$$
这证明 (2)，且给每个 $C_{\rm cov}\ne0$ 的固定复权点 $x$
$$
\dim_{\mathbb C}
\bigl(\mathscr B\otimes_{A'}\mathbb C_x\bigr)\le5.
\tag{19}
$$
所有重根、非约化部分和原同点关系都包含在 (19) 中。再加入完整剩余均值、singleton N/P 或其他原值条件只会再取商，不能增加固定纤维的长度。

在已经固定的有限维纤维中反演几何 $D$ 或其他原几何元素，也不会增加长度。本篇不把对全基作几何局部化的代数自动称为有限 $A'$ 模。

整个 $C_{\rm cov}=0$ 面保留既有八生成定理的范围；本篇不给它新的排除或新的五生成声明。也没有计入 $\rho$ 的二次扩张或独立 $U_0$ 的尺度，不据此报告整个 Phi 的全规范点数。

## 5. 如何接实际四条同 f 证书

[beta 零面的完整仿射 f,t 图](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-bN-zero-complete-affine-f-t-original-twelve-columns.md)及[完整 JX 原身份](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-bN-zero-original-JX-identity-and-lambda-affine-chart.md)给
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda
-\frac{\delta}{s\ell J}\beta.
\tag{20}
$$
在 $\beta=0$ 商中，$f$ 与 $\lambda$ 之间的仿射系数 $2Qm/J$ 是权单位。故该商可用同一普通 $f,t$ 环表示。

如果实际源在这个环中已经完整返回
$$
C_{\rm cov}
=\xi_2 H_2+\xi_N a_N+\xi_3 H_3+\xi_V H_V,
\tag{21}
$$
其中 $H_2,H_3,H_V$ 是原 $E_2,E_3,NV$ 在 $\beta=0$ 的同点恢复，且所有最终分母均在 (3) 的已付权支持内，那么 (21) 正是 (1) 的一个充分来源。

形式上，先把 (21) 经 (20) 提到 $A_J[\lambda,\beta,t]$。专门化为 $\beta=0$ 后的完整差为零，故该差被 $\beta$ 整除；再用 (6) 将 $a_N$ 换回 $N_1-2sE_1-\beta t$，就得到 (1)。这是普通多项式商的核等于 $(\beta)$，不借泛型相等或复点稠密性。

本篇不声称 (21) 已经由尚未返回的运行取得。若实际只返回非恒定同 $f$ 公因子、未清的终端极点、或资源边界，必须保持其原回执范围，不能套用 (1)–(19)。本篇也没有重跑四同 $f$ 门、旧范数或五列原矩阵；它只说明一份未来或已存在的完整原权证书能够严格推出什么。
