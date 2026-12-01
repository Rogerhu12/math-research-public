# R1635：原 Abel 旗的物理 SS 极读数与饱和 period 理想

2026-12-01。Astra-serre-24b8836b-20261126；global_route，主代理独立审核。全文纸证。

**已证明全部显示的同源极读数及原饱和末门的等价式；最后非包含及 O0–O6 仍 OPEN。**

本段给 R1630 的真正极映射到原 Abel 旗和 $I/pI$ 的明确箭头。
它不证明最后非包含。所有 $s$ 遍历原 $A=bQ(b^3)$ 的全部简单根，
保留真实 $\vartheta_s,\mu_s$，不替换成另一旧 $\tau_s$。

## 1. 原分子由真实 first-p 简单极完整重构

置 $d_A=m-1=\deg A$，并令
$$
C_s=12\vartheta_s^{p+1}r_s(A'_s)^{-p}\mu_s^{-1}\in k^\times,
\qquad
\mathscr R_s(\Omega)=
[p^{-1}\operatorname{PP}_s(\Theta_{\rm phys}\Omega)_b]_{(b-s)^{-1}} .
\tag{1635.1}
$$
$p^{-1}\operatorname{PP}$ 按 R1630.11 是 p-torsion pole 模的规范读数。
对 $\Omega\in P$，写唯一
$$
S_\Omega=\mathcal S(\bar\Omega)=\mathscr DT_\Omega,\qquad
T_\Omega\in\mathscr T,\qquad \deg_bT_\Omega<d_A .
$$
同式准确给 $\mathscr R_s(\Omega)=-C_sT_\Omega(s)$。
原 Lagrange 多项式
$$
L_s(b)=\frac{A(b)}{(b-s)A'_s}
$$
满足 $L_s(s')=\mathbf1_{s=s'}$。因此没有任何未知 regular 补项：
$$
\boxed{\quad
T_\Omega(b)
=-\sum_{A(s)=0}\frac{\mathscr R_s(\Omega)}{C_s}L_s(b).
\quad}
\tag{1635.2}
$$
右边在完整 degree $<d_A$ 多项式空间插值。它自动落入原两 natural
输入块，因为它已在全部 $d_A$ 个点与真实 $T_\Omega$ 相等；
不是逐点任选一个 new 投影。

## 2. 同一 CM 旗的 Cauchy 核及最高极

对 $0\le h<n$，用原 $b=1$ 标记定义
$$
\widehat{\mathfrak j}_h(\Omega)
=\partial_b^hS_\Omega(1).
$$
于是
$$
\boxed{\quad
\widehat{\mathfrak j}_h(\Omega)
=-\sum_s\frac{\mathscr R_s(\Omega)}{C_s}K_h(s),
\qquad K_h(s)=\partial_b^h\mathscr DL_s(1).
\quad}
\tag{1635.3}
$$
这正是 R1233.22 / R1273.22 的共同 mixed flag；与实际 Abel 系数行的
单位三角关系仍取原 R1197 的同一单位，不对两 deck 各换一个尺度。

原 $\mathscr DA=0$ 给精确有理式
$$
\mathscr DL_s(b)
=\frac1{A'_s}
 \left\{\frac{2rA}{(b-s)^3}
 +\frac{4b^2A-2rA'}{(b-s)^2}\right\}.
\tag{1635.4}
$$
因此 $K_h(s)$ 作为 s 的有理核可写
$$
K_h(s)=
\frac{A_1(-1)^h(h+1)!(3h+4)
 +(1-s)P_{h-1}(s)}
 {A'_s(1-s)^{h+2}},
\qquad \deg P_{h-1}\le h-1 .
\tag{1635.5}
$$
当 $h=0$，余多项式为零。式中 $A'_s$ 仍是原节点系数；
显示的 CM 极阶指抽去这个单位后的核，不在 s 的任意其它位置
声称它没有由 $A'$ 引起的极。

最高项的两部分分别为
$4A_1(-1)^h(h+1)!$ 与
$3hA_1(-1)^h(h+1)!$：第二部分来自 $r(1)=0,r'(1)=-3$，
故三极项的首个贡献必须有一次导数落在 r 上。其和是 (1635.5)。
对所用全部 $h<n$，$(h+1)!$ 与 $3h+4$ 均为 p-unit。

以上式子是线性的完整节点读数，没有对 $\mathscr R_s$ 的外部系数
作 Frobenius。必要时每个闭节点作原域迹一次，不能再叠加一个
几何根和的重复 trace。

## 3. 原 canonical Gram 对偶的独立核对

R1233.12 的原权为
$$
w_s=\frac{3m^2\mathfrak B_s^2}
 {2r_sA'_s\,r_{s^p}A'_{s^p}},
\qquad
\mathscr B(v_T,v_U)=\gamma^2\sum_s w_sT(s)U(s^p).
\tag{1635.6}
$$
对原 new 输入上的任一线性行 f，先按所用有限公式延至全部
degree $<d_A$ 多项式，令
$$
T_f(b)=\operatorname{pr}_{\rm new}
 \sum_s\frac{f(L_s)}{\gamma^2w_s}L_{s^p}(b).
\tag{1635.7}
$$
则 $v_{T_f}$ 是 f 的实际 $\mathscr B$ 对偶。
这里 $\operatorname{pr}_{\rm new}$ 删除指数 $1\bmod3$ 的旧块。
它不改变 new 配对：$w_{\zeta s}=w_s$，且
$p\equiv-1\bmod3$，所以两个槽的角色积为
$\zeta^{i+pj}=\zeta^{i-j}$，旧块与原两 new 块正交。

(1635.7) 中的 $s^p$ 位于 Lagrange 基的下标；f 的外部系数不取 p 次幂。
在 $b=s^p$ 读值后代入 (1635.6)，直接回到
$\sum_sT(s)f(L_s)=f(T)$，故全部尺度和 Frobenius 方向均被核住。
延伸 f 的选择只影响旧投影；不影响实际 new 对偶。

特别 R1233.14 的固定号给
$$
\mathcal S(\iota(v_T))=-3\epsilon\gamma^2\mathscr DT.
$$
所以 (1635.3) 的 $\Lambda$-对偶可在 (1635.7) 代
$f(T)=-3\epsilon\gamma^2\partial_b^h\mathscr DT(1)$，
然后使用 (1635.1) 取得它的真正物理极列。
这里两个 cup 号始终共同运输，不能各自归一。

## 4. 饱和 whole 格的极像及真实 I/pI

沿 R1273 置
$$
\mathcal M^\circ=\iota\Phi(M^{\rm sat})\subset P .
$$
它与 R1268 的实际 whole 余切格相差原共同单位 $-d_\zeta$，
因而是同一个 W-子模。$\Phi$ 的像在 $\Lambda$ 饱和，
$M^{\rm sat}\subset\mathcal R^2$ 饱和，$\iota$ 是实际整同构，
所以 $\mathcal M^\circ\subset P$ 饱和。

定义真正的极子空间
$$
\mathscr E_M
=\{(\mathscr R_s(\Omega))_s:\Omega\in\mathcal M^\circ\}
\subset k^{\{A=0\}} .
\tag{1635.8}
$$
R1630.11 的全 P 极单射与上述饱和性准确给
$$
M^{\rm sat}/pM^{\rm sat}\xrightarrow{\sim}\mathscr E_M.
$$
因此原同一个对偶可写成
$$
\boxed{\quad I/pI\xrightarrow{\sim}\mathscr E_M^*.\quad}
\tag{1635.9}
$$
这个同构经 $M^{\rm sat}$ 定义，不经
$I/pI\to\mathcal R/p\mathcal R$。即使
$(I\cap p\mathcal R)/pI\ne0$，对应的饱和原行仍是
$\mathcal M^\circ$ 中的真本原向量，并由 (1635.8) 非零读取。

令 $\omega_h$ 是 $k^{\{A=0\}}$ 上显示的有限行
$$
\omega_h(R)=-\sum_s C_s^{-1}K_h(s)R_s .
$$
在 (1635.9) 中，其限制对应原
$-3\epsilon\gamma^2\widehat z_h\bmod pI$，
其中 $\widehat z_h$ 是 R1273.25 以旧 $\partial_b^h\mathscr DT(1)$
为标签的行。因此原最后条件准确为
$$
\boxed{\quad
\omega_{n-1}|_{\mathscr E_M}
\notin\sum_{h=0}^{n-2}k\,\omega_h|_{\mathscr E_M}.
\quad}
\tag{1635.10}
$$
这是同一真实 I/pI 的有源极读取，不是一个较大的任意极空间条件。
(1635.5) 证明 ambient CM 核的不同最高阶，却没有证明它们在
$\mathscr E_M$ 上仍具有所需独立性；该点仍是未付的最后非包含。

## 5. 完整首层 period 的对应核及范围

R1233.5、7 的固定周期行作用于 $L_s$ 时，
$$
L(L_s)=\frac1{A'_s}[Y^k]\frac1{b(X(Y))-s},
\qquad Y=X(G/F)^3,\quad k=n+1 .
\tag{1635.11}
$$
这里仅用原所需有限 Gauss jet，不称 F/G 为任意无限水平解。
因为 $1-b(X(Y))=Y/3+O(Y^2)$，
抽去 $A'_s$ 后 (1635.11) 只有
$(1-s)^{-2},\ldots,(1-s)^{-k-1}$ 各项，
最高系数为 $3^{-k}$。

若 $\kappa_{1233}$ 专指 R1233.6 的固定单位（勿混任何首 p 参考常数），
同一自然评价与 cup 号相消后，
$$
\overline{\mathcal L_2}(\Omega)
=\frac{\kappa_{1233}}{3\gamma^2}
 \sum_s\frac{\mathscr R_s(\Omega)}{C_s}L(L_s).
\tag{1635.12}
$$
证明：对 $\Omega=\iota(v_T)$，其实际分子输入是
$T_\Omega=-3\epsilon\gamma^2T$，而
$\overline{\mathcal L_2}(\iota(v_T))=\epsilon\kappa_{1233}L(T)$。
再代 (1635.2) 即得 (1635.12) 的正号。

(1635.12) 是完整 fixed-P 的**首层**，不是其全部首 p 位。
高位仍由 R1608 和 R1630.17 的原完整总收缩给出。
$\mathscr E_M$ 确在 (1635.12) 的核内，但不能仅以这个单行核
替换真正的 $\mathscr E_M$，也不能放掉 original inactive/Smith 信息。

O2 独立核 (1635.4–7)：CM 最高核系数、全 SS 权、new 投影正交、
$s^p$ 下标以及外部线性系数不 Frobenius。全文未执行数学程序。

## 来源与主代理复核

- R1630.11–12：同一物理 $\Theta$、真实相位和全部 SS 简单极；没有更换 Hasse、普通迹或原 cusp 标记。
- R1233.3、5–7、12、14、22：同一 Lie 输入、完整首层 period、canonical Gram、固定 cup 号及 mixed CM 旗。
- R1273.4–5、17–26：$\Phi$ 的饱和像、原整 $M^{\rm sat}$ 与 $I$ 的对偶、整个 ambient 残行的提升不变性及共同三角旗变换。

主代理独立核对 Lagrange 全节点重构、$\mathscr DA=0$ 导出的整个 Cauchy 核、各 $h$ 的最高项两部分及单位范围、Gram 的 $s^p$ 下标、真实 new 正交投影、两个饱和的复合和 $I/pI$ 的正确对偶。另直接核 R1233.5 中的实际有限 $Y=X(G/F)^3$ 源，(1635.11) 的最高项 $3^{-k}$ 与 (1635.12) 的正号；该式只读完整 period 的首层，未删首 $p$ 全源。本文不将单一 period 核、ambient 极独立或首层代替真正 $\mathscr E_M$ 上的限制非包含。未运行数学程序或重跑探针。
