# R1573：两个原 deck 的亚纯 RC 与实际 CM 临界源

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；global_route / root。

**状态：已证明（两个原 deck 的指定 RC／CM analytic 合并块）。**
本文接 R1571 的实际低 RC，并单独计算 R1567 的 CM 临界源。它不计算整
F1573.10 的含 p 分母部分，也不将首 p 的全 fixed-P 周期称为已完成。

## 1. 正 deck 的实际有理范围

沿 R1555 同一个固定整参考，写
$$
S_-=(T_1)^-\in\mathbf k(B),\qquad
S_+=(T_1)^+=bR(B),\qquad B=b^3,\quad X=1-B.
$$
负侧用 R1571.1 的范围。正侧的准确范围是
$$
\operatorname{pole}_{Q=0}R\le2,\qquad
\operatorname{pole}_{B=1}R\le1,\qquad
\operatorname{pole}_{B=0}R\le1,\qquad
R=O(B^n)\quad(B=\infty).
\tag{1573.1}
$$
确实，R1555 在 b=0 给 T1 至多二阶极，而正角色要求 Laurent 指数为
1 mod 3；唯一可能的负指数是 -2，正对应 R 的 B^-1。
负侧的指数为 0 mod 3，所以同一 pole≤2 确禁止 B=0 的极。
这两个范围不可互换。

在已付三次求和以后，负侧取原 lambda1=-6b/X，正侧取原
lambda0=-6/X。R1213§2 的有限缩放恒等对有理 S 仍逐项成立：
正侧 lambda1 的全部三轨和消失，固定 b=0 的相应局部留数亦由同一角色
消失；留下的 lambda0 与 S+ 的总角色，和负侧 lambda1、S- 相同。
这一步是完整局部留数的角色求和，不是在有极点的 S 上代值。

定义与 R1571 同规范的低阶 RC：
$$
\mathcal T={2\over m(m-1)m!}\operatorname{RC}_{m-2}^{2,3},\qquad
J_+(B)=3b^pX^{m-1}\mathcal T(K_{0,b},E_{S_+,b})\big|_0.
\tag{1573.2}
$$
这是显示的有理算子，所以 J+ 属于 k(B)，并满足同一导数式
$$
J_+'=B^{2k-1}X^k\mathsf P_+(B).
\tag{1573.3}
$$
不另选积分常数或 p 次幂项。

令 R1571 原 E0 上
$$
\mathcal H_+=-{\kappa\gamma^p\over3U^p}J_+.
$$
则同一代数给
$$
D\mathcal H_+=X^{1-k}\mathsf P_+,\qquad
{\mathcal H_+\omega_0\over h^2}
={\kappa^2\over9}{J_+\,dB\over(BX)^{2k+1}Q(B)^2}.
\tag{1573.4}
$$
在内部 SS，正侧至多二阶极，R1571§4 的实际 finite-part 证明不变。
在 b=0 也必须使用该证明：此时 S+ 可有 b^-2，低 primitive 至多
m 阶极，乘原 dt/t² 后至多 m+2<p，所以所有非恒定 pth frame 项仍
不能贡献 residue。B=b³ 的真 ramification 3 将这一点纳入同一个
全 SS 求和；不删除 B=0。

无穷远方面，lambda0 比 lambda1 少一次，S+ 比 S- 多一次，故
$$
K_{0,b}^{(i)}=O(b^{-i-3}),\quad
E_{S_+,b}^{(j)}=O(b^{p+2-j}),\quad
\mathcal T=O(b^{m+2}),\quad J_+=O(B^{p-1}).
$$
(1573.4) 右边仍为 O(B^-2)dB。于是原全 SS 的 meromorphic RC 收缩为
$$
\Sigma_{\rm RC}^+(S_+)
=-{1\over3}\operatorname{Res}_{B=1}
 {J_+\,dB\over(BX)^{2k+1}Q^2}.
\tag{1573.5}
$$

## 2. 正侧的同一个 CM 有限窗

在原 good 图 X=v³、t=vG/F 中，正侧的 K 为
$$
K_0={6F^2\over v}={6\over t}+(L_0)',\qquad
L_0=\sum_{j\ge1}\ell_j^{(0)}t^{3j},
$$
$$
\mathcal E_+=-{v^2F^3bR(B)\over A_1}
=e_{-1}t^{-1}+\sum_{j\ge1}e_{j-1}t^{3j-1}.
\tag{1573.6}
$$
这里 F、G 只指原 R1209/R1213 在所需次数内的有限周期；
所有恒等式在足够的有限 Laurent 窗内使用，不声明无限 char-p
水平解。输入只需至 t 次数 m+2，低 RC 最多取 m-2 次导数，
故任意更高延伸不影响所读 residue。F^-p=1+O(t^{3p}) 亦不影响。

(1573.4) 到 good 图的实际运输与 R1571 相同，故
$$
\Sigma_{\rm RC}^+(S_+)
={1\over A_1^2}[t^0]\mathcal C_m(K_0,-A_1\mathcal E_+).
\tag{1573.7}
$$
因此 R1571 的 CM finite-part 全式对正侧成立，只须将 L1 换成 L0、
E- 换成 E+。特别新增项是
$$
{4m c_m\nu\over A_1}\ell_{n+1}^{(0)}e_{-1}.
\tag{1573.8}
$$
没有抹去 kA：当 S+=A 时，仍按该整个输入计算，而非仅按其 SS 取值。

## 3. actual CM 临界源，不外推旧 k=0 原函数

以下陈述的是给定实际 Omega 和固定参考下，首 p 分子 S 对
CM analytic block 的线性贡献。它不包括原 leading T 的其它 first-p
变形、static 单位、twister 或 F1573.10 的其它部分。

在同一个 good CM full node，R1555§3 已将原 W[G]Omega、真实 bounded
character、KS 及 N=p 的 pure polynomial 比例一完整运输。
R1567§3、5 在此给同一局部临界读取
$$
pR_m\,m\,\lambda_{m+1}\vartheta^{m+1}\Gamma_p
={pR_m\vartheta^m\over4}\,
m\lambda_{m+1}e_{-1}.
\tag{1573.9}
$$
用的是 actual e_-1=4vartheta Gamma_p；CM 的 double pole 被真实
mu3 角色排掉。此处不将 R1209 的 dH_k 公式延伸到 k=0。

(1573.9) 与所有低 h analytic 项有同一个外因子
p Rm vartheta^m/4。实际 full-node 到粗尾的 ramification 6、原
Weil 轨 trace 和 Serre 方向均不依赖 h；所有相位先在 full 图运输后
再下降。h=m+1=3k 与 e_-1 的指数和仍为 m，因此没有额外 mu3 号。

具体核定这一公共因子，可用已经付清的任一低 h=3j、
N=3l-1、j+l=n+1 槽。R1567 的权为
$$
w_N={(h)_N\over a_N}
={2(-1)^{l-1}(m-1)!\over(3j-1)!(3l+1)!}.
$$
R1209.34 的原全 CM 系数除以此权，恰为
$$
{3m\over2(m-1)}{c_m\nu\over A_1}
=-{m c_m\nu\over A_1}\quad\text{于 }\mathbf k.
\tag{1573.10}
$$
R1555 与 (1573.9) 支付相同 factor 在临界槽仍成立，而不是由一次系数
类比高层。

三 CM 标记处，负侧 E_xi=E-、正侧 E_xi=xi E+，原相位为
nu xi/A1，原合法 log 为 L_xi=xi²L1+xi L0。
所以负侧依旧取 L1，正侧依旧取 L0。所有 ell_j，包括
ell_(n+1)，沿同一个 analytic unit、原 Teich/Weil 标记及零常数
规范读取；在本项中只需其模 p 值。

令 epsilon=1 表示负侧、epsilon=0 表示正侧。新的 actual CM
analytic 临界项遂为
$$
\boxed{\quad
\mathcal V_{\rm CM,an,crit}^{\,\epsilon}(S)
=-{m^2 c_m\nu\over A_1}\,
\ell_{n+1}^{(\epsilon)}e_{-1}(S).
\quad}
\tag{1573.11}
$$

## 4. 已完成的合并与仍须保留的项

把 R1571 的全 SS meromorphic RC 与这里的全部 CM analytic
线性项相加，低正次卷积依旧由原
2m!+3m(m-2)!=0 相消。新增 CM finite part 与 (1573.11) 的和是
$$
(4m-m^2){c_m\nu\over A_1}\ell_{n+1}^{(\epsilon)}e_{-1}
=-{9c_m\nu\over4A_1}
 \ell_{n+1}^{(\epsilon)}e_{-1}.
$$
因此这一指定合并块准确为
$$
\boxed{\quad
\mathcal V_{\rm SS,RC}^{\,\epsilon}(S)
+\mathcal V_{\rm CM,an}^{\,\epsilon}(S)
=-{16c_m\nu\over A_1}e_n(S)
-{9c_m\nu\over4A_1}\ell_{n+1}^{(\epsilon)}e_{-1}(S).
\quad}
\tag{1573.12}
$$
它不是完整 first-p 周期。每个非 CM SS 上 actual critical 与 RC
的差仍是 R1571 已给的
9(lambda_(m+2)e_-2-lambda_(m+1)e_-1/2)，带原外尺度。
原 CM static、两接口、leading T 的算术变形与同参考 harmonic 项、
完整 F1573.10 的 p 分母块也仍保留。regular 只按原 actual V_M 允许改变。

来源：R1209 §§2、3、7；R1213 §§2–5；R1555 §§2–3；
R1567 §§3–7；R1571 全文。全部为纸面证明，无数学程序。


**root 复核。** 回读 R1213 的同一 deck 缩放、CM 额外 $\xi$ 与全轨相位及 R1555 §3 的实际 good-frame、ramification 六和 $N=p$ pure 比例一。逐式核正侧 $B=0$ 极不可删除、无穷次数、同一有限周期窗、公共系数 $3m/[2(m-1)]=-m$ 和临界和 $4m-m^2=-9/4$。本篇只支付显示的合并块；实际 $\Omega$、固定参考、完整 FP.10、两个接口及其余 first-$p$ 来源没有被改选或宣称消失。
