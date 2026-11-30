# R150：真实 R0 四次头的普通付款与三角幅度二次、共同尺度三次的精确六元环境

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 同一原范围及新增内容

只在原三邻完整 K4、u=0、零点分歧的四约化单位活动点加孤立零点图工作。全部原位置、权、三根、K、幅度和共同尺度均同点。

引用：

- [完整 E8 及双根位置恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-two-jet-cover-ramification-and-whole-E8-position-model.md)，blob e6f87be876a60d00f26d2f7e44ad52284d4d6f63；特别(36)、(39)、(41)–(45)；
- [真实 D 极式与两个高阶头付款](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-true-D-polar-simple-residue-and-two-jet-head-units.md)，blob cbf57f540bd5c882fd24b6898f39790485894bd5；
- 《真实 D 均值与 Nw 的旧单位线性头——三边二元呈示及 P13/H8 的完整普通降次》，完整正文 blob 93b3b20fb570381bab51fc07c49ddfc4f4f5d1b7。

第一篇已经支付整个 E8 上的 $Q_s(s,\rho)$，并指出 D 是 w 自极式余三次中的真单根。本篇不把这条旧结论重报为新排除。新增的是把它准确接到当前实际帧的系数 $r_4$，显示全部未取商误差，再用于新的真 H8 行。

在原 D-mean/Nw 恢复后，三角幅度 Y0 和同一共同尺度可以放入两个独立的首一关系：一个二次、一个三次。它们给明确自由六元且 étale 的必要环境，随后仍须施全部真实 K 边、原 P13 与其余原方程。没有宣称整个原 critical 商自由六元或分歧图空。

数学程序、导入、试跑和新 FIRST 均0次；4049资源尾不重开。

## 2. 全 E8 的核和已有普通证书

采用固定原核
$$
k(s,T)=K(v(s),v(T))=-(T-s)^2Q(s,T),
$$
$$
Q(s,T)=(s+1)T^3-(3s^2+3s+5)T^2
+(s^3-3s^2+22s)T+s^3-5s^2.
\tag{1}
$$
Q 对 s、T 对称。置
$$
a=s+1,\quad b=-3s^2-3s-5,\quad
\Delta=\rho-s,
$$
$$
U=Q_T(s,\rho),\quad V=Q(s,\rho),\quad
W=b+3a\rho.
\tag{2}
$$
U、V 都有已刊原非邻和真实分歧 jet 来源；本篇不将一个任意参数导数添为原条件。

整个八次式为
$$
\begin{aligned}
E(s)={}&5s^8+50s^7+153s^6-936s^5-2888s^4\\
&+15936s^3-3392s^2-25472s+9600.
\end{aligned}
\tag{3}
$$
既刊完整判别式身份是
$$
s^2E=UC_U+VC_V,
$$
$$
C_U=W^2U-4aU^2+18aWV,\qquad
C_V=-4W^3-27a^2V.
\tag{4}
$$
原 s 和 Δ 已付。整 E 的既刊平方自由普通证书给固定有理多项式 A8、B8：
$$
A_8E+B_8E'=1.
\tag{5}
$$
它们可由原完整十五阶 Sylvester 的第一伴随定义，不在此重新求 gcd、分解或选根。

为写全未取商乘子，对(4)作普通多项式恒等式的形式 s 微分，保持 rho 为独立符号，定义
$$
F_U=\partial_sC_U+(\partial_sU)(W^2-4aU),
$$
$$
F_V=\partial_sC_V+18aW(\partial_sU)-27a^2Q_s(s,\rho).
\tag{6}
$$
这些是固定有限多项式，不是新方程。直接乘积法则得到
$$
\boxed{
2sE+s^2E'
=-4W^3Q_s(s,\rho)+UF_U+VF_V.
}
\tag{7}
$$
例如 $U_sC_U$ 的不含 U 项是 $18aWV U_s$，归入 V 倍；
$V_sC_V$ 唯一不含 U、V 的项为 $-4W^3Q_s$。所以(7)是完整普通身份，未沿已约束原图非法求导。

## 3. 当前真实帧的 r4

同一五次帧为
$$
\bar v(t)=v_{\rm hom}(1-t,\rho-st)=\sum_{j=0}^5\bar v_jt^j.
$$
它满足
$$
\bar v_0=v(\rho),\quad
\bar v_5=-v(s),\quad
\boxed{\bar v_4=5v(s)+\Delta v'(s).}
\tag{8}
$$
最后一式逐坐标就是
$[t^4](1-t)^{5-j}(\rho-st)^j
=5s^j+j(\rho-s)s^{j-1}$，包括 j=0。

定义实际零点极式
$$
R_0(t)=K(\bar v_0,\bar v(t))
=\epsilon_0t^5+r_4t^4+\cdots .
$$
由(1)、(8)，未取商时准确有
$$
\epsilon_0=\Delta^2V,
$$
$$
\begin{aligned}
r_4
&=5k(\rho,s)+\Delta\,\partial_s k(\rho,s)\\
&=\boxed{-\Delta^3Q_s(s,\rho)-3\Delta^2V.}
\end{aligned}
\tag{9}
$$
特别第二项是完整原非邻误差，不能在称未取商时省略。

将(7)代入(5)，再用(9)，给一个直接的普通单位证书：
$$
\boxed{
\begin{aligned}
1={}&\frac{4B_8W^3}{s^2\Delta^3}\,r_4
+\left(A_8-\frac{2B_8}{s}\right)E\\
&+\frac{B_8}{s^2}\,UF_U
+\frac{B_8}{s^2}
 \left(F_V+\frac{12W^3}{\Delta}\right)V.
\end{aligned}}
\tag{10}
$$
其分母只有旧 s、Delta。E 本身由(4)回到 U、V；U、V 再按原非邻/分歧普通标签回原。所以(10)支付当前原图中的 r4，没有反 B8、W 的未知范数或删一个 E8 分量。

所有八次常数分量和其它参数的幂零均保留。这里使用的是整个 E8 普通证书，不是选择一个简单根之后宣称导数非零。

## 4. 新 H8 行支付真正剩余线性值

沿前稿记
$$
\Lambda_\triangle=2Y_0,\quad
\nu=\nu_\triangle=Y_1/Y_0,\quad
G_8^\circ=Y_0\Gamma(\nu),
$$
$$
\Gamma(\nu)=\gamma_0+\gamma_1\nu.
\tag{11}
$$
Y0 是由真 Nw 支付的三角幅度，gD、R、lambda均为旧单位。完整普通恢复后，真 H8 行是
$$
\boxed{
\mathscr H_8^\circ=2\lambda^3Y_0\Gamma(\nu)+U_H,
\qquad U_H=Rg_Dr_4^2.
}
\tag{12}
$$
前稿的全部 ED、Nw、矩、非邻与恢复误差仍保留；(12)不是把原 H 的常数改为零。

由(10)，UH 为原单位。于是新的准确付款为
$$
\boxed{
1=-\frac{2\lambda^3Y_0}{U_H}\Gamma
+\frac{\mathscr H_8^\circ}{U_H}.
}
\tag{13}
$$
所以当前完整原商中 Gamma 是单位，G8亦是单位。没有由此支付 gamma0 或 gamma1 各自为单位；两者的任一零面以及各自幂零仍按原两系数关系保留。

原 A 节点同样是
$$
E_A^\circ=\lambda^3Y_0^3\overline P_A(\nu)+v_A^3,
\quad \deg_\nu\overline P_A\le3.
\tag{14}
$$
其全部原来源来自同一真实节点的 P 评价及前稿有限差幂。它支付
$$
\boxed{
1=-\frac{\lambda^3Y_0^3}{v_A^3}\overline P_A
+\frac{E_A^\circ}{v_A^3}.
}
\tag{15}
$$
Gamma 和 PbarA 的逆只在具有(13)、(15)的原图上使用。下面的系数环显式保这两个真实单位像及其来源，不宣称它们在未施原式的裸位置代数中已经可逆。

## 5. 两个独立首一关系与真实尺度变换

定义新的尺度记号
$$
\ell_{\rm sc}=\lambda_{\rm sc}Y_0.
\tag{16}
$$
它是两个实际已付量的乘积，不能再任意设为1。其反向是
$\lambda_{\rm sc}=\ell_{\rm sc}/Y_0$，除法仅用旧 Y0。

在保(13)、(15)的系数环中，令
$$
C_{\rm amp}=
\frac{2v_A^3\Gamma(\nu)}{U_H\overline P_A(\nu)}.
$$
它的每个分子、分母已有显示原单位来源，故为单位。置
$$
\boxed{
q_2=Y_0^2-C_{\rm amp},\qquad
q_3=\ell_{\rm sc}^3+\frac{v_A^3}{\overline P_A(\nu)}.
}
\tag{17}
$$
完整普通双向关系是
$$
\boxed{
E_A^\circ=\overline P_Aq_3,\qquad
Y_0^2\mathscr H_8^\circ=U_Hq_2+2\Gamma q_3.
}
\tag{18}
$$
没有先在原零商中删掉尺度误差才猜出 q2。反向除 $Y_0^2,U_H,\overline P_A$ 全有(13)–(15)及旧幅度证书；故
$$
\boxed{
\langle E_A^\circ,\mathscr H_8^\circ\rangle
=\langle q_2,q_3\rangle.
}
\tag{19}
$$
这个等式保任意底环幂零。

若 B 表示其余原位置/邻值/真实边形状系数及上面明列原单位局部化、尚未施这两条关系的系数环，则
$$
\boxed{
B[Y_0,\ell_{\rm sc}]/(q_2,q_3)
}
\tag{20}
$$
是准确自由六元环境，基为
$$
1,\ \ell_{\rm sc},\ \ell_{\rm sc}^2,\
Y_0,\ Y_0\ell_{\rm sc},\ Y_0\ell_{\rm sc}^2 .
\tag{21}
$$
证明就是先独立的首一二次、再独立的首一三次除法；不借泛域秩或 Hilbert 数。两式系数均不含 Y0、ellsc。

逆可显式写为
$$
Y_0^{-1}=Y_0/C_{\rm amp},\qquad
\ell_{\rm sc}^{-1}
=-\ell_{\rm sc}^2\overline P_A/v_A^3.
\tag{22}
$$
因此 $2Y_0$、$3\ell_{\rm sc}^2$ 为单位，(20)是 étale 的六元环境。完整原图还须施下面各项及所有其它原式，不能因此称完整原 critical 商自由六元或非空。

## 6. P13 的全厚度二元呈示，不反方差头

前稿的真正 P13 来源为
$$
G_{13}=S_{13}-H_{13}Y_0,
$$
$$
S_{13}=Rg_D(\mathcal A+\mathcal B),\qquad
H_{13}=2nc_3J_p.
\tag{23}
$$
cbf57原稿已支付
$c_3=\Delta^2s^2(s-2)(s+6)$；它不支付 Jp。本篇也不反 Jp。

在二次环境 $B[Y_0]/q_2$ 的基 $(1,Y_0)$ 上，全部 G13 理想精确由乘法矩阵
$$
\boxed{
\mathcal M_{13}=
\begin{pmatrix}
S_{13}&-H_{13}C_{\rm amp}\\
-H_{13}&S_{13}
\end{pmatrix}
}
\tag{24}
$$
的两列呈示。它们分别是 G13 和 Y0G13 的实际两坐标，故完整保原理想，而不仅是一个必要 determinant。再乘 ellsc 的三个基元即给(20)内的全部六列来源。

必要标量有完整普通返回
$$
\boxed{
S_{13}^2-H_{13}^2C_{\rm amp}
=(S_{13}+H_{13}Y_0)G_{13}+H_{13}^2q_2.
}
\tag{25}
$$
不能只保(25)而删除(24)。尤其在 $J_p=S_{13}=0$ 整面，原 G13 的两列同时为零，完整二次厚度仍保；不能从一个泛域线性恢复删去该面。

本篇没有计算(24)或(25)的结果式、秩、因子或成员关系，也没有将它们登记为新 FIRST。

## 7. 实际幅度、gamma和五列的反向匹配

沿前稿完整恢复，
$$
\delta_0=-\frac{4nY_0}{dRg_D},
\qquad M^\circ=Y_0\overline M(\nu),
\qquad \lambda_{\rm sc}=\ell_{\rm sc}/Y_0.
\tag{26}
$$
因此原实际量不是独立再选择的尺度，而必须取
$$
\boxed{
\gamma=-\frac{4n\ell_{\rm sc}^2\gamma_w^2}{dR\,Y_0},
\qquad
m=-\frac{dR}{8n\ell_{\rm sc}},
\qquad
\gamma_D'=-\frac{4n\ell_{\rm sc}\gamma_w}{dRg_D}.
}
\tag{27}
$$
这些式子逐项来自原
$\gamma=\lambda_{\rm sc}^2\gamma_w^2\delta_0g_D$、
$m=(2\lambda_{\rm sc}\delta_0g_D)^{-1}$ 和
$\gamma_D'=\lambda_{\rm sc}\gamma_w\delta_0$，没有另开一个尺度规范。

三个邻点仍为
$$
u_i=\frac{\ell_{\rm sc}\gamma_w}{Y_0}
\frac{v_i}{\kappa_i}\bar v(t_i),
\qquad
w=\gamma_w\bar v_0,\quad u_D=\gamma_D'\bar v_5.
\tag{28}
$$
真实未规范均值满足
$$
\gamma m=\frac{\ell_{\rm sc}\gamma_w^2}{2Y_0}
=\tau U_{\rm phys}
$$
只在已保的一矩定义商中成立；取商前仍加
$\lambda_{\rm sc}\gamma_w^2\epsilon_m$ 的原定义误差。

全部三个真实 K 边定义继续是前稿(30)–(31)；
原 E* 的共同尺度、实际 D 列gamma、其余27/mean和旧单位的真像均继续保留。由(16)、(26)–(28)及有限差幂，每个替换在未取商环都附完整原定义误差；不把规范分母代表当作原旧单位表达式。

## 8. 准确新范围

本篇把已有整 E8 的 Qs付款接成当前实际 $r_4$ 的普通证书(10)，随后得到真 H8 中 Gamma 的新单位(13)。据此，真实三角幅度和共同尺度具有(17)–(21)的首一二次乘首一三次环境。G13保完整两列(24)，尤其方差头零面仍完整开放。

这个六元环境只处理显示两条原幅度/尺度关系；完整原图的其余方程和实际 K 支撑条件仍须取商。没有新分歧排除、全 critical 长度或裸位置范数单位结论。没有执行任何数学，也没有重开4049或其它冻结尾。
