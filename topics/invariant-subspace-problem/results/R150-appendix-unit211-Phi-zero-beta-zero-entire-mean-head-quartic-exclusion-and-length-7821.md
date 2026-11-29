# 正确 Phi 的 beta 零面：整三均值头四次曲线原单位与全图三元模型

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

## 1. 本次结论

在正确 $\Phi=0$、物理 $D\ne0$、第二 NV 头内的整个 $\beta=b_N=0$ 图，记旧已付纯权环为 $A$，七原理想为
$$
I_7=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o})\subset A[\lambda,t].
$$
本次唯一执行已给出整四次权曲线
$$
P_\Delta=Q^2-2(u-1)^2Q
 +8(u-1)^2\big((u-1)^2+(u-1)-1\big)
$$
上的完整原单位。准确结论是
$$
\boxed{\quad 1\in I_7+(P_\Delta).\quad}                    \tag{1}
$$
实际最后的 $E_3,NV$ 两个乘子均为零，初始必要投影与旧 $u=0$ 原证明也不使用它们。因此同一范围内还有更强的
$$
\boxed{\quad
1\in(E_2,E_1,N_1,E_{B,e},E_{B,o},P_\Delta).
\quad}                                                    \tag{2}
$$
这是原理想单位，包含同点的全部复嵌入及重数；没有反演 $D$、选一个复根或把模素数空性提升到 $\mathbb Q$。

由既成
$$
\Delta_t=\frac{4Ms^3}{J\delta^2L}P_\Delta
$$
及旧前置单位，$P_\Delta$ 与 $\Delta_t$ 在原五式商、因而在 $I_7$ 商中均为单位。原三均值的头开图现在覆盖整个当前 $\beta=0$ 原商。第 7 节将已成三元环境推广到全图，并把既有有限长度上界从 $15642$ 收紧到 $7821$。

本篇没有排除整个 $\beta=0$ 图，更没有排除整个正确 Phi 图。本次关闭的是上述完整 $P_\Delta=0$ 头零支。

本次证据为[冻结输入](../notes/2026-11-29-unit211-Phi-zero-beta-zero-mean-t-head-quartic-entire-rational-curve-original-fibers-8542-input.md)、[唯一源码](../notes/2026-11-29-unit211-Phi-zero-beta-zero-mean-t-head-quartic-entire-rational-curve-original-fibers-8542.py)及[完整实际回执](../notes/2026-11-29-unit211-Phi-zero-beta-zero-mean-t-head-quartic-entire-rational-curve-original-fibers-8542-execution.json)。以下只解释已实际返回的原身份与其纯代数后果。

## 2. 原范围、整 u 零支与完整有理参数图

令
$$
\begin{gathered}
s=u-1,\quad \delta=1-Q,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,\\
M=\delta\ell^2-m^2,\quad bc=M/(4\delta),\quad
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL .
\end{gathered}
$$
与[原 beta 零仿射图](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-bN-zero-complete-affine-f-t-original-twelve-columns.md)相同，
$$
A=\mathbb Q[u,Q,U^{-1}],\qquad
U=Q(Q-1)s(Q+4s)L(QM)(uQ-L)(3Q-2L)J.                       \tag{3}
$$
不在 (3) 中的纯权首项没有自动获得逆。

[整四次曲线纯证明](R150-appendix-unit211-Phi-zero-beta-zero-mean-t-head-quartic-and-entire-rational-weight-curve.md)已证明
$$
P_\Delta=JL-2s(2u-3)T_0,\qquad
(\Delta_t)=(P_\Delta)\quad\text{在 }A\text{ 中}.             \tag{4}
$$
它还完整处理了 $u=0$：旧 $L$ 单位使 $Q=-2$，真正原二矩为
$$
E_2=9\lambda^2-13\lambda+\frac{23}{4}.
$$
原三均值给
$$
r=(E_1+3E_{B,e}-3E_{B,o})/2=16\lambda^2+9,\qquad
l=9r-16E_2=208\lambda-11,
$$
以及普通身份
$$
2704r-(l+22)l=24457.                                      \tag{5}
$$
故 $1\in(E_2,E_1,E_{B,e},E_{B,o},P_\Delta,u)$。
本次没有重算或再执行 (5)；使用的是这个已经成立的原单位结论。
因此 $u$ 在加入这些原式后的整 $P_\Delta=0$ 商中可逆，不仅是点集非零。

令
$$
z=Q/s-s,\qquad \nu=(z-3)/u,\qquad D_\nu=\nu^2+7.
$$
原曲线给
$$
D_\nu u=6(1-\nu),\qquad
D_\nu\left(1+\frac{u(\nu+1)}6\right)=8.
$$
所以 $D_\nu$ 也在同一原商中为单位，全部曲线可双向恢复为
$$
\boxed{
u=\frac{6(1-\nu)}{\nu^2+7},\qquad
Q=\frac{4(\nu^2+6\nu+1)(\nu^2-5)}{(\nu^2+7)^2}.
}                                                        \tag{6}
$$
这个运输没有选择 $P_\Delta$ 的单个 $Q$ 根。$u=0$ 原支已由 (5) 排除，(6) 因而覆盖全部其余原曲线，包括后续原商中的幂零结构。

本源只把 (3) 的旧单位和这里已证的 $u,D_\nu$ 拉回。记录中的参数旧单位乘积总次数为 $33$、$34$ 项，SHA256 为
5057e3ce57296c698e9b25f5f437c782862abe6c4da9946637b6c2a9e110d0a0。
每个实际恢复和原式分母都逐次以这个支持支付并完整乘回。没有新增 $\lambda,t,D$ 或未知值头的逆。

## 3. 首个新投影的四原列与全部七源返回

全部原式在 (6) 上仍用同一点的 $\lambda,t$。其恢复是
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda,\qquad
E=\frac{P_{02}\lambda+4s^2f+sT_0}{Q},
$$
$$
T=T_0E/P_{02}-\ell,\quad
\sigma=\frac{\ell(\lambda-\tfrac32)-T}{m},\quad
w=\lambda-1-T,\quad
V=f-E+bct .
$$
随后按真正 $\rho^2=\delta$ Gram 构造七原式；$E_1$ 始终含真正 dual 乘积 $2d_0d_1$，完整 $N_1$ 和 NV 都从原定义构造。

原
$$
a_E=[t^2]E_1=-\frac{bc\,\ell Q}{2\delta}
$$
是旧单位。设 $k_e=[t^2]E_{B,e}$、$k_o=[t^2]E_{B,o}$，定义新的
$$
B_q=\ell E_{B,e}+mE_{B,o}
-\frac{\ell k_e+mk_o}{a_E}E_1 .                            \tag{7}
$$
本次逐项返回了 (7) 的全部七原标签和 $t$ 的完全消失；$E_2,B_q$ 的实际 $\lambda$ 次数都是二。
其分子、分母的实际次数 $(\nu,\lambda,t)$ 为：

| 原式 | 分子次数 / 项数 | 分母次数 / 项数 |
|---|---:|---:|
| $E_2$ | $(9,2,0)$ / 30 | $(9,0,0)$ / 10 |
| $B_q$ | $(9,2,0)$ / 30 | $(8,0,0)$ / 9 |

唯一固定投影是四列
$$
E_2,\quad\lambda E_2,\quad B_q,\quad\lambda B_q
$$
在基 $(1,\lambda,\lambda^2,\lambda^3)$ 中的 $4\times4$ 矩阵。
其容量始终是 $2+2$，没有因特定首项变化而选择另一个目标。
首伴随列的全部四坐标返回后，将两个 $B_q$ 乘子合回 (7)，再合并全部七个实际原乘子。

所有七式先取真正已付分母，随后才对这些最终普通分子乘子清分母、约共同内容，并完整乘回。实际结果为：

| 终端对象 | $\nu$ 次数 | 项数 |
|---|---:|---:|
| 全七终端分母 LCM | 38 | 39 |
| 目标与全七乘子的共同内容 | 2 | 3 |
| 其后剥除的已付参数支持 | 14 | 15 |
| 新必要 $C_\nu$ | 24 | 25 |

因此在参数图的原理想中真正有
$$
C_\nu=\sum_{i=0}^{6}\Omega_i N_i,                           \tag{8}
$$
其中 $N_i$ 是七原式的普通分子，所有 $\Omega_i$ 的分母均是已经支付的参数单位。共同内容的零面由约后的普通原身份覆盖，不能将其误记为新的物理单位。

三变量编码的 $C_\nu$ profile SHA256 为
935b8199d730294fca2abda405ce33886f79e19119c88b8f4161d576679823ce。
同一多项式转为一变量规范后，profile SHA256 为
7f753515e07dc4c8a1998daeadb2180afe14b42b8180cdd7e3c067fb38e80906。
这两种编码不同，不是两个数学目标。

本次没有以 $C_\nu\ne0$ 宣称曲线排空；它随后完整处理了 $C_\nu=0$。

## 4. 唯一整个 QQ 常数域与真正同 lambda gcd

完整 $\mathbb Q[\nu]$ 因式和乘回实际给出
$$
C_\nu=64\,\phi(\nu),                                      \tag{9}
$$
其中 $\phi$ 是一个次数 $24$、$25$ 项的不可约多项式，重数恰为一。
其一变量 profile SHA256 为
f497b22328f31900b26e5d9595e1de541e4cb2363910dc24f37af3cd52eaf964。
没有遗漏其他因子或重数；(9) 全部相乘回原 $C_\nu$。

于是本次只需进入整个数域
$$
K=\mathbb Q[\nu]/(\phi).
$$
所有系数逆均由完整扩展 Euclid 和乘回验证，保留该域的全部 $24$ 个复嵌入；没有选单个复数近似根或使用模素数替代。

在 $K[\lambda]$ 中按实际次数修剪 $E_2,B_q$，返回的新同 $\lambda$ gcd 为真正首一一次式
$$
g_\lambda=\lambda+\gamma,\qquad
g_\lambda\in(E_2,B_q)\subset I_7.                         \tag{10}
$$
(10) 的原七标签完整返回，profile SHA256 为
60aaf9a22d1971594d70d8b88dca097d78cce19f8cd7e362df919d294bc0e8c6。
这是一次的必要同点关系；不是一般函数域上得到一个常数就丢弃整权例外。

再取真正首一
$$
q_t=E_1/a_E.
$$
先后两个首一关系给实际自由代数
$$
\mathcal E=K[\lambda,t]/(g_\lambda,q_t),
$$
其 $K$ 维数恰为二、基为 $(1,t)$；若只把它看作 $\mathbb Q$ 向量空间则维数为 $48$。
这是环境的自由性，不是原七式商的自由性。

本次完整构造全部七式及其 $t$ 倍共 $14$ 列。
每次普通首一短除都保留 $g_\lambda,q_t$ 的两个商，并将其加回七个真正原式。
完整原理想列的 $K$ 秩实际为二。程序没有仅凭秩结束，而是接着对事前固定第一个目标 $1$ 作了完整原返回。

## 5. 原目标 1：从两坐标到普通 QQ 七源加 phi

事前目标序列为
$$
1,\quad N_D,\quad N_D^2,\ \ldots,\quad N_D^{\dim_K\mathcal E},
$$
其中 $N_D$ 是真实物理 $D=\ell A_2-T^2$ 的普通分子，只允许正幂。本次第一个目标就已返回；后面的 $D$ 正幂没有进入。

实际为
$$
1=\sum_{i=0}^{6}\omega_iN_i
       \quad\text{在 }K[\lambda,t]\text{ 中}.             \tag{11}
$$
$\omega_i$ 合并了完整 $14$ 列的来源、全部首一商和原七式分母。
随后把每个域系数取次数小于 $24$ 的 $\mathbb Q[\nu]$ 代表，得到真正普通多项式
$\widetilde\omega_i\in\mathbb Q[\nu,\lambda,t]$。
程序不是仅核模 $\phi$ 的两个坐标，而是精除完整差式并返回
$$
\boxed{
1=\sum_{i=0}^{6}\widetilde\omega_iN_i+B_\phi\phi
   \quad\text{在 }\mathbb Q[\nu,\lambda,t]\text{ 中}.
}                                                        \tag{12}
$$
实际 $B_\phi$ 的次数为 $(14,3,2)$，总次数 $16$、$124$ 项；
其 SHA256 为
9db432844bf4e8ef4547a2b994b40f4813d66bfc0ae530c83bbc94cba6770153。

原七乘子的实际几何次数如下：

| 原式 | $\deg_\lambda\widetilde\omega_i$ | $\deg_t\widetilde\omega_i$ | $\nu$ 次数 / 项数 |
|---|---:|---:|---:|
| $E_2$ | 1 | 0 | 23 / 48 |
| $E_1$ | 1 | 0 | 23 / 48 |
| $N_1$ | 0 | 0 | 23 / 24 |
| $E_3$ | 零 | 零 | 零 |
| $NV$ | 零 | 零 | 零 |
| $E_{B,e}$ | 1 | 0 | 23 / 48 |
| $E_{B,o}$ | 1 | 0 | 23 / 48 |

由 (8)–(9)，$\phi$ 本身已经在参数图的原理想中。把 (8) 代入 (12) 即给整个参数曲线上的原单位，不留任何 $\phi$ 纤维。
实际 $\phi$ 的重数为一，所以没有需要另作的高重数提升；输入和因式乘回始终保留了重数，没有先把它平方自由化后遗失理想信息。

结合第 2 节的 (5)、完整参数逆及全部已付分母，即得 (1)。整个链没有 $D$ 逆，输出目标明确是常数 $1$。

又因为 (8) 的 $N_1,E_3,NV$ 标签为零，(12) 的 $E_3,NV$ 标签也为零，且 (5) 仅用 $E_2$ 和三个均值，完全相同的组合已经证明 (2)。这项加强只是读取实际非零乘子的范围，不是另一次运行或新的系数计算。

## 6. 精确执行身份与资源

本源只执行了一次，使用 Python 3.12.14 与 python-flint 0.9.0；没有 Actions 数学 run，执行种类为本地 Linux terminal Python。

| 项目 | 实际值 |
|---|---|
| 源 git blob | 32198cca59718f6f1443ea7d5857091b50cf5eb2 |
| 源字节 / SHA256 | 24616 / 88681247e8b07769453bc2d69db9d8ba22aa0288dee682ba8e7daef2c7e25b50 |
| 输入 git blob | 2fd26e3ff75d21527cbf2077fc1472fdbfbe0ffd |
| 源与规则读取 commit | e7cd7d92a4c49b2a220a7b095141445133672c32 |
| UTC 开始 / 结束 | 2026-11-29 01:24:26.935075 / 01:24:27.255539 |
| driver elapsed | 0.32044355900143273 秒 |
| 最大子进程 RSS | 29260 KiB |
| 源退出码 | 0 |
| 原预算 | 内层绝对 120 秒 / 1 GiB；外层 135 秒 |
| stdout | 17948 B / 7 条数学记录；无无法解析行 |
| stdout SHA256 | f7fb6f687aae33d767ecb973acc37f37f8a6e8caa569b15af5798693a4fb10d0 |
| stderr | 0 B |
| 完整回执 git blob | ff29afb1115465783c6489a2f3e4d8208fecc524 |
| 回执字节 / SHA256 | 31087 / eae4a33dcbefbcbec1315d6a0253e790e2a74b3da97ae7d45999d521074a7291 |

driver 本身不作 pull；它实际读取上述 commit 的根与主题 README，分别为
99c5ad8d06e939e6cfbbab1afdeffa5463f15f18、
5fbd905291dd044c88d35bd9c07ac0e586ff795a。
没有外层超时、额外调用或资源续轮。

七条真实记录的先后完成时间为：

| 阶段 | 秒 |
|---|---:|
| 整曲线恢复、完整新 $B_q$ 与原值 | 0.1034034070 |
| 固定 $2+2$ 投影及全部七原终端 | 0.1181172090 |
| 完整 QQ 因式与重数乘回 | 0.1192103240 |
| 整个 $K_{24}$ 中同 $\lambda$ 一次 gcd | 0.1440952410 |
| 真自由二元环境及全部 14 原列 | 0.2646405060 |
| 目标 1 与普通 QQ 七源加 $\phi$ 返回 | 0.2790434700 |
| 全曲线终端结果 | 0.2794249270 |

最终统计包含 $8018$ 次精确多项式乘回、四个伴随坐标、
$17$ 次完整数域逆、两次同 $\lambda$ 除法、
$40$ 次首一短除步骤、$14$ 个原列、
一次普通七源单位返回和一次完整 QQ 提升。
这些数是实际记录，不把理论包络维数冒充已展开的更大矩阵。

## 7. 全 beta 原商上的 Delta 单位、三元包络与长度 7821

设
$$
r_e=p_e+h_et,\qquad r_o=p_o+h_ot,\qquad
h_e=e_0+e_1\lambda,\quad h_o=o_0+o_1\lambda .
$$
既成三均值原身份是
$$
\Delta_t t+g=e_1r_o-o_1r_e,\qquad
\Delta_t=e_1o_0-o_1e_0,\quad g=e_1p_o-o_1p_e.              \tag{13}
$$
由 (2)、(4)，$\Delta_t$ 在当前原五式商中已经是单位，因此 (13) 的恢复
$t=-g/\Delta_t$ 现在覆盖整个原七式商，不再留下一个待处理的头零支。

令 $A'=A[\Delta_t^{-1}]$。在原商中这个局部化是同构；
不能据此声称 $\Delta_t$ 是裸 $A$ 的单位。
沿[幺模三矩的原首一三次](R150-appendix-unit211-Phi-zero-beta-zero-unimodular-moments-and-exact-six-by-thirty-original-presentation.md)，仍有同点必要
$$
q_\lambda=\lambda^3+c_2\lambda^2+c_1\lambda+c_0
\in(E_2,E_3,NV),\qquad c_i\in A .
$$
于是
$$
\mathcal E_3=A'[\lambda,t]/(t+g/\Delta_t,\ q_\lambda)
\simeq A'[\lambda]/(q_\lambda)                            \tag{14}
$$
是真正自由秩三的环境，基为 $(1,\lambda,\lambda^2)$。
原 $I_7$ 商是其进一步的原理想商，不称自由。
[已成三均值完整模型](R150-appendix-unit211-Phi-zero-beta-zero-true-three-mean-t-head-and-exact-three-original-model.md)
的七原式各乘三基给完整 $3\times21$ 呈示；本次只是用已证头单位将其范围扩大到整个当前原商，不重新运行该 21 列目标。

又由[W71 全图必要支持](R150-appendix-unit211-Phi-zero-beta-zero-three-mean-original-W71-global-support-and-length-15642.md)及[既成 C37](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-bN-zero-original-C37-weight-cover.md)，
两纯权必要式的双次数分别为
$$
(\deg_uW,\deg_QW)=(69,36),\qquad
(\deg_uC,\deg_QC)=(36,19).
$$
W 的完整 QQ 不可约性与总次数差已经给二者无公共曲线；
其权 Artin 商长度至多
$$
69\cdot19+36\cdot36=2607.
$$
局部化 $\Delta_t$ 只删除这个有限 Artin 商的分量，不增加长度。
在其上，(14) 的三个真实生成元覆盖整个原七式商。因此
$$
\boxed{\quad
\operatorname{length}_{\mathbb Q}\big(A[\lambda,t]/I_7\big)
\le 3\cdot2607=7821 .
\quad}                                                    \tag{15}
$$
这里使用同一已付权环及全部原恢复。随后按真实物理 $D$ 局部化也不增加有限长度。
(15) 不包括另添 $\rho$ 或独立原尺度 $U_0$ 的代数，不把这两个坐标的有限次数默默包含进来。

(14)–(15) 没有恢复任何旧错误 compact 链，也没有重启冻结的 H48 同 Q Euclid、旧 C37 或旧投影。下一步可以在现在完整覆盖全图的三元环境中加入真正新的原值目标；现有结果本身仍不宣称整个 beta 零图为空。
