# 正确 Phi / beta 零面的整条 Q+2s² 曲线：首次原奇均值二次、两小标量与全 QQ 纤维输入

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。

**状态：只完成静态源与本输入；数学尚未执行。** 根会话持有唯一首次执行。本文不预报标量非零、因式、次数等号、秩或整支排除。

## 1. 唯一输入、资源与真正新目标

源文件：

- `notes/2026-11-29-unit211-Phi-zero-beta-zero-entire-odd-mean-t-head-cross-norm-original-fibers-8542.py`
- Git blob：`a41813af9703f3ac96b7719980e30be161d73cba`
- UTF-8：27383 字节。
- SHA-256：`fd76efd4fe8859eec7b94798a4d90c360d8d363fd176d835cd52e7d573027c21`。
- 数学文件依赖：零。完整原定义、算术、原乘子返回与整常数域代码均自含。
- Python 3 / python-flint 0.9.0；绝对 **120 秒、1 GiB**，在导入 flint 前开始。
- 外层 driver **135 秒**；这不是额外数学预算，不允许延续或重置内层截止。

预定唯一首目标为整条未付曲线
$$
Q+2s^2=0,\qquad s=u-1
$$
上的完整 E3/NV/EBo 同点输入：真奇均值先给首一 $\lambda^2$，完整 E3 和 NV 除后形成一个 $t$ 次数至多二的交叉式 $C$、一个 $t$ 次数至多三的完整 NV 范数 $N$。**固定容量 $(2,3)$、固定五列**
$$
(C,\ tC,\ t^2C,\ N,\ tN)
$$
只作一次五阶首伴随组合，保全部降头。随后如得非零非恒定权支持，只处理它的所有完整 QQ 不可约域、原 $\lambda,t$ 纤维和固定原目标。

本输入不再生或读取旧 C37、H48、W71、旧 mean-pair、四矩列、原 $P_\Delta$ 投影、任何旧结果式或系数载荷；不续被冻结的同 Q Euclid。已有原 Gram 坐标只作为本次新曲线的必要定义重建。部分纯算术/整域程序模板来自此前代码文本，**没有执行旧源的 main、前缀或旧证明门**。

源在准备时只被 `ast.parse` 解析过；这不是数学执行。

## 2. 纯纸来源及准确原范围

本输入使用已完整证明、尚未另行计算的
[真奇均值首一二次与十二列](../results/R150-appendix-unit211-Phi-zero-beta-zero-true-odd-mean-monic-lambda-two-and-exact-twelve-column-model.md)，最终正文 blob
`ce094e54e12224c3cff7ea07b0f1b526c974f39f`。
其中 (12) 后已给完整 $N_4$ 推导，全部独占数学分隔符已由根整理。

原范围是正确 Phi、第二 NV 头、整个 $\beta=b_N=0$ 的同点七原必要系统，旧权环为
$$
A=\mathbb Q[u,Q,U^{-1}],\qquad
U=Q(Q-1)s(Q+4s)L(QM)(uQ-L)(3Q-2L)J,
$$
$$
L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,\quad\delta=1-Q,\quad
M=\delta\ell^2-m^2,\quad bc=M/(4\delta),
$$
$$
J=Q-4s^2,\quad T_0=-Q-4s,\quad P_{02}=2sL,\quad
\theta=u-\ell Q.
$$
原七式次序固定为
$$
F_0=E_2,\ F_1=E_1,\ F_2=N_1,\ F_3=E_3,\
F_4=NV,\ F_5=E_{B,e},\ F_6=E_{B,o}.
$$
这里 $F_i$ 只是七原索引，不能与 trace 符号 $F_2^{\rm trace}=2f$ 混淆。

[整个 u 零的实际原排除](../results/R150-appendix-unit211-Phi-zero-beta-zero-entire-u-zero-original-exclusion-and-u-unit.md)，正文 blob
`70349078ff4e3d7adab72e05c427b29355154bb2`，已由唯一原执行与全 QQ 五源回返给出
$$
(E_2,E_1,N_1,E_{B,e},u)=(1).
$$
根已刊 2725 / main `1be895d3ed616b8f08db96086afa440f6c181d56`。
所以本次可用 $A_u=A[u^{-1}]$ 表示同一原商。它不称 $u$ 在未取原理想商的裸 $A$ 中自动可逆，也不使用 W 支的单位。

本次所有输出只属于这条曲线与上述原范围。物理 $D\ne0$ 仅用于解释实际返回的正 $D$ 幂；源码从不反演 $D$。

## 3. 整条曲线的双向参数与全部旧分母

取同一个 $s=u-1$，有
$$
u=s+1,\qquad Q=-2s^2,\qquad
\ell=2-\frac1s,\quad m=\frac{s^2-s+1}{s},\quad
\delta=1+2s^2,
$$
$$
J=-6s^2,\qquad T_0=2s(s-2),\qquad
P_{02}=-4s^2(2s-1),\qquad
M=\frac{7s^3-6s^2+3s-2}{s}.
$$
反向仍是 $s=u-1$，所以没有选一个根或遗失曲线的一部分。
整个旧 $Uu$ 的拉回非零条件由以下唯一乘积表达：
$$
U_s=s(s+1)(s-2)(2s-1)(s^2-s+1)(2s^2+1)
(7s^3-6s^2+3s-2).
$$
源码直接定义这个乘积，并对 $s,u,Q,\delta,\ell,m,M,T_0,J,P_{02},3-2\ell$ 的正反分母作完整精除支撑检查。所有计算分母必须只含 $U_s$。

不加入新的 $\lambda$、$t$、$a_1$、范数头、交叉头或物理 $D$ 单位。所有 $s$ 复值由整个 QQ 多项式环与之后的完整常数域保留；这里只删除已经原证明不可能的 $U_s=0$。

## 4. 必要定义重建：真 Gram 与完整七原式

在这个参数环中，源码恢复
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda,\qquad
E=\frac{P_{02}\lambda+4s^2f+sT_0}{Q},
$$
$$
T=T_0E/P_{02}-\ell,\quad
\sigma=\{\ell(\lambda-\tfrac32)-T\}/m,\quad
w=\lambda-1-T,
$$
$$
V=f-E+bct,\quad A_1=2E,\quad W_1=T_0/2+2uf,\quad
x=(\theta V-mW_1)/M,\quad y=(\ell W_1-uV)/M.
$$
令 $\rho^2=\delta$，
$$
b=\ell/2+m\rho/(2\delta),\ c=\bar b,\quad
p=1+\rho,\ q=1-\rho,\quad X=x+\rho y,\ Y=\bar X,
$$
$$
r_B=X-(1-\ell)p-ct,\qquad r_C=Y-(1-\ell)q-bt.
$$
原四行是
$$
g_0=(0,0,p,q),\quad g_1=(0,A_1,r_B,r_C),\quad
g_B=(p,r_B,0,t),\quad g_C=(q,r_C,t,0).
$$
dual 乘法保留第二坐标 $v_0w_1+v_1w_0$；
真正 mean1 使用 $d*d$ 的第二坐标 $2d_0d_1$。
代码完整重建
$$
N_4(v)=2\tau(dv^2)-F_2^{\rm trace}\tau(v^2)
 -4\tau(v)\tau(dv)+2F_2^{\rm trace}\tau(v)^2+\tau(vDKv),
$$
其中 $F_2^{\rm trace}=2f$。两个 trace 项都保留，不沿旧错误 R 链。

谱值取 $h=\lambda-\tfrac12-\rho\sigma$、$k=\bar h$。
E2/E3 是 $b(h-1)^j+c(k-1)^j$ 减原目标；
NV 是完整 $N_4(1,w,h,k)$；
N1 是 $N_4(g_0+g_1)-N_4(g_0)-N_4(g_1)-4\lambda wP_{02}$。
这些定义全在同一个 $\lambda,t$ 上，不能把不同原式的根分别配对。

源码还准确返回纯纸新身份
$$
\frac{NV+2fE_2}{2}
=R E-f(R+4\lambda-3)-w\{u(\lambda-\tfrac32)+\theta\sigma\},
\quad R=(\lambda-\tfrac32)^2-\delta\sigma^2.
$$
由此 E2/E3/NV 均不含 $t$，$\lambda$ 次数上界依次 $2,3,3$。
只返回这次必要的新完整 NV 身份，不重建旧投影证书。

## 5. 真 EBo 二次与两个预定小标量

实际原系数必须完整返回
$$
h_B=[\lambda^2]E_{B,o}=-32us^2/J,\qquad
q_B=E_{B,o}/h_B=\lambda^2-a(t)\lambda-b(t).
$$
$h_B$ 已由第 2 节的原单位支付。
在本条曲线上，源码必须返回
$$
\deg_t a\le1,\qquad \deg_t b\le1.
$$
不满足这些定义或上界时按真实失败保存；不能更换输入。

只对完整 E3 和 NV 各作一次普通首一除法：
$$
F=Q_Fq_B+A_F+B_F\lambda,\qquad F\in\{E_3,NV\}.
$$
设 $r_3=A_3+B_3\lambda$、$r_V=A_V+B_V\lambda$。
两个固定目标为
$$
C=A_3B_V-A_VB_3=B_Vr_3-B_3r_V,
$$
$$
N=A_V^2+aA_VB_V-bB_V^2
 =(A_V+aB_V-B_V\lambda)r_V+B_V^2q_B.
$$
全部七原乘子从
$r_F=F-Q_FE_{B,o}/h_B$ 直接合成。
原恒等式和次数上界 $\deg_t C\le2,\deg_t N\le3$ 都要实际全返回。

这两个式子只是必要条件；单独 norm/cross 零不冒称七原商充分。
之后的完整原纤维程序正是为保留它们可能引入的额外支。

## 6. 固定五阶原伴随与终端权支持

以 $1,t,\ldots,t^4$ 为行、预定
$$
(C,tC,t^2C,N,tN)
$$
为列得到 $M_5$。不按实际降次改变容量、不换列、不试另一对。
令
$$
\omega_j=(-1)^j\det(M_5[\widehat0,\widehat j]).
$$
必须逐行返回
$$
M_5\omega=(\det M_5)e_0
$$
并通过全部列的七原标签得到
$$
\det M_5=\sum_{i=0}^6\Omega_iF_i .
$$
所有 $\lambda,t$ 头零都在这个普通恒等式内，不需要反演它们。

若 $\det M_5=0$，只记录零目标及完整七原返回，整个曲线保留，结束这一个输入；不改用实际低容量结果式。

否则令 $F_i=n_i/d_i$。先真正把 $\Omega_i$ 除以 $d_i$，
再对目标和全部七个实际原分子乘子取分母 LCM。
对所得到的普通身份只约除左端与**全部七个实际乘子**的共同因子，然后再次逐项乘回。
这是多项式恒等式约除，未知共同因子的零面没有被删除。

最后只剥除 $U_s$ 支撑，完整返回
$$
C_s(s)=\sum_{i=0}^6\widetilde\Omega_i\,n_i
\quad\text{在 }\mathbb Q[s,\lambda,t,U_s^{-1}]\text{ 中}.
$$
常数非零且这个返回成功，才直接排本曲线。非恒定 $C_s$ 则完整 QQ 因式分解、逐因子乘回并保每个重数。不会因多变量 gcd 为一、泛型满秩或有限权点就宣告整支空。

## 7. 全部 QQ 因子的完整同 lambda 原纤维

设 $C_s=c\prod_\phi\phi^{m_\phi}$ 为实际完整分解。排序固定按度数、规范字符串；不按有利输出选因子。
每个不可约 $\phi$ 保留整个
$$
K_\phi=\mathbb Q[s]/(\phi).
$$
不选单个复根、不取数值嵌入、不用模素数空性提升 QQ。
若 $U_s$ 在整个域中为零，该因子的全部嵌入都由原单位排除；否则全部原分母在这个域中通过扩展 Euclid 逆后完整乘回。

之后只对**本条曲线与该完整域中的新原**
$$
E_2(\lambda),\quad E_3(\lambda),\quad NV(\lambda)
$$
按这个固定次序作 degree-trimmed $\lambda$ gcd，每条 Euclid 边保全部七原标签并乘回。
首项是整域中的常数；实际为零时只降次，不能丢纤维。非零时可在完整域中求逆，不是泛域头逆。

若实际 gcd 是常数 1，立即作第 9 节的普通七原加 $\phi$ 返回。
若三式均零，保整个 $\lambda,t$ 纤维，结束该因子。若 gcd 非恒定，
$$
g(\lambda)\text{ 首一},\qquad 1\le d=\deg_\lambda g\le3
$$
有实际完整七原来源。所有 $\lambda$ 重数保留，不作平方自由化。

## 8. 真自由有限环境与全部原理想列

原 E1 的 $t^2$ 系数为
$$
a_E=-bc\,\ell Q/(2\delta),
$$
在第 3 节全图为单位。于是
$$
q_t=E_1/a_E\quad\text{首一二次于 }t.
$$
完整环境为
$$
K_\phi[\lambda,t]/(g(\lambda),q_t),
$$
是对 $K_\phi$ 真自由的 $2d$ 维代数，基
$$
\lambda^i t^j,\qquad 0\le i<d,\quad 0\le j<2 .
$$
先除 $q_t$、后除 $g$；$g$ 不含 $t$，所以此顺序保全部普通商及原标签。没有把一个任意行模块假作结合代数。

七条原式乘每一个基元，形成全部 $7(2d)$ 原列。
这完整生成有限代数中的原理想。
行消元只给原列线性组合，每个基向量关系和最终坐标都返回；
秩本身不是排空证明。

固定原目标依次为
$$
1,\ D_{\rm num},\ldots,D_{\rm num}^{\,2d},\qquad
D=\ell(2\lambda^2-2\lambda+1)-T^2.
$$
$D_{\rm num}$ 是同一点 $D$ 的普通分子，分母只含 $U_s$。
源码从不反演 $D$，也不根据早期输出改变目标列表。

只有实际零余式才进入完整普通回返。未零的目标如实保留其余坐标；全列表未完成或未闭即保该整域。有限维数只决定这个预定列表，不用“至多维数”猜测 nilpotence 已经发生。

## 9. 普通 QQ 七原返回与原重数提升

某个域实际返回目标后，首先在完整 $K_\phi[\lambda,t]$ 中合并七个原乘子；
再除各实际 $d_i$，返回原分子身份。
将这些整域系数全部提升为次数小于 $\deg\phi$ 的 QQ 多项式代表，并完整精除差式：
$$
D_{\rm num}^{\,r}
-\sum_{i=0}^6\widehat\Omega_i n_i
=\phi\,\Xi,\qquad 0\le r\le2d.
$$
$r=0$ 时左端目标是 1。这一普通
$\mathbb Q[s,\lambda,t]$ 恒等式必须全部乘回成功；不只检查一个矩阵坐标。

为保原 $m_\phi$，先按 $C_s$ 的互素因子 CRT 分开。只在相应
$R/(I_7,\phi^{m_\phi})$ 主分量中，$\phi$ 才幂零。
$r=0$ 的 $1=\phi\Xi$ 使整个主分量为零；
$r>0$ 则给
$$
D_{\rm num}^{\,r m_\phi}=0
$$
于该主分量，因此只在原物理 $D\ne0$ 范围排除它。
源码记录该原正幂，而不倒 $D$，不把一阶域结论直接冒称保留厚度的商已经相同。

如每个非禁因子都实际返回 1，可更强地说明本曲线的七原商为零；
若用了某个正 $D$ 幂，只作原 $D\ne0$ 图的整支排除。
未知/未返回的整域、$\lambda$ 重数、$t$ 双根及原 $\phi$ 厚度全部保留。
不从这些必要七式的非零商宣称实际物理解存在。

## 10. 唯一执行与冻结边界

全部参数、源、固定五列、域次序、原目标和资源在首次执行前确定。
不存在候选点表、替换 pair、增加预算、追加模素数、排序重试或从旧失败尾续算。

任何超时、内存边界或实现断言失败都保存原退出值、最后完整 checkpoint 和完整日志；
尚未返回的投影/整域/原目标保持未付，不写空性。
若新五阶标量为零，则整个曲线保持开放；不会改用另一个结果式。
若其中某个完整域未闭，只列准确保留范围，继续的数学必须是另一个真正新原输入。

此次只能由根会话第一次执行本冻结源。当前本文不含执行结果，也不产生普通 ISP、全 Phi 或全 beta 零面的完成声明。
