# R150：真实 D 边的三次极化消去——四个无 D 尺度的同 theta 原系数

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 新结论与原适用范围

本篇继续原三邻 K4、u0、零点分歧的实际五列图。沿用：

1. [完整二十七物理系数及共同尺度](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-full-twenty-seven-physical-coefficients-and-common-cubic-scale.md)；
2. [完整三 polar、权和 theta 回填](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-full-polar-theta-parameter-and-original-twenty-seven-return.md)，blob b4954d04e2df89114e9d7e68d28e647fc5cbd0a8；
3. [真实 D 点的最高三个 P jet 与两个 H jet](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-true-D-highest-three-jets-and-H-two-linear-jets.md)，blob df10df743b08b711d622238cf963dc732bc32386。

新的关键不是再解一个 D 尺度头。真实 D 交叉块恰由最高行本身构造，故其 N 项是同一原 P 的三线性极化。原 P15、P14 正好普通消去 H10、H9 中的 D 尺度。

最终得到同一 theta 的四个完整多项式
$$
\Phi_{15},\quad\Phi_{14},\quad\Psi_{10},\quad\Psi_9
$$
，其 theta 次数至多
$$
\boxed{10,\quad10,\quad12,\quad12.}
\tag{1}
$$
它们全部不含 $\delta_{\rm sc}$，并且在保留原非邻零值误差的层次上，准确替换所选四个原系数的理想，保全部幂零。

这不是以四个值代替完整27系数。真实 D 尺度、全部其它原系数、六 mean、gamma定义和共同尺度继续保留。所有新多项式的头零面都保，不预称非零、互素或原图空。

本篇只有纸面恒等式；数学程序、导入、试跑、秩/gcd与 FIRST 均0次。不重做3988，不续3971的冻结尾。

## 2. 原 P 的对称三线性型

权为同一个 $(a_A,a_B,a_C,d)$，总迹 $\tau1=1$。对任意向量 X，原三次式是
$$
P(X)=\tfrac12\tau X^3-\tfrac32(\tau X)\tau X^2+(\tau X)^3.
$$

定义其完整对称三线性型
$$
\begin{aligned}
P_3(X,Y,Z)={}&\tfrac12\tau(XYZ)\\
&-\tfrac12\{\tau X\,\tau(YZ)+\tau Y\,\tau(XZ)
                        +\tau Z\,\tau(XY)\}\\
&+\tau X\,\tau Y\,\tau Z.
\end{aligned}
\tag{2}
$$
于是 $P_3(X,X,X)=P(X)$。这里下标3表示三线性型，与原多项式的次数3系数不同。

对真实对称 Gram M，写
$$
D_MX=M\operatorname{diag}(a_A,a_B,a_C,d)X,\quad
d_M=D_M1,\quad F_M=\tau d_M/2 .
$$
完整原二次式是
$$
N_M(X)=\tfrac12\tau[(d_M-F_M)X^2]
-(\tau X)\tau(d_MX)+F_M(\tau X)^2
+\tfrac14\tau(XD_MX).
\tag{3}
$$
所有四项均保留，尤其最后的真实矩阵项不能省掉。

## 3. D 交叉块的普遍未取商身份

令 $e_D=(0,0,0,1)$，取一个满足 $p_D=0$ 的向量 p，设
$$
M^D=p e_D^{\mathsf T}+e_Dp^{\mathsf T},\qquad \mu_p=\tau p.
$$
矩阵作用逐项给
$$
d_{M^D}=dp+\mu_pe_D,\qquad F_{M^D}=d\mu_p,
$$
$$
D_{M^D}X=dX_Dp+\tau(pX)e_D,\qquad
\tau(XD_{M^D}X)=2dX_D\tau(pX).
\tag{4}
$$

将(4)直接代完整(3)，得到整个多项式环中的身份
$$
\boxed{
N_{M^D}(X)=dP_3(p,X,X)
+\frac{dX_D}{2}
 \{\mu_pX_D-2\mu_p\tau X+\tau(pX)\}.
}
\tag{5}
$$
第二项就是完整 D 坐标误差；不是假定任意 X 都在三邻坐标平面。

因此，对 $X_D=Y_D=0$，半极化给
$$
\boxed{
N_{M^D}(X)=dP_3(p,X,X),\qquad
N_{M^D,B}(X,Y)=dP_3(p,X,Y).
}
\tag{6}
$$
其中 $N_{M,B}(X,Y)=(N_M(X+Y)-N_M(X)-N_M(Y))/2$。

## 4. 为什么本篇的 p 恰是同一最高行

沿真实帧，定义
$$
f_i(t)=K(\bar v(t_i),\bar v(t))/\kappa_i,\quad
\tau_i=K(\bar v(t_i),\bar v_5)/\kappa_i .
$$
因此
$$
k_i:=[t^5]f_i=\tau_i
$$
是字面系数身份，不来自某个参数点的巧合。

同一个原形状 Gram 为
$$
M=M^\triangle+\delta_{\rm sc}M^D,\qquad
M^\triangle_{ij}=v_iv_jh_{ij}\quad(i,j=A,B,C),
$$
$$
M^D_{iD}=v_i\tau_i,\qquad
M^\triangle_{iD}=M^\triangle_{DD}=M^D_{DD}=0.
\tag{7}
$$
原曲线的自极使 $f_D$ 的次数至多3，所以完整四活动 polar
$$
Q(t)=(v_Af_A(t),v_Bf_B(t),v_Cf_C(t),\delta_{\rm sc}f_D(t))
$$
的最高两行准确是
$$
p=q_5=(v_Ak_A,v_Bk_B,v_Ck_C,0),\qquad
q=q_4=(v_Al_A,v_Bl_B,v_Cl_C,0),
\tag{8}
$$
其中 $l_i=[t^4]f_i$。由 $k_i=\tau_i$，(7)的 $M^D$ 正是(4)的矩阵。

记
$$
p_{15}=[t^{15}]P(Q)=P(p),\qquad
p_{14}=[t^{14}]P(Q)=3P_3(p,p,q),
$$
$$
n_0=N_{M^\triangle}(p),\qquad
m_0=N_{M^\triangle,B}(p,q).
$$
原 N 对 M 一次，故(6)给
$$
\boxed{
[t^{10}]N_M(Q)=n_0+d\delta_{\rm sc}p_{15},
}
$$
$$
\boxed{
[t^9]N_M(Q)=2m_0+\frac{2d\delta_{\rm sc}}3p_{14}.
}
\tag{9}
$$
(9)保任意 $\delta_{\rm sc}$，不反任何新一次头，也不用原 Nw 去解尺度。

## 5. 回到真实 P/H 及全部低定义误差

保前稿准确尺度。令
$$
\widehat F_P=\lambda_{\rm sc}^3P(Q)+R_0^3,\qquad
\widehat F_H=2\lambda_{\rm sc}^3N_M(Q)
                         +(1+2\epsilon_m)R_0^2,
$$
$$
\epsilon_0=[t^5]R_0=\bar K_{05},\qquad
r_4=[t^4]R_0.
\tag{10}
$$
$\epsilon_0$ 是原非邻零值的真实旧尺度倍；$\epsilon_m$ 是前稿的真实均值定义误差。未取商时两者都保留。

由(9)、(10)，准确有
$$
\boxed{
\begin{aligned}
2\lambda_{\rm sc}^3n_0={}&
[\widehat F_H]_{10}
-2d\delta_{\rm sc}[\widehat F_P]_{15}\\
&-(1+2\epsilon_m)\epsilon_0^2
+2d\delta_{\rm sc}\epsilon_0^3,
\end{aligned}}
\tag{11}
$$
$$
\boxed{
\begin{aligned}
4\lambda_{\rm sc}^3m_0={}&
[\widehat F_H]_9
-\frac{4d\delta_{\rm sc}}3[\widehat F_P]_{14}\\
&-2(1+2\epsilon_m)\epsilon_0r_4
+4d\delta_{\rm sc}\epsilon_0^2r_4.
\end{aligned}}
\tag{12}
$$
这是对原完整最高系数和 H 系数的普通线性组合；没有把任意 Gram 参数的偏导新增为原条件。

所选两条原 P 系数本身是
$$
\lambda_{\rm sc}^3p_{15}=[\widehat F_P]_{15}-\epsilon_0^3,
$$
$$
\lambda_{\rm sc}^3p_{14}=[\widehat F_P]_{14}-3\epsilon_0^2r_4.
\tag{13}
$$
整个 $\epsilon_0^2,\epsilon_0^3$ 厚度均保留。

## 6. 两个完整同 theta 的 N 多项式

沿前稿保同一 $\mathcal J,\mathcal L,V_i,q_i$，且
$$
v_i=V_i/\mathcal J,\qquad
a_iv_i=q_i/(2\mathcal L^2).
\tag{14}
$$
$V_i,q_i$ 对 theta 次数至多2；$h_{ij},k_i,l_i$ 只依整个真实位置/根代数，不选一个嵌入。

为了显示 n0、m0 的真实分母和全部系数，定义
$$
T=\sum_{i<j}q_iq_jh_{ij},
$$
并对任意三元常数列 $u=(u_i),v=(v_i')$ 定义
$$
A(u)=\sum_iq_iu_i,\qquad
B(u,v)=\sum_iq_iV_iu_iv_i',
$$
$$
S_1(u,v)=
\sum_{i<j}q_iq_jh_{ij}
 (V_i^2u_iv_i'+V_j^2u_jv_j'),
$$
$$
S_2(u)=\sum_{i<j}q_iq_jh_{ij}(V_iu_i+V_ju_j),
$$
$$
S_3(u,v)=\sum_{i<j}q_iq_jh_{ij}V_iV_j
                       (u_iv_j'+u_jv_i').
\tag{15}
$$
$v_i'$ 在(15)仅表示第二个输入列的分量，不是原邻值的导数。后面只使用 $u=k,v=k$ 和 $u=k,v=l$。

定义显式对称双线性式
$$
\begin{aligned}
\mathcal K(u,v)={}&
2\mathcal L^4S_1(u,v)-\mathcal J\mathcal L^2T B(u,v)\\
&-\mathcal J\mathcal L^2\{A(u)S_2(v)+A(v)S_2(u)\}\\
&+\mathcal J^2T A(u)A(v)+\mathcal L^4S_3(u,v).
\end{aligned}
\tag{16}
$$

直接由原矩阵(7)、(14)得
$$
F_{M^\triangle}=T/(4\mathcal L^4),
$$
$$
\tau(X_uX_v)=\frac{B(u,v)}{2\mathcal J\mathcal L^2},\qquad
\tau X_u=\frac{A(u)}{2\mathcal L^2},
$$
$$
\tau(d_{M^\triangle}X_uX_v)
=\frac{S_1(u,v)}{4\mathcal J^2\mathcal L^4},\quad
\tau(d_{M^\triangle}X_u)
=\frac{S_2(u)}{4\mathcal J\mathcal L^4},
$$
$$
\tau(X_uD_{M^\triangle}X_v)
=\frac{S_3(u,v)}{4\mathcal J^2\mathcal L^4},
\tag{17}
$$
其中 $X_u=(v_Au_A,v_Bu_B,v_Cu_C,0)$。代入完整(3)的半极化，逐项得到
$$
\boxed{
16\mathcal J^2\mathcal L^8
N_{M^\triangle,B}(X_u,X_v)=\mathcal K(u,v).
}
\tag{18}
$$
这里 $h_{ii}=0$ 是真实曲线自极，所有三个无序边都保留。

因此令
$$
\boxed{
\Psi_{10}=\mathcal K(k,k),\qquad
\Psi_9=\mathcal K(k,l).
}
\tag{19}
$$
它们分别等于 $16\mathcal J^2\mathcal L^8n_0$ 与
$16\mathcal J^2\mathcal L^8m_0$。

(15)中 T 的次数至多4，A、B、S1、S2、S3 的次数分别至多2、4、8、6、8。又 $\deg\mathcal J\le2,\deg\mathcal L\le1$，所以(16)每项次数都至多12。该结论不要求任何最高系数非零。

## 7. 连同两个 P 多项式的完整四值与原标签

沿前稿定义
$$
A_5=A(k),\quad A_4=A(l),\quad
B_{10}=\sum_iq_iV_ik_i^2,\quad B_9=\sum_iq_iV_ik_il_i,
$$
$$
C_{15}=\sum_iq_iV_i^2k_i^3,\qquad
C_{14}=\sum_iq_iV_i^2k_i^2l_i.
$$
两个原值为
$$
\Phi_{15}
=2\mathcal L^4C_{15}
-3\mathcal J\mathcal L^2A_5B_{10}
+\mathcal J^2A_5^3
=8\mathcal J^2\mathcal L^6p_{15},
$$
$$
\Phi_{14}
=2\mathcal L^4C_{14}
-\mathcal J\mathcal L^2(A_4B_{10}+2A_5B_9)
+\mathcal J^2A_5^2A_4
=\frac83\mathcal J^2\mathcal L^6p_{14}.
\tag{20}
$$

(11)–(13)、(18)给四个完整普通原来源。特别新增两条为
$$
\begin{aligned}
\Psi_{10}=\frac{8\mathcal J^2\mathcal L^8}{\lambda_{\rm sc}^3}
\bigl\{&
[\widehat F_H]_{10}
-2d\delta_{\rm sc}[\widehat F_P]_{15}\\
&-(1+2\epsilon_m)\epsilon_0^2
+2d\delta_{\rm sc}\epsilon_0^3\bigr\},
\end{aligned}
\tag{21}
$$
$$
\begin{aligned}
\Psi_9=\frac{4\mathcal J^2\mathcal L^8}{\lambda_{\rm sc}^3}
\bigl\{&
[\widehat F_H]_9
-\frac{4d\delta_{\rm sc}}3[\widehat F_P]_{14}\\
&-2(1+2\epsilon_m)\epsilon_0r_4
+4d\delta_{\rm sc}\epsilon_0^2r_4\bigr\}.
\end{aligned}
\tag{22}
$$
只有旧 $\lambda_{\rm sc},\mathcal J,\mathcal L$ 出现在这些转换的分母中。$\delta_{\rm sc}$ 只作为普通乘子，没有除它或它的某个头。

## 8. 选中四个原系数的精确理想替换

在保留完整原恢复定义的环内，由(11)–(13)、(20)–(22)以及旧单位，准确有
$$
\boxed{
\begin{aligned}
\langle\epsilon_0,\,[\widehat F_P]_{15},[\widehat F_P]_{14},
[\widehat F_H]_{10},[\widehat F_H]_9\rangle\\
=\langle\epsilon_0,\,
\Phi_{15},\Phi_{14},\Psi_{10},\Psi_9\rangle .
\end{aligned}}
\tag{23}
$$
反向可按(13)恢复两个 P 系数，再按(11)、(12)恢复两个 H 系数。两向都是单位对角的普通三角行变换；$\epsilon_m$ 不需要先置零。这给整个参数底环及全部幂零上的理想等式。

(23)没有声称这四个多项式生成完整原理想。其余原 P/H 系数、全部 mean、节点值、同一个 gamma、真实 D 尺度及共同 $\lambda_{\rm sc}^3$ 继续施加。尤其所有尚未付的 theta 最高项和纯位置零头都保留，不从“四个一元值”直接推互素或有限长度。

## 9. 从恢复环回实际原系数的顺序

本篇(3)–(23)在同一个已刊双向恢复定义环中是字面恒等式。回实际五列前必须依次保：

1. 三原矩及邻值定义误差、全部 Fi 与 $\mathcal Jv_i-V_i$；
2. 真实 E* 的低系数误差、$\ell_i$ 的同一位置/尺度恢复；
3. gamma定义与 $\epsilon_m$，实际 $\gamma_D'$ 的符号；
4. 原帧的同一 Sym15/Sym10 变换，将显示的 t 系数返回原十六/十一系数。

第一、二项按已刊固定 A、B、C 顺序的有限多项式差商回返；分母只有所显示的旧单位。第三项在(10)–(22)已显式保留。第四项只用原帧差 $\rho-s$ 的幂，不把显示 t 系数误当原齐次系数。

本次所有新增行都含完整原 P 或完整原 N 的实际最高系数，使用全同点 D 边的真实矩阵性质。没有外部 mean、任意参数偏导、未知位置范数反演或旧失败目标的算法重放。
