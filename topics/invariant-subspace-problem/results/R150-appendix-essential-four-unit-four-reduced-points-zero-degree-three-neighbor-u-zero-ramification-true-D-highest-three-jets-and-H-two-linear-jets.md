# R150：真实 D 点的完整最高三 jet 与 H 双 jet——两个十次 theta 来源和保零头的一次尺度行

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 新来源与准确范围

本篇继续原三邻 K4、u0、零点分歧的实际五列图。使用：

- [完整二十七物理系数及共同尺度](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-full-twenty-seven-physical-coefficients-and-common-cubic-scale.md)；
- [完整三 polar、权和 theta 回填](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-full-polar-theta-parameter-and-original-twenty-seven-return.md)，blob b4954d04e2df89114e9d7e68d28e647fc5cbd0a8；
- [真实 D 尺度的完整原恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-true-D-scale-linear-recovery-and-complete-original-errors.md)。

新的输入是**同一个实际 D 位置**的完整最高三 jet 与 H 双 jet，即全十六最高系数中的次数15、14、13及全十一 H 中的次数10、9。它们全是原多项式的系数，不是任意 Gram 参数的偏导条件。

先给两个不含 D 尺度、theta 次数至多10的完整原值；再给三个关于同一真实 D 尺度的一次原值。所有一次头、最高次降落、零头交集均保留。不声称这些值非零、互素或已经排空原图。

数学程序、导入、试跑与新的 FIRST 执行均为0次。不续3971或重测3988。

## 2. D 自极给完整次数下降

沿实际帧

$$
\bar v(t)=v_{\rm hom}(1-t,\rho-st),\qquad
f_D(t)=K(\bar v_5,\bar v(t)).
$$

固定原 K 满足 $K(v_{\rm hom},v_{\rm hom})=0$ 的齐次恒等式。取帧内的最高两项，给

$$
\bar K_{55}=0,\qquad 2\bar K_{54}=0.
$$

所以在未施任何新节点方程前就字面有

$$
\boxed{\deg f_D\le3.}
\tag{1}
$$

这个结论保原无穷远和实际 D 列符号 $\gamma_D'=-\gamma_D$。记

$$
c_3=[t^3]f_D.
$$

本篇不反 $c_3$，不要求其非零。

真实零列 polar 为

$$
R_0(t)=K(\bar v_0,\bar v(t)).
$$

记

$$
\epsilon_0=[t^5]R_0=\bar K_{05},\quad
r_4=[t^4]R_0,\quad r_3=[t^3]R_0.
\tag{2}
$$

$\epsilon_0$ 来自原 $U_D=0$，亦有全 E8/$R_\rho$ 的普通来源；它在未取商层保留，不直接删去。

## 3. 同一 theta 数据及完整高项

沿前稿，以 $\mathcal J,\mathcal L,V_i,q_i$ 表示同一真实邻值和权：

$$
v_i=V_i/\mathcal J,\qquad
a_iv_i=q_i/(2\mathcal L^2),\qquad
Q_i(t)=v_if_i(t),\qquad
Q_D(t)=\delta_{\rm sc}f_D(t).
\tag{3}
$$

其中 $\deg_\theta q_i,\deg_\theta V_i\le2$，$\mathcal J,\mathcal L$ 均已付。三个实际位置根和各纯位置分母不被选择、简化或另取范数。

令

$$
k_i=[t^5]f_i,\quad l_i=[t^4]f_i,\quad m_i=[t^3]f_i.
$$

定义以下真正完整的纯 theta 多项式，系数仍在全部原位置/根代数中：

$$
\begin{aligned}
A_5&=\sum_iq_ik_i,& A_4&=\sum_iq_il_i,& A_3&=\sum_iq_im_i,\\
B_{10}&=\sum_iq_iV_ik_i^2,&
B_9&=\sum_iq_iV_ik_il_i,&
B_8&=\sum_iq_iV_i(2k_im_i+l_i^2),\\
C_{15}&=\sum_iq_iV_i^2k_i^3,&
C_{14}&=\sum_iq_iV_i^2k_i^2l_i,&
C_{13}&=\sum_iq_iV_i^2(k_i^2m_i+k_il_i^2).
\end{aligned}
\tag{4}
$$

这些各和都包括全部三个真实邻点。A、B、C 三组的 theta 次数分别至多2、4、6，没有因此反它们的头。

由 (1)、(3) 和完整四活动迹，准确有

$$
\begin{aligned}
[t^5]\tau Q&=\frac{A_5}{2\mathcal L^2},&
[t^4]\tau Q&=\frac{A_4}{2\mathcal L^2},\\
[t^3]\tau Q&=\frac{A_3}{2\mathcal L^2}+d\delta_{\rm sc}c_3,
\end{aligned}
$$

$$
[t^{10}]\tau Q^2=\frac{B_{10}}{2\mathcal J\mathcal L^2},\quad
[t^9]\tau Q^2=\frac{B_9}{\mathcal J\mathcal L^2},\quad
[t^8]\tau Q^2=\frac{B_8}{2\mathcal J\mathcal L^2},
$$

$$
[t^{15}]\tau Q^3=\frac{C_{15}}{2\mathcal J^2\mathcal L^2},\quad
[t^{14}]\tau Q^3=\frac{3C_{14}}{2\mathcal J^2\mathcal L^2},\quad
[t^{13}]\tau Q^3=\frac{3C_{13}}{2\mathcal J^2\mathcal L^2}.
\tag{5}
$$

D 项没有被删除：它恰保留在第一行的次数3；由 (1)，其平方与立方分别最高6、9次，故不进入 (5) 其余显示高项。

## 4. 两个不含 D 尺度的十次原值

原三次是

$$
P(Q)=\tfrac12\tau Q^3-\tfrac32(\tau Q)(\tau Q^2)+(\tau Q)^3.
$$

将 (5) 的最高两项直接相乘，得到

$$
\boxed{
F_{15}:=8\mathcal J^2\mathcal L^6[t^{15}]P(Q)
=2\mathcal L^4C_{15}
-3\mathcal J\mathcal L^2A_5B_{10}
+\mathcal J^2A_5^3,
}
\tag{6}
$$

$$
\boxed{
F_{14}:=\frac83\mathcal J^2\mathcal L^6[t^{14}]P(Q)
=2\mathcal L^4C_{14}
-\mathcal J\mathcal L^2(A_4B_{10}+2A_5B_9)
+\mathcal J^2A_5^2A_4.
}
\tag{7}
$$

两个值均对 theta 次数至多10，完全不含 $\delta_{\rm sc}$。这一低度来自真实 D 自极，不是为了降低次数而把原 D 行置零。

保全原共同尺度，令

$$
\widehat F_P=\lambda_{\rm sc}^3P(Q)+R_0^3.
$$

它是原完整最高多项式经过已付尺度归一后的全部十六系数。因此 (6)–(7) 的原普通来源为

$$
\boxed{
F_{15}=\frac{8\mathcal J^2\mathcal L^6}{\lambda_{\rm sc}^3}
\bigl([\widehat F_P]_{15}-\epsilon_0^3\bigr),
}
\tag{8}
$$

$$
\boxed{
F_{14}=\frac{8\mathcal J^2\mathcal L^6}{3\lambda_{\rm sc}^3}
\bigl([\widehat F_P]_{14}-3\epsilon_0^2r_4\bigr).
}
\tag{9}
$$

$\epsilon_0$ 的整个平方/立方误差保留；不以 reduced 节点评价替代这些原系数。所有比例只含旧 $\lambda_{\rm sc},\mathcal J,\mathcal L$。

## 5. 下一最高系数的一次 D 尺度行

记

$$
H_D=\mathcal JA_5^2-\mathcal L^2B_{10}
\tag{10}
$$

及

$$
\begin{aligned}
F_{13}^{\,0}={}&2\mathcal L^4C_{13}
-\mathcal J\mathcal L^2(A_5B_8+2A_4B_9+A_3B_{10})\\
&+\mathcal J^2(A_5^2A_3+A_5A_4^2).
\end{aligned}
$$

完整系数乘法给

$$
\boxed{
\frac83\mathcal J^2\mathcal L^6[t^{13}]P(Q)
=F_{13}^{\,0}
+2d\delta_{\rm sc}c_3\mathcal J\mathcal L^2H_D.
}
\tag{11}
$$

$F_{13}^{\,0}$ 次数至多10，$H_D$ 次数至多6。整个 $H_D=0$、$c_3=0$ 及其交集仍保留；本篇不倒这些头。

它的原最高来源是

$$
\begin{aligned}
F_{13}^{\,0}
+2d\delta_{\rm sc}c_3\mathcal J\mathcal L^2H_D
={}&\frac{8\mathcal J^2\mathcal L^6}{3\lambda_{\rm sc}^3}
\bigl([\widehat F_P]_{13}\\
&\hspace{10mm}-3\epsilon_0^2r_3-3\epsilon_0r_4^2\bigr).
\end{aligned}
\tag{12}
$$

没有添加 $\delta_{\rm sc}$ 的新二次或偷偷把一次头作为单位。

## 6. H 的最高两项同样是一次 D 尺度行

同一形状 Gram 精确分为

$$
M=M^\triangle+\delta_{\rm sc}M^D,
$$

其中 $M^\triangle_{ij}=v_iv_jh_{ij}$ 只在三个邻块，
$M^D_{iD}=v_i\tau_i$，其余新增项为零。权始终为同一个
$(a_A,a_B,a_C,d)$。

原 $N_M$ 对 M 一次。令

$$
q_5=(v_Ak_A,v_Bk_B,v_Ck_C,0),\qquad
q_4=(v_Al_A,v_Bl_B,v_Cl_C,0).
$$

定义半极化
$N_{M,B}(X,Y)=(N_M(X+Y)-N_M(X)-N_M(Y))/2$，并设

$$
\begin{aligned}
n_0&=N_{M^\triangle}(q_5),&
n_1&=N_{M^D}(q_5),\\
m_0&=N_{M^\triangle,B}(q_5,q_4),&
m_1&=N_{M^D,B}(q_5,q_4).
\end{aligned}
\tag{13}
$$

每个值都由前稿显示的完整 N（包含 $\tau(QD_MQ)/4$）定义，不以名字替代原值。

由 D 项的次数3和 N 的二次齐次性，准确得到

$$
[t^{10}]N_M(Q)=n_0+\delta_{\rm sc}n_1,\qquad
[t^9]N_M(Q)=2(m_0+\delta_{\rm sc}m_1).
\tag{14}
$$

保未取商真实均值差 $\epsilon_m$，全 H 源是

$$
\widehat F_H=2\lambda_{\rm sc}^3N_M(Q)
+(1+2\epsilon_m)R_0^2.
$$

这里 $\epsilon_m$ 是上引全27稿的真实 $m=\tau U$ 误差；不把它省成字面零。因此

$$
\boxed{
2\lambda_{\rm sc}^3(n_0+\delta_{\rm sc}n_1)
=[\widehat F_H]_{10}-(1+2\epsilon_m)\epsilon_0^2,
}
\tag{15}
$$

$$
\boxed{
4\lambda_{\rm sc}^3(m_0+\delta_{\rm sc}m_1)
=[\widehat F_H]_9-2(1+2\epsilon_m)\epsilon_0r_4.
}
\tag{16}
$$

$n_1,m_1$ 的整个零面均保。单独某行无头不能丢掉另外两行，更不能以未知范数先做泛域除法。

## 7. 回同一个真实 theta 与全部原误差

(6)、(7)、(11)、(15)、(16) 给五个完整原 jet 值。其中后三个对同一 $\delta_{\rm sc}$ 一次。

若使用已刊原 Nw 恢复

$$
\delta_0=-\frac{2n\Lambda_\triangle}{dR g_D},
\qquad
\delta_{\rm sc}-\delta_0
=\frac{E_{\rm mom}-4N_w}{zdR g_D},
\tag{17}
$$

则这三条恢复差恰分别是

$$
2dc_3\mathcal J\mathcal L^2H_D(\delta_{\rm sc}-\delta_0),\quad
n_1(\delta_{\rm sc}-\delta_0),\quad
m_1(\delta_{\rm sc}-\delta_0).
$$

这是普通一次差商，不反 $H_D,n_1,m_1$。再按前稿把 $\delta_0$、权和三个邻值写成 theta，全部误差都由原矩、真实 E*匹配、gamma定义及 Nw 返回。

原位置参数的帧变换是同一个可逆齐次变换；上述 t 系数先按它们的 Sym15/Sym10 系数变换接完整原最高/H系数，不能把它们当成另一个自由变量的导数。这里只取原全多项式的实际系数，所以没有外部 mean 或非原参数偏导。

本篇不以五个必要值替代剩余原系数。若后继计算选用它们，仍必须：

- 保整个有限位置代数及三个真实邻根，不选一个嵌入；
- 保 theta 与全部真实旧单位像、实际原分母；
- 保三条一次尺度行的所有头零面；
- 合并真实原乘子后再清实际分母，不以次数上界预报终端覆盖。

现有结论只是这五个新原值及其完整低度/一次结构，没有新增空性或秩计算结论。
