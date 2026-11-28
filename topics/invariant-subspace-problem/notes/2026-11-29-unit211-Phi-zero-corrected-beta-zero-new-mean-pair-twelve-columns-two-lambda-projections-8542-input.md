# 正确 Phi 的整个 beta 零面：新完整均值二元呈示与两个固定 lambda 投影输入

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

## 1. 唯一新目标、源身份与边界

这是尚未执行的新输入。固定源为
[自含 Python 源](2026-11-29-unit211-Phi-zero-corrected-beta-zero-new-mean-pair-twelve-columns-two-lambda-projections-8542.py)，
$16421$ B，SHA256：

cc11c06844ee5ebfab5d27202be14e0782d02bd9f12d43abf088645fcf6eb5c7

静态准备只作文本读取、写入与 AST 语法解析，没有导入或运行此源。

本次只处理正确 $\Phi=0$、物理 $D\ne0$ 的**第二完整 NV 头内整个 $\beta=b_N=0$ 支**。既有 $C_{37}=0$ 必要曲线全部保留；源不重建它的系数，不重跑已经完成的 $E_2/a_N$ 同 $f$ gcd，不把当前工作包装为其审计或重复门。

新输入先把真 $E_{B,e},E_{B,o}$ 加入同一点的原二元环境，给完整十二列呈示；随后只计算两个固定新目标：
$$
\operatorname{Sylv}_{2,3}(a,K),\qquad
\operatorname{Sylv}_{2,4}(b,N_B),                                \tag{1}
$$
容量分别为 $5$ 和 $6$，定义见 §§4–6。即使实际次数降低，容量、列序、原式顺序不改。首项为零的全部纤维由原行列式身份保留。

**一次资源：**自含、零依赖、Python 3.12 / python-flint 0.9.0；从源开始设置一个绝对 $120$ 秒时限与 $1$ GiB 的 RLIMIT_AS，外层 $135$ 秒。没有子源、阶段重置、重试、换点或失败后续轮。资源边界只记录已完成阶段，不产生未返目标；不据边界更换同一目标的容量、顺序或预算。

## 2. 原权环及 beta 零面同点恢复

沿已刊[特殊 beta 三列核与七原商十五列呈示](../results/R150-appendix-unit211-Phi-zero-corrected-second-NV-head-beta-three-overlaps-and-exact-fifteen-column-original-presentation.md)，令
$$
s=u-1,\quad\delta=1-Q,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,
$$
$$
M_n=2uL-L^2-u^2Q,\quad M=M_n/Q,\quad bc=M/(4\delta),
$$
$$
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL,\quad
\theta=u-\ell Q.
$$
本次系数环是
$$
A=\mathbb Q[u,Q,U^{-1}],\quad R=A[\lambda],
$$
$$
U=Q(Q-1)s(Q+4s)L M_n(uQ-L)(3Q-2L)J.                            \tag{2}
$$
$3Q-2L$ 只使用第二 NV 头内已闭的 $\ell=3/2$ 交集；$J$ 使用正确整 A0 的两个原线性支排除。其余因子与已成 beta 模型一致。没有反演 $u,\lambda,t,\beta,D,C_{37}$ 或任何新 $\lambda$ 首项。

直接置 $\beta=0$，而不重建旧三规则：
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda,\qquad
E=\frac{P_{02}\lambda+4s^2f+sT_0}{Q},
$$
$$
T=\frac{T_0E}{P_{02}}-\ell,\qquad
\sigma=\frac{\ell(\lambda-\tfrac32)-T}{m},\qquad
w=\lambda-1-T,
$$
$$
V=f-E+bc\,t,\quad A_1=2E,\quad W_1=T_0/2+2uf,
$$
$$
x=\frac{\theta V-mW_1}{M},\qquad
y=\frac{\ell W_1-uV}{M}.                                     \tag{3}
$$
这些是同一点的原仿射恢复；所有分母均由 (2) 支持。式 (3) 没有用 $C_{37}$ 或新投影结果。

源使用 $\rho^2=\delta$ 的完整二次代数，置
$$
b_w=\ell/2+m\rho/(2\delta),\quad c_w=\bar b_w,\quad
p=1+\rho,\ q=1-\rho,\quad X=x+\rho y,\ Y=\bar X.
$$
原四行为
$$
(0,0,p,q),\quad(0,A_1,r_B,r_C),\quad
(p,r_B,0,t),\quad(q,r_C,t,0),
$$
其中 $r_B=X-(1-\ell)p-c_wt$，$r_C=Y-(1-\ell)q-b_wt$。
germ 乘法严格是
$$
v w=(v_0w_0,\ v_0w_1+v_1w_0,\ v_Bw_B,\ v_Cw_C).
$$
源直接取真正的 germ 平方第二坐标，不使用旧错误 compact 均值。

七条原式固定为
$$
F=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}).                       \tag{4}
$$
$E_2,E_3$ 是原同 $\sigma$ 两矩，$N_1$ 为完整 N4 极化误差，$NV$ 为完整 $N_4(1,w,h,k)$，其中
$h=\lambda-\tfrac12-\rho\sigma,\ k=\bar h$。不会用模 $E_2$ 的短式替代完整 $NV$，也不借其他分支的权单位。

## 3. 自然三角代表与完整二元自由环境

记
$$
a_E=-\frac{bc\,\ell Q}{2\delta}\in A^\times,\qquad
q_t=E_1/a_E=t^2-c_2t-c_0,                                    \tag{5}
$$
$$
a=-E_2,\qquad b=-(N_1-2sE_1).                                \tag{6}
$$
源完整返回 $a,b$ 不含 $t$、$\deg_\lambda a,\deg_\lambda b\le2$，
以及 $q_t$ 真正首一、$\deg_\lambda c_0\le2,\deg_\lambda c_2\le1$。

**与旧三规则名字的区别。**若旧
$q_1=E_2/a_{\beta\beta}=\beta^2-a_0-a_1\beta$，
$q_2=N_1-2sE_1-A_{\beta\beta}q_1=\beta t-b_0-b_1\beta$，
则在 $\beta=0$ 上
$$
a=a_{\beta\beta}a_0,\qquad
b=b_0+\frac{A_{\beta\beta}}{a_{\beta\beta}}a.                    \tag{7}
$$
这里 $a_{\beta\beta}$ 是旧已付权单位；本源不计算旧 $a_0,b_0,A_{\beta\beta}$，只以 (5)、(6) 的完整原式定义当前代表。$q_t$ 与旧 $q_3|_{\beta=0}$ 也只差 $(a,b)$ 的组合。
所以这是一项准确三角变换，不把旧 $a_0,b_0$ 的某个实际值暗中当成新源系数。

令
$$
\mathcal E=R[t]/(q_t).
$$
因为 $q_t$ 首一，$\mathcal E=R\oplus Rt$ **确实自由二元**；任意重根和系数零点都保留。对六个原种子
$$
S=(a,b,E_3,NV,E_{B,e},E_{B,o})
$$
作普通首一除法
$$
S_i=p_i+h_it+k_iq_t.
$$
前四个种子与商都不含 $t$，故 $h_i=k_i=0$；末两个只是对 $E_1$ 的首一二次短除。
准确的 $\lambda$ 次数容量为
$$
\deg_\lambda p_i\le(2,2,3,3,2,2),\qquad
\deg_\lambda h_i\le(-1,-1,-1,-1,1,1).                         \tag{8}
$$
$-1$ 表示恒零，不是删去特殊点的声明。

乘 $t$ 在这个真正自由环境中为
$$
H_t=\begin{pmatrix}0&c_0\\1&c_2\end{pmatrix},
\qquad H_t^2=c_2H_t+c_0I.
$$
因此每个完整种子理想由两列
$$
\binom{p_i}{h_i},\qquad
\binom{c_0h_i}{p_i+c_2h_i}                                  \tag{9}
$$
生成。六对共十二列，全部 $24$ 坐标和全部七原标签逐列返回。

若 $T_i$ 是 $p_i+h_it$ 对七原式的标签，第二列标签精确为
$$
tT_i-h_iT_q,\qquad T_q=(0,a_E^{-1},0,0,0,0,0).
$$
第一列标签是种子标签减 $k_iT_q$。
原式的逆向恢复是
$$
E_2=-a,\quad E_1=a_Eq_t,\quad
N_1=2s a_Eq_t-b,
$$
以及 $E_3,NV,E_{B,e},E_{B,o}$ 各自的普通除法公式。源把这七个逆向身份也完整返回。
故十二列的 cokernel **恰为**
$$
R[t]/(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}),                   \tag{10}
$$
不是仅给必要列，不预设新的自由商或 confluence。因 $H_t^2=c_2H_t+c_0I$，两基倍已经包含所有更高 $t$ 倍。

## 4. 只新增完整均值 pair 的两个标量

为便于对应 EBe、EBo，记其两余式为
$$
L_B=p_B+h_Bt,\qquad L_O=p_O+h_Ot.
$$
本次只新增
$$
K=p_Bh_O-p_Oh_B,\qquad
N_B=p_B^2+c_2p_Bh_B-c_0h_B^2.                               \tag{11}
$$
它们有无除法的普通原身份
$$
K=h_OL_B-h_BL_O,
$$
$$
N_B=(p_B+c_2h_B-h_Bt)L_B+h_B^2q_t.                          \tag{12}
$$
源把 (12) 完全合回七原式，再返回普通多项式身份；
$\deg_\lambda K\le3$、$\deg_\lambda N_B\le4$。

没有反演 $h_B,h_O$、两个均值的 $\lambda$ 首项或 $K,N_B$ 的任何因子。
若 $h_B=0$，范数退化为 $p_B^2$，其重数仍完整保留；不据范数零任意拼接两个不同的 $t$ 根。

十二列是精确的同点模型；只取 (11) 是它的**必要原标量**，并非宣称这两个标量单独与全部同 $t$ 解等价。其余十个原列、两矩与完整 $NV$ 条件始终保留。

## 5. 两个固定 5 阶、6 阶 Sylvester 的原身份

固定输入依次为
$$
(a,K)\text{，容量 }(2,3);\qquad
(b,N_B)\text{，容量 }(2,4).                                  \tag{13}
$$
每个有理多项式 $F=F_{\rm num}/F_{\rm den}$ 已约分，$F_{\rm den}$ 只含 (2) 的权单位。
矩阵使用两个**原分子**，不再取 primitive content、不删未知权因子，也不反演任何 $\lambda$ 首项。

对容量 $(d,e)$，矩阵的列依次为
$$
F_{\rm num},\lambda F_{\rm num},\ldots,\lambda^{e-1}F_{\rm num},
$$
$$
G_{\rm num},\lambda G_{\rm num},\ldots,\lambda^{d-1}G_{\rm num},
$$
坐标是 $(1,\lambda,\ldots,\lambda^{d+e-1})$。
这一定义保实际降次；不在看结果后缩小矩阵。

源以固定先行次序的 Bareiss 多项式精除求删首行的小余子式。中间除法均完整乘回；非常数主元仅用于已证整除，不当原权单位。以
$$
\omega_j=(-1)^j\det S_{\widehat0,\widehat j},
\qquad D_S=\sum_j S_{0j}\omega_j
$$
定义第一伴随列与原行列式，并逐行返回
$$
S\omega=D_Se_0.                                             \tag{14}
$$
因此有完整普通恒等式
$$
D_S=A(\lambda)F_{\rm num}+B(\lambda)G_{\rm num}.              \tag{15}
$$
再把 $F_{\rm den},G_{\rm den}$ 运回 (6)、(12) 的真实七原标签，得到 $D_S=\sum_i\Theta_iF_i$。
矩阵、伴随及末七原式都会以完整等式返回，只输出 profile；不保存可重算的大系数载荷。

若 $D_S=0$，仍返回 (14)、(15) 及七原式零身份，准确保该未决目标，不跳换矩阵或调用旧结果。

## 6. 只清最终七乘子、实际共同取消与旧单位剥离

写原七式 $F_i=n_i/d_i$。先对最终实际有理乘子
$$
\Omega_i=\Theta_i/d_i
$$
逐项约分，再取它们的分母 LCM $D_{\rm den}$，完整返回
$$
D_{\rm den}D_S=\sum_i P_i n_i.                              \tag{16}
$$
若 $D_S\ne0$，只取消 (16) 左边与全部七个实际 $P_i$ 的共同多项式因子，逐项精除并再返回完整身份。这个合法普通约除覆盖共同因子的全零面；不要求它是原物理单位。

随后只从新目标中剥离 (2) 的旧已付权支持，运输全部七乘子，得两个可能非零的纯权必要式
$$
C_{\rm cross}(u,Q),\qquad C_{\rm norm}(u,Q).                 \tag{17}
$$
最终所有分母再次逐项用 (2) 实际支持支付。任何未知权因子、$\lambda$ 首项及整个 $C_{37}=0$ 面都保留。

如果两个新式均非零，源只作**这两个新式之间**的首次 QQ 多项式 gcd，并返回两个整商的乘回。它不读取或重算 $C_{37}$。
若 gcd 为常数，只能得到两新权曲线无共同分量及总次数乘积的权交点界；**不能据多变量 gcd 为一称原理想含一或整个 beta 零支空**。
若 gcd 非常数，其整公共曲线及其他共同点继续保留。
若某个行列式为零，不作这个两式 gcd，也不预报有限权支持。

## 7. 首次返回后可支持什么，不能支持什么

只有完整内层返回后才能登记实际次数、项数、SHA、是否非零及 QQ gcd。当前不给任何预报。

本次新信息来自完整 EBe/EBo 与原 $E_1$，故与旧只使用 $E_2,a_N$ 的 $C_{37}$ 来源不同。旧三规则、两 lambda 五次、d20 二十列、C37 gcd、其已成输出与所有冻结门均不运行、不恢复证明段。

若新结果只把权支持缩到有限点，仍须在其完整原常数域和全部 $\lambda,t$ 纤维继续处理 (10)；不能把有限权点当作整个分支已经排除，也不把单个模根、rank 或 separate norm 当作完整原同点证书。

旧 $C_{37}$ 仅作为已经成立的必要约束存在。任何将来的共同支持比对必须作为新数学目标给完整来源，不能在本次源末临时添旧数据或改目标。此输入不声称已经处理所有第二 NV 头或整个 Phi。
