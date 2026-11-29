# 正确 Phi 的 beta 零面：整个 u 零支的原理想排除与 u 单位

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

**结论已经由唯一首次实际完整返回。** 在当前正确 Phi、第二 NV 头、$\beta=b_N=0$ 的旧权环中，
$$
(E_2,E_1,N_1,E_{B,e},u)=(1).                               \tag{1}
$$
因此 $u$ 在相应原四式商、原五式商以及完整七式必要商中都是单位。
本结论覆盖整个 $u=0$，没有附加 $P_\Delta=0$ 或 $Q=-2$。
实际目标就是普通原单位一；没有使用 $D$ 的逆，也没有进入后两个预定的正 $D$ 目标。

这不说明整个 $\beta=0$ 分支为空。它支付的是该原商中此前没有反演的 $u$，
供后继同点坐标与完整 NV/E3 使用。没有将 Fitting 支持与消去理想等同。

本篇先给完整原来源，再记录本次真实六次数域、十列和普通 QQ 回代。
全部七条实际数学记录已经逐条读取，并按原 JSON 序列重组为完全相同的 stdout；
没有重跑数学源。

## 1. 同一个原权环与整个 u 零图

采用[原 beta 零仿射图](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-bN-zero-complete-affine-f-t-original-twelve-columns.md)
及[幺模三矩与六元呈示](R150-appendix-unit211-Phi-zero-beta-zero-unimodular-moments-and-exact-six-by-thirty-original-presentation.md)的符号：
$$
A=\mathbb Q[u,Q,U^{-1}],\qquad
U=Q(Q-1)s(Q+4s)L(QM)(uQ-L)(3Q-2L)J,
$$
$$
s=u-1,\quad L=Q-2s(u-2),\quad \ell=L/Q,\quad
m=u-\ell,\quad \delta=1-Q,\quad M=\delta\ell^2-m^2,
$$
$$
bc=M/(4\delta),\qquad T_0=-Q-4s,\qquad
J=Q-4s^2,\qquad P_{02}=2sL.                                \tag{2}
$$
整个 beta 零面的七原式仍为
$$
(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}) .
$$
这里不预先反演 $u$、$D$ 或任何新首项。

在 $u=0$ 写 $l=\ell$。完整双向权图为
$$
Q=\frac4{1-l},\quad s=-1,\quad
L=J=Q-4,\quad T_0=-L,\quad P_{02}=-2L,
$$
$$
m=-l,\quad M=-Ql^2,\quad
bc=-\frac{Ql^2}{4\delta},\qquad
A/(u)\simeq A_0=\mathbb Q[l,\{l(1-l)(l+3)(3-2l)\}^{-1}].
                                                               \tag{3}
$$
这是 $Q(1-l)=4$ 的双向坐标，$1-l$ 的逆来自原 $Q$；
不是删除一个未知权面。全部原单位在 (3) 的支持逐项返回。
特别没有把 $Q+2$、$2l-1$、$\lambda$ 或 $D$ 放入新的单位清单。

同一点的几何量准确恢复为
$$
f=-2\lambda,\qquad E=l-2\lambda,\qquad
T=-\lambda-l/2,\qquad w=2\lambda+l/2-1,
$$
$$
\sigma=1-(1+1/l)\lambda,\quad
V=-l+bct,\quad W_1=-lQ/2,
$$
$$
x=-1/2+\kappa t,\quad y=1/2,\quad
\kappa=bc/l,\quad A_1=2(l-2\lambda),                        \tag{4}
$$
$$
d_1=l-4\lambda-bct,\qquad F_2=-4\lambda .
$$
源把 (4) 逐项返回到一般 beta 零恢复；它不只是点集换元。
物理差仍为
$$
D=l(2\lambda^2-2\lambda+1)-(\lambda+l/2)^2.                 \tag{5}
$$

## 2. 真 Gram、完整 N1 与五条原短式

构造 $\rho^2=\delta$、$b=l/2-l\rho/(2\delta)$、$c=\bar b$、
$p=1+\rho$、$q=\bar p$、$X=x+\rho/2$、$Y=\bar X$，以及原四行
$$
g_0=(0,0,p,q),\quad
g_1=(0,A_1,X-(1-l)p-ct,Y-(1-l)q-bt),
$$
$$
g_B=(p,X-(1-l)p-ct,0,t),\qquad
g_C=(q,Y-(1-l)q-bt,t,0).
$$
使用真正 dual 乘法 $(vw)_1=v_0w_1+v_1w_0$，
原迹 $\tau(v)=(1-l)v_0+v_1+bv_B+cv_C$，以及 $d=DK(1)$。
完整 $N_4$ 为
$$
N_4(v)=2\tau(dv^2)-F_2\tau(v^2)-4\tau(v)\tau(dv)
       +2F_2\tau(v)^2+\tau(vDKv).                          \tag{6}
$$
本图 $F_2=-4\lambda$，所以 (6) 的两个 $F_2$ 项均实际保留。
$E_1$ 也使用真正的 $vm(d,d)_1$，没有沿用错误的旧 compact 均值。

固定五原条件次序为
$$
R=(E_2,E_1,N_1,E_{B,e},E_{B,o}),
$$
其中
$$
N_1=N_4(g_0+g_1)-N_4(g_0)-N_4(g_1)-4\lambda wP_{02},
$$
$$
E_2=b(h_B-1)^2+c(h_C-1)^2-(2\lambda^2-2\lambda+1),
\qquad h_B=\lambda-\tfrac12-\rho\sigma,\quad h_C=\bar h_B .
$$
本次首先从这些原定义完整返回
$$
a_E=-\frac{bc\,lQ}{2\delta}
=\frac{Q^2l^3}{8\delta^2}\in A_0^\times,
$$
$$
\begin{aligned}
E_1={}&a_Et^2+2bc(4\lambda-1)t
       +32\lambda^2-8l\lambda-l^2Q/2,\\
E_{B,e}={}&(l/2-l\kappa-2\kappa^2)t^2
       +[\kappa(2l+4-8\lambda)-l]t+12\lambda+1-Q/2,\\
E_{B,o}={}&-\frac{l(Q+2)}{4\delta^2}t^2
       +\frac l\delta t+4\lambda-1,\\
N_1={}&-\frac{4(bc)^2}{l}t^2-4bc(4\lambda-1)t
       +16L\lambda^2-4L(l+1)\lambda+2L(1-l).
\end{aligned}                                               \tag{7}
$$
这里 $N_1$ 的二次项是 $(bc)^2$，不是 $b\,c^2$。
所有式子都是普通原式身份，不只是在某个已约化商中的比较。

## 3. 原一次与整个 A 零面

由 (7) 直接得到
$$
G=(N_1+2E_1)/Q=16\lambda^2-8l\lambda+l(2-3l).
$$
真第二矩的实际返回为
$$
-4l(1-l)E_2
=4C(l)\lambda^2-4l(5l+11)\lambda+l(l^2+11l+4),
\quad C(l)=2l^2+11l+3 .
$$
令
$$
A_l=2l^2+l-19,\qquad B_l=6l^3+33l^2+31l+10 .
$$
普通原组合
$$
\mathcal L=-16(1-l)E_2-\frac{C(l)}{lQ}(N_1+2E_1)
          =8A_l\lambda+B_l                                \tag{8}
$$
保留整个 $A_l=0$ 面。
它不是以某个未付首项为分母得到的泛型关系。

完整常数身份为
$$
d_l=B_l-(3l+15)A_l=73l+295,\qquad
5329A_l-(2d_l-1107)d_l=51264.                              \tag{9}
$$
又有
$d_l=\mathcal L-(8\lambda+3l+15)A_l$。
所以 (9) 在原商中直接支付 $A_l$；例如
$$
51264=
[5329+(2d_l-1107)(8\lambda+3l+15)]A_l
 -(2d_l-1107)\mathcal L .
$$
由此 $\lambda=-B_l/(8A_l)$ 是整个原商中的唯一恢复，没有遗漏 $A_l=0$。

新的纯权原式为
$$
F_6=B_l^2+4lA_lB_l+4l(2-3l)A_l^2,                         \tag{10}
$$
并有完整三原、因而五原身份
$$
F_6=4A_l^2G+(4lA_l+B_l-8A_l\lambda)\mathcal L .
                                                               \tag{11}
$$
源码先对五个原有理式返回 (11)，再把每个乘子除以相应原式的实际分母，
对五个普通原分子再次返回。
所有这些分母都属于 (3) 的旧支持。

## 4. 本次真实六次因子与整体数域

唯一执行实际得到：$F_6$ 为六次、七项、最高系数 $36$，
QQ 完整因式只有一个不可约因子，重数一。源码规范因式输出常数为 $1$，
唯一因子就是它所采用的原 $F_6$；进入数域前改成首一
$$
\phi=F_6/36,\qquad K=\mathbb Q[l]/(\phi).
$$
不能把“一个因子、重数一”误读成一次因子。

| 对象 | 次数 / 项数 | 规范 SHA256 |
|---|---:|---|
| 原 $F_6$ | 6 / 7 | 0bf86ab052a87d30d03bdfe07abcfce324f4d60764ed872e3893865f62113440 |
| 首一 $\phi$ | 6 / 7 | cf46ed70afafd224870b7fe4d62956955afe2eb55c0f00561daa047c29db2b4d |
| 原 $\lambda$ 一次，K 系数规范 | $\lambda$ 次数 1 | 19ab6118c12344a7350fe26ea03030dbbcf43faf56e4255f892372d0bb1bb633 |

没有 paid-forbidden 域，没有选取单个实根或复根；全部六个嵌入同时保留。
所有实际域逆都经完整乘回，包括原分母、$A_l$、$a_E$ 及实际线性主元。
$F_6\bmod A_l=B_l^2$ 与 (9) 也独立保证没有 $A_l=0$ 的参数分量。

本次首先返回带有完整五原标签的
$$
g_\lambda=\lambda+B_l/(8A_l).
$$
再用原
$$
q_t=E_1/a_E
$$
构造真实代数
$$
S=K[\lambda,t]/(g_\lambda,q_t).
$$
$g_\lambda$ 首一一次且不含 $t$；$q_t$ 首一二次。
因此 $S$ 对 K 自由秩二、基为 $(1,t)$，对 QQ 的环境维数为十二。
这说的是辅助环境，不是原理想商自由。

## 5. 全部十列与真正目标一

源码先除 $q_t$、再除 $g_\lambda$，每次保存两个普通商并返回完整五原标签。
五原式各乘完整基 $(1,t)$，恰给十个原列。
由于每个原生成元的所有环境基倍都被包含，这十列的 K-跨度就是 $S$ 中的完整原理想，
不是任意截断容器。

本次全部十列两坐标均返回，实际秩为二。
但正式排除不只依赖这个秩：固定第一个目标 $1$ 在
$0.6509804790002818$ 秒返回，随后完成普通分子转换和 QQ 提升：
$$
\boxed{\quad
1=\sum_{i=0}^4\widetilde\Omega_i\,n_i+\Theta\phi
\quad\hbox{于 }\mathbb Q[l,\lambda,t],
\qquad n_i=(R_i)_{\rm num}.
\quad}                                                     \tag{12}
$$
$\phi$ 乘子来自对普通差式的精确多项式除法，并完整乘回；
不是仅在域中的向量相等。

各最终 QQ 乘子的实际规范如下，次数顺序为 $(l,\lambda,t)$。

| 乘子对应原分子 | 次数 | 总次 / 项数 | SHA256 |
|---|---|---:|---|
| $E_2$ | (5,2,1) | 7 / 30 | faae90a007ca56ddbe4c21352709c9ccd669b4edcb232731d02e2050efae4cc9 |
| $E_1$ | (5,2,1) | 7 / 30 | 7c9211f4ab8a094f049c37439aa99cf52ffda701c600e13b5404a93ed05fabf7 |
| $N_1$ | (5,2,1) | 7 / 30 | 803982d2ee8fcb552208868bd242664987db9385b3e86ec3db719b0e761d5151 |
| $E_{B,e}$ | (5,0,1) | 6 / 12 | f4ba62fff52e5037363e993b4b605e21b900a9a82818ee1194e6af9c1a7349f2 |
| $E_{B,o}$ | 零 | — / 0 | 4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945 |
| $\phi$ | (3,4,3) | 6 / 40 | f7227ec38aca16b131b38864c10b9fc1dd0d49db6ef6d11a44564135e1daa117 |

(11) 已经给 $\phi\in(E_2,E_1,N_1)$ 于 $A_0[\lambda,t]$。
将它的普通原身份代入 (12)，每个 $n_i$ 与 $R_i$ 的实际分母又都是旧单位，
因此得到
$$
(E_2,E_1,N_1,E_{B,e})=A_0[\lambda,t].                       \tag{13}
$$
实际 $E_{B,o}$ 末乘子为零，所以 (13) 比仅五式排除更强。
$E_3,NV$ 完全没有进入本次新源，也没有借其原单位。

唯一因子的实际重数为一，所以本次无需做更高 primary 幂零提升。
程序预先保留全部重数和正目标框架，但实际已在第一目标一结束；
$D_{\rm num},D_{\rm num}^2$ 均未执行，不能把它们记为额外成功。

## 6. 从整个 u 零排除到原商中的 u 单位

(3) 是原 $A/(u)$ 的真正双向坐标，而不是从泛型点选取的图。
因而 (13) 等价于
$$
1\in(E_2,E_1,N_1,E_{B,e},u)\subset A[\lambda,t],
$$
即 (1)。

这里的提升也不需要额外分母：模 $u$，
$l^{-1}=Q/L$，
$(1-l)^{-1}=Q/4$，
$(l+3)^{-1}=Q/[4(Q-1)]$，
$(3-2l)^{-1}=Q/(3Q-2L)$，
都有原 $A$ 中的代表。
所以 (13) 的系数可提升到原权环。
形式上存在 $\Gamma,\Gamma_i\in A[\lambda,t]$ 使
$$
u\Gamma+\Gamma_2E_2+\Gamma_1E_1+\Gamma_NN_1+
\Gamma_eE_{B,e}=1.
$$
这是由已返回 (12) 和双向坐标得到的严格理想结论；
没有宣称本次另行展开了这个全 $u$ 的大系数逆。

于是 $u$ 在
$$
B_4=A[\lambda,t]/(E_2,E_1,N_1,E_{B,e}),
$$
以及其五原、七原商中均为单位。
可以把这些商的系数环扩大为 $A[u^{-1}]$ 而不丢失分量。
结合已刊整个 $P_\Delta$ 排除，同一原五式商中 $u$ 与 $\Delta_t$ 均已付；
后继以它们作原商内坐标是合法的，不需重跑 W71、C37 或旧同 Q 链。

物理 $D\ne0$ 原范围当然包含在该结论内。
这里更强的 (1) 本身不依赖 $D$ 局部化；没有从模 $D$ 的计算推回原理想。
仍然保留整个 $\beta=0$ 中的其他权点与几何纤维。

## 7. 唯一真实执行与可复核记录

冻结输入见
[本次输入](../notes/2026-11-29-unit211-Phi-zero-beta-zero-entire-u-zero-five-original-sextic-fibers-8542-input.md)，
源码见[自含原源](../notes/2026-11-29-unit211-Phi-zero-beta-zero-entire-u-zero-five-original-sextic-fibers-8542.py)。
完整实际记录见[完整执行回执](../notes/2026-11-29-unit211-Phi-zero-beta-zero-entire-u-zero-five-original-sextic-fibers-8542-execution.json)，
另有[小回执](../notes/2026-11-29-unit211-Phi-zero-beta-zero-entire-u-zero-five-original-sextic-fibers-8542-small-receipt.json)。

- 源 Git blob：ea15aa9bac9d2bb4cdc735f08c5afbde6ecd495a；
  22496 B，SHA256 046524d2c45397305a73e1260a587aa6b349aee17cd51f17b547b0c21fbab950。
- 输入 Git blob：0bcfd8bfded320689853ed437824507b7c490766。
- 唯一 source/read commit：e7b1b782b3fb50b0d5f4acd047a72f72fabfe12d。
- 本地 Linux Python，Python 3.12.14 / python-flint 0.9.0；
  不是 Actions 数学 run，调用次数为一，driver 本身不执行 pull。
- UTC：2026-11-29 01:56:53.146127 至 01:56:53.978919。
- driver 用时 0.8327711729980365 秒，max child RSS 27924 KiB，退出码 0；
  外层 135 秒未触发，自含源仍为原定 120 秒 / 1 GiB。
- 七条数学记录，最后 stage 在 0.6511693690008542 秒；
  stderr 为零字节，无无法解析的 stdout 行。
- 原 stdout 15450 B，SHA256
  b4f91e3f5de80446f8f4abe99c9f81930eff5cff9d33c7be70367210edcf7d41。
- 完整回执 27247 B，SHA256
  a9b697d55ff9086aee2070eeac0c1a90b7020a94ccd5883096c910ed8a60d7f0，
  Git blob 53bd2a1d7ce54b08133dc63e56c5015756523eb8。

最后计数为：6163 次精确乘回、10 个坐标返回、5 条真 Gram 短式、
4 个全五原身份、3 个原线性单位身份、2 次完整因式乘回、
9 个整体域逆、28 次首一除法、10 个原列、2 条基返回、
1 个目标、1 个普通五原分子返回和 1 个 QQ 五原加因子提升。
这些是本次真实输出；未完成或未进入的目标没有计入。

根 README 与题目 README 读取标识分别为
99c5ad8d06e939e6cfbbab1afdeffa5463f15f18、
5fbd905291dd044c88d35bd9c07ac0e586ff795a。
本篇使用完整真实回执与原定义写成，没有复跑任何既成或冻结计算。
