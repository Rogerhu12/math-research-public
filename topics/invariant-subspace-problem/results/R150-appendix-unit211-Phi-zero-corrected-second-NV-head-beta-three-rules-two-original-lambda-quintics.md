# R150 补充：正确 Phi 第二 NV 头的真 beta 三规则与两条完整原 lambda 五次

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

## 1. 已完成的结论

在当前正确 $\Phi=0$、物理 $D\ne0$ 图的第二完整 NV 头
$$
\ell(3-2\lambda)+2T+2m\sigma=0                                  \tag{1}
$$
上，令 $\beta=b_N$ 为真正原 $N_1-2(u-1)E_1$ 的 $t$ 斜率。本次唯一实际执行已完成两个新原理想身份
$$
\boxed{C_E(u,Q,\lambda)=\sum_{j=0}^{6}\Omega_{E,j}F_j,\qquad
       C_V(u,Q,\lambda)=\sum_{j=0}^{6}\Omega_{V,j}F_j,}             \tag{2}
$$
其中原式顺序严格为
$$
(F_0,\ldots,F_6)=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}).            \tag{3}
$$
全部 $\Omega$ 属 §2 的旧已付权环上的普通多项式环；没有 $\beta$、$t$、$\lambda$、$D$ 或新头的逆。两式的原乘子已经完整返回，$\Omega_{E,4}=0$，$\Omega_{V,3}=0$。

实际两个非零多项式的 $\lambda$ 次数均为 $5$：

| 原三列组 | $\deg_u$ | $\deg_Q$ | $\deg_\lambda$ | 总次数 | 单项数 |
|---|---:|---:|---:|---:|---:|
| $(E_3,E_{B,e},E_{B,o})$ 的 $C_E$ | 22 | 11 | 5 | 26 | 903 |
| $(NV,E_{B,e},E_{B,o})$ 的 $C_V$ | 25 | 13 | 5 | 29 | 1209 |

按源码五指数 $(u,Q,\lambda,\beta,t)$ 的升序规范编码，两条最终多项式 SHA256 分别为

- $C_E$：`494daa203fcadf575a8959efb022e854d58381a2f26fce884f0d9bf0d34c9e23`；
- $C_V$：`94a369064acb4f7128ee017612bc9382c653e97ecf28e7c4b8b25d13f46fadd8`。

(2) 覆盖整个当前第二头，**包括整 $\beta=0$ 及既成 $C_{37}=0$ 权曲线**。本次未反演二者，也没有计算两新五次的 gcd、结式或共同零集。两条 $\lambda^5$ 首项都未付单位，全部首项零纤维保留；本篇不排整个第二头、整个 Phi 或普通 Hilbert ISP。

[冻结源](../notes/2026-11-29-unit211-Phi-zero-corrected-second-NV-head-beta-three-rules-two-three-column-original-cofactors-8542.py)、[首次输入](../notes/2026-11-29-unit211-Phi-zero-corrected-second-NV-head-beta-three-rules-two-three-column-original-cofactors-8542-input.md)和[完整实际回执](../notes/2026-11-29-unit211-Phi-zero-corrected-second-NV-head-beta-three-rules-two-three-column-original-cofactors-8542-execution.json)共同固定这些对象和全部原乘子来源。正文用有限规则与伴随公式定义它们，不另保存展开系数载荷。

## 2. 系数环与原单位的准确范围

记
$$
s=u-1,\quad\delta=1-Q,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,
$$
$$
M_n=2uL-L^2-u^2Q,\quad M=M_n/Q,\quad bc=M/(4\delta),
$$
$$
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL,\quad
\theta=u-\ell Q.                                                \tag{4}
$$
取
$$
A=\mathbb Q[u,Q,U^{-1}],\qquad
U=Q(Q-1)s(Q+4s)L M_n(uQ-L)(3Q-2L)J.                             \tag{5}
$$
这是用于覆盖当前物理图的系数环，不是将额外单位任意赋给所有未局部化的抽象模型。

$P_{02}=2sL$、$M_n=4bc\delta Q$ 与原规范给对应单位。$m$ 使用已恢复的完整原等权排除。$3Q-2L=Q(3-2\ell)$ 仅由[当前第二头与 ell=3/2 的完整原排除](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-ell-three-halves-complete-original-exclusion.md)支付；不借 W，也不外推到其他 Phi 头。$J$ 由[正确 A0 第一线性支](R150-appendix-unit211-Phi-zero-true-Azero-first-linear-branch-exclusion.md)及[第二线性支和整 A0](R150-appendix-unit211-Phi-zero-true-Azero-second-linear-and-whole-curve-exclusion.md)支付，不是本篇新结论。

每个实际分母均检查只有 $u,Q$，反复与 (5) gcd 精除并乘回，最后确为常数。本次共完成 66 个不同分母的旧支持返回。$u,\lambda,\beta,t,D,C_{37}$ 均没有作为新逆使用；特别没有从 [C37 必要支持](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-bN-zero-original-C37-weight-cover.md)的补图结论偷去它的零曲线。

原物理 $D\ne0$ 是本篇应用范围；程序和下文原理想身份都没有除 $D$。后续如对几何变量再局部化，不能仅凭本篇把所得整个商称为权环上的有限自由模。

## 3. 同一个原 Gram 上的真 beta 坐标

由[完整原 JX 身份](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-bN-zero-original-JX-identity-and-lambda-affine-chart.md)，设置
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda
  -\frac{\delta}{s\ell J}\beta,\qquad
E=\frac{P_{02}\lambda+4s^2f+sT_0}{Q},
$$
$$
T=\frac{T_0E}{P_{02}}-\ell,\qquad
\sigma=\frac{\ell(\lambda-3/2)-T}{m},\qquad w=\lambda-1-T.          \tag{6}
$$
再取
$$
V=f-E+bc\,t,\quad A_1=2E,\quad W_1=T_0/2+2uf,
$$
$$
x=\frac{\theta V-mW_1}{M},\quad
y=\frac{\ell W_1-uV}{M},\quad
x_0=x-\frac{\theta t}{4\delta},\quad
y_0=y+\frac{ut}{4\delta}.                                       \tag{7}
$$
唯一执行完整返回七条坐标身份，含
$$
\beta=4bc(W_1-x_0-\delta y_0-2s^2),\qquad
\frac{\partial\beta}{\partial\sigma}\Big|_\lambda
=c_\beta=\frac{\ell^2JQ^2m}{2\delta T_0},                         \tag{8}
$$
以及原 $\lambda,T$ 恢复、(1)、$A_1=2E$ 与
$$
J\left(f-u+\frac{u}{2\ell}\right)
=2Qm\lambda-\frac{\delta}{s\ell}\beta.                            \tag{9}
$$
$c_\beta\in A^\times$，故 (6) 是整个第二头的仿射换图，所有 $\beta=0$ 都保留。这里不需要 $\lambda$ 或 $u$ 的逆。

为固定原意义，在完整 $\rho^2=\delta$ 环内取
$$
b=\ell/2+\frac{m\rho}{2\delta},\quad c=\bar b,\quad
p=1+\rho,\quad q=1-\rho,\quad X=x+\rho y,\quad Y=x-\rho y.
$$
记 $a_0=1-\ell$、$r_B=X-a_0p-ct$、$r_C=Y-a_0q-bt$。原四行
$$
g_0=(0,0,p,q),\quad g_1=(0,A_1,r_B,r_C),\quad
g_B=(p,r_B,0,t),\quad g_C=(q,r_C,t,0)                             \tag{10}
$$
使用真正 dual 乘法
$$
vz=(v_0z_0,v_0z_1+v_1z_0,v_Bz_B,v_Cz_C),\qquad
\tau(v)=a_0v_0+v_1+bv_B+cv_C.
$$
$DK(v)_j=\tau(g_jv)$，$d=DK(\mathbf1)$，$F_2=\tau(d)$。每条均值直接由原公式构造，$E_1$ 的平方项为 $-4d_0d_1$；没有沿错误 compact $R$ 链。$E_{B,e},E_{B,o}$ 是同一个原 $E_B$ 的偶、奇系数，$E_C=\bar E_B$ 完整返回。

完整
$$
N_4(v)=2\tau(dv^2)-F_2\tau(v^2)-4\tau(v)\tau(dv)
       +2F_2\tau(v)^2+\tau(vDK(v))
$$
给
$$
N_1=N_4(g_0+g_1)-N_4(g_0)-N_4(g_1)-4\lambda wP_{02}.             \tag{11}
$$
原 $E_0=0$、$F_2=2f$、$N_4(g_0)=2\lambda P_{02}$、完整 $P$-jet$=3wP_{02}$ 都由 (10) 当场返回。

设 $a=\lambda-3/2$，$h=\lambda-1/2-\rho\sigma$、$k=\bar h$、$V_{\rm phys}=(1,w,h,k)$。
同一原两矩给
$$
E_2=\ell a^2-2ma\sigma+\ell\delta\sigma^2-A_2,
$$
$$
E_3=\ell a^3-3ma^2\sigma+3\ell\delta a\sigma^2-m\delta\sigma^3-B_3,
                                                                    \tag{12}
$$
$A_2=2\lambda^2-2\lambda+1$、$B_3=4\lambda^3-6\lambda^2+3\lambda-1$。
完整 $NV=N_4(V_{\rm phys})$ 又返回为
$$
NV=2\{-(\lambda^2+\lambda-3/4-\delta\sigma^2)f
       +(a^2-\delta\sigma^2)E-w(ua+\theta\sigma)\}-2fE_2.          \tag{13}
$$
这条普通等式保留 $-2fE_2$，没有先取商。$E_3$ 和完整 NV 在本图均与 $t$ 无关。实际共返回 14 项真 Gram、极化、共轭及同点来源检查。

## 4. 三条普通首一规则

由 (8)、(12) 得
$$
a_{\beta\beta}=[\beta^2]E_2=\frac{\ell\delta}{c_\beta^2}
\in A^\times,\qquad q_{\beta\beta}=E_2/a_{\beta\beta}.             \tag{14}
$$
原 [E1/N1 线性余式](R150-appendix-unit211-Phi-zero-true-E1-monic-t-quadratic-and-original-N1-linear-remainder.md)在这次同点输入中完整返回
$$
N_1-2sE_1=a_N+\beta t,\qquad
a_N\in A[\lambda,\beta],\quad\deg a_N\le2.                         \tag{15}
$$
设 $A_{\beta\beta}=[\beta^2]a_N$，定义
$$
q_{\beta t}=N_1-2sE_1-A_{\beta\beta}q_{\beta\beta}.                \tag{16}
$$
真正 $E_1$ 的 $t^2$ 头为
$$
a_E=-\frac{bc\ell Q}{2\delta}\in A^\times.
$$
令 $q_E=E_1/a_E$，$d_{\beta\beta}=[\beta^2]q_E$，$d_{\beta t}=[\beta t]q_E$，
$$
q_{tt}=q_E-d_{\beta\beta}q_{\beta\beta}-d_{\beta t}q_{\beta t}.     \tag{17}
$$
这些被减系数全是纯权。实际三条规则均总 $(\lambda,\beta,t)$ 次数至多二；各自唯一的 $(\beta,t)$ 二次单项式分别为 $\beta^2,\beta t,t^2$，系数均为一。

它们的七原标签完整返回，反向也返回
$$
E_2=a_{\beta\beta}q_{\beta\beta},
$$
$$
E_1=a_E(q_{tt}+d_{\beta\beta}q_{\beta\beta}
                   +d_{\beta t}q_{\beta t}),\qquad
N_1=q_{\beta t}+A_{\beta\beta}q_{\beta\beta}+2sE_1.                 \tag{18}
$$
因此前三原式理想与三规则理想相等。六项正反原身份、21 个规则标签坐标已经完成。

每次选最大 $(i+j,i,j)$ 的 $\beta^it^j$：$i\ge2$ 用 (14)，否则 $i,j\ge1$ 用 (16)，否则用 (17)。每步只乘系数并降低 $(\beta,t)$ 总次。任何指定原多项式 $H$ 都得到一条普通恒等式
$$
H=r_0+r_\beta\beta+r_tt+\sum_{k=0}^6\tau_kF_k.                  \tag{19}
$$
不需要三规则构成 Groebner 基，不需要不同归约路径一致，更不把 $(1,\beta,t)$ 当成自由基。它们只给一个生成映射；(19) 的来源由普通乘回直接给出。

## 5. 四个实际新余式及固定伴随目标

本次只对 $E_3,NV,E_{B,e},E_{B,o}$ 各作一次 (19)，没有再生旧二十列。实际十步降次后，四行的 $\lambda$ 次数为

| 原式 | 常数坐标 | $\beta$ 坐标 | $t$ 坐标 |
|---|---:|---:|---:|
| $E_3$ | 3 | 2 | 零 |
| 完整 $NV$ | 3 | 2 | 零 |
| $E_{B,e}$ | 2 | 1 | 1 |
| $E_{B,o}$ | 2 | 1 | 1 |

每行同时返回三规则商与合并七原标签两种完整普通恒等式，共八次返回、十二个余坐标。前两行 $t$ 坐标为零是本次实际来源，与它们原本不含 $t$ 及只用 (14) 的固定归约相容；没有因此从系统中删除物理 $t$。

写任一前行余式为 $p_0+p_\beta\beta$，两个均值余式为
$$
b_0+b_\beta\beta+b_tt,\qquad
c_0+c_\beta'\beta+c_tt.
$$
此处 $c_\beta'$ 是均值余坐标，与 (8) 的坐标导数 $c_\beta$ 区别。两组矩阵分别为
$$
M_p=
\begin{pmatrix}
p_0&b_0&c_0\\
p_\beta&b_\beta&c_\beta'\\
0&b_t&c_t
\end{pmatrix},
\qquad p=E_3,\ NV.                                               \tag{20}
$$
固定第一列伴随给
$$
\omega_p=
\begin{pmatrix}
b_\beta c_t-c_\beta'b_t\\
-p_\beta c_t\\
p_\beta b_t
\end{pmatrix},\qquad
M_p\omega_p=(S_p,0,0)^t,                                        \tag{21}
$$
$$
S_p=p_0(b_\beta c_t-c_\beta'b_t)
       -p_\beta(b_0c_t-c_0b_t).
$$
每组全部三坐标已返回。没有求矩阵逆或反演任一首项。
由上表，$\deg_\lambda S_p\le5$；两次实际都达到五次。

将四行 (19) 的原标签代入，立即得到
$$
S_p=\sum_{j\in\mathrm{triple}}\omega_{p,j}F_j
-\sum_{k=0}^6
 \left(\sum_{j\in\mathrm{triple}}\omega_{p,j}\tau_{jk}\right)F_k. \tag{22}
$$
三坐标只是组织这条普通身份的容器；(21)、(22) 并不调用三生成模的自由性、结合性或相容性假设。

## 6. 最终清分母和没有遗漏的零面

先将 (22) 的原式各写成实际约分 $F_k=n_k/d_k$，把七乘子各除 $d_k$；之后才取七个最终乘子和 $S_p$ 的分母 LCM $D_p$。完整清分母给
$$
\widetilde S_p=\sum_{k=0}^6\widetilde\Omega_{p,k}n_k
\quad\hbox{在 }\mathbb Q[u,Q,\lambda,\beta,t]\hbox{ 中}.           \tag{23}
$$
实际结果如下：

| 项目 | $E_3$ 组 | 完整 NV 组 |
|---|---:|---:|
| 最终 LCM 的 $(u,Q,\mathrm{total})$ 次数 | $(40,25,44)$ | $(40,25,44)$ |
| LCM 单项数 | 623 | 641 |
| 清分母标量的 $(u,Q,\lambda,\mathrm{total})$ 次数 | $(42,24,5,49)$ | $(44,25,5,51)$ |
| 全部七实际乘子共同因子 | $1$ | $1$ |
| 最后剥去的旧权单位积 $(u,Q,\mathrm{total})$ 次数 | $(20,13,23)$ | $(19,12,22)$ |

两 LCM 的规范 SHA256 分别为
`c9616db343daae1769f441fa14de9abdc2d783b5d32d3ebc3f5d94b378e423c4`、
`3138fabbd12729d3c16fc949a8cc5770e277fec94d6ac9c19bd5adc14a2c79ee`。

程序只允许取消全部七个实际多项式乘子的共同因子，并将目标和每个乘子精除后完整乘回。本次两共同因子实际均为常数一，因此并未删除任何新的共同零面。随后仅把 (5) 中旧单位支持从 $\widetilde S_p$ 除去，同一除数运输到全部七乘子，分别按 $n_k$ 及原 $F_k$ 再返回，得到 (2)。

终端共完成十六个清分母精除乘回、十六个共同因子精除乘回、两次旧单位积完整乘回与八次七原身份返回。全部分母在 $A$ 内支付；没有“标量分母小所以乘子应正则”的推断。

两首项 $h_E=[\lambda^5]C_E$、$h_V=[\lambda^5]C_V$ 实际为

| 首项 | $\deg_u$ | $\deg_Q$ | 总次数 | 单项数 |
|---|---:|---:|---:|---:|
| $h_E$ | 19 | 11 | 21 | 130 |
| $h_V$ | 22 | 13 | 24 | 178 |

其规范 SHA256 分别为
`bca7edb98462eed1c91901a775f3663d05ee2369cc644fc63a58f11c945ae289`、
`108c402119940caa298db052d347d0e23e7dd548743eced61b63d299aa058b8e`。
这里没有对 $h_E,h_V$ 做因式或单位证明。任何下一同 $\lambda$ 投影都必须保持它们的整零纤维；本篇没有据两条非零必要式声称共同零集有限或空。

## 7. 唯一实际执行及范围结算

本次是恢复后的本地 Linux 终端唯一执行，**不是另一个 Actions run**：

- 原源 blob `6a65e4b3566db607823ac1bee615f6872dd47f46`；17500 bytes；SHA256 `cb633823818264130675d2a603c4bd5347714b6f7820d8c7373f039e34987437`。
- 源及规则读取提交 `91534f391fd51ed247f28c4edcfaf7f50df34ad3`；Python 3.12.14、python-flint 0.9.0。
- UTC `2026-11-28T22:27:46.099711+00:00` 至 `2026-11-28T22:27:48.867143+00:00`。
- 驱动 2.767383042999427 秒；数学末记录 2.628064276999794 秒；峰值 RSS 34728 KiB；退出码 0；源调用次数恰为 1。
- 原 stdout 49326 bytes，十二条完整数学记录，SHA256 `d33f7fa0b21fed3b2914a5cb57131f9f5420b97ee30527df1b405e7205b92cba`；stderr 为空，未解析行为空。
- 完整紧凑回执 50708 bytes，SHA256 `613a603dbf124e8a1cfe6e25628de155dc58bd58d29cd82706f2481ebd18ebe6`；其十二记录与原 stdout 逐条相同。紧凑化只是 JSON 格式，不是第二次执行。
- 10471 个精除乘回，66 个旧分母支持返回，7 条新坐标身份、14 项真 Gram 身份、6 项规则正反身份、10 步普通降次、8 次完整余式返回、6 个伴随坐标及 8 次七原身份均完成。

本篇没有调用 d20 的旧四元二十列或三个四阶伴随，也没有重跑 606e 的同 $f$ Euclid、C37 支持或任何冻结目标。结论严格是 (2) 的两条新原必要五次，及其已明确的普通来源与全头零覆盖。已有[第二头八生成结构](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-true-slope-coordinate-and-eight-generator-original-algebra.md)和[C37 补图五生成推论](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-bN-zero-weight-cover-to-five-generator-original-algebra.md)保持各自范围；本次没有把这些生成界冒充自由性，也没有恢复任何被撤回的旧 Phi 结论。

