# 首次输入：三邻零权和 kappa 零支的全部原来源与固定 Phi/Euler 普通投影

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

## 1. 新目标、源码和资源

本输入接[全 mean 双参数曲线与完整原节点](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-two-parameter-curve-and-original-node-input.md)，其最终正文 blob 为
67e08e8afdaaf7c96a4a034e282623a07ce82241，7105B，SHA-256
ecd8c341ebc0250e8cfe8f92dfd1a03c87b6253b04f91f82cbb612d1423779a4。

**本 source 尚未执行，数学调用次数为 0。** 没有 import、AST、pilot、参数试点或小列试算。新增目标是同一真实双参数来源上的一个固定 Sylvester／伴随矩阵普通投影；不再执行既成 AD0、AB0、仿射九源或其它已登记的有限返回。

建议源码文件名：
2026-11-29-three-neighbor-nzero-kappa-zero-all-original-Phi-Euler-Sylvester-first-8542.py。

源码 blob：
494a5fae3bdb6603a7b93d63887482f630f0c620；19409B；SHA-256
f56d8c9d84ecd9da9b6a7db7986b815eeeba480cf4804f0d0cef8ace9e610912。

运行不带参数，依赖 Python 3 与 **python-flint**。源码在任何 flint 导入前设置绝对 120 秒计时器和 RLIMIT_AS=1 GiB，外层固定 135 秒；运行日志记录实际 Python/flint 版本。只输出小型阶段元数据、次数、项数和 SHA，不写系数数据文件。源码的数学定义完全自含，没有其它数学文件依赖。

本次只允许所固定的一对投影；不因结果为零、超时或未闭改换来源对，也不在同一运行中作泛型根选择、有限域筛查、因子域搜索或另一个投影。实际异常、资源终止和已返回阶段分别如实记录，运行前不宣任何结果。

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
$r,t,r+t,r^2+t$ 及任何投影的首项系数均未被宣布为单位。所有参数有理函数的约简分母必须逐因子由 (2) 支持。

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
程序先返回真实 $\mathcal N=N(G_x)$、$\mathcal P=P(G_x)$ 的全部三个系数、全部四个 mean 坐标及 $N_D,P_D$。恢复中恒为零的来源保留零标签，不从完整字典中删除。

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

以下 **十四个标量来源必须全部形成并输出元数据之后**，才构造 Sylvester 矩阵：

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

## 5. Phi 的原标签与唯一固定 Sylvester

定义
$$
J_0=-3r^3+2r^2-3r-6r^2t-10t-6t^2,
$$
$$
\Phi=
3H_0G_0(R-r-2)
+sG_0(RJ_0-18t^2)-9RH_0st^2.
\tag{9}
$$
源码从 (6) 的真正 $\mathscr E_2$ 精确返回
$$
\Phi=6H_0G_0s\,\mathscr E_2.
\tag{10}
$$
没有预先把 $\Phi$ 置零或用它减少其余来源；完整十四来源在自由的 $\mathbb Q(r,t)$ 参数域中形成。

固定选
$$
f=\Phi,\qquad
g=\operatorname{num}\bigl(\tau_\triangle(\mathcal P-2\mathcal N)\bigr),
$$
其中 numerator 是源码的精确有理函数约简分子。令 $p=\deg_t f,\ q=\deg_t g$。列顺序一次固定为
$$
f,tf,\ldots,t^{q-1}f,\qquad
g,tg,\ldots,t^{p-1}g.
\tag{11}
$$
行对应 $1,t,\ldots,t^{p+q-1}$。这给真正的 $(p+q)$ 阶 Sylvester 矩阵 $\mathsf S$，系数环为 $\mathbb Q[r]$。若其中一个固定多项式恒零，输出准确边界并停止此输入，不改用其它来源。

用 fraction-free Bareiss 计算
$$
\mathcal R(r)=\det\mathsf S,\qquad
z=\operatorname{adj}(\mathsf S)e_0.
$$
只求这一列伴随，不求其它伴随列。所有 Bareiss 和回代除法都在 $\mathbb Q[r]$ 中执行精确整除，并逐次回乘；中间 pivot 没有被作为原几何单位。行换位的符号同时作用于行列式与伴随列。若矩阵奇异，记录 $\mathcal R=0$ 和未返回的伴随阶段，不换来源对。

从 $z$ 恢复两个多项式 $A_f,A_g\in\mathbb Q[r,t]$，逐坐标及整式返回
$$
A_f\Phi+A_gg=\mathcal R(r).
\tag{12}
$$
因此全部首项退化纤维仍受这一个普通恒等式约束；不靠泛型首一化删除任何纤维。

## 6. 终端必须回到全部原分子及实际分母

设固定十四个来源分别约简成 $J_i=n_i/d_i$。由 (10) 及约分，源码实际精确整除并回乘
$$
B_\Phi=\frac{6H_0G_0s}{d_2}\in\mathbb Q[r,t],
\qquad B_\Phi n_2=\Phi.
$$
定义完整十四个普通乘子
$$
L_2=A_fB_\Phi,\qquad L_9=A_g,\qquad L_i=0\quad(i\ne2,9).
$$
终端要求两次不同层次的完整返回：
$$
\boxed{\sum_{i=0}^{13}L_i n_i=\mathcal R(r),}
\qquad
\boxed{\sum_{i=0}^{13}(L_i d_i)J_i=\mathcal R(r).}
\tag{13}
$$
这些都在原有理参数的完整四点来源上检查；(8)、(10) 将其回填到原物理 mean、节点、同 $m$ 矩和零点条件。零乘子保留，不只输出非零两项。

返回 (13) 后，唯一允许的末步是从 $\mathcal R$ 中准确剥除已经支付的
$$
sRH_0G_0(3-R)\operatorname{num}(\det M_{\mathcal N})
$$
的公共支持，逐次整除并乘回，保留全部重数。所得剩余多项式仍为纯 $r$：

- 剩余为非零常数：才支付该 $n=\kappa=0$ 原闭面为空；目标本身是已付单位的普通原返回，不冒充常数乘子。
- 剩余非常数：只得到实际普通纯 $r$ 必要投影，全部未付零面仍保；不称整个面排空。
- 固定结式为零或没有完成普通回代：不付新的原排除。

没有调用完整因式分解、根域搜索、第二来源对、gcd 代替全原标签或重算旧节点证书。另一 $\lambda=-\mu$ 分支、整个 $n=0$ 面和普通 ISP 都未由输入本身关闭。

## 7. 实际回执应记录的范围

回执应列源提交、文件 SHA、实际版本、开始／结束时刻、内外时间、峰值 RSS、退出码、stdout/stderr 字节及 SHA，并分别记录以下最后完成阶段：

1. 真四点 $N/P$、mean、D 节点与 (10)。
2. 真 $\mathcal N$ 逆、全部十四来源及分母付款。
3. 固定 Sylvester 的实际双次数和矩阵阶数。
4. 实际行列式／第一伴随列的完整坐标返回。
5. (13) 的全部原普通分子及实际分母返回。
6. 仅旧单位支持剥除后的准确剩余范围。

脚本与输入足以重新定义此次目标；可重算系数、矩阵和大数据不入库、不经工具编码传送。官方实现接口参考 [python-flint 的 fmpq_mpoly 文档](https://python-flint.readthedocs.io/en/latest/fmpq_mpoly.html) 与 [fmpq_poly 文档](https://python-flint.readthedocs.io/en/latest/fmpq_poly.html)，实际运行版本以日志为准。这些接口资料只用于实现，不作为原数学断言的外部证明。
