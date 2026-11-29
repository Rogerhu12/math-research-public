# 新 C51 全常数域输入：三邻 kappa 零支的完整 QQ 分解、十四原来源与全重数普通合成

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

## 1. 准确历史、新目标和固定资源

本输入处理[正确原 mean 与双参数曲线](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-two-parameter-curve-and-original-node-input.md)上的 $\kappa=0,n=0$ 原闭面。完整数学更正见[二次项更正](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-kappa-zero-mean-quadratic-term-correction.md)。

该族已实际发生三次数学调用，历史不改写：

1. run 46309587311／job 141492732439：原 mean 漏 $+2bh^2$，0.314631309 秒、退出 1；完整十四来源尚未返回。
2. run 46311154501／job 141497600695：修错数学第 2 次，0.966849332 秒、退出 0；完整十四来源和真 $N$ 逆形成，固定 $\Psi$/Euler 的 11 阶 Sylvester 恒零。未返回伴随、投影或空性。
3. run 46312905743／job 141503141079：全部十四原来源的带标签生成新目标第 1 次，2026-11-29 21:34:46.016838–21:34:47.935673 UTC，1.918653804 秒、退出 0、RSS 52456 KiB。源提交 8e6cec2c95f361ec3f47ded4ae7ef865ff8982e9。完整来源于 0.967902028 秒形成，固定第 2、6 项后在 $\mathbb Q(r)[t]$ 得到 $1$；清回全部原标签给 135 次 $B_{135}(r)$，其已付支持剥除后剩 51 次 $C_{51}(r)$。没有分解 $C_{51}$，没有处理任何常数域，也没有排空。

第 3 次的必要输入精确定位如下：

- 完整源 blob 47d60fb7530c8b641b8a1d445e5efa03d8b7460a；26002B；SHA-256 80892c827f8cbe899567d20a41b69f009663b04310ca584cdf02fb87c17db449。
- 输入 blob ff88df9b074b9a02c806e97c69d8931953e09c92；14113B；SHA-256 0df48e9d441fd272f1914af5e63bef8fcc9cb4b94668ed8d04c2d6ba538af080。
- $B_{135}$ 的原 univariate profile SHA 为 33bec76155378cabed0d8715b398466bdb23d3650c7285dde69e9f8e77832f2d，135 次、102 项。
- $C_{51}$ 的原 bivariate profile SHA 为 eaf9d830c59e3ff5bbb93e63f65b2a04ec877825ae87e72177ffe19f7b276929，次数 $(51,0)$、52 项。
- 已付被剥因子次数 84、51 项，SHA ef01e0d6769db008419e0c0ef6bd31c2da37ad6e84f917ed86bae0e0c237d9cd。
- stdout 18386B／SHA a158f750500a7abd8fa8260dd2edb4028978bed61e5a023af0e79cee8cd0477a；stderr 0B。

**本源尚未执行。它是本族数学调用第 4 次、C51 全部 QQ 因子／全部常数域这个新目标的第 1 次。** $C_{51}$ 只作为必要输入重建并同原普通标签连接，不是重跑旧目标作审计；不构造旧 Sylvester，不以另一次同 pair 投影代替新来源。

建议源名：
2026-11-29-three-neighbor-nzero-kappa-zero-C51-all-constant-fields-whole-fourteen-first-8542.py。

完整最终源 blob be5f0ef87efda74cd6473aeafd48405fc1aaca0c，40969B，SHA-256
c90cf9229051bfc5c10abe327717d40d9df4411f2d1234ba3dc49334a3f6af71。

首派前草稿 source 82b8c0655c45aebcf0414b979a7df51a07c14fcd／input 60bcaf5fe43d1bc496ea35923dd27963a4451a26 均未执行。此次纯静态修订只保留已付的实际 $K_{\rm old}$ 作为最终目标因子，撤去额外膨胀成大支持幂的非必需步骤；各常数域、原重数、全部来源、数学目标与预算均未改。未执行草稿不算失败或一次数学调用。

运行不带参数，只依赖 Python 3 与 python-flint；数学定义和所有返回代码自含。绝对 120 秒和 RLIMIT_AS=1 GiB 在 flint 导入前设定，外层 135 秒；必要输入重建与全部新域共享这同一个预算，中途不重启计时器。无数学 pilot、有限点筛查、import/AST 预运行、可选域搜索或预算提升。只输出小元数据与哈希，不保存多项式系数文件。

## 2. 原商及全部付款范围

原对象为四个活动点与孤立零点的完整物理模型：原三邻、$m\ne0$、活动 $K_4$，取
$$
n=1-d=0,\qquad \kappa=0,\qquad \mu=1.
$$
$\mu Q$ 在 $n=0$ 上已有完整普通付款；$2Q=1$ 整面也已排除。这里小写 $c=2Q$ 是形状参数，不是原四点中的第三个权重。$M=\lambda+1$ 与三个实际 D 值之差、$W=T_AT_BT_C$ 都是已付单位。另一 $\lambda=-\mu$ 支不由本输入处理。

沿用
$$
s=1-r,\quad R=-r^2-4t,\quad
A_0=(r+t)(r^2+t),\quad
H_0=4A_0-Rs^2,\quad G_0=3A_0-Rs^2.
$$
此处 $R$ 是 $bc/\omega$ 的恢复值，不是其它论文中的 $1-2d$。原恢复严格为
$$
c=\frac{4G_0}{3H_0},\qquad 1-c=\frac{Rs^2}{3H_0},\qquad
a=2-3c,\quad b=3c(1-c),
$$
$$
M=\frac1s,\quad \lambda=\frac r s,\quad
h=\frac{t}{cs},\quad
\omega=\frac{3c^2(1-c)}R,\quad W=\omega(1-R/3),
\quad p=(2c-1)\lambda+c/2.
\tag{1}
$$
基本单位乘积为
$$
U_{\rm base}=sRH_0G_0(3-R).
\tag{2}
$$
$t,r+t,r^2+t$ 及任何消元首项系数均未被宣布为单位。根线程后继 3832 的完整普通返回（commit 6e2f56ff）已经支付全 $n=0$ 上的 $\lambda=2f$；由 $r=s\lambda$ 与旧 $s$ 单位，$r$ 现也是普通单位。本次参数定义的原分母仍逐因子由 (2) 支持；$r$ 只在最终已付支持中加入，不倒置用于修补任一原定义。

## 3. 真三点代数、完整第四点及原 N/P

全程用实际三点代数的真基 $(1,x,e)$：
$$
x^3-ax^2-bx-\omega=0,\qquad
e=x^2-ax-b,\quad xe=\omega,\quad
e^2=\omega(x-a)-be.
\tag{3}
$$
$\tau_\triangle$ 取此基中 $x$ 的系数，故
$$
H=\begin{pmatrix}0&1&0\\1&a&0\\0&0&\omega\end{pmatrix},\qquad
H^{-1}=\begin{pmatrix}-a&1&0\\1&0&0\\0&0&1/\omega\end{pmatrix}.
$$
内部算子与完整四点算子是
$$
\mathsf A=
\begin{pmatrix}
p&-ap-(a^2+b)\lambda-2\omega h&-bp-(\omega+ab)\lambda/2\\
\lambda&p+a\lambda&\omega h\\
h&ah-bp/\omega-(\omega+ab)\lambda/(2\omega)&-2p-a\lambda
\end{pmatrix},
$$
$$
\mathsf D=\begin{pmatrix}\mathsf A&(c,1,0)^{\mathsf T}\\(1,a+c,0)&0\end{pmatrix}.
\tag{4}
$$
源码实际形成 $K=\mathsf AH^{-1}$ 并返回其对称性。原节点行从
$$
G_x=\bigl((1,x,e)K,\ x+c\bigr)
$$
生成；它的对角值在 (3) 中精确为零。原 D 行为 $(c,1,0,0)$。完整四点向量的乘法是在前三坐标用 (3)，第四坐标逐项相乘；完整 $\tau$ 等于第二坐标加第四坐标。原单位为 $(1,0,0,1)$，
$$
d=\mathsf D1=(p+c,\lambda+1,h,1),\qquad F=\tau d/2=1+\lambda/2.
$$

源码按原定义形成
$$
N(X)=\frac12\tau((d-F1)X^2)-(\tau X)\tau(dX)
       +F(\tau X)^2+\frac14\tau(X\mathsf DX),
$$
$$
P(X)=\frac12\tau X^3-\frac32(\tau X)\tau X^2+(\tau X)^3.
\tag{5}
$$
所有 D 交叉项都来自 (4)，没有以内部 $3\times3$ 模型代替完整四点来源。

原 mean 也从同一行直接形成：
$$
e_i=\tau(G_i^2),\qquad
\mathscr E=e-2\mathsf Dd-2d^2+4Fd.
\tag{6}
$$
程序先返回真实 $\mathcal N=N(G_x)$、$\mathcal P=P(G_x)$ 的全部三个系数、全部四个 mean 坐标及 $N_D,P_D$。恢复中恒为零的来源保留零标签，不从完整字典中删除。原 $E_0,E_1$ 与 $R_0$ 组合已完整手推确认不变；第二 mean 的准确式包含 $+2bh^2$。

## 4. 唯一实际代数逆与先形成的十四个来源

令 $M_{\mathcal N}$ 为在 (3) 的真基上乘以 $\mathcal N$ 的矩阵。原节点给
$$
N_i=-4m^3v_i^2,\qquad P_i=-8m^3v_i^3,
$$
而 $m,v_i$ 已付单位，故 $\det M_{\mathcal N}$ 和 $\det M_{\mathcal P}$ 都是原单位。三个原 D 值差已付，因而这个付款适用于整个恢复商，包含非约化参数厚度，不是选取一个泛型根后才成立。

程序只用一次真实 $3\times3$ 伴随逆形成
$$
M_3=-\frac12\tau_\triangle\mathcal N,\qquad
\widehat v=\frac{\mathcal P}{2\mathcal N}.
\tag{7}
$$
其唯一新增分母支持是 $\det M_{\mathcal N}$ 的实际约简分子；约简分母仍由 (2) 支持。程序回乘 $\mathcal N\mathcal N^{-1}=1$，没有给三个点分别选择平方根或立方根。

以下 **十四个标量来源必须全部形成并输出元数据之后**，才开始必要 $C_{51}$ 的同源构造和本次全常数域运算：

| 固定位置 | 原标签 |
|---|---|
| 0–3 | $\mathscr E_0,\mathscr E_1,\mathscr E_2,\mathscr E_D$ |
| 4–5 | $N_D,P_D$ |
| 6–8 | $\mathcal N^3+M_3\mathcal P^2$ 的全部三个坐标 |
| 9 | 原同 $m$ Euler：$\tau_\triangle(\mathcal P-2\mathcal N)$ |
| 10–12 | $\tau_\triangle\widehat v^j-\frac12,\ j=1,2,3$ |
| 13 | 完整四点 $N((\widehat v,0))$ |

$N_D,P_D$ 和已经恢复的 mean 坐标即使恒零，也仍在这十四个位置中。全部真实 $N/P$ 值、乘法行列式和同一 $M_3$ 另行记录元数据。任何中途异常都不能冒称已完成这个完整来源检查点。

下面给出这些标签的普通原运输，避免只凭点集必要性。令原 $\mathfrak m=m^3$（区别于 (1) 的 $M=\lambda+1$），保留原 $v$，并记
$$
H_i=N_i+4\mathfrak m v_i^2,\qquad
C_i=P_i+8\mathfrak m v_i^3,\qquad
\Delta_i=P_i-2v_iN_i=C_i-2v_iH_i,
$$
$$
e_j=\tau_\triangle v^j-\frac12.
$$
则完整恒等式为
$$
M_3-\mathfrak m=-\frac12\tau_\triangle H+2\mathfrak m e_2,
$$
$$
N_i^3+M_3P_i^2
=N_i^2H_i+4\mathfrak m N_iv_i\Delta_i
+\mathfrak m\Delta_i^2+(M_3-\mathfrak m)P_i^2,
$$
$$
\tau_\triangle(P-2N)
=\tau_\triangle C-2\tau_\triangle H-8\mathfrak m(e_3-e_2).
\tag{8}
$$
尤其第一式 $e_2$ 项为 **加号**。又
$$
\widehat v-v=\frac{\Delta}{2N}.
$$
三矩的运输使用有限差幂恒等式；原零点二次式使用 (5) 的真实二次极化：
$$
N(\widehat v,0)-N(v,0)
=N(\widehat v-v,0)
+\bigl[N(v+\widehat v-v,0)-N(v,0)-N(\widehat v-v,0)\bigr].
$$
括号是明确双线性项。这些乘子只使用已经支付的 $N$ 代数逆；原全部物理条件并未被十四条必要来源取代。最终若能从其中返回单位，就已是原全理想的普通单位。

## 5. 必要 C51 的原标签只作为本次输入

用前述真正原 mean 回乘更正的
$$
\Psi=3H_0(R-r-2)+s(RJ_0-18t^2)=6H_0s\,\mathscr E_2,
$$
$$
J_0=-3r^3+2r^2-3r-6r^2t-10t-6t^2.
\tag{9}
$$
源保全部十四个实际约简函数 $J_i=n_i/d_i$，重建同一个既成次序
$$
2,\ 6,\ 7,\ 8,\ 9,\ 10,\ 11,\ 12,\ 13
\tag{10}
$$
的带标签 $\mathbb Q(r)[t]$ 必要输入；得到 $1$ 即不再增加该阶段的 Euclid。全部 $r$ 分母清回，准确保留
$$
\sum_{i=0}^{13}L_i^{\rm old}n_i=K_{\rm old}C_{51},
\tag{11}
$$
其中 $K_{\rm old}$ 是完整已付支持上的实际多项式，不能凭摘要替代其同原返回。源码核对 (11) 和上述两个真实 profile SHA，随后才进入新因子目标。源中没有旧 11 阶矩阵或伴随算法。

唯一允许的支持仍为
$$
\boxed{S=r\,sRH_0G_0(3-R)\operatorname{num}(\det M_{\mathcal N}).}
\tag{12}
$$
$r$ 的付款来自 3832 的全 $n=0$ 普通 $\lambda$ 单位证明；其它因子和实际 $N$ 行列式的付款见前文。所有原分母都已逐因子由 (12) 支持。本次不增加任何新的首项、判别式、节点投影头或常数域坐标作为几何单位。

## 6. 完整 QQ 分解和全部常数域

本次首次执行精确的有理不可约分解
$$
C_{51}(r)=c\prod_{\nu=1}^{q}f_\nu(r)^{m_\nu},
\tag{13}
$$
$f_\nu$ 取首一、$m_\nu\ge1$，$c\in\mathbb Q^\times$。完整乘积必须在 $\mathbb Q[r]$ 中返回 $C_{51}$。因子排序固定为次数优先、随后升幂有理系数的规范字符串顺序，只决定遍历顺序，不删除任何因子。

**所有**因子都进入原常数域
$$
K_\nu=\mathbb Q[r]/(f_\nu),
\tag{14}
$$
不取一个复根、不选择一个嵌入，也不以有限数值点代替整个域。每个域首先形成全部十四个 $n_i,d_i$ 的投影和 (12) 的投影。

域内的非零常数倒数由 $\mathbb Q[r]$ 的完整扩展 Euclid 求出：
$$
a(r)u(r)+f_\nu(r)v(r)=1,
\tag{15}
$$
并精确回乘；不把某个只在泛型 $r$ 上非零的函数当成原几何单位。模 $f_\nu$ 的每个余式除法同样回乘。最终所有域运算都必须提升成下节的普通 $\mathbb Q[r,t]$ 身份，所以没有隐藏的常数域分母。

若 $S\bmod f_\nu$ 恒零，则 (12) 本身给整个常数域的单位排除：
$$
S=B_\nu f_\nu
$$
为准确普通整除。此时不使用任何可能同时消失的原有理分母。否则全部 $d_i\bmod f_\nu$ 必须非零；其支持来自原已付 (12)，没有被自由反演成无标签参数。

## 7. 每个常数域的完整十四标签返回

在 $K_\nu[t]$ 中按同一个 (10) 的次序作扩展 Euclid，始终携带十四个原分子标签。达到 $1$ 即停止此域的新增 Euclid；其余原分子已经形成，零标签保留。

若最后 gcd 为非常数，只可用与 (12) 的投影之 gcd 作确定剥除。每一步的两个商都须整除并回乘，与前次必要输入同样保持
$$
g Q_e=S^e g_e.
\tag{16}
$$
若所有剩余部分均属已付支持，则在整个 $K_\nu[t]$ 上返回
$$
\sum_i a_{\nu i}n_i=S^{e_\nu}.
\tag{17}
$$
系数取模 $f_\nu$ 的规范多项式代表 $A_{\nu i}\in\mathbb Q[r,t]$；再以普通整除明确计算
$$
B_\nu=
\frac{S^{e_\nu}-\sum_iA_{\nu i}n_i}{f_\nu}.
$$
终端必须在未经模去 $f_\nu$ 的原多项式环中回乘
$$
\boxed{\sum_iA_{\nu i}n_i+B_\nu f_\nu=S^{e_\nu}.}
\tag{18}
$$
每个原实际分母也分别返回：
$$
\sum_i(A_{\nu i}d_i)J_i+B_\nu f_\nu=S^{e_\nu}.
$$
这是完整常数域的 ordinary 返回，不能只凭域中 gcd 为 $1$ 作排除。

若 gcd 仍有未付部分，保留该完整 $f_\nu^{m_\nu}$ 纤维，输出实际 gcd、全部标签的必要普通关系和真实完成状态。按固定表继续其它因子，不换目标或来源。若预算中止，则只有已经完整返回的域可登记，未完成域一律保留。

## 8. 原重数厚度的准确提升

(18) 只先处理约化模 $f_\nu$，不能直接删去 $f_\nu^{m_\nu}$。记
$$
U_\nu=S^{e_\nu},\quad B=B_\nu,\quad f=f_\nu,\quad m=m_\nu,\quad
F=\sum_iA_{\nu i}n_i=U_\nu-Bf.
$$
差幂恒等式给
$$
U_\nu^m
=F\sum_{j=0}^{m-1}U_\nu^{m-1-j}(Bf)^j+B^m f^m.
\tag{19}
$$
源码按 (19) 实际形成全部十四个提升乘子，并完整回乘
$$
\boxed{S^{e_\nu m_\nu}
=\sum_i\widetilde A_{\nu i}n_i+\widetilde B_\nu f_\nu^{m_\nu}.}
\tag{20}
$$
所以每一条关闭的是原完整重数纤维。没有将某个幂零量直接置零，也没有只在点集上使用不可约因子。

## 9. 全部常数域与原 C51 输入的普通合成

对所有已关闭因子，逐项相乘合成
$$
S^E=\sum_iA_i n_i+B C_{\rm closed},
\qquad
C_{\rm closed}=\prod_{\nu\ {\rm closed}}f_\nu^{m_\nu}.
\tag{21}
$$
具体地，若前一步是 $S^a=\sum_iL_i n_i+K P$，新一步是
$S^b=\sum_iM_i n_i+V f^m$，则下一步的十四乘子为
$$
S^bL_i+KP M_i,
$$
余项是 $KV P f^m$。每次都实际乘回，不仅声明一个抽象 CRT。

保留所有未关闭因子的原完整乘积
$$
C_{\rm open}=\prod_{\nu\ {\rm open}}f_\nu^{m_\nu},
\qquad
c C_{\rm closed}C_{\rm open}=C_{51}.
$$
将 (21) 乘 $K_{\rm old}C_{\rm open}$，再代 (11)，得
$$
\boxed{
K_{\rm old}C_{\rm open}S^E
=\sum_i\left[K_{\rm old}C_{\rm open}A_i+\frac{B}{c}L_i^{\rm old}\right]n_i.}
\tag{22}
$$
这一步只除有理常数 $c$。它把必要 $C_{51}$、全部已关闭常数域以及未完成的完整纤维连接到同一组十四原来源。

(11) 已实际给出 $K_{\rm old}$ 的完整已付支持返回；其原多项式保持在最终目标中，不再非必需地膨胀成额外的大支持幂。最终完整返回为
$$
\boxed{\sum_iT_i n_i=K_{\rm old}C_{\rm open}S^E,\qquad
\sum_i(T_i d_i)J_i=K_{\rm old}C_{\rm open}S^E,}
\tag{23}
$$
其中
$$
T_i=K_{\rm old}C_{\rm open}A_i+\frac{B}{c}L_i^{\rm old}.
$$
全部十四乘子包括零项均保留，实际分母逐项精确清回。$K_{\rm old}$ 另经既定 paid-denominator 路径确认，依赖的是此前真实 gcd／整除及原普通标签，绝非“在泛型上非零”便当作单位。

只有 $C_{\rm open}$ 为非零常数且 (23) 全部返回时，才宣布本 $\kappa=0,n=0$ 原闭面排空。如果有任何未关闭因子，(23) 仅给更新的、保全原重数的纯 $r$ 必要覆盖；不据未付 gcd 声称存在。另一 $\lambda=-\mu$ 支、整个 $n=0$、一般三邻 K4 和普通 ISP 不由输入本身关闭。

## 10. 回执与输出边界

固定阶段为：同源必要 C51 与全十四原标签；完整 QQ 分解乘回；每个完整常数域的全部原分子／分母／支持；域内固定次序标签生成；普通模子返回 (18)；原重数返回 (20)；全域乘积及 (23) 最终返回。

回执记录源提交／SHA、Python/flint 版本、起止时刻、120 秒内限／135 秒外限、RSS、退出码、stdout/stderr 字节与 SHA，以及实际最后完成的阶段。源、输入和小型回执持久保存；可重算系数与中间数据不入库或编码传送。代码中没有数值根、复数嵌入、另一目标选择或预算重置。

实现采用 [python-flint 0.9.0 的 fmpq_poly 文档](https://python-flint.readthedocs.io/en/latest/fmpq_poly.html)明确的 factor(monic=True) 接口；完整因子乘积、所有逆身份及最终 ordinary 返回均在本源内精确检查。文档只说明实现接口，不替代任何原物理条件或数学结论。
