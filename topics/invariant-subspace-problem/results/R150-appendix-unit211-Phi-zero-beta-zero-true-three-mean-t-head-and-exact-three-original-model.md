# 正确 Phi 的 beta 零面：完整三均值的一次 t 恢复与精确三元原模型

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

本篇给出一个与已冻结同 $Q$ 目标不同的原结构：完整三个均值提供
$$
\Delta_t(u,Q)t+g(u,Q,\lambda)\in(E_1,E_{B,e},E_{B,o}),
\qquad \deg_\lambda g\le2.                                  \tag{1}
$$
$\Delta_t$ 是非零纯权有理函数，分母只含原已付单位。它的整个零面保留；本篇不称其为物理单位。在明确的 $\Delta_t\ne0$ 图上，原首一 $\lambda^3$ 将七原条件的环境降为真正自由三元，全部七条原式及其 $\lambda,\lambda^2$ 倍给准确的 $3\times21$ 呈示。

后续可从固定的完整 $N_1,E_{B,e},E_{B,o}$ 三条余式取一次伴随原组合。只有把全部七原乘子合并、清除实际分母并共同约除后所得的普通恒等式，才能返回整个旧权图，包括 $\Delta_t=0$。本篇不预报这项固定伴随目标的非零性、因子或单位。

## 1. 范围与既成首一环境

采用[H48 与原首一三次](R150-appendix-unit211-Phi-zero-corrected-beta-zero-four-moment-H48-and-length-20160.md)及[幺模三矩与精确六元模型](R150-appendix-unit211-Phi-zero-beta-zero-unimodular-moments-and-exact-six-by-thirty-original-presentation.md)的正确 $\Phi=0$、物理 $D\ne0$ 第二 NV 头内整个 $\beta=b_N=0$ 图。

记
$$
s=u-1,\quad \delta=1-Q,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,
$$
$$
M_n=2uL-L^2-u^2Q,\quad M=M_n/Q,\quad bc=M/(4\delta),
$$
$$
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL,
$$
$$
U=Q(Q-1)s(Q+4s)L M_n(uQ-L)(3Q-2L)J,\qquad
A=\mathbb Q[u,Q,U^{-1}].
$$
七原式仍按
$$
F=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}),\qquad I_7=(F)
                                                                    \tag{2}
$$
排列，全部来自同一点的真正 dual Gram、完整 $N_4$ 极化与完整 NV。没有新增 $u,\lambda,t,D,\beta$ 的逆。

既成原 $E_1$ 的 $t^2$ 系数是
$$
a_E=-\frac{bc\,\ell Q}{2\delta}\in A^\times.
$$
故
$$
q_t=E_1/a_E=t^2-c_2(\lambda)t-c_0(\lambda),\quad
\deg_\lambda c_2\le1,\quad\deg_\lambda c_0\le2.                \tag{3}
$$
既成原三矩组合还给
$$
q_\lambda=\lambda^3+q_2\lambda^2+q_1\lambda+q_0
 \in(E_2,E_3,NV),\qquad q_i\in A,                            \tag{4}
$$
它不含 $t$。因此原六元环境是顺次两个首一商；本篇没有重跑其证明或 H48 的因式分解。

## 2. 从两个完整均值提取一个纯权头

设 $k_e,k_o\in A$ 为完整 $E_{B,e},E_{B,o}$ 的 $t^2$ 系数。只作必要定义
$$
r_e=E_{B,e}-k_eq_t=p_e(\lambda)+h_e(\lambda)t,
$$
$$
r_o=E_{B,o}-k_oq_t=p_o(\lambda)+h_o(\lambda)t.                 \tag{5}
$$
原同点恢复对 $(\lambda,t)$ 仿射，三个完整均值至多二次，故
$$
\deg_\lambda p_e,\deg_\lambda p_o\le2,\qquad
h_e=e_0+e_1\lambda,\quad h_o=o_0+o_1\lambda,\quad e_i,o_i\in A.
$$
固定
$$
\Delta_t=e_1o_0-o_1e_0,\qquad g=e_1p_o-o_1p_e.
                                                                    \tag{6}
$$
则没有任何除法即有
$$
\begin{aligned}
\Delta_t t+g
 &=e_1r_o-o_1r_e\\
 &=e_1E_{B,o}-o_1E_{B,e}
   -\frac{e_1k_o-o_1k_e}{a_E}E_1.
\end{aligned}                                               \tag{7}
$$
这是完整三原式身份，且 $\deg_\lambda g\le2$。任何 $e_1,o_1,h_e,h_o$ 的零点都保留。尤其没有用某一个均值的一次头恢复 $t$ 后丢掉该头零面。

$\Delta_t$ 的非零性可直接由合法有理权点 $(u,Q)=(2,2)$ 作纸面验证。此时
$$
\ell=m=1,\quad\delta=-1,\quad bc=\tfrac12,\quad
f=1-2\lambda,\quad E=-1-2\lambda,
$$
$$
x_0=\tfrac12-4\lambda,\quad y_0=\tfrac32+4\lambda,\quad
x=x_0,\quad y=y_0+\tfrac12t.
$$
代入完整真均值的偶奇式，得到下列实际系数恒等式：

| 原式 | $t^2$ 系数 | $t$ 系数 |
|---|---:|---|
| $E_1$ | $1/2$ | $3+12\lambda$ |
| $E_{B,e}$ | $1/2$ | $3+8\lambda$ |
| $E_{B,o}$ | $1$ | $2+12\lambda$ |

因此
$$
h_e=-4\lambda,\qquad h_o=-4-12\lambda,\qquad
\Delta_t(2,2)=16\ne0.                                      \tag{8}
$$
这里只证明 (6) 在原权函数环中非零，不声称该点满足七原式，也不把非零性当作全图可逆性。这一纸算不要求新执行。

## 3. 头补图上的真实自由三元环境

写 $A_\Delta=A[\Delta_t^{-1}]$。在这个明示开图中，(7) 给
$$
q_L=t+\frac{g}{\Delta_t}\in I_7A_\Delta[\lambda,t].
$$
结合 (4)，
$$
S_\Delta=A_\Delta[\lambda,t]/(q_L,q_\lambda)
 \simeq A_\Delta[\lambda]/(q_\lambda)                         \tag{9}
$$
是自由秩三代数，基为
$$
(1,\lambda,\lambda^2).
$$
证明是先以首一 $q_L$ 消 $t$，再以不含 $t$ 的首一 $q_\lambda$ 作普通除法。它不假设原七式商自由，也不假设旧三元余式具有某种未证的合流性。

对每条 $F_i$，执行这两个有固定顺序的普通除法，保留完整标签：
$$
F_i=R_i+A_iq_L+B_iq_\lambda,\qquad
R_i\in A_\Delta+A_\Delta\lambda+A_\Delta\lambda^2.            \tag{10}
$$
$q_L,q_\lambda$ 都有同七原式的显式乘子，所以每个 $R_i$ 也有完整同七原标签。反过来，(10) 说明加入全部 $R_i$ 不改变原商。于是
$$
A_\Delta[\lambda,t]/I_7
 \simeq S_\Delta/(R_0,\ldots,R_6).                            \tag{11}
$$
在真代数 $S_\Delta$ 中，任意乘子都是 $1,\lambda,\lambda^2$ 的 $A_\Delta$ 组合。因此其原理想恰由
$$
R_i,\quad \lambda R_i,\quad \lambda^2R_i\quad(0\le i\le6)
                                                                    \tag{12}
$$
的普通首一余式生成。这是一个准确的 $3\times21$ 模呈示，保留任意重根与非约化权基变换。它只是 (11) 的完整模呈示，没有把极大子式理想等同原消去理想。

在 $\Delta_t=0$ 上不能使用 (9) 的分母；完整六元原模型仍在，且 (7) 只给必要式 $g=0$。本篇不删除该整支。

## 4. 一个固定的全七原伴随目标

按 (12) 的顺序，每条原式的三个幂次依次放列。固定选择列
$$
(6,15,18),
$$
即完整 $N_1,E_{B,e},E_{B,o}$ 的零次倍余式。令 $B$ 是这三列的 $3\times3$ 系数矩阵，$e_0=(1,0,0)^t$。普通伴随身份给
$$
B\,\operatorname{adj}(B)e_0=\det(B)e_0.                       \tag{13}
$$
合并三条余式的完整七原标签，得到
$$
d=\det(B)=\sum_{i=0}^6\Omega_iF_i,\qquad
d\in A_\Delta,\quad\Omega_i\in A_\Delta[\lambda,t].           \tag{14}
$$
三列固定一次；若 $d=0$，只能保留零目标，不后选另三列。

(14) 的分母可能含未付 $\Delta_t$。因此不能只因 $d$ 在函数域非零而把它或 $\Delta_t$ 支付成原单位。返回全图时，先写 $F_i=n_i/d_i$ 并把 $\Omega_i/d_i$ 的全部终端分母和 $d$ 的分母取同一 LCM $D_f$。完整普通返回
$$
D_fd=\sum_i\left(D_f\Omega_i/d_i\right)n_i.                   \tag{15}
$$
随后只能约去左端和所有七个右乘子的实际共同多项式因子，并再次完整返回；最后只剥旧 $U$ 的因子，将同一剥离乘积运输到全部乘子分母。

如果这些步骤实际完成，所得 $W(u,Q)$ 满足
$$
W=\sum_i\widetilde\Omega_i n_i,\qquad
\widetilde\Omega_i\in A[\lambda,t],                           \tag{16}
$$
从而是整个旧 $\beta=0$ 权图上的原必要支持。因为 (15) 及共同约除后的身份是普通多项式恒等式，(16) 也包含 $\Delta_t=0$；不是只从稠密开图外推。

若 $W$ 非恒定，全部 $W=0$ 仍须保留；只有实际返回非零常数的完整七原身份，才可排空原支。若目标为零或预算触界，也不预报非零、因式、长度改进或排空。

## 5. 与既成和冻结目标的区别

本篇的新结构使用完整三个均值的 $t$ 头和完整 $N_1$，没有调用或继续 H48/$N_3$/$N_V$ 的同 $Q$ Euclid，没有重做 $C_{37}$，也没有重跑旧均值的 $K$、单范数或两个 $\lambda$ 结果式。

必要原 Gram、首一 $q_t$ 和首一 $q_\lambda$ 是这里的参数定义。新的执行目标应只登记 (7)、全部 (10)–(12)、固定 (13)–(16) 及真正完成的新头/新支持因式；旧结论不再作为新门。任何计算均须有唯一事先固定的资源预算和准确实际回执。本篇自身是纯证明，没有执行数学源。
