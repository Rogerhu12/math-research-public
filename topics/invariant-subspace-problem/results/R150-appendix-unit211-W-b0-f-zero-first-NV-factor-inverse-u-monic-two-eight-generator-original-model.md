# W/b0 的 f=0、T+uσ=0：倒 u 的首一二次与完整三角八元原模型

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**纯原推导，未执行数学源。** 本篇在 [完整第一 NV 因子极化与首一四次](R150-appendix-unit211-W-b0-f-zero-first-NV-factor-entire-polarization-monic-four-and-original-u-quadratic.md) 的整个原附加图上，把未知 u² 头保留为参数，改用已经付清的 u 逆，得到首一 λ⁴、v² 的三角八元环境。完整 W 权关系与三条真均值成为四个新原行。本文不预报它们的秩、纯参数覆盖、整域结果或排空。

## 1. 原图、符号与两个已付原身份

范围始终是当前特征 1009 的 W/b0 原图，另加

$$
f=0,\qquad T+u\sigma=0,\qquad
\zeta=u\sigma=-T,\qquad v=1/u,\qquad \mu=2\lambda-3.
\tag{1}
$$

u、σ 为旧单位，故 ζ 和 v 为单位；由原 b0 的 T=κμ、旧 κ 单位，μ 在本附加图也是单位。这个支付不移到整个 W。

简记

$$
A=2\lambda^2-2\lambda+1,\qquad
B=4\lambda^3-6\lambda^2+3\lambda-1,\qquad
w=\lambda-1+\zeta.
$$

前篇由完整 N4 极化和真实原 N0 运输给

$$
\begin{aligned}
F(\lambda,\zeta)={}&
4(\lambda-1)\zeta^3+4(3-2\lambda)\zeta^2\\
&+(-12\lambda^3+8\lambda^2+4\lambda-6)\zeta\\
&-8\lambda^4+12\lambda^3-8\lambda^2+4\lambda-1,
\end{aligned}
$$

$$
\begin{aligned}
F={}&\sigma NV-2\sigma^3N_{\rm aff}\\
&+\sigma^2[2(1-u)\sigma-1+2w]E_0
 +(6\lambda\zeta+1)E_2+2\lambda E_{3,c}.
\end{aligned}
\tag{2}
$$

这里

$$
N_{\rm aff}=(1-u)T_0+Jf-QV+bcQt-\lambda P_{02}
$$

是原 N0 仿射式，已由真实 f0 坐标恢复保留。前篇完整证明

$$
N_4(g_0)-2\lambda P_{02}
=2N_{\rm aff}-2(1-u)E_0,
$$

并非仅把左端定义为新符号后宣布它为零。

原 b0 的普通残差记为

$$
L_b=A_*T-uQ\ell\mu.
$$

同一二、三矩又给

$$
uG=\zeta^2L_b+u^2(9\zeta-\mu u)E_2+4u^3E_{3,c},
\tag{3}
$$

$$
G=u^2(\mu A-4B)
-u(9A\zeta+2\zeta^3+2\mu\zeta^2)+4\zeta^3.
\tag{4}
$$

本篇不反演未知的 μA−4B。

## 2. 倒 u 的真首一二次与八元自由环境

令

$$
q_\lambda=-F/8,
$$

$$
\boxed{
q_v=v^2-
\frac{9A+2\zeta^2+2\mu\zeta}{4\zeta^2}v
+\frac{\mu A-4B}{4\zeta^3}.
}
\tag{5}
$$

因为 v=1/u，

$$
4\zeta^3u^2q_v=G.
\tag{6}
$$

首项 4ζ³ 来自 G 的常数项，已经由旧 ζ 单位支付；未知 u² 头只是 qv 的常数项。包括 μA−4B=0 的整个零面都在 (5) 中，没有另开一个被丢掉的支。

取

$$
R_0=\mathbb F_{1009}[\zeta,\zeta^{-1}],\qquad
\mathcal E=R_0[\lambda,v]/(q_\lambda,q_v).
\tag{7}
$$

先以首一 λ⁴ 商得到自由四元环，再在该环上以首一 v² 商。因此 E 真正是自由八元 R0 模，基可固定为

$$
1,\lambda,\lambda^2,\lambda^3,\quad
v,\lambda v,\lambda^2v,\lambda^3v.
\tag{8}
$$

这不是把一个非结合的八坐标容器当作商。两层都是普通首一商；全部 overlap 已由普通多项式乘法包含。v=0、v=1 等在裸 E 中暂不删除，随后只能按旧原单位支持处理。这里的自由八元性不等于整个已局部化原图自由或已经有限。

## 3. 二、三矩的双向恢复与所有新分母

定义

$$
\Omega=2A\zeta v+B,\qquad
\Lambda=2\zeta^2v-A.
$$

完整权恢复为

$$
\boxed{
u=\frac1v,\qquad
Q=\frac{\Omega}{\zeta^3v^2},\qquad
\ell=\frac{\zeta\Lambda}{\Omega},\qquad
e=\frac{1-v}{v},\qquad
k=\frac{\Omega}{\zeta^3v(1-v)}.
}
\tag{9}
$$

所有新写出的分母都有明确原来源：

$$
v=1/u,\qquad
1-v=e/u,\qquad
\Omega=Q\zeta^3v^2.
\tag{10}
$$

故 v、1−v、Ω 均在当前原图由旧 u、e、Q、ζ 单位支付。没有把 Ω 的范数或新的 ζ 多项式直接设成单位。

令 V2=2u−ellQ、V3=2V2−Qu、σ=ζv，则 (9) 逐项给普通恒等式

$$
V_2=\frac{A}{\zeta^2v^2},\qquad
V_3=-\frac{B}{\zeta^3v^3},
$$

$$
E_2=V_2\sigma^2-A=0,\qquad
E_{3,c}=-V_3\sigma^3-B=0.
\tag{11}
$$

反方向，在原图中 E2=E3c=0 与 u、σ 的旧单位性严格给 (9)。所以没有挑一个矩方程的根，也没有丢掉某个矩方案的重数。

定义

$$
\Theta=A-2\zeta^2,\qquad
\Pi=2\zeta^3-3A\zeta-B.
$$

(9) 同时给

$$
T_0=\frac{\Theta}{\zeta^2v^2},\qquad
P_{02}=\frac{\Pi}{\zeta^3v^3}.
\tag{12}
$$

因此 Θ、Π 只是在此原恢复图上分别由旧 T0、P02 单位支付。它们在裸 E 中的零分量不能提前删除；实际输入必须先清分母或作旧单位正目标。

其余原权量仍按完整定义：

$$
\delta=1-Q,\quad m=u-\ell,\quad
M=\delta\ell^2-m^2,\quad bc=M/(4\delta),\quad V_b=uk+2,
$$

$$
J=2u(1-u)+\ell Q,\quad
A_*=4uQ-J,\quad
\Phi=T_0+4u-4+Q,\quad \theta=u-\ell Q.
\tag{13}
$$

所有此前已付权单位依然只按这些原有理量的实际分子、分母运输，不把一个未知纯参数 norm 升为单位。

## 4. 完整 W 权关系保留为一个新原行

(9) 解决的是两个原中心矩；不能因此假设所有 W 权关系都已成立。完整剩余权关系取

$$
\boxed{
\mathscr W=
\ell Q(uQ+2e)
-u[(Q+2e)^2-2Qe^2].
}
\tag{14}
$$

这是原 W 显式权定义

$$
\frac{\ell}{u}
=\frac{(k+2)^2-2ek}{k(uk+2)},\qquad k=Q/e
$$

的普通清分母式。uQ+2e=eVbar 为旧单位，故二者在当前原图完全等价。

因此 (14) 必须作为真实原行留在新模型中。它未通过 qλ、qv 被预先设为零，也不从已成 C14/C17/C20 或其他旧权投影再生。

## 5. f0 的真实 t、N0/P1 与 Gram 恢复

设

$$
T=-\zeta,\qquad \sigma=\zeta v,\qquad
S=\frac{(1-u)T_0-\lambda P_{02}}Q.
$$

完整原恢复采用

$$
\boxed{
t=-\frac{T_0S+(\ell+T)P_{02}}{bc\Phi},
\qquad V=S+bct,\qquad W_1=T_0/2.
}
\tag{15}
$$

这直接解原 f0 的 N0 与 P1 线性式：

$$
QS=(1-u)T_0-\lambda P_{02},\qquad
T_0S+(\ell+T)P_{02}+bc\Phi t=0.
\tag{16}
$$

没有用未知新头，也没有 µ 逆。与此前 b0 恢复的

$$
t_{\rm old}=-\frac{(T_0-2\kappa Q)S+
 P_{02}\ell+\kappa[2(1-u)T_0-3P_{02}]}{bc\Phi}
$$

之间有明确普通误差

$$
t-t_{\rm old}
=-\frac{P_{02}}{A_*bc\Phi}\,L_b.
\tag{17}
$$

所以即使尚未施加 qv，两个恢复的差也有完整原 b0 乘子；在原 b0 商上完全一致。不能在裸新参数场中隐去这项后假称 b0 已成立。

再令

$$
x=\frac{\theta V-mW_1}{M},\qquad
y=\frac{\ell W_1-uV}{M},\qquad
A_1=-2S.
$$

在 ρ²=δ 的完整二次代数中重建

$$
b=(\ell+m/\rho)/2,\quad c=(\ell-m/\rho)/2,\quad
p=1+\rho,\quad q=1-\rho,\quad X=x+\rho y,\quad Y=x-\rho y,
$$

$$
r_B=X-(1-\ell)p-ct,\qquad
r_C=Y-(1-\ell)q-bt.
$$

原四行是

$$
(0,0,p,q),\quad(0,A_1,r_B,r_C),\quad(p,r_B,0,t),\quad(q,r_C,t,0).
\tag{18}
$$

由这些行的真实 dual 乘法可直接恢复三条原均值 E1、EB偶、EB奇，保留两个 singleton 的全部共轭信息。E0=0、F2=0 和 Naff=0 由以上普通恢复准确成立；它们不是通过模 qλ/qv 的抽样验证。

## 6. qλ、qv 的普通原来源不能丢

在 (9)、(15)、(18) 的完整恢复中，(11) 使 E2=E3c=0，E0=Naff=0。故 (2)、(3)、(6) 专门化为普通有理身份

$$
\boxed{
q_\lambda=-\frac{\sigma}{8}\,NV,\qquad
q_v=\frac{1}{4\zeta u^3}\,L_b.
}
\tag{19}
$$

这里 NV 是由 (18) 逐迹定义的整个 N4 值，不是最高项、某个分量或不完整范数。等式右侧的所有除数均为当前原图旧单位。

因此新三角环境既保留 b0/NV 整个原零面，也有明确的普通原乘子。任何未来矩阵计算中，两个首一短除的商都必须运输回 (19)。例如普通恒等式

$$
T=\sum_i a_i P_i+Q_\lambda q_\lambda+Q_vq_v
$$

必须最终返回

$$
T=\sum_i a_i d_iF_i
-\frac{\sigma Q_\lambda}{8}NV+\frac{Q_v}{4\zeta u^3}L_b,
\tag{20}
$$

其中 Pi=diFi 为实际清分母的原行。不能只报在八维余类中的目标或矩阵秩。

## 7. 四个新原行与完整 8×32 的来源范围

在 E 中取固定四行

$$
(\mathscr W,\ E_1,\ E_{B,e},\ E_{B,o}).
\tag{21}
$$

每行先完整清除其真实原分母，再乘 (8) 的全部八个基元；全部三十二列才是此新四行理想在自由八元环境中的完整模像。这是新原来源：W 权关系、真三均值以及 (19) 的完整 NV、b0。它不重用或恢复任何旧冻结投影。

在反向恢复与旧单位支持下，以上模型精确呈示以下必要子系统：

- 原中心二、三矩与第一因子 T+uσ=0；
- 原 f0 的 E0、N0、P1 恢复；
- 原 b0、完整 NV；
- 完整 W 权关系和真三均值。

它没有把尚未加入的 N1、NS、PS 或所有个别 N/P 宣称为四行的推论。若这个必要子系统将来返回原单位，则足以排原图；若未返回，全部未付支必须保留。

实际原支持依赖 λ、v，故不能为了在 Fp(ζ) 或整 Kφ 中求解而先把它的范数倒掉。可保整个自由八元环境，并用正幂旧单位目标回返；在每个固定 ζ 整域内，8 次幂是可事前固定的候选，但是否返回必须由唯一新原输入实际决定。全部新纯 ζ 极点需进入完整整域，最终普通原式与 φ 乘子均保留。本篇不执行这个目标，也不预报其结果。

## 8. 未支付的 Bv 补图因子

本图上仍有普通身份
$$
B_v=-\ell(\mu+2\zeta v).
$$
此前所引 e207 的整个 Bv0 原排除已撤回，见[第一均值更正](R150-appendix-e207-dual-E1-correction-withdrawn-Bv-cover-and-retained-fourteen-conditional-fibers.md)。
所以 μ+2ζv 不得作为旧单位或正支持。后继新输入必须去掉这一项。

首一 λ⁴/v²、双向矩恢复、t 的完整误差及 qλ/qv 普通原标签均不使用这个未付因子，仍有效。
四个新原行中 E1 必须明确为
$$
2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2F_2d_1.
$$
本文没有执行任何新矩阵、投影或单位目标，也未宣称整图排空。
