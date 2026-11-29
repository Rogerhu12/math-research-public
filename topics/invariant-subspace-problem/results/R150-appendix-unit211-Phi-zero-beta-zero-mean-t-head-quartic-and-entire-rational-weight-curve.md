# 正确 Phi 的 beta 零面：三均值 t 头的四次曲线与完整有理参数图

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

本篇是纯证明，不执行任何数学源。它把[完整三均值的一次 t 头](R150-appendix-unit211-Phi-zero-beta-zero-true-three-mean-t-head-and-exact-three-original-model.md)精确写成
$$
\Delta_t=\frac{4Ms^3}{J\delta^2L}\,P_\Delta,\qquad
P_\Delta=Q^2-2s^2Q+8s^2(s^2+s-1).                         \tag{1}
$$
前置因子在当前旧权环中为单位，因此未知头的整零图正是一个总次数四、对 $Q$ 首一二次的不可约权曲线。

在这个整头零图内，原七式还直接排除 $u=0$：四条真正原式给有理常数 $24457$。于是剩余全部曲线可作一个明确的有理参数变换；没有挑选单个复根，也没有删除几何值或幂零结构。本篇在 $\mathbb Q$ 上陈述这些原恒等式，不另登记模素数计算。

## 1. 原范围与记号

仍取正确 $\Phi=0$、物理 $D\ne0$、第二 NV 头内整个 $\beta=b_N=0$ 图。沿用[原仿射均值与十二列](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-bN-zero-complete-affine-f-t-original-twelve-columns.md)及[幺模三矩的六元完整呈示](R150-appendix-unit211-Phi-zero-beta-zero-unimodular-moments-and-exact-six-by-thirty-original-presentation.md)的记号：
$$
s=u-1,\quad \delta=1-Q,\quad
L=Q-2s(u-2),\quad \ell=L/Q,\quad m=u-\ell,
$$
$$
M=2u\ell-\ell^2Q-u^2=\delta\ell^2-m^2,\quad
bc=\frac{M}{4\delta},
$$
$$
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL.
$$
令 $M_n=QM$，旧系数环为
$$
A=\mathbb Q[u,Q,U^{-1}],\qquad
U=Q(Q-1)s(Q+4s)L M_n(uQ-L)(3Q-2L)J.                         \tag{2}
$$
因此本篇可用的权逆全部在 (2) 中；特别尚未反演 $u$、$P_\Delta$ 或任何几何头。

七原条件按
$$
I_7=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o})                  \tag{3}
$$
排列。它们都是同一点的原二、三矩、真正 Gram 均值、完整 $N_4$ 极化和完整 NV。本篇不以七式满足作为完整物理系统的充分条件。

在 $\beta=0$ 上，必要恢复是
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda,\qquad
E=\frac{P_{02}\lambda+4s^2f+sT_0}{Q},
$$
$$
y_0=\frac{s[\,2u(s-f)-T_0/2\,]}{Qm},\qquad
x_0=2s-(2u-3)y_0,
$$
$$
x=x_0+\frac{\theta}{4\delta}t,\qquad
y=y_0-\frac{u}{4\delta}t,\qquad \theta=u-\ell Q.              \tag{4}
$$
另有 $V=f-E+bct$、$d_1=f+E-(1-\ell)u-bct$。这些恢复不含 $u^{-1}$。

## 2. 完整原均值的 t 系数

记 $a_0=1-\ell$。既成真正偶、奇均值的完整式为
$$
\begin{aligned}
E_{B,e}={}&-a_0(2-Q)-2d_1+2(2f-s)x+2\delta y
          -2(x^2+\delta y^2)\\
&+\frac{\ell}{2}t^2-\ell t(x-s)+mt(1-y),\\
E_{B,o}={}&-2a_0+2x-2d_1+2(2f-s)y-4xy\\
&-\ell t(1-y)-\frac{m}{2\delta}t^2+\frac{m}{\delta}t(x-s).
\end{aligned}                                             \tag{5}
$$
正确的原均值组合是
$$
2\mathcal R+E_1-\ell E_{B,e}-mE_{B,o}=0,
$$
其中
$$
\mathcal R=-\frac{bc\,s(2u-3)}{\delta}t^2
       +4bc(f-x_0)t-4(f-u)E.                              \tag{6}
$$
这里使用的是已更正的真正原 $\mathcal R$，不恢复旧错误 compact 链。

为写清系数，置
$$
v=2u-3,\qquad B=Q+2s^2.
$$
从 (4)–(5) 直接逐项取 $t^2$，得到
$$
k_e=[t^2]E_{B,e}=\frac{QM-2\ell\delta B}{8\delta^2},
\qquad
k_o=[t^2]E_{B,o}=\frac{mB}{4\delta^2}.                       \tag{7}
$$
原 $E_1$ 的二次头仍为
$$
a_E=[t^2]E_1=-\frac{bc\,\ell Q}{2\delta}
           =-\frac{M\ell Q}{8\delta^2}\in A^\times.         \tag{8}
$$
同样把 (5) 的一次系数代入 (6)，其中 $x_0$ 的系数精确抵消，得
$$
[t]E_1=4bc(y_0-f+s).                                       \tag{9}
$$
这是完整原一次系数，不是仅在某个 $E_1=0$ 点作的替代。

现作中心化
$$
f_*=u-\frac12,\qquad h=f-f_*,\qquad
a=\frac{2us}{Qm}.
$$
只用 $L$ 的定义，有
$$
Qm+2us=-sT_0.
$$
于是 (4) 等价于
$$
y_0=\frac12-ah,\qquad x_0=f_*+vah,\qquad
y_0-f+s=-(a+1)h=\frac{sT_0}{Qm}h.                          \tag{10}
$$
故 (9) 亦为
$$
[t]E_1=\frac{4bc\,sT_0}{Qm}h.
$$
在 $h=0$ 时，(5) 的一次系数化为
$$
[t]E_{B,e}=-\frac{ms^2}{\delta},\qquad
[t]E_{B,o}=\frac{\ell s^2}{\delta}.                          \tag{11}
$$
这里 $h=0$ 只用于读取仿射函数的常数项，不假设某个物理解必须位于此中心。

## 3. 楔积给完整未知头

定义真正首一 $q_t=E_1/a_E$，以及
$$
r_e=E_{B,e}-k_eq_t=p_e(\lambda)+h_e(\lambda)t,\qquad
r_o=E_{B,o}-k_oq_t=p_o(\lambda)+h_o(\lambda)t.
$$
两头 $h_e,h_o$ 对 $\lambda$ 都至多一次；写
$$
h_e=e_0+e_1\lambda,\qquad h_o=o_0+o_1\lambda,\qquad
\Delta_t=e_1o_0-o_1e_0.                                    \tag{12}
$$
因 (9) 在 $h=0$ 为零，两短除头在该中心的值仍是 (11)。

从 (6) 得
$$
\ell h_e+mh_o
=2\left([t]\mathcal R-\frac{[t^2]\mathcal R}{a_E}[t]E_1\right).
$$
使用
$$
\frac{[t^2]\mathcal R}{a_E}=\frac{2sv}{\ell Q},
\qquad f-x_0=(1-va)h,
$$
得到精确仿射式
$$
\ell h_e+mh_o
=8bc\left[1-va+\frac{2sv}{\ell Q}(a+1)\right]h
=\frac{8bc\,sP_\Delta}{\ell Q^2m}h,                         \tag{13}
$$
其中
$$
P_\Delta=JL-2svT_0.
$$
最后一个等号只需展开
$$
\ell Q^2m-2sv(u\ell Q+sT_0)=s(JL-2svT_0).
$$

设 $h_e=\alpha_eh-ms^2/\delta$，
$h_o=\alpha_oh+\ell s^2/\delta$。由 (13)，
$$
\ell\alpha_e+m\alpha_o=\frac{8bc\,sP_\Delta}{\ell Q^2m}.
$$
又由 (4) 有 $[\,\lambda\,]h=2Qm/J$，所以 (12) 的楔积为
$$
\begin{aligned}
\Delta_t
 &=\frac{2Qm}{J}\frac{s^2}{\delta}
      (\ell\alpha_e+m\alpha_o)\\
 &=\frac{16bc\,s^3P_\Delta}{\ell QJ\delta}
  =\frac{4Ms^3P_\Delta}{J\delta^2L}.
\end{aligned}                                             \tag{14}
$$
这证明 (1)，不需要任何新数值验证。全部因子 $4,M,s,J,\delta,L$ 在旧 $A$ 中为单位，因此
$$
(\Delta_t)=(P_\Delta)\quad\text{在 }A\text{ 中}.              \tag{15}
$$
(15) 是整个主理想相等，包含其所有非约化基变换；不是仅点集等价。

展开 $JL-2svT_0$ 正好给
$$
P_\Delta=Q^2-2s^2Q+8s^2(s^2+s-1).
$$
其 $Q$ 判别式为
$$
4s^2(-7s^2-8s+8)=4s^2(-7u^2+6u+9).
$$
二次式 $-7u^2+6u+9$ 有两个不同零点，因而不是 $\mathbb Q(u)$ 中的平方。由首一性与 Gauss 引理，$P_\Delta$ 在 $\mathbb Q[u,Q]$ 中不可约，总次数为四。这里没有声称它与所有原值条件一起有解。

## 4. 头零图内整个 u=0 由原四式排除

在 $u=0$ 时，$s=-1$ 且
$$
P_\Delta=(Q-4)(Q+2),\qquad L=Q-4.
$$
旧 $L$ 已为单位，所以在 $(P_\Delta,u)$ 商中必有 $Q=-2$，没有选择或遗漏另一个允许分量。相应的权及恢复是
$$
\delta=3,\quad\ell=3,\quad m=-3,\quad M=18,\quad bc=\frac32,
$$
$$
T_0=6,\quad J=-6,\quad P_{02}=12,\quad
f=-2\lambda,\quad E=3-2\lambda,
$$
$$
x=\frac{t-1}{2},\quad y=\frac12,\quad
T=-\frac32-\lambda,\quad \sigma=1-\frac43\lambda.
$$
这里的原第二矩始终采用源中的定义
$
E_2=b(h_B-1)^2+c(h_C-1)^2-A_2
=\ell(\lambda-\tfrac32)^2-2m(\lambda-\tfrac32)\sigma
 +\ell\delta\sigma^2-(2\lambda^2-2\lambda+1).
$
将这些精确代入真正 (5)–(6) 及这个同一点的原第二矩，得到
$$
\begin{aligned}
E_1&=\frac32t^2+(12\lambda-3)t+32\lambda^2-24\lambda+9,\\
E_{B,e}&=-\frac12t^2+(2-4\lambda)t+12\lambda+2,\\
E_{B,o}&=t+4\lambda-1,\\
E_2&=9\lambda^2-13\lambda+\frac{23}{4}.
\end{aligned}                                             \tag{16}
$$
现在是普通多项式身份，完全不除 $\lambda$ 或 $t$。令
$$
r=\frac{E_1+3E_{B,e}-3E_{B,o}}2=16\lambda^2+9,
\qquad
l=9r-16E_2=208\lambda-11.
$$
则
$$
2704r-(l+22)l=24457.                                        \tag{17}
$$
因 $24457\ne0$ 是有理常数，(17) 给
$$
1\in I_7+(P_\Delta,u)\subset A[\lambda,t].                  \tag{18}
$$
从而 $u$ 在 $A[\lambda,t]/(I_7,P_\Delta)$ 中确为单位。这个支付属于加入原七式后的整头零图，不能据此把裸权环 $A/(P_\Delta)$ 中的 $u$ 预先宣为单位。

## 5. 剩余整曲线的双向有理参数

在 (18) 已付的原商中，可令
$$
z=\frac Qs-s,\qquad \nu=\frac{z-3}{u}.                      \tag{19}
$$
由于 $s$ 是旧单位，$P_\Delta=0$ 等价于
$$
z^2=-7u^2+6u+9.
$$
把 $z=3+\nu u$ 代入，并使用这里已经证明的 $u$ 单位，得
$$
(\nu^2+7)u=6(1-\nu).                                      \tag{20}
$$
$D_\nu=\nu^2+7$ 也不是未检查的分母：由 (20) 直接有
$$
D_\nu\left(1+\frac{u(\nu+1)}6\right)=8.
$$
所以它在同一原商中可逆。全部恢复是
$$
u=\frac{6(1-\nu)}{\nu^2+7},\qquad
s=-\frac{\nu^2+6\nu+1}{\nu^2+7},
$$
$$
z=\frac{-3\nu^2+6\nu+21}{\nu^2+7},\qquad
Q=\frac{4(\nu^2+6\nu+1)(\nu^2-5)}{(\nu^2+7)^2}.            \tag{21}
$$
反向就是 (19)，故这是真正的有理坐标同构，而非单向消元必要式。

准确的代数范围是先在权曲线 $A/(P_\Delta)$ 上明示局部化 $u$，再用 (19)–(21)；随后 (18) 说明这一步没有丢掉任何满足原七式的点或幂零分量。新的参数环必须保留原 $U$ 的全部拉回分母；不能只列出 (21) 中几个分母而忘记 $M,m,T_0,J,\ell,3-2\ell$ 的旧范围。$u,s,Q$ 的单位还相应给 $1-\nu,\nu^2+6\nu+1,\nu^2-5$ 单位，均来自已说明的原来源。

$\lambda,t$ 不因 (21) 被专门化或倒置，全部七原式仍须在同一点、同一 $\lambda,t$ 上保留。若将来以该参数图构造新的原返回，不能把分别范数为零冒作它们有共同几何根。

## 6. 这条头零曲线的严格有限长度范围

[既成 H48 原返回](R150-appendix-unit211-Phi-zero-corrected-beta-zero-four-moment-H48-and-length-20160.md)已给
$$
H\in I_7\cap A,\qquad \deg H=48,
$$
且 $H$ 是 $\mathbb Q[u,Q]$ 中单个不可约因子，重数一。本篇没有重跑该返回或因式门。

因 $P_\Delta$ 的总次数四、非零，$H$ 不可能整除它。由 $H$ 的既成不可约性，
$$
\gcd_{\mathbb Q[u,Q]}(H,P_\Delta)=1.
$$
这只证明没有公共曲线，不是单位理想。相应特征零权交的 Artin 长度由平面 Bézout 给
$$
\operatorname{length}A/(H,P_\Delta)\le48\cdot4=192.          \tag{22}
$$
复数扩张是忠实平坦的，零维性与长度界不会因可能的几何分解失效；局部化旧 $U$ 只会减小长度。

既成首一 $\lambda^3$ 与原首一 $q_t$ 给整个七原商至多六个权生成元，故头零部分满足
$$
\dim_{\mathbb Q}A[\lambda,t]/(I_7,P_\Delta)\le6\cdot192=1152. \tag{23}
$$
这是包含重数的原商长度界，不是六元自由性的声明；也未把独立 $\rho$ 或尺度 $U_0$ 计入。最后再作物理 $D$ 局部化只能减小已经有限的商。

(22)–(23) 不排空任何剩余纤维。它们与 (21) 共同给后续整常数域或同点原值目标一个更小、完整的入口；本篇没有执行这种后继目标。

## 7. 与唯一首次源及冻结目标的关系

完整三均值的 $3\times21$ 首次源仍保持原字节、固定三列及原预算。本篇没有修改它，也不预报其终端必要支持、因子或空性。式 (14) 是独立纯纸身份；未知 $P_\Delta=0$ 的完整处理仍如 (18)–(23) 明示。

本篇没有继续已冻结的 H48/$N_3$/$N_V$ 同 $Q$ Euclid，没有重做 $C_{37}$ 或旧均值 pair 投影，也没有运行任何既成头或范数门。新的 (17) 是原四式在本篇新头零交集上的明确多项式组合，不依赖旧投影的系数载荷。
