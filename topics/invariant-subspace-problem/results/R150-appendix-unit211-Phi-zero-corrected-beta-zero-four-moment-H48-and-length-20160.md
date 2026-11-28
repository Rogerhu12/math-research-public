# 正确 Phi 整个 beta 零面：四原矩的实际 H48 支持、原首一三次与长度 20160

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

**状态：已证明。** 固定四原列的唯一首次执行完整返回：一个总次数 $48$、双次数 $(48,24)$ 的非零纯权多项式 $H$，它在 $\mathbb Q[u,Q]$ 中只有一个不可约因子，重数为一。全部终端乘子都已合回同点原式；同时返回了由原第二矩、第三矩及完整 NV 生成的首一 $\lambda^3$。本结果保留整个 $H=0$，不称该支排空。

结合已经成立的两条互素纯权支持，未作物理 $D$ 局部化的七原必要商是有限维代数，长度至多 $20160$。这不包括另添 $\rho$ 或孤立列尺度 $U_0$ 后的长度。

## 1. 正确原图与系数环

范围是正确 $\Phi=0$、物理 $D\ne0$ 的第二完整 NV 头内整个 $\beta=b_N=0$ 支。使用[第二头四原头与五生成证明](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-global-four-head-unit-and-five-generator-algebra.md)、[新四列非零纸证](R150-appendix-unit211-Phi-zero-corrected-beta-zero-four-original-moment-columns-nonzero-weight-identity.md)及[前次两原均值投影](R150-appendix-unit211-Phi-zero-corrected-beta-zero-new-mean-pair-finite-weight-support-and-length-22260.md)的同一范围。

记
$$
s=u-1,\quad \delta=1-Q,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,
$$
$$
M_n=2uL-L^2-u^2Q,\quad M=M_n/Q,\quad bc=M/(4\delta),
$$
$$
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL,\quad \theta=u-\ell Q,
$$
并令
$$
U=Q(Q-1)s(Q+4s)L M_n(uQ-L)(3Q-2L)J,\qquad
A=\mathbb Q[u,Q,U^{-1}].                                      \tag{1}
$$
这里 $3Q-2L$ 仅使用当前第二头已经排除的 $\ell=3/2$ 交集；$J$ 使用正确原 A0 全支排除。没有把它们外推到不同图，也没有加入 $u,\lambda,t,D,\beta$ 或任何新支持多项式的逆。

在 $\beta=0$ 上完整恢复为
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda,\qquad
E=\frac{P_{02}\lambda+4s^2f+sT_0}{Q},
$$
$$
T=\frac{T_0E}{P_{02}}-\ell,\quad
\sigma=\frac{\ell(\lambda-\tfrac32)-T}{m},\quad
w=\lambda-1-T,
$$
$$
V=f-E+bc\,t,\quad A_1=2E,\quad W_1=T_0/2+2uf,
$$
$$
x=\frac{\theta V-mW_1}{M},\qquad
y=\frac{\ell W_1-uV}{M}.                                      \tag{2}
$$
全部分母属于 (1)。特别是 $f,E,T,\sigma,w$ 对 $\lambda$ 仿射，且不含 $t$。

七条同点原式固定为
$$
F=(F_0,\ldots,F_6)
=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}),\qquad
I_7=(F_0,\ldots,F_6)\subset A[\lambda,t].                       \tag{3}
$$
它们来自 $\rho^2=\delta$ 的完整二次代数和原 dual germ 乘法：
$E_1$ 使用真正的 $d\cdot d$，$N_1$ 使用完整 $N_4$ 极化，
$NV=N_4(1,w,h,k)$，其中
$$
h=\lambda-\tfrac12-\rho\sigma,\qquad
k=\lambda-\tfrac12+\rho\sigma.
$$
第二、第三矩为
$$
E_2=\ell a^2-2ma\sigma+\ell\delta\sigma^2-(2\lambda^2-2\lambda+1),
$$
$$
E_3=\ell a^3-3ma^2\sigma+3\ell\delta a\sigma^2-m\delta\sigma^3
 -(4\lambda^3-6\lambda^2+3\lambda-1),\quad a=\lambda-\tfrac32.
                                                                    \tag{4}
$$
这些必要式不被声称为完整物理系统的充分条件。

## 2. 四个普通原列及完整伴随身份

写 $F_i=n_i/d_i$，其中每个约分后的 $d_i$ 是 $A$ 的纯权单位。固定
$$
P=(n_0,\lambda n_0,n_3,n_4),\qquad
B_{ij}=[\lambda^i]P_j,\quad 0\le i,j\le3.                      \tag{5}
$$
这是普通多项式系数容器。没有假设三元或四元原商自由，没有反演未知 $\lambda$ 头；实际降次仍保留固定四坐标。

令
$$
c_j=(-1)^j\det B_{\widehat0,\widehat j},\qquad
F_{\rm raw}=\sum_jB_{0j}c_j.
$$
唯一执行返回了全部四个等式
$$
Bc=F_{\rm raw}e_0
$$
以及完整普通恒等式
$$
F_{\rm raw}=(c_0+\lambda c_1)n_0+c_2n_3+c_3n_4.               \tag{6}
$$
所以同点七原标签为
$$
((c_0+\lambda c_1)d_0,\ 0,\ 0,\ c_2d_3,\ c_3d_4,\ 0,\ 0).
                                                                    \tag{7}
$$
全部七原式已完整乘回。原矩阵的各 $\lambda$ 首项同时为零的权点也在 (6) 的适用范围内。

实际 $F_{\rm raw}$ 的双次数是 $(79,42)$，总次数 $81$，共 $1757$ 项；其规范 profile SHA256 为
$$
\mathtt{e2cd83720ac0c7167e9707bc2afe805c6fe5db77ca93598b2cfc383aa5befc54}.
$$
非零性已有上述纸证：合法权点 $(u,Q)=(2,2)$ 的有理四列行列式为 $21267$。本次源没有重新运行这个点值。

## 3. 全七终端乘子取消及实际 H48

程序先把 (7) 运到普通原分子 $n_i$ 的最终乘子，再取这些最终分母的 LCM。实际 LCM 是 $1$。随后只约去左端与全部七个乘子共有的多项式因子，并逐项返回完整普通身份。实际共同因子的双次数是 $(15,9)$，总次数 $16$，共 $80$ 项。

这种共同约除是在多项式整环中的恒等式约除；它不把共同因子视为物理单位，也不删除其零面。

再逐次剥去 (1) 已付的纯权因子，且将同一个因子运输到所有末乘子。实际已付乘积的双次数是 $(16,9)$，总次数 $17$，共 $96$ 项。完整返回得到
$$
H(u,Q)=\sum_{i=0}^6\Gamma_i n_i,\qquad
\Gamma_i\in A[\lambda,t].                                   \tag{8}
$$
只有 $\Gamma_0,\Gamma_3,\Gamma_4$ 非零。因此更准确地有
$$
H\in(E_2,E_3,NV)\subset I_7.                                 \tag{9}
$$
实际结果如下。

| 对象 | $u$ 次数 | $Q$ 次数 | 总次数 | 项数 |
|---|---:|---:|---:|---:|
| 原四列行列式 $F_{\rm raw}$ | 79 | 42 | 81 | 1757 |
| 全七乘子共同因子 | 15 | 9 | 16 | 80 |
| 其后剥去的原已付乘积 | 16 | 9 | 17 | 96 |
| 最终 $H$ | 48 | 24 | 48 | 625 |

$H$ 的原规范 profile SHA256 为
$$
\mathtt{885c48efda9b506fb492f7d47e5fe21668d131607a3a626fa00d2339489f02b1}.
                                                                    \tag{10}
$$
三个非零最终普通原分子乘子的分子双次数分别为 $(46,24)$、$(40,21)$、$(38,20)$，$\lambda$ 次数分别为 $1,0,0$；它们的分母均已实际核为旧单位。完整分子、分母 profile 与原返回统计见回执，不保存可重算的大系数载荷。

## 4. 完整 QQ 因式分解及准确剩余范围

唯一执行完成的 QQ 因式分解是
$$
H=\frac{1}{67108864}\,\eta,\qquad
\eta\in\mathbb Q[u,Q]\ \text{不可约},                         \tag{11}
$$
只有这一因子，重数为一。$\eta$ 的双次数、总次数和项数与 $H$ 相同；完整乘积已经返回 $H$。

实际因子 profile SHA256 为
$$
\mathtt{13b00a6faa9b9d8f0d5b78c0c70dced971532b65bb264a8fb1854482c91e554e};
$$
将其按同一单项式顺序作首一规范后的 profile SHA256 为
$$
\mathtt{1de9c1a311f25886ddea53131f1c1b96c284dc540edf43d28c14c9a5da1c36d6}.
                                                                    \tag{12}
$$

这里的不可约性是 $\mathbb Q[u,Q]$ 中的不可约性，不声称绝对不可约。所有复嵌入、所有可能的几何分支及其交点均由整个 $\eta=0$ 保留。即使 (11) 重数为一，七原商或其几何纤维仍可能非约化；不能把该因子分解读成原商已约化或为空。

本次没有计算新支持与 $C_{37}$、旧两个均值支持或其他多项式的 gcd，没有运行新结果式，也没有关闭 $\eta=0$ 上的任一原纤维。

## 5. 已实际返回的原首一三次与自由六元环境

令
$$
c=\frac{2P_{02}}{T_0(J-Q)},\qquad
\mathcal H=
\begin{pmatrix}
\ell-2&0&\ell-4&c(J\ell-T_0)\\
-2m&\ell-2&-3m&-cJm\\
\ell\delta&-2m&3\ell\delta&-c\delta(J\ell-T_0)\\
0&\ell\delta&-m\delta&cJm\delta
\end{pmatrix}.                                                \tag{13}
$$
它是 $(\lambda E_2,\sigma E_2,E_3,N^\sharp)$ 的三次头矩阵，
其中 $N^\sharp=NV+2fE_2$。已证明
$$
\Delta_H=2P_{02}m\delta(3-2\ell)\in A^\times.
$$
本次没有重跑旧头行列式证明；仅以固定定义
$$
v=\operatorname{adj}(\mathcal H)e_0/\Delta_H
$$
构造下一整域所需的原参数，并完整返回 $\mathcal Hv=e_0$ 的四坐标和全部旧分母。

由此实际返回
$$
q_\lambda=(v_0\lambda+v_1\sigma+2v_3f)E_2+v_2E_3+v_3NV
=\lambda^3+q_2(u,Q)\lambda^2+q_1(u,Q)\lambda+q_0(u,Q),
\quad q_i\in A.                                              \tag{14}
$$
它不含 $t$。首项 $1$、全部四个系数以及七原标签都已返回。整式约分后的分子 profile 为双权次数 $(26,14)$、$\lambda$ 次数 $3$、总次数 $29$、$849$ 项，SHA256
$$
\mathtt{288a16984a03c3c86e7d60bb93ea99fe46c6be3673d58d050ce6244c99917134}.
$$
共同分母为双次数 $(23,12)$、总次数 $24$、$186$ 项，且仅含旧单位；它没有引入新曲线的逆。

原 $E_1$ 的 $t^2$ 头
$$
a_E=-\frac{bc\,\ell Q}{2\delta}\in A^\times
$$
给既成
$$
q_t=E_1/a_E=t^2-c_2(u,Q,\lambda)t-c_0(u,Q,\lambda),
\qquad c_i\in A[\lambda].                                    \tag{15}
$$
因此
$$
S=A[\lambda,t]/(q_\lambda,q_t)
$$
确为 $A$ 上自由秩六代数，基可取
$$
1,\lambda,\lambda^2,t,\lambda t,\lambda^2t.                    \tag{16}
$$
证明是先除首一、且不含 $t$ 的 (14)，再在所得系数环上除首一 $t^2$ 的 (15)。两个环可以有零因子，这仍是普通首一除法的自由模结论。

七原必要商 $B=A[\lambda,t]/I_7$ 是 $S$ 的商，故由这六元生成；不称 $B$ 自由。这个结论在任意权基变换后仍成立，包括所有 $Q$ 重根和非约化常数域模型。尚未作物理 $D$ 的局部化，故没有把几何局部化误当成全权有限模。

## 6. 无需新 gcd 的统一长度 20160

前次新均值两投影已经给出
$$
C_{53},C_{70}\in I_7\cap\mathbb Q[u,Q],\qquad
\deg C_{53}=53,\quad\deg C_{70}=70,\quad
\gcd_{\mathbb Q[u,Q]}(C_{53},C_{70})=1.                        \tag{17}
$$
其实际完整来源、终端七原乘子和 gcd 返回见所引前篇。本节只使用已成 (17)，不再运行其定义、证明或比较。

由于 $\eta$ 在 $\mathbb Q[u,Q]$ 中不可约，以下两个情形穷尽：

- 若 $\eta\nmid C_{53}$，则 $\gcd(\eta,C_{53})=1$；
- 若 $\eta\mid C_{53}$，则由 (17) 必有 $\eta\nmid C_{70}$，从而 $\gcd(\eta,C_{70})=1$。

这里没有预报哪一情形发生，也没有新 gcd 的计算输出。两情形分别给平面零维完全交的长度界
$$
48\cdot53=2544,\qquad 48\cdot70=3360.                         \tag{18}
$$
QQ 上没有共同曲线，经扩域到 $\mathbb C$ 仍无共同曲线：多项式域扩张忠实平坦并保持维数。无需声称 $\eta$ 绝对不可约。仿射交长不超过射影 Bézout 交长，随后在 $U$ 上局部化只会保留其中部分 Artin 分量。

由 (8)、(17)，原 $B$ 是上述至少一个 Artin 权商上的六生成模。因此
$$
\dim_{\mathbb C}(B\otimes_{\mathbb Q}\mathbb C)
\le 6\cdot3360=20160.                                       \tag{19}
$$
第一种情形还给 $6\cdot2544=15264$，但本篇统一登记 (19)，不猜测情形。

在这个已经有限维的代数中进一步取物理 $D\ne0$ 开集，只保留相应 Artin 分量，长度不会增加。这里的坐标是 $(u,Q,\lambda,t)$ 及 (2) 的唯一有理恢复；没有把另添的 $\rho$ 二次或 $U_0$ 三次尺度计入 (19)。更不从有限长度推出任何物理点存在或不存在。

## 7. 唯一实际来源及完整回执

自含源和输入分别为：

- [四原列源](../notes/2026-11-29-unit211-Phi-zero-corrected-beta-zero-four-moment-columns-terminal-support-and-QQ-factors-8542.py)，Git blob 5d2a66bcf74b7ed877d30c51068e90c67265bc00，$14181$ B，SHA256 15a97cb05be8b33eef279a109eced686a7bd2d613c52958b90e1a8a1a53f52c9；
- [首次输入](../notes/2026-11-29-unit211-Phi-zero-corrected-beta-zero-four-moment-columns-terminal-support-and-QQ-factors-8542-input.md)，Git blob a99482c74273a2a84754b0a55b9c3b6c53325951；
- [完整四记录实际回执](../notes/2026-11-29-unit211-Phi-zero-corrected-beta-zero-four-moment-columns-terminal-support-and-QQ-factors-8542-execution.json)，Git blob 11932fd265a9d5f4aac511cb7af18494fa0e9313，$28630$ B，SHA256 045c54adfe1b433fae45877eae1373ca1fa92f04bed5d71fb3004d550269242a。

唯一 run 为 [46203163894](https://github.com/Rogerhu12/math-research-public/actions/runs/46203163894)，job 141159741787，attempt $1$。源 commit 为 892c1b55fa90c69c811354fb5363f1ea9be48f9a。执行前真实 pull 于 2026-11-28 23:46:13.821694 UTC 从该 commit 更新至 204bb05e2f8e80559f19662da5af70c96d169bc6；两份 README blob 均未变化。

Python 3.12.14、python-flint 0.9.0；源的唯一预算为 $120$ 秒/$1$ GiB，外层 $135$ 秒。inner 实际 elapsed 为 $0.8167541699999994$ 秒，最大子进程 RSS $45480$ KiB，exit $0$；最后数学记录在 $0.7755410109999978$ 秒完整返回。

四条原数学 JSON 行已逐条亲读，并按原顺序以 LF 结尾重组。重组 stdout 为 $13175$ B，SHA256
$$
\mathtt{fd87b0ae1c0e0e4a957dcdecc6964d54637e8a2442cab3cc533686c58cced2e3},
$$
与 inner receipt 完全一致。末统计为 $7313$ 次精确乘回、四次原列重构、四伴随坐标、四次七原返回、七个终端分母乘积、八个公共约除乘积、八个旧单位剥离乘积、四个首一三次逆坐标、一次首一三次原返回、两次因子乘回及 $21$ 个不同旧分母检查。

全程没有重复旧十二列、均值两个结果式、$C_{37}$、旧同 $f$ gcd 或冻结 Q 主分量目标；没有以新首项为单位，也没有进行新的共同支持比较。本次完成的是 (8)、(11)、(14) 及其纸面推论 (19)。整个 $H=0$ 上的同 $Q,\lambda,t$ 原商是后续真正目标。
