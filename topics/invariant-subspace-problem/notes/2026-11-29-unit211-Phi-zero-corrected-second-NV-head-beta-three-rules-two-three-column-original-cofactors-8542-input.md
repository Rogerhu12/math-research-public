# 正确 Phi 第二 NV 头：真 beta 三规则及两组新三列原伴随输入

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

**状态：首次执行前的完整输入，没有数学执行回执，不预报非零标量、实际次数、头单位或排空。**

[冻结源](2026-11-29-unit211-Phi-zero-corrected-second-NV-head-beta-three-rules-two-three-column-original-cofactors-8542.py)：Git blob `6a65e4b3566db607823ac1bee615f6872dd47f46`，17500 bytes，SHA256 `cb633823818264130675d2a603c4bd5347714b6f7820d8c7373f039e34987437`。
自含、零依赖；一次绝对 120 秒、1 GiB、外层 135 秒。本地仅保存文件、计算摘要及解析语法树，没有导入或执行数学源。

## 1. 唯一新目标和完整范围

只在当前**正确** $\Phi=0$、物理 $D\ne0$ 图的第二完整 NV 头
$$
\ell(3-2\lambda)+2T+2m\sigma=0                                      \tag{1}
$$
上，使用真正原线性余式斜率 $\beta=b_N$，保留整 $\beta=0$。
七原式顺序固定为
$$
F=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}).                            \tag{2}
$$
$E_1$ 取真正 dual 平方，$N_1$ 取完整一阶 germ 极化误差，$NV=N_4(V_{\rm phys})$ 取完整原值，不换成范数、最高项或单个分量。

新目标先由前三式构造 $\beta^2,\beta t,t^2$ 三条普通首一规则；且仅归约后四个原值，再对事前固定两组
$$
(E_3,E_{B,e},E_{B,o}),\qquad (NV,E_{B,e},E_{B,o})                   \tag{3}
$$
各作一个三阶伴随第一列。全部反传到 (2) 的七原式，才清终端分母和取消全部七个实际乘子的共同因子。每个标量的 $\lambda$ 次数只有先验上界 $5$；零标量、降次和未付头零全部保留。

本次不求必要标量的 gcd、结式、因式或模点值。不调用旧二十列、旧四阶 cofactor、旧五生成范数/交换子或已冻结 Q/轴输入。已经实际获得的 $C_{37}$ **不在 PAID**，其整个零曲线在新源范围内。

## 2. 系数环及所有允许分母

记
$$
s=u-1,\quad\delta=1-Q,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,
$$
$$
M_n=2uL-L^2-u^2Q,\quad M=M_n/Q,\quad bc=M/(4\delta),
$$
$$
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL,\quad\theta=u-\ell Q.
                                                                    \tag{4}
$$
系数环 $A=\mathbb Q[u,Q,U^{-1}]$，其中
$$
U=Q(Q-1)s(Q+4s)L M_n(uQ-L)(3Q-2L)J.                              \tag{5}
$$
单位只用当前正确原物理图的既有来源，不外推到未局部化的其他图：

- $Q,\delta,bc,P_{02},T_0$ 属已付原规范；$P_{02}=2sL$、$M_n=4bc\delta Q$ 给对应多项式单位。
- $uQ-L=Qm$ 只用已重新静核的完整原等权排除，不借被撤回的 wrong-R 链。
- $3Q-2L=Q(3-2\ell)$ 仅由[第二头与 ell=3/2 的完整原排除](../results/R150-appendix-unit211-Phi-zero-corrected-second-NV-head-ell-three-halves-complete-original-exclusion.md)支付，blob `cbd49c43a4c7d10d19ff1bb188403d601e2322b9`；不称整个 Phi 支付该因子。
- $J$ 由[正确 A0 第一线性支](../results/R150-appendix-unit211-Phi-zero-true-Azero-first-linear-branch-exclusion.md)与[第二线性支及整 A0](../results/R150-appendix-unit211-Phi-zero-true-Azero-second-linear-and-whole-curve-exclusion.md)支付；原 blob 分别为 `85735d53d05913b7481d9980fd1f3d482d584d6d`、`73607455ac2955cb8eac2c0a8c63e4a583a428a3`。

每个实际分母须只含 $u,Q$，然后反复与 (5) 取 gcd 精除，完整乘回，直到常数才接受。没有 $u,\lambda,\beta,t,D,C_{37}$ 或任何新头的物理逆。不选单个复嵌入。

## 3. 真 beta 坐标和完整同点原 Gram

依据[原 JX 身份](../results/R150-appendix-unit211-Phi-zero-corrected-second-NV-head-bN-zero-original-JX-identity-and-lambda-affine-chart.md)及[第二头八生成结构](../results/R150-appendix-unit211-Phi-zero-corrected-second-NV-head-true-slope-coordinate-and-eight-generator-original-algebra.md)，取
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda-\frac{\delta}{s\ell J}\beta,
\qquad E=\frac{P_{02}\lambda+4s^2f+sT_0}{Q},
$$
$$
T=\frac{T_0E}{P_{02}}-\ell,\quad
\sigma=\frac{\ell(\lambda-3/2)-T}{m},\quad w=\lambda-1-T,            \tag{6}
$$
$$
V=f-E+bc\,t,\quad A_1=2E,\quad W_1=T_0/2+2uf,\quad
x=\frac{\theta V-mW_1}{M},\quad y=\frac{\ell W_1-uV}{M}.            \tag{7}
$$
令 $x_0=x-\theta t/(4\delta)$、$y_0=y+ut/(4\delta)$。源码完整返回
$$
\beta=4bc(W_1-x_0-\delta y_0-2s^2),\qquad
c_\beta=\frac{\partial\beta}{\partial\sigma}
=\frac{\ell^2JQ^2m}{2\delta T_0},                                 \tag{8}
$$
以及 (1)、$JX$、原 $\lambda,T$ 两恢复式和 $A_1=2E$。
所有坐标仿射于 $(\lambda,\beta,t)$；$c_\beta$ 和逆都只需 (5)，因此这是整第二头内的仿射图，没有施加 $\beta\ne0$。

在完整 $\rho^2=\delta$ 环内取
$$
b=\ell/2+m\rho/(2\delta),\quad c=\overline b,\quad
p=1+\rho,\quad q=1-\rho,\quad X=x+\rho y,\quad Y=x-\rho y.
$$
令 $a_0=1-\ell$、$r_B=X-a_0p-ct$、$r_C=Y-a_0q-bt$，
$$
g_0=(0,0,p,q),\quad g_1=(0,A_1,r_B,r_C),\quad
g_B=(p,r_B,0,t),\quad g_C=(q,r_C,t,0).                             \tag{9}
$$
乘法严格为
$$
vz=(v_0z_0,v_0z_1+v_1z_0,v_Bz_B,v_Cz_C),\quad
\tau(v)=a_0v_0+v_1+bv_B+cv_C.
$$
$DK(v)_j=\tau(g_jv)$，$d=DK(\mathbf1)$，$F_2=\tau(d)$。
均值按原 $\tau(g_j^2)-2DK(d)_j-2(d^2)_j+2F_2d_j$ 构造；$j=1$ 第一项是 $2\tau(g_0g_1)$、平方项是 $-4d_0d_1$。取 $E_{B,e},E_{B,o}$ 为原 $E_B$ 的 $1,\rho$ 系数，完整检查 $E_C=\overline{E_B}$。

使用
$$
N_4(v)=2\tau(dv^2)-F_2\tau(v^2)-4\tau(v)\tau(dv)
       +2F_2\tau(v)^2+\tau(vDK(v)),
$$
$$
N_1=N_4(g_0+g_1)-N_4(g_0)-N_4(g_1)-4\lambda wP_{02}.             \tag{10}
$$
源同时返回 $F_2=2f$、$E_0=0$、$N_4(g_0)=2\lambda P_{02}$ 和完整 $P$-jet$=3wP_{02}$，没有先将均值设零。

令 $a=\lambda-3/2$、$h=\lambda-1/2-\rho\sigma$、$k=\bar h$、$V_{\rm phys}=(1,w,h,k)$，由同 $h,k$ 构造两个完整矩误差，另返回
$$
E_2=\ell a^2-2ma\sigma+\ell\delta\sigma^2-A_2,
$$
$$
E_3=\ell a^3-3ma^2\sigma+3\ell\delta a\sigma^2-m\delta\sigma^3-B_3,
                                                                    \tag{11}
$$
其中 $A_2=2\lambda^2-2\lambda+1$、$B_3=4\lambda^3-6\lambda^2+3\lambda-1$。
完整 $NV=N_4(V_{\rm phys})$ 还与已经刊出的极化式逐项相等：
$$
NV=2\{-(\lambda^2+\lambda-3/4-\delta\sigma^2)f
       +(a^2-\delta\sigma^2)E-w(ua+\theta\sigma)\}-2fE_2.          \tag{12}
$$
$-2fE_2$ 不删除；本图完整 NV 不含 $t$。

## 4. 三条首一规则及正反原理想身份

设
$$
a_{\beta\beta}=[\beta^2]E_2=\frac{\ell\delta}{c_\beta^2},\qquad
q_{\beta\beta}=E_2/a_{\beta\beta}.                                 \tag{13}
$$
$a_{\beta\beta}$ 是旧权单位。由[真正 E1/N1 原余式](../results/R150-appendix-unit211-Phi-zero-true-E1-monic-t-quadratic-and-original-N1-linear-remainder.md)在同一点返回
$$
N_1-2sE_1=a_N+\beta t,\qquad
a_N\in A[\lambda,\beta],\quad\deg a_N\le2.                         \tag{14}
$$
取 $A=[\beta^2]a_N$，定义
$$
q_{\beta t}=N_1-2sE_1-Aq_{\beta\beta}.                             \tag{15}
$$
原 $t^2$ 头是 $a_E=-bc\ell Q/(2\delta)\in A^\times$。
令 $q_E=E_1/a_E$、$d_{\beta\beta}=[\beta^2]q_E$、$d_{\beta t}=[\beta t]q_E$，
$$
q_{tt}=q_E-d_{\beta\beta}q_{\beta\beta}-d_{\beta t}q_{\beta t}.     \tag{16}
$$
显示的三个被减系数均纯权。源码以全部七原标签返回 (13)、(15)、(16)，并反向返回
$$
E_2=a_{\beta\beta}q_{\beta\beta},\quad
E_1=a_E(q_{tt}+d_{\beta\beta}q_{\beta\beta}+d_{\beta t}q_{\beta t}),
$$
$$
N_1=q_{\beta t}+Aq_{\beta\beta}+2sE_1.                             \tag{17}
$$
所以前三原式与三规则理想相同。每规则的 $(\beta,t)$ 二次部分恰是其显示的首一单项式，其余 $(\beta,t)$ 总次至多一；总 $(\lambda,\beta,t)$ 次数至多二。

**不声称这是 Groebner 基，不声称三坐标自由，不声称不同归约路径一致。**

## 5. 恰四条新余式和两个固定三阶目标

按照最大 $(i+j,i,j)$ 次序选 $\beta^it^j$；有 $i\ge2$ 用 (13)，否则 $i,j\ge1$ 用 (15)，否则用 (16)。系数在 $A[\lambda]$，只乘不除。每步严格降低 $(\beta,t)$ 总次，最后普通返回
$$
F_i=r_{i0}+r_{i\beta}\beta+r_{it}t+
     \sum_{k=0}^6\tau_{ik}F_k.                                   \tag{18}
$$
仅 $i=3,4,5,6$。源同时返回三规则商与合并七标签两种普通恒等式。后三坐标的 $\lambda$ 次数上界依次是
$$
(3,2,2),\quad(3,2,2),\quad(2,1,1),\quad(2,1,1).                  \tag{19}
$$
这是输入断言的上界，不预报实际等号。

对 (3) 每组三列构造 $M_i$，取
$$
\omega_i=\operatorname{adj}(M_i)e_0,\qquad
M_i\omega_i=(S_i,0,0)^t.                                         \tag{20}
$$
$\omega$ 是删首行、对应列的三个有符号二阶行列式；三个坐标都完整返回，不倒行列式或条目。
将 (18) 代入，七原身份是
$$
S_i=\sum_{j\in\mathrm{triple}}\omega_{ij}F_j
-\sum_{k=0}^6\left(\sum_{j\in\mathrm{triple}}
                    \omega_{ij}\tau_{jk}\right)F_k.             \tag{21}
$$
列次数 $3,2,2$ 和基权 $(0,1,1)$ 给 $\deg_\lambda S_i\le5$。
此论证不需自由性或乘法结合假设。可能的其他 overlap 只使原理想更大，不损害直接普通返回的 (21)。

## 6. 最终七乘子清分母和完整零面

写 $F_k=n_k/d_k$ 为实际约分原式。先把 (21) 的七乘子各除 $d_k$，成为原多项式分子 $n_k$ 的乘子；仅此后收集它们和 $S_i$ 的实际终端分母 LCM。全部须由 (5) 支付。

清分母后返回普通身份 $S=\sum\Omega_kn_k$。仅从**全部七个实际乘子**取共同 gcd $g$；精确除回 $S$ 及每个 $\Omega_k$，再完整普通返回。这保留 $g=0$，不是一般开图身份靠稠密性外推。

非零 $S$ 仅剥 (5) 旧权支持；同一除数运输到七乘子，并分别按 $n_k$ 和原 $F_k$ 全返回。只输出目标、头和乘子的规范 profile，不保存系数载荷。零标量准确保留为零；非常数标量的全部零集和全部未付头零集仍在。只有实际最终标量为非零常数且完整七原返回已成，才可排当前命名第二头；不能据此称全 Phi、unit211 或 ISP 已解决。

## 7. 去重、固定预算与失败边界

旧 [d20 四元二十列源](2026-11-28-unit211-Phi-zero-corrected-second-NV-t-head-original-four-generator-columns-8542.py) blob `d20becf217080f2f22bbe5b696822d3cddca9ec4`，15512B，SHA256 `c7141ce12424d916ee415c0ac0121ea938ff206d20b5a8c12193bb3a1cdcdaa1`，使用 $\sigma^2,t^2$ 两首一式和四基 $(1,\sigma,t,\sigma t)$。其固定目标为
$(R,\sigma R,E_{B,e},N_1)$、$(R,\sigma R,E_{B,e},E_3)$、$(R,\sigma R,E_{B,e},NV)$。
本次不再生或执行这些二十列、三个伴随及证明检查；完整真 Gram 定义直接自含，没有 AST 执行旧源。

本次是实际 $\beta=b_N$ 仿射图，以 $E_2,E_1,N_1$ 给三普通规则，恰四个新余式及两组 (3)，七原顺序亦不同。
旧606源 `606e47f218a1efff7178c588bbf7cabfc2b3d18f` 的唯一 actual run `46193510943` / job `141129433739` 已完成 $C_{37}$；其零曲线未闭。本源不重跑同 $f$ Euclid，亦不剔除该曲线。第一 NV 头三标量 gcd、Q 主分量、旧轴、旧五生成交换子/范数、d20 与 odd-N/P 八列的既成或冻结状态全部保持。

一次绝对 120 秒 /1 GiB /outer135，没有嵌套 loader 或延时子进程。两个目标、次序和单位事前固定。若截止、内存异常或来源断言失败，只登记已完整返回的阶段，不加预算、换序、续轮重放。执行前不把断言记作事实。计算不反演物理 $D$；全原几何开集另行取，普通三余坐标不冒称有限自由代数。

