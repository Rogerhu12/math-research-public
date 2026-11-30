# R150：真实 D 缩放下的完整二十七原系数——十一 H 的二次尺度精确替换

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 新结论及范围

本篇继续三邻 K4、u0、零点分歧的同一真实五列模型。依赖：

- [完整27物理系数与共同三次尺度](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-full-twenty-seven-physical-coefficients-and-common-cubic-scale.md)；
- [D 极式的完整因式与高阶头单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-true-D-polar-simple-residue-and-two-jet-head-units.md)，blob cbf57f540bd5c882fd24b6898f39790485894bd5；
- [D 三次极化消去的四个同 theta 原值](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-four-scale-free-theta-original-coefficients.md)，blob ebfddbdb441d2e12c5363a3c73184b809783af1e。

本篇将上一稿最高两项的消尺度推广到完整原 H。新的多项式
$$
\mathcal J_D(t)=f_D(t)\widehat F_H(t)-2\mu_p\widehat F_P(t)
$$
对真实 D 尺度 $\delta_{\rm sc}$ 的次数至多2；完整三次项字面抵消，包括真实均值定义误差。

保原两个位置核误差 U、V 后，原16个 P 系数和11个 H 系数，精确等价于原16个 P 系数和
$$
[t^2]\mathcal J_D,\ldots,[t^{12}]\mathcal J_D.
$$
这11个新值全为尺度二次式。恢复只用已付 W 的有限几何级数，不反 $f_D(t)$、余单根头、未知范数或新的二次头。

这仍是完整原理想的低次呈示，不是排空、有限长度或新数学运行。数学程序、导入、试跑与 FIRST 均0次；所有旧实际输入不重放。

## 2. 同一个实际矩阵和全部原迹

记四活动 trace 为 $\tau$，权 $(a_A,a_B,a_C,d)$ 满足
$$
\tau1=1,\qquad n=a_A+a_B+a_C=1-d,\qquad R=2n-1=1-2d.
$$
写
$$
\delta=\delta_{\rm sc},\quad f=f_D,\quad
X(t)=(v_Af_A(t),v_Bf_B(t),v_Cf_C(t),0),
$$
$$
Q(t)=X(t)+\delta f(t)e_D.
\tag{1}
$$
真实形状 Gram 是
$$
M=M^\triangle+\delta M^D,\qquad
M^D=p e_D^{\mathsf T}+e_Dp^{\mathsf T},
$$
$$
p=(v_Ak_A,v_Bk_B,v_Ck_C,0),\quad
k_i=[t^5]f_i=\tau_i,\quad \mu_p=\tau p.
\tag{2}
$$
因此 p 是同一实际最高行，不能由一个自由替代向量取代。

令
$$
d_\triangle=D_{M^\triangle}1,\qquad
F_\triangle=\tau d_\triangle/2,
$$
$$
\mu=\tau X,\quad E_X=\tau X^2,\quad
A_X=\tau(d_\triangle X),\quad
A_p=\tau(pX),\quad B_p=\tau(pX^2),
$$
$$
P_\triangle=P(X),\quad N_\triangle=N_{M^\triangle}(X),\quad
T_p=P_3(p,X,X).
\tag{3}
$$
全部都是同一个 t 的原多项式。$T_p$ 的完整三线性定义为
$$
T_p=\tfrac12B_p-\tfrac12\mu_pE_X-\mu A_p+\mu_p\mu^2.
\tag{4}
$$

## 3. P 的完整三次 D 尺度展开

因为 $X_D=0$，原 P 的三线性型直接给
$$
P_3(X,X,e_D)=d(\mu^2-E_X/2),
$$
$$
P_3(X,e_D,e_D)=-dR\mu/2,\qquad
P(e_D)=dnR/2.
$$
于是整个多项式环中准确有
$$
\boxed{
\begin{aligned}
P(Q)={}&P_\triangle
+\frac{3d\delta f}{2}(2\mu^2-E_X)
-\frac{3dR\delta^2f^2}{2}\mu
+\frac{dnR\delta^3f^3}{2}.
\end{aligned}}
\tag{5}
$$
没有先施原三矩或只在几何点取值。

## 4. N 的完整三次 D 尺度展开

原完整二次式为
$$
N_M(Y)=\tfrac12\tau[(d_M-F_M)Y^2]
-(\tau Y)\tau(d_MY)+F_M(\tau Y)^2
+\tfrac14\tau(YD_MY).
\tag{6}
$$

三邻块的 D 行为零，故
$$
N_{M^\triangle}(e_D)=-dR F_\triangle/2,
$$
$$
N_{M^\triangle,B}(X,e_D)
=d(F_\triangle\mu-A_X/2).
\tag{7}
$$
上稿的完整交叉块身份
$$
N_{M^D}(Y)
=dP_3(p,Y,Y)
+\frac{dY_D}{2}
\{\mu_pY_D-2\mu_p\tau Y+\tau(pY)\}
$$
进一步给
$$
\boxed{
N_{M^D}(X+ze_D)
=dT_p+\frac{dRz}{2}(A_p-2\mu_p\mu)
+\frac{dnR\mu_pz^2}{2}.
}
\tag{8}
$$
这里 z 只是这一普遍展开的临时标量，不是旧内部 z 参数；不对它局部化。

把 $z=\delta f$ 代入(8)，再连同(7)及 $N_M=N_{M^\triangle}+\delta N_{M^D}$，得到
$$
\boxed{
\begin{aligned}
N_M(Q)={}&N_\triangle
+d\delta\{T_p+f(2F_\triangle\mu-A_X)\}\\
&+\frac{dR\delta^2}{2}
 \{f(A_p-2\mu_p\mu)-F_\triangle f^2\}\\
&+\frac{dnR\mu_p\delta^3f^2}{2}.
\end{aligned}}
\tag{9}
$$
原 $\tau(YD_MY)/4$ 已在(7)、(8)完整使用。

## 5. 三次尺度项的字面抵消

由(5)、(9)，定义
$$
C_0=fN_\triangle-\mu_pP_\triangle,
$$
$$
C_1=df\left\{
T_p+f(2F_\triangle\mu-A_X)
-\frac{3\mu_p}{2}(2\mu^2-E_X)
\right\},
$$
$$
C_2=\frac{dRf^2}{2}(A_p+\mu_p\mu-F_\triangle f).
\tag{10}
$$
则准确有
$$
\boxed{fN_M(Q)-\mu_pP(Q)=C_0+\delta C_1+\delta^2C_2.}
\tag{11}
$$
其中 $\delta^3$ 项分别都是 $dnR\mu_pf^3/2$，所以字面消掉，不需要三次头非零，也不取商删除它。

保完整物理归一：
$$
\widehat F_P=\lambda_{\rm sc}^3P(Q)+R_0^3,
$$
$$
\widehat F_H=2\lambda_{\rm sc}^3N_M(Q)
+(1+2\epsilon_m)R_0^2.
\tag{12}
$$
这里沿已刊未取商定义
$$
\epsilon_0=K(\bar v_0,\bar v_5),\qquad
M_1=\tau_\triangle v-\tfrac12,\qquad
\epsilon_m=M_1+d\delta\epsilon_0.
\tag{13}
$$
因此新的完整多项式为
$$
\boxed{
\mathcal J_D=f\widehat F_H-2\mu_p\widehat F_P
=\mathcal J^{(0)}+\delta\mathcal J^{(1)}
                     +\delta^2\mathcal J^{(2)},
}
\tag{14}
$$
其中
$$
\begin{aligned}
\mathcal J^{(0)}
&=2\lambda_{\rm sc}^3C_0+
 [(1+2M_1)f-2\mu_pR_0]R_0^2,\\
\mathcal J^{(1)}
&=2\lambda_{\rm sc}^3C_1+2d\epsilon_0 fR_0^2,\\
\mathcal J^{(2)}
&=2\lambda_{\rm sc}^3C_2.
\end{aligned}
\tag{15}
$$
式(15)特别保留 $\epsilon_0$ 带来的真实 $\epsilon_m$ 尺度项，不把 m 的原定义预先当成无误差等式。

## 6. 全部原 U/V 误差和固定有限逆

沿同一 E8 帧，记
$$
\Delta=\rho-s,\quad
U=Q_T(s,\rho),\quad V=Q(s,\rho),\quad
W=b+3a\rho,\quad H=a\Delta-W.
$$
这些字母是原位置核的系数，和(3)中的迹量不同。已刊完整普通身份为
$$
f=t^2\Delta^4(W+Ht)+Uu(t)+Vv(t),
$$
$$
u(t)=\Delta^3t(1-t)^2,\qquad
v(t)=\Delta^2(1-t)^3.
\tag{16}
$$
$\Delta,W$ 已在整个原位置环付款。H 也已有来源，但本篇的恢复只使用 W 的逆。

置
$$
B(t)=\Delta^4(W+Ht),\qquad
\mathcal V_{10}(t)=
\frac1{\Delta^4W}\sum_{j=0}^{10}
 \left(-\frac HWt\right)^j.
\tag{17}
$$
有限几何恒等式准确给
$$
B(t)\mathcal V_{10}(t)
=1+\left(\frac HW\right)^{11}t^{11}.
\tag{18}
$$
式(18)不要求 t、H 或 $f(t)$ 为单位；它不是在一个未知范数上做分式除法。

## 7. 十一原 H 系数的完整普通反向恢复

由(14)、(16)，在未取商层次就有
$$
\boxed{
\mathcal J_D+2\mu_p\widehat F_P
-(Uu+Vv)\widehat F_H
=t^2B(t)\widehat F_H.
}
\tag{19}
$$
右侧恰被 $t^2$ 整除。因此(17)–(18)对每个 $0\le j\le10$ 给字面的有限普通身份
$$
\boxed{
\begin{aligned}
[\widehat F_H]_j
=\frac1{\Delta^4W}\sum_{k=0}^{j}
 \left(-\frac HW\right)^k
 \Bigl\{&
[\mathcal J_D]_{j-k+2}
+2\mu_p[\widehat F_P]_{j-k+2}\\
&-U[u\widehat F_H]_{j-k+2}
-V[v\widehat F_H]_{j-k+2}
\Bigr\}.
\end{aligned}}
\tag{20}
$$
左侧没有 H 系数被遗失。右侧出现的 H 多项式只是 U、V 的普通乘子；这不是循环反演。式(19)的次数0、1项字面为零，故(20)只需显示的 $k\le j$，不遗漏额外低项。

原 P 的全部次数0至15仍保留；(20)只用其中次数2至12，不对其余系数作推测或删去。

## 8. 二十七条原系数的精确同环替换

设
$$
I_{27}=
\langle[\widehat F_P]_0,\ldots,[\widehat F_P]_{15},
       [\widehat F_H]_0,\ldots,[\widehat F_H]_{10}\rangle.
$$
定义同样27个生成元的理想
$$
I'_{27}=
\langle[\widehat F_P]_0,\ldots,[\widehat F_P]_{15},
       [\mathcal J_D]_2,\ldots,[\mathcal J_D]_{12}\rangle.
$$
由(14)，新11条全是原 P/H 的普通倍；由(20)，原11条 H 全能反向返回。因此
$$
\boxed{\langle U,V,I_{27}\rangle
       =\langle U,V,I'_{27}\rangle.}
\tag{21}
$$
这保完整原理想厚度，不只是具有相同复零点。新11条均由(15)给真实尺度二次式；其各二次头、一次头和常数同时为零的整面也保留。

U、V 本来就有原非邻值与原分歧 jet 的普通来源。把这些来源加入完整原图后，(21)是原全系数条件的准确呈示；没有另加某个物理支撑点或参数偏导。

## 9. 同点 theta、实际尺度及范围边界

所有 $v_i,a_i,h_{ij},f_i$ 继续用同一 theta 与全部位置根恢复。此恢复在原 Fi、共同尺度、gamma定义及实际 D 列误差下有已刊有限差商返回。式(5)–(21)在这一原定义环中成立；依次回填不需新增物理单位。

$\delta_{\rm sc}$ 仍是真实 D 尺度，不能在新二次式中另挑一个根后丢弃原 Nw、gamma关系或共同 $\lambda_{\rm sc}^3$。若使用已刊 Nw 线性恢复，仍必须保其完整原误差；本篇没有以该恢复假设推导(14)。

原帧下显示的 t 系数还须通过同一个 Sym15/Sym10 可逆变换接回原十六/十一系数。其分母仅原帧差的幂，所有旧单位像继续保。本文没有运行位置域、theta投影、二次gcd或任何新消元，也没有将此完整27呈示冒称原分歧图空。
