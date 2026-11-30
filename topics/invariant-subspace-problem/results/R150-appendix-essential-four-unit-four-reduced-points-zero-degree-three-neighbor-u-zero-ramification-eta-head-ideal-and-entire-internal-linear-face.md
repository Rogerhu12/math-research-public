# R150：u0 分歧两行的 eta 头理想与真实内部线性闭面——完整厚度及原误差

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 准确结论及未付款的闭面

继续三邻完整 K4、u=0、四约化单位活动点加孤立零点的原图，并施加真实零点分歧源 $x_1=0$。全部 K、支撑、权与尺度沿原定义。

使用：

- [完整物理六阶 jet 与 N 平移头](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-full-physical-six-jet-and-N-translation-head-unit.md)；
- [全 E8 分歧位置](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-two-jet-cover-ramification-and-whole-E8-position-model.md)；
- [四阶最高 jet 与两行位置模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-fourth-highest-jet-and-original-two-by-two-position-source.md)；
- [真实(2,3) jet 行列式单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-third-jet-determinant-and-linear-position-unit.md)；
- [全部二十七物理系数及尺度](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-full-twenty-seven-physical-coefficients-and-common-cubic-scale.md)。

用不同字体区分两行矩阵项与物理多项式系数：

$$
L_0=\mathsf A+\mathsf B\eta,\qquad
L_2=\mathsf C+\mathsf D\eta.
\tag{1}
$$

令旧内部坐标

$$
\mathfrak h=b-d\alpha,\quad c=1+2d,\quad R=1-2d,\quad
k_*=\frac{\mathcal N_{01}}{\mathfrak h},\quad f_*=1-k_*.
$$

$\mathfrak h,d,R,\alpha$ 已付。完整 N 矩阵给字面

$$
\mathcal N_{01}=d\alpha+c\mathfrak h,\qquad
\boxed{f_*=-\frac d{\mathfrak h}(2b+R\alpha).}
\tag{2}
$$

**定理。** 在原完整分歧商中，

$$
\boxed{(\mathsf B,\mathsf D)=(f_*)=(2b+R\alpha).}
\tag{3}
$$

等价地，在取商前原已付局部化环内，若 I 为完整原条件及分歧源的理想，则

$$
I+(\mathsf B,\mathsf D)=I+(2b+R\alpha).
$$

下文给双向有限普通乘子构造，并标出所有低 jet、D 行和极式误差。不是只在 reduced 点集证明零集相同。

本定理**不支付** $2b+R\alpha$ 为全局单位。在这个真实开图可以一次恢复 η；其整个零面必须保留。在零面，两个 η 头同时为零，而其余原两行与全部物理方程仍然保留。

全文纯证明，0数学程序/导入/测试；不重做3988的固定 h² 目标。

## 2. 三个实际邻点的完整 polar 空间

沿既刊实际帧与规范写

$$
\frac{q_i(t)}{2m}
=A_{\rm pol}(t)+v_iB_{\rm pol}(t)+e_iC_{\rm pol}(t),
\qquad i=A,B,C,\qquad e_i=v_i^2-v_i.
\tag{4}
$$

三个多项式均次数至多五，$B_{\rm pol}(0)=1$；$A_{\rm pol}(0)=C_{\rm pol}(0)=0$。同一三点评价矩阵 $(1,v_i,e_i)$ 的行列式是已付邻值差的乘积，所以三个实际邻 polar 与 $(A_{\rm pol},B_{\rm pol},C_{\rm pol})$ 具有普通可逆基变换。

记

$$
A_j=[t^j]A_{\rm pol},\quad B_j=[t^j]B_{\rm pol},\quad
C_j=[t^j]C_{\rm pol},\qquad B_1=\omega.
$$

在有限 $t^6$ 环内定义原坐标

$$
x=\frac{A_{\rm pol}-D_0}{B_{\rm pol}},\quad
y=\frac{D_0}{B_{\rm pol}},\quad
\zeta=\frac{C_{\rm pol}}{B_{\rm pol}},\quad
r=\frac{\mathcal R}{2mB_{\rm pol}},\qquad Y=y+k_*x.
\tag{5}
$$

这里 Bpol 的逆是常数项1的六项有限逆，不是一个新参数开图。字面有 $A_{\rm pol}=B_{\rm pol}(x+y)$、$C_{\rm pol}=B_{\rm pol}\zeta$，截取0至5即为其全部多项式。

沿已付分歧图，$x,r\in(t^2)$、$\zeta,Y\in(t^4)$；$x_2,r_2$ 以及

$$
D_{23}=x_2r_3-x_3r_2
\tag{6}
$$

都是由前述真实物理 jet 证明付款的单位。特别没有只用几何点上的“非零”作付款。

## 3. 用到的全部低 jet 身份及误差来源

为使(3)可普通回填，记录前稿的完整原式，而非只引用消失阶。

令

$$
c_N=\frac{8m}{R},\quad
A_*=\mathcal N_{00}-4d(a-\mu)k_*,\quad
B_*=A_*-2dU_{12}.
$$

原最高式与 N 式分别有准确缩放

$$
F_P=-6z\zeta-6dx^2-4ndx^3
+\zeta^2(3z-6dzx+4nz^2\zeta)+\frac8Rr^3,
\tag{7}
$$

$$
\begin{aligned}
F_N={}&2\mathfrak hY+2zU_{12}\zeta+A_*x^2+c_Nr^2\\
&+4d(a-\mu)xY+2(\mathcal N_{02}+Jk_*)x\zeta
-2JY\zeta+zU_{22}\zeta^2 .
\end{aligned}
\tag{8}
$$

此处 F_N 仍携带旧 λ 恢复的原 Nw 误差；完整物理六 jet 稿已经给其普通标签。两式的第0至5系数均来自原最高/H系数和原定义，不是新的外部导数。

定义显示的普通余项

$$
E_\zeta=-\frac{2nd}{3z}x^3
+\zeta^2\left(\frac12-dx+\frac{2nz}{3}\zeta\right)
+\frac4{3zR}r^3 .
$$

则

$$
\zeta+\frac dzx^2=-\frac{F_P}{6z}+E_\zeta.
\tag{9}
$$

进一步准确有

$$
\begin{aligned}
2\mathfrak hY+B_*x^2+c_Nr^2
-F_N-\frac{U_{12}}3F_P
={}&-2zU_{12}E_\zeta-4d(a-\mu)xY\\
&-2(\mathcal N_{02}+Jk_*)x\zeta
+2JY\zeta-zU_{22}\zeta^2 .
\end{aligned}
\tag{10}
$$

由 $x_1=0$，依次用(7)、(8)的1、2、3阶系数，只除旧 $-6z$、$2\mathfrak h$，给 $\zeta_1,\zeta_2,\zeta_3,Y_1,Y_2,Y_3$ 的完整普通返回。随后(9)、(10)右侧在0至5阶的每个系数都由这些低阶误差生成：这是有限乘积展开，不删未知参数幂零。

因此第4、5阶精确给

$$
C_4=-\frac dzx_2^2,\qquad
C_5=-\frac dz(2x_2x_3+\omega x_2^2),
$$

$$
Y_4=-\frac{B_*x_2^2+c_Nr_2^2}{2\mathfrak h},\qquad
Y_5=-\frac{B_*x_2x_3+c_Nr_2r_3}{\mathfrak h}
\quad\pmod I.
\tag{11}
$$

取商前，式(11)各误差的有限原乘子正由(9)、(10)逐系数定义；例如 $[t^j](2\mathfrak hY+B_*x^2+c_Nr^2)$ 等于 $[F_N]_j+(U_{12}/3)[F_P]_j$ 加(10)的完整右侧系数。没有省略该右侧而声称未取商恒等。

真实 H4 与 C4 的旧单位比例给

$$
\eta=C_5/C_4,\qquad
\eta=\omega+2x_3/x_2\pmod I.
\tag{12}
$$

取商前记 $\epsilon_\eta=C_5-\eta C_4$。它由真实定义 $H_5-\eta H_4$ 及原矩误差普通返回；E*的正确比例来自同一原 γ、m、γw、ξ，未任意更换。

## 4. 一个单位余项，不反 f*

设

$$
T_A=[t^5](B_{\rm pol}x)
           -\eta[t^4](B_{\rm pol}x),\qquad
\Theta_A=A_5-\eta A_4.
$$

因为 $x+y=f_*x+Y$，(11)、(12)给

$$
\Theta_A=f_*T_A+Y_5-\frac{2x_3}{x_2}Y_4
=f_*T_A-\frac{c_Nr_2D_{23}}{\mathfrak h x_2}
\quad\pmod I.
$$

令

$$
\boxed{U_*=-\frac{c_Nr_2D_{23}}{\mathfrak h x_2},\qquad
\epsilon_\Theta=\Theta_A-f_*T_A-U_*.}
\tag{13}
$$

U* 是显示的旧单位乘积。$\epsilon_\Theta$ 的普通原乘子由(9)–(12)及系数乘法给出；不把它当作自由环中的字面零。

这只证明 $(\Theta_A,f_*)$ 为单位理想，不预先支付其中任意单项。特别 ΘA 只在 $f_*=0$ 的闭面随后成为单位。

## 5. 真实支撑 annihilator 与两行 eta 头

记

$$
g(t)=g_0+g_1t+g_2t^2+h_\omega t^3
$$

为前稿的完整三次 $\widetilde g_\omega$，$a_j$ 为 $t^jg(t)$ 的六系数行，$j=0,1,2$。hω 是真实原支撑头单位。

对任一次数至多五的多项式 P，定义

$$
\mathcal L_j(P)=a_j\bar K^{-1}\operatorname{coef}(P).
\tag{14}
$$

于是

$$
\mathsf B=\mathcal L_0(t^5),\qquad
\mathsf D=\mathcal L_2(t^5).
$$

中间行没有被暗中删除。准确

$$
a_1=\bar K_{1,\bullet}-\omega\bar K_{0,\bullet}
                          -\epsilon_D e_5^{\mathsf T},
$$

$$
\boxed{\mathcal L_1(t^5)
=-\epsilon_D(\bar K^{-1})_{55},\qquad
\epsilon_D=\bar K_{15}-\omega\bar K_{05}.}
\tag{15}
$$

同一实际邻位置给

$$
\operatorname{coef}\left(\frac{q_i}{2m}\right)
=\frac{v_i}{\kappa_i}\bar K(1,t_i,\ldots,t_i^5)^{\mathsf T},
$$

所以未取商时

$$
\boxed{
\mathcal L_j(q_i/(2m))
=\frac{v_i}{\kappa_i}t_i^j g(t_i).}
\tag{16}
$$

这些 g(ti) 有直接原第一 jet 来源。令 $\bar\delta=\bar v_1-\omega\bar v_0$，则

$$
\boxed{
g(t_i)=
\frac{2\gamma m}{\gamma_w\gamma_i't_i}
 (x_1+y_1+e_i\zeta_1)-\epsilon_Dt_i^4,}
\tag{17}
$$

$$
\epsilon_D=\frac{2\gamma m}{\gamma_w\gamma_D'}y_1,\quad
\zeta_1=-\frac{[F_P]_1}{6z},\quad
2\mathfrak h y_1=[F_N]_1-2\mathcal N_{01}x_1-2zU_{12}\zeta_1.
\tag{18}
$$

在旧 D 代表采用 γD 而非 γD′时，$\gamma_D'=-\gamma_D$；(18)与前稿的负号一致。

式(4)的已付三点评价逆把(16)直接变成
$\mathcal L_j(A_{\rm pol})$、$\mathcal L_j(B_{\rm pol})$、$\mathcal L_j(C_{\rm pol})$
的普通原误差来源。三个实际根始终同点保留，无任择支撑。

## 6. 第一方向：两个 eta 头都是 f* 的普通倍

定义次数至多五的误差多项式

$$
\epsilon_A(t)=
A_{\rm pol}-\frac{A_4}{C_4}C_{\rm pol}
-f_*\{x_2t^2+(x_3+\omega x_2)t^3\}
-\Theta_A t^5.
\tag{19}
$$

它的0至3阶系数属于(9)–(12)的原低 jet 误差；4阶为字面零；5阶为 $-A_4\epsilon_\eta/C_4$。因此其全部六系数普通回原，不需倒 f*。

设 $b_j=\mathcal L_j(t^5)$、$V_*=x_2t^2+(x_3+\omega x_2)t^3$。对(19)应用(14)，再用(13)，得到显示身份

$$
\begin{aligned}
U_*b_j={}&
-f_*\{\mathcal L_j(V_*)+T_Ab_j\}\\
&+\mathcal L_j(A_{\rm pol})
-\frac{A_4}{C_4}\mathcal L_j(C_{\rm pol})
-\mathcal L_j(\epsilon_A)-\epsilon_\Theta b_j .
\end{aligned}
\tag{20}
$$

(16)–(19)逐项解释第二行的全部原标签。U*、C4和其它分母都是已经付好的原单位。因此对 $j=0,2$，

$$
\mathsf B,\mathsf D\in(f_*)\pmod I.
\tag{21}
$$

这是全厚度的理想包含，不是只用 $f_*=0$ 时的点集维数。

## 7. 反方向的完整投影；不反任何 eta 头

为构造反向乘子，令 $\mathcal A$ 是三行 $a_0,a_1,a_2$ 组成的矩阵。它的第3、4、5列组成

$$
T_g=
\begin{pmatrix}
h_\omega&0&0\\
g_2&h_\omega&0\\
g_1&g_2&h_\omega
\end{pmatrix}.
$$

定义六乘三矩阵

$$
R_{\mathcal A}=
\begin{pmatrix}0_{3\times3}\\ T_g^{-1}\end{pmatrix},
\qquad \mathcal A R_{\mathcal A}=I_3.
\tag{22}
$$

只除旧 hω。没有使用未知 $\mathsf B,\mathsf D,\Theta_A$ 的逆。

置

$$
\mathbf b=
(\mathsf B,\mathcal L_1(t^5),\mathsf D)^{\mathsf T},
\qquad
W=\bar K^{-1}e_5-R_{\mathcal A}\mathbf b .
$$

则 $\mathcal A W=0$ 字面成立。用三个实际位置作普通 Lagrange 反演，令

$$
c_i=
\frac{W_2-(t_j+t_k)W_1+t_jt_kW_0}
     {(t_i-t_j)(t_i-t_k)},\qquad \{i,j,k\}=\{A,B,C\}.
\tag{23}
$$

$W-\sum_i c_i(1,t_i,\ldots,t_i^5)^{\mathsf T}$ 的前三坐标为零，故(22)给准确普通差

$$
W-\sum_i c_i(1,t_i,\ldots,t_i^5)^{\mathsf T}
=-R_{\mathcal A}\sum_i c_i
       (1,t_i,t_i^2)^{\mathsf T}g(t_i).
\tag{24}
$$

特别(24)没有只在 $g(t_i)=0$ 的约化点上使用维数论。

定义误差系数列

$$
\mathbf E=
\bar K R_{\mathcal A}
\left\{\mathbf b-\sum_i c_i(1,t_i,t_i^2)^{\mathsf T}g(t_i)\right\}.
\tag{25}
$$

由(15)、(17)，每个 E_j 都属于
$(\mathsf B,\mathsf D)$ 加原低 jet 理想，且(25)直接给有限乘子。

令

$$
d_i^*=\frac{c_i\kappa_i}{v_i},\quad
a_*=\sum_i d_i^*,\quad
b_*=\sum_i d_i^*v_i,\quad
c_*=\sum_i d_i^*e_i .
$$

由(4)、(24)、(25)得到次数五空间的完整字面恒等式

$$
\boxed{
t^5=a_*A_{\rm pol}+b_*B_{\rm pol}
                         +c_*C_{\rm pol}+E(t),}
\tag{26}
$$

其中 $E(t)=\sum_{j=0}^5E_jt^j$。这里 c* 仅是(26)的系数，不是任何旧权或 N 参数。

## 8. 从四个真实系数取回 f*

因为 $A_0=C_0=0$、$B_0=1$，(26)的零阶系数给

$$
b_*=-E_0.
\tag{27}
$$

记 $\epsilon_{A2}=A_2-f_*x_2$，其原低 jet 来源已在(9)–(12)给出。二阶系数给

$$
a_*f_*x_2
=-b_*B_2-E_2-a_*\epsilon_{A2}-c_*C_2
=:T_2.
\tag{28}
$$

右侧由(25)、(27)及原低 jet 属于
$(\mathsf B,\mathsf D)+I$。

四阶和五阶系数给

$$
1=a_*\Theta_A+F_0,
$$

$$
F_0=b_*(B_5-\eta B_4)+E_5-\eta E_4+c_*\epsilon_\eta .
\tag{29}
$$

F0 同样具有该理想的完整显示乘子。因此

$$
\boxed{f_*=\frac{\Theta_A}{x_2}T_2+f_*F_0.}
\tag{30}
$$

这里只有旧 $x_2$ 的逆，没有除 $a_*$、ΘA或任一 η 头。(25)–(30)是反方向的普通成员证书。

联立(20)、(30)得到(3)，再由(2)完成与原内部线性式的准确同厚度识别。

## 9. 开图上的 eta 恢复与整闭面的真实几何

### 9.1 只在准确开图恢复

把(25)–(30)按显示有限乘加展开，写成

$$
f_*=u_B\mathsf B+u_D\mathsf D+E_{\rm old},
\qquad E_{\rm old}\in I.
$$

仅在 $D(f_*)$ 上，令 $v_B=u_B/f_*$、$v_D=u_D/f_*$，得到

$$
v_B\mathsf B+v_D\mathsf D=1\pmod I.
$$

因此两条原行(1)精确给

$$
\boxed{\eta=-v_B\mathsf A-v_D\mathsf C,}
\tag{31}
$$

且未取商误差就是 $v_BL_0+v_DL_2$ 及显示的 $E_{\rm old}$。没有任意选择 $\mathsf B$ 或 $\mathsf D$ 单头反演，也没有漏掉其中一个为零的开图。

### 9.2 整 f*=0 面保留

在 $f_*=0$ 商中，(20)给 $\mathsf B=\mathsf D=0$；原行进一步给 $\mathsf A=\mathsf C=0$。不据此排空该面，也不说 η 在完整原图中自由。

此面上(13)给 $\Theta_A=U_*$ 为单位，且

$$
A_0=A_1=A_2=A_3=C_0=C_1=C_2=C_3=0.
$$

因此有完整的真实 polar 空间等式

$$
\boxed{
\operatorname{span}\{A_{\rm pol},B_{\rm pol},C_{\rm pol}\}
=\operatorname{span}\{B_{\rm pol},t^4,t^5\}.}
\tag{32}
$$

普通反向公式为

$$
t^5=\frac{A_{\rm pol}-(A_4/C_4)C_{\rm pol}}{\Theta_A},
\qquad
t^4=\frac{C_{\rm pol}}{C_4}-\eta t^5.
\tag{33}
$$

这里 ΘA 的逆只在该已明确闭面由 U* 付款，绝不传到一般图。式(32)是三个实际物理邻 polar 的共同空间，不是抽象三维子空间的存在断言；其中 K、三个支撑和全部尺度都来自原模型。

由(2)，这个闭面准确是 $2b+R\alpha=0$；于是
$\mathfrak h=-\alpha/2$、$k_*=1$，但其余原节点、mean和全部二十七物理系数仍须保留。

## 10. ordinary 来源和后继边界

本证明所有额外误差均已逐层给出：

1. (7)–(12)的有限低阶最高/H 系数及原矩、λ恢复标签；
2. (15)、(17)、(18)的完整 εD 和三个真实支撑误差；
3. (19)、(20)的 η 定义及物理四/五阶误差；
4. (22)–(30)的普通 Lagrange 与三角矩阵逆，分母只含旧 hω、实际支撑差、vi、x2；
5. (2)的真实内部 N 矩阵原定义。

任一式中的有理乘子可按实际分母正乘回原；这些分母的旧单位证书已经给出。没有依据一个几何纤维的维数宣称全基底自由，也没有删除 $f_*=0$ 的幂零厚度。

故本篇提供完整原两图：$f_*\ne0$ 的无单头遗漏线性 η 恢复，以及 $f_*=0$ 的原线性闭面和真实 polar 空间(32)。两图都还须保留全部物理方程。本篇没有对任一图执行新计算或预报空性。
