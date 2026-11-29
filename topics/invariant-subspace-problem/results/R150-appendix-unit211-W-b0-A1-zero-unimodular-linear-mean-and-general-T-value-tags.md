# R150：A1 全图两均值的幺模线性补式与一般 T 的原值接口

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

**状态：完整纸面证明。** 在当前 W/b0 的整个 $A_1=0$ 剩余图上，已成首一均值二次可补成一个真正幺模变换。两条原均值精确等价于一个首一二次与一个至多一次的原式。保留原 b0 线性方程后，可在同一个二元环境中加入完整 q2/R6；一般 T 的 q2 关系包含明确的 b0 余项，不能直接套用先设 b0=0 后的短式。

## 1. 全图单位和已成首一原式

沿[全图首一 eta 二次](R150-appendix-unit211-W-b0-A1-zero-global-monic-eta-quadratic-and-six-original-environment.md)，使用已付系数环 $\mathcal A$，其中 $r_0,\mathcal D_m$ 都已通过完整零面证明成为单位。保持
$$
\eta=f-u,\quad
Z=um-a\theta,\quad H=a\delta u-m\theta,
$$
$$
A_h=Z^2+H^2/\delta,\quad B_h=2ZH,\quad
W_h=(QM\mathcal D_m)^2,
$$
$$
K=-\frac{r_0^2}{2\delta^2Q^2\mathcal D_m^3},\qquad
A_h^2-B_h^2/\delta=W_h\in\mathcal A^\times.
$$
已成完整原组合是
$$
q_\eta=K(A_hE_{B,e}-B_hE_{B,o})
=\eta^2+q_1\eta+q_0.                                      \tag{1}
$$
所有原式均已在同一点的
$$
\xi=\frac{u(a_c+\mathcal D_m\eta)}{4bc\,r_0},\qquad
v=\frac{Z\eta-\theta a_c}{bc\,r_0},\quad t=v+2
$$
上定义。单个 $A_h,B_h,Z,H$ 都没有被反演。

## 2. 完整线性补式和两个反向原标签

定义
$$
\boxed{r_m=B_hE_{B,e}-\delta A_hE_{B,o}.}                    \tag{2}
$$
前篇的两个真实二次头分别为
$$
p_e=-\frac{\mathcal D_m A_h}{8b^2c^2r_0^2},\qquad
p_o=-\frac{\mathcal D_m B_h}{8b^2c^2r_0^2\delta}.
$$
所以 $B_hp_e-\delta A_hp_o=0$，即
$$
\deg_\eta r_m\le1.                                        \tag{3}
$$
它可以降为常数甚至零，整个此类权面都保留。

同时
$$
\binom{q_\eta}{r_m}=
\begin{pmatrix}KA_h&-KB_h\\B_h&-\delta A_h\end{pmatrix}
\binom{E_{B,e}}{E_{B,o}}.
$$
行列式为
$$
\boxed{
U_m=-K\delta W_h=\frac{r_0^2M^2}{2\delta\mathcal D_m}
=\frac{8\delta b^2c^2r_0^2}{\mathcal D_m}
\in\mathcal A^\times.
}                                                        \tag{4}
$$
这给两个完整反向标签
$$
E_{B,e}=\frac{-\delta A_hq_\eta+KB_hr_m}{U_m},\qquad
E_{B,o}=\frac{-B_hq_\eta+KA_hr_m}{U_m}.                     \tag{5}
$$
因此
$$
\boxed{(E_{B,e},E_{B,o})=(q_\eta,r_m)}
\quad\text{于 }\mathcal A[\eta].                           \tag{6}
$$
(6) 是原理想的精确等式，包含非约化结构。没有从两个标量 norm 的零集推理。

## 3. 两条真实仿射式的同参数必要标量

原 N0/Pjet 定义
$$
\lambda=\frac{(J-Q)f+(1-u)T_0}{P_{02}},\qquad
T=-\ell-\frac{bc\Phi t}{P_{02}},
$$
而原 b0 仍保留为
$$
L_b=T-\kappa(2\lambda-3),\qquad b_0=2mA_*L_b,\qquad
\deg_\eta L_b\le1.                                       \tag{7}
$$
写 $r_m=s_0+s_1\eta$、$L_b=l_0+l_1\eta$。不除任意首项即可得到普通原标量
$$
C_{m,b}=l_1r_m-s_1L_b=s_0l_1-s_1l_0,                     \tag{8}
$$
以及在首一二次 (1) 中的两个 norm
$$
N_m=s_0^2-q_1s_0s_1+q_0s_1^2,\qquad
N_b=l_0^2-q_1l_0l_1+q_0l_1^2.                            \tag{9}
$$
例如
$$
N_b=(l_0-q_1l_1-l_1\eta)L_b+l_1^2q_\eta.
$$
故 (8)、(9) 都是同一个原点、同一个参数的完整原组合。若 $s_1,l_1$ 同时为零，或两条仿射式整体为零，它们照原公式存在；本篇没有删除这些面。

本篇没有执行 (8)、(9) 的消元、因式分解或投影，亦不预报其是否非零或互素。它们是下一固定输入可用的真正原来源。

## 4. 一般 T 的 q2 及不可遗漏的 Lb 余项

记
$$
A_\lambda=2\lambda^2-2\lambda+1,\quad
B_\lambda=4\lambda^3-6\lambda^2+3\lambda-1,
$$
$$
D=\ell A_\lambda-T^2,\quad
K_3=\ell^2B_\lambda-3\ell A_\lambda T+2T^3,\quad
C_*=A_*m^2+J\delta\ell^2.
$$
这里 $D$ 是原物理量，与 $\mathcal D_m$ 不同。完整原定义为
$$
a_\Delta=M\ell^2Q(3-4\lambda)+MA_*T^2
+2MuQ(3-2\lambda)\ell T+DC_*,
$$
$$
q_2=2a_\Delta/\ell,\qquad
R_6=MK_3^2-4m^2D^3.                                      \tag{10}
$$
由 $MA_*+C_*=4uQ\delta\ell^2$ 逐项整理，
$$
\boxed{
q_2=
2C_*A_\lambda+2M\ell Q(3-4\lambda)
-8uQ\delta\ell T^2+\frac{4MA_*}{\ell}\,T L_b.
}                                                        \tag{11}
$$
这个全式在一般同参数 T 上成立。只有另外施加 $L_b=0$ 时，最后一项才为零；在构造原五式理想及其标签期间必须保留它。

原值来源沿[完整 lambda,T 原值表示](R150-appendix-unit211-W-pure-lambda-T-six-four-five-entire-value-equivalence.md)。记
$$
q_v=M\sigma^2-D=\ell E_2,\quad
H_v=K_3-2mD\sigma
=\ell(2m\sigma+3\ell+3T)E_2-\ell^2E_3.
$$
原 Delta 身份给
$$
\Phi(a_\Delta+Mb_0\sigma)
=M\ell^2E_\Delta-C_*\Phi q_v.
$$
所以在保留 $L_b$ 的完整原理想中
$$
\boxed{
q_2=\frac{2M\ell}{\Phi}E_\Delta-2C_*E_2
-\frac{4MmA_*}{\ell}\sigma L_b ,
}                                                        \tag{12}
$$
$$
\boxed{R_6=MH_v(K_3+2mD\sigma)+4m^2D^2q_v.}               \tag{13}
$$
所有分母只是旧纯权单位，$D,\sigma$ 均只正乘。故对
$$
F=(E_{B,e},E_{B,o},L_b,q_2,R_6)
$$
完整返回的单位证书，可以用 (7)、(12)、(13) 复合回真正原方程。不能在先构造原标签前省掉 (11) 的最后一项。

## 5. 下一真实二元呈示的准确范围

由 (6)，五原必要商精确为
$$
\mathcal A[\eta]/(F)
=\mathcal A[\eta]/(q_\eta,r_m,L_b,q_2,R_6).
$$
在真实自由二元环境 $\mathcal A[\eta]/(q_\eta)$ 中，用四种子
$$
r_m,\ L_b,\ q_2,\ R_6
$$
及各自的 $\eta$ 倍，得到精确八列原呈示。首一除法的商乘 (1)，种子的原标签由 (2)、(7)、(10) 给出，所以所有列能回到全部五原式。

这仍只是原物理系统的必要子系统。全权空间的空性、常数域覆盖和任何原单位，须由真正新输入的实际完整返回决定。本篇完成的是幺模等式 (6)、一般 T 余项 (11) 和完整原接口 (12)、(13)，没有运行或续跑任何旧目标。
