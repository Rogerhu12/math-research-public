# R150：311零首均值平方零面的同K二次商、纯位置两头与真实N4尺度消元

日期：2026-12-01（UTC）；会话 Astra-ISP-8542378f-20261127。  
作者：stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。

本篇只做有限原恒等式和纯手推导，数学程序/import/AST/pilot/FIRST均为0。
不改任何旧来源、目标、资源、成功或冻结尾。
本文的所有商是显示首一二次的普通多项式余商，不是任选一个位置根。

## 1. 原范围和依赖

继续同一实际311、rankH5全单位图，规范u=1、v=t，trace不变。
$I$ 包含全部原P/N/mean及真实物理高系数。取
$$
J=I+(m_{\rm raw},\nu_{\rm raw}^2).
\tag{1}
$$
旧u单位使规范 $\nu=\nu_{\rm raw}/u$，故(1)也可写成规范nu平方理想。
始终保 $\nu=0$ 与 $\nu^2=0$ 的区别。

准确前置为：

- 完整原十五值：e75f291baea3e8b5fa317966a8672289845d81d4；
- 一般不等图：1a017ad5a62b261bcbdd01492a5f1ed74cc11035；
- m0五步恢复及首一nu三次：994263f4d08b47b2a48acc3e1e13472f66a1d5e1；
- 本面kB整零面普通排除：8d8ec465adb7fe92f65c5e0b32361831dd6a01af；
- 实际N3/P3、六列Gram及位置二次：
  7128371e5f4266d6f7e36e9ed848e8644514c1ce。

最后一篇的原证书须完整接入后，才使用其中的新单位。
本篇不把这些条件单位迁到一般m0或X非零。

采用前篇的
$$
s=t-1,\quad h=t+1,\quad b=-ct^3,\quad
z=\kappa p=ctsh,\quad V=ct^2s/2,\quad a=1-b-c,
$$
$$
C=t^2B-ts/2,\qquad
\ell=s(F-z+tB-t/2)/(ct^2),
$$
$$
H_B=B-a-c\ell,\quad H_C=C-at-b\ell,\quad
M=bB+cC,\quad M_2=2F-M,
$$
$$
S_A=M_2-az-bH_B-cH_C,\qquad
T=H_B-H_C/t-zs/t,
$$
$$
k=B-F+V+z/2+ct\ell/2.
\tag{2}
$$
这里 $k=k_B$ 已在本面付。F、ell和T未分别付款。

前篇已经普通支付
$$
\mathcal G=(C-tB)^2+4tF\ell,\quad
f,\quad \rho_A,\quad \Delta_Z=\beta^2-4\gamma,
\tag{3}
$$
并保所有逆的原误差。
它还给真实相对位置 $Z_B,Z_C$，旧单位差 $Z_B-Z_C$，
及首一二次
$$
Q(Z)=Z^2+\beta Z+\gamma.
$$
实际 $e_B=Q(Z_B),e_C=Q(Z_C)$ 在 $J+(\nu)$ 有明确原标签，
不能在J里直接删去。

本篇新增完整接口为：

1. 一个纯A的实际normalizing norm有ordinary逆；
2. 两个纯A位置函数 $\mathsf E,\mathsf J$ 有共同单位理想，
   给纯A系数的两个图，不付任一单头；
3. 真四阶原 $N_4$ 与旧 $N_2$ 正乘组合，在不反ell、F、$\mathsf E$ 或 $\mathsf J$
   的情况下消去 $\kappa\lambda^2$，形成新的完整低位置相容式；
4. 所有精确nu0关系通过显示有限费用回整个nu平方厚面。
   新相容式的平方属于J，未称整个J为空。

## 2. 同一裸K的五个实际配对多项式

有限A已由p旧单位覆盖，保B/C无穷远的相对向量为
$$
\mathcal V_A(Z)=Z^5V(A+Z^{-1}).
$$
这是六维多项式向量，Z0准确是simple无穷远。
裸 divided jets为 $V_i=V^{(i)}(A)/i!$。
令
$$
f=A^2(A-2)(A+6),\quad q_b=-f'/2,
$$
$$
s_b=54-24A-12A^2,\quad
r_{13}=6A^2+12A-32,\quad r_{23}=-4(A+1).
$$
这里$q_b$只指裸曲率交项，不是原Gram的q。

定义 $K_i(Z)=K(V_i,\mathcal V_A(Z))$，完整为
$$
\begin{aligned}
K_0&=fZ^3-q_bZ^2+5Z-(A+1),\\
K_1&=-2fZ^4+q_bZ^3+r_{13}Z^2+5(A+1)Z-1,\\
K_2&=fZ^5+q_bZ^4+s_bZ^3+r_{23}Z^2+5Z,\\
K_3&=-q_bZ^5+r_{13}Z^4+r_{23}Z^3-8Z^2,\\
K_4&=5Z^5+5(A+1)Z^4+5Z^3.
\end{aligned}
\tag{4}
$$
这些逐项是同一固定K的裸配对，不是换过的核。
特别
$$
\boxed{r_{13}+s_b/2=-5.}
\tag{5}
$$
后面真实N4的常数消项正使用(5)。

按前篇定义
$$
N_A=V_3-a_0V_0-a_1V_1-a_2V_2,\qquad
a_2=-q_b/f,
$$
其完整原正交恒等式还给
$$
K_3-a_0K_0-a_1K_1-a_2K_2=\rho_A Q/(2f^3).
\tag{6}
$$
(6)保完整二次模数，不只在两根代入。

## 3. 实际K0的norm支付，保全部二次误差

首一除法固定
$$
K_0=k_0+k_1Z+QH_0.
$$
置
$$
\mathsf N=k_0^2-\beta k_0k_1+\gamma k_1^2.
\tag{7}
$$
这是一条纯A有理函数，起初不反它。

前篇的精确两个费用是
$$
e_s=Z_B+Z_C+\beta=(e_B-e_C)/(Z_B-Z_C),\qquad
e_p=Z_BZ_C-\gamma=Z_Be_s-e_B.
$$
因此字面
$$
\begin{aligned}
K_0(Z_B)K_0(Z_C)-\mathsf N
={}&k_0k_1e_s+k_1^2e_p\\
&+e_BH_0(Z_B)(k_0+k_1Z_C)
+e_CH_0(Z_C)(k_0+k_1Z_B)\\
&+e_Be_CH_0(Z_B)H_0(Z_C).
\end{aligned}
\tag{8}
$$
右边有 $J+(\nu)$ 的完整原标签，其平方属于J。

实际u/v与不同支撑、旧尺度分别支付 $K_0(Z_B),K_0(Z_C)$：
$$
u=\sigma\gamma_A\gamma_B\ell_A(B)^5K_0(Z_B)=1,\qquad
v=\sigma\gamma_A\gamma_C\ell_A(C)^5K_0(Z_C)=t.
$$
故 $\mathsf U=K_0(Z_B)K_0(Z_C)$ 为旧物理单位。
若(8)记为 $\mathsf U-\mathsf N=\varepsilon_{\mathsf N}$，
则
$$
\mathsf N\,
\mathsf U^{-1}(1+\varepsilon_{\mathsf N}\mathsf U^{-1})-1
=-\varepsilon_{\mathsf N}^2\mathsf U^{-2}\in J,
\tag{9}
$$
并保旧 $\mathsf U^{-1}$ 的普通逆误差。
这才支付纯A的mathsfN；没有反未知norm或舍去它的零纤维。

## 4. 四个实际二次余商和比值的全部普通桥

仅在(9)后定义
$$
U_0(Z)=(k_0-\beta k_1-k_1Z)/\mathsf N.
$$
完整
$$
K_0U_0=1+QC_0,\qquad C_0=H_0U_0-k_1^2/\mathsf N.
\tag{10}
$$
固定三次普通除法：
$$
K_iU_0=A_i+B_iZ+QH'_i,\qquad i=1,2,
$$
$$
(K_4-5K_2/f)U_0=A_4+B_4Z+QH'_4.
\tag{11}
$$
所有Ai/Bi/Hi均为该首一除法的实际余式/商，
分母只含f、rhoA和本篇已付mathsfN。

记
$$
\mathsf L=A_1,\quad \mathsf H=A_2,\quad
\mathsf J=B_2,\quad \mathsf J_4=B_4.
$$
若把前篇K1的余式写为 $l_0+l_1Z$，则
$$
B_1=(l_1k_0-l_0k_1)/\mathsf N.
\tag{12}
$$
前篇的完整w/r与两个Q余商给 $B_1\in J+(\nu)$，
不是仅从位置点集判断它为零。

对i1/2/4，令 $\widetilde K_4=K_4-5K_2/f$，
其余 $\widetilde K_i=K_i$。
(10)–(11)给字面
$$
\widetilde K_i-K_0(A_i+B_iZ)
=Q\{K_0H'_i-\widetilde K_iC_0\}.
\tag{13}
$$
所以在每个真实P=B,C，
$$
\frac{\widetilde K_i(Z_P)}{K_0(Z_P)}
=A_i+B_iZ_P+
e_P\,\frac{K_0H'_i-\widetilde K_iC_0}{K_0}(Z_P).
\tag{14}
$$
这明确保原误差的所有操作数与实际K0逆。
精确nu0商中，K1/K0同值mathsfL；其余两比值的差为
mathsfJ或mathsfJ4乘 $Z_B-Z_C$。
整个J则始终保(14)的费用和(12)。

## 5. 真实交边的纯A函数，不反该函数

令
$$
\mathcal K(Z,W)=K(\mathcal V_A(Z),\mathcal V_A(W)).
$$
先按Q(Z)、再按Q(W)做固定首一除法，完整余式是
$$
c_{00}+c_{01}(Z+W)+c_{11}ZW.
$$
因同一原曲线各点自极为零，$\mathcal K(Z,Z)=0$字面成立，
所以
$$
c_{00}=\gamma c_{11},\qquad 2c_{01}=\beta c_{11}.
$$
保实际余商 $\mathcal A,\mathcal B$：
$$
\mathcal K(Z,W)
=c_{11}\{\gamma+\beta(Z+W)/2+ZW\}
+Q(Z)\mathcal A+Q(W)\mathcal B.
\tag{15}
$$
置纯A函数
$$
K_\times^*=-c_{11}\Delta_Z/2,\qquad
\boxed{\mathsf E=fK_\times^*/\mathsf N.}
\tag{16}
$$
E头本身尚未付款。
实际交边费用准确为
$$
\mathcal K(Z_B,Z_C)-K_\times^*
=c_{11}(\beta e_s/2+e_p)
+e_B\mathcal A(Z_B,Z_C)+e_C\mathcal B(Z_B,Z_C).
\tag{17}
$$

令 $\lambda$ 是原A参数的一阶单位，定义实际旧尺度
$$
\tau_*=\kappa\lambda^2.
\tag{18}
$$
这里没有设κ1、没有选择lambda根或新物理曲线。
由 $p=\sigma\gamma_A^2\lambda^2f$、zκp和实际u/v，
整环准确有
$$
z\ell\,K_0(Z_B)K_0(Z_C)
=t\tau_*f\,\mathcal K(Z_B,Z_C).
$$
故
$$
\begin{aligned}
\mathsf N\{z\ell-t\tau_*\mathsf E\}
={}&z\ell\{\mathsf N-K_0(Z_B)K_0(Z_C)\}\\
&+t\tau_*f\{\mathcal K(Z_B,Z_C)-K_\times^*\}.
\end{aligned}
\tag{19}
$$
右边由(8)、(17)完整返回 $J+(\nu)$。
定义实际
$$
\varepsilon_\ell=z\ell-t\tau_*\mathsf E.
$$
(19)给它的ordinary来源，没有反ell或E。

## 6. 原germ前三阶、两个低位置关系及其费用

把原germ写为
$$
W(\epsilon)=
(\gamma_A+\gamma_1\epsilon+\gamma_2\epsilon^2+\gamma_3\epsilon^3+\cdots)
V(A+\lambda\epsilon+\mu\epsilon^2+\eta_3\epsilon^3+\cdots).
$$
只为写系数，定义真实
$$
\alpha=\gamma_1/(\gamma_A\lambda),\quad
r=\mu/\lambda^2,\quad
\beta_1=r+\alpha,\quad
\beta_0=\gamma_2/(\gamma_A\lambda^2),\quad
\zeta=\eta_3/\lambda^3.
$$
这些不是自由新增的物理参数。
有
$$
W_1=\gamma_A\lambda(V_1+\alpha V_0),\qquad
W_2=\gamma_A\lambda^2(V_2+\beta_1V_1+\beta_0V_0).
\tag{20}
$$

取 $L_q=q_b/f$。
精确nu0中由真实w=q0得
$$
\alpha_*=-\mathsf L,\qquad
\beta_{1*}=(L_q-\mathsf L)/2,\qquad
r_*=(L_q+\mathsf L)/2.
\tag{21}
$$
这三条的未取商费用不是省略的：
由(14)的i1在B点，
$$
\alpha+\mathsf L=
w/\lambda-B_1Z_B
-e_B\{K_0H'_1-K_1C_0\}(Z_B)/K_0(Z_B),
$$
而实际原q配对给
$$
\beta_1-\beta_{1*}=(\alpha+\mathsf L)/2-q/(2p\lambda),\qquad
r-r_*=(\beta_1-\beta_{1*})-(\alpha+\mathsf L).
\tag{22}
$$
w与q都有前篇的实际nu倍数及原五步低源费用。

同一Gram的sA行进一步准确给
$$
\beta_0=\frac{s_A}{2p\lambda^2}-\frac{s_b}{2f}
-\beta_1L_q+\beta_1^2.
$$
定义
$$
\beta_{0*}=\frac{S_A}{2z\tau_*}-\frac{s_b}{2f}
-\frac{L_q^2-\mathsf L^2}{4},
$$
则
$$
\beta_0-\beta_{0*}
=(\beta_1-\beta_{1*})(\beta_1+\beta_{1*}-L_q).
\tag{23}
$$
所有逆都是已付p、f、lambda、κ，不反SA。

实际低比值由(20)、(14)得精确nu0身份
$$
H_B-H_C/t=\tau_*\mathsf J(Z_B-Z_C).
$$
定义
$$
\varepsilon_2=H_B-H_C/t-\tau_*\mathsf J(Z_B-Z_C).
\tag{24}
$$
(14)、(22)逐乘给它的全部有限来源。
例如V0项在B/C比值差中严格消去；
V1项含 $B_1(Z_B-Z_C)$ 及i1的两e费用，
V2项含i2的两e费用。
所以 $\varepsilon_2\in J+(\nu)$，没有从商中直接宣布零。

## 7. 纯A的四Gram见证与两头共同cover

定义
$$
\mathsf C=\frac{s_b}{f}
+\frac{(L_q-\mathsf L)^2}{2}
-2\mathsf H+\beta\mathsf J,
$$
$$
\boxed{\mathsf D
=\Delta_Z\mathsf J^2+2\mathsf E\,\mathsf C+\mathsf E^2.}
\tag{25}
$$
这是纯A函数，不涉及κ或trace自由坐标。

在精确nu0原商，取裸几何基
$$
V_0,\quad V_2+\beta_{1*}V_1,\quad
\mathcal V_A(Z_B)/K_0(Z_B),\quad
\mathcal V_A(Z_C)/K_0(Z_C).
$$
这里缩放B/C只是为计算同K的Gram行列式，不是重设原trace权。
其Gram的四个角为 $0,f,1,1$，B/C交项为mathsfE/f，
第二行的两个simple项为
$$
\mathsf H+\mathsf JZ_B+\beta_{1*}\mathsf L,\quad
\mathsf H+\mathsf JZ_C+\beta_{1*}\mathsf L,
$$
第二对角为
$$
s_b+f(L_q^2-\mathsf L^2)/2.
$$
完整四阶行列式正是(25)。

回实际 $W_0,W_2,W_B,W_C$，
其单位列尺度依次为
$$
\gamma_A,\quad \gamma_A\lambda^2,\quad
1/(\sigma\gamma_A),\quad t/(\sigma\gamma_A).
$$
W2中的beta0 V0是行列式1的列加法，故准确
$$
\boxed{\mathcal G=t^2\tau_*^2\mathsf D}
\quad\text{在精确nu0商中。}
\tag{26}
$$
实际未取nu商时，令
$$
\varepsilon_G=\mathcal G-t^2\tau_*^2\mathsf D.
$$
把四Gram的实际条目按(14)、(17)、(22)–(24)
逐项做行列式有限乘法差，即给 $\varepsilon_G\in J+(\nu)$。
因此 $\varepsilon_G^2\in J$。

若 $u_G\mathcal G=1+e_G$ 是前篇实际ordinary逆，
则本篇mathsfD的一个完整逆见证为
$$
t^2\tau_*^2u_G(1+\varepsilon_Gu_G),
$$
乘积减1为
$$
e_G(1+\varepsilon_Gu_G)-\varepsilon_G^2u_G^2\in J.
\tag{27}
$$
所以mathsfD确在整个J中付成单位。
这不是从定义环境一个非零值或泛型rank取得逆。

由字面的(25)有
$$
\boxed{
1=\frac{\mathsf E+2\mathsf C}{\mathsf D}\,\mathsf E
+\frac{\Delta_Z\mathsf J}{\mathsf D}\,\mathsf J.
}
\tag{28}
$$
这里系数只依赖A和本面已经普通支付的纯A支持。
把mathsfD逆换回(27)即接原理想全部标签。
结论只是 $(\mathsf E,\mathsf J)=(1)$；
E0或J0都是完整保留的图，不能倒任一单头。
它也不宣称纯A全部必要曲线已经排空。

## 8. 真四阶N系数与全部原操作数

实际高行继续
$$
T_3=(-q+a_{13}\epsilon+a_{23}\epsilon^2;u_3;v_3),
$$
$$
T_4=(-a_{13}-s_A/2+a_{14}\epsilon+a_{24}\epsilon^2;u_4;v_4).
\tag{29}
$$
T4常数由同一曲线的完整自极系数
$2K_{04}+2K_{13}+K_{22}=0$ 给出，不是任意自由取值。
所有高配对保持实际W3/W4。

原二次N的完整四阶系数是
$$
\boxed{N_4=B_N(T_0,T_4)+B_N(T_1,T_3)+N(T_2).}
\tag{30}
$$
精确nu0像仍有 $T_1=-2p\epsilon$，不能将它删除。
沿前篇完整梯度直接得到
$$
B_N(T_0,T_4)
=(V/2+bs\,k/t)(a_{13}+s_A/2)+bk(u_4-v_4/t),
$$
$$
B_N(T_1,T_3)=2z(F+z)a_{13}.
\tag{31}
$$
完整旧N2为
$$
\kappa N_2=-2z^2(F+z)-zV/2+bkT.
\tag{32}
$$
所以不反F的普通组合是
$$
\begin{aligned}
N_4+\kappa a_{13}N_2/z
=N(T_2)+Vs_A/4
+bk\left\{u_4-v_4/t+\frac{s\,s_A}{2t}
+\frac{H_B-H_C/t}{z}a_{13}\right\}.
\end{aligned}
\tag{33}
$$
(33)保原N4和N2标签；其高a13项完整抵消，不只在某个根试算。

为使N(T2)完全可审，设 $Y=\kappa T_2$，在真实even子代数
$\eta_A=\epsilon^2/\kappa$ 中 $\tau\eta_A=1,\eta_A^2=0$。
实际
$$
Y=(z+S_A\eta_A;H_B;H_C),\qquad
d=(M_2\eta_A;B;C),\qquad \tau Y=M_2.
$$
定义全部实际迹
$$
Q_2=az^2+2zS_A+bH_B^2+cH_C^2,\qquad
U_2=zM_2+bBH_B+cCH_C,
$$
$$
R_0=z^2+bH_B+ctH_C,
$$
$$
R_B=az+S_A+zH_B+cH_C\ell,\qquad
R_C=azt+tS_A+zH_C+bH_B\ell,
$$
$$
T_D=(az+S_A)R_0+zQ_2+bH_BR_B+cH_CR_C.
$$
于是从完整原N、未删D交项，有
$$
\boxed{
\mathcal N_2^\sharp:=\kappa^2N(T_2)
=\frac{z^2M_2+bBH_B^2+cCH_C^2-FQ_2}{2}
-M_2U_2+FM_2^2+\frac{T_D}{4}.
}
\tag{34}
$$
这里的mathcalN是原N在T2的值，不是原二阶系数N2；
两者在(30)–(33)严格区分。

## 9. 真实四阶germ的全部补偿与常数−5

令实际germ再有 $\eta_4,\gamma_4$。
保未约化的四阶展开
$$
\begin{aligned}
W_4=\gamma_A\lambda^4\{&
V_4+(3r+\alpha)V_3
+(r^2+2\zeta+2\alpha r+\beta_0)V_2\\
&+(\eta_4/\lambda^4+\alpha\zeta+\beta_0r
+\gamma_3/(\gamma_A\lambda^3))V_1
+\gamma_4/(\gamma_A\lambda^4)V_0\}.
\end{aligned}
\tag{35}
$$
它表明高germ费用没有被当作免费独立列。

原实际a13配对还给完整字面恢复
$$
\zeta=rL_q+\alpha^2/2+r_{13}/(2f)-\beta_0
-a_{13}/(2p\lambda^2).
$$
置
$$
\zeta_*=r_*L_q+\mathsf L^2/2+r_{13}/(2f)-\beta_{0*}
-a_{13}/(2p\lambda^2),
$$
则精确费用为
$$
\zeta-\zeta_*
=L_q(r-r_*)+(\alpha^2-\mathsf L^2)/2-(\beta_0-\beta_{0*}).
\tag{36}
$$
因此(35)的每个实际系数都可按(22)、(23)、(36)返回。

在B/C比值差中V0项字面消去，V1项由(12)–(14)给原费用。
(6)又将V3差改成 $-q_b/f$ 倍V2差，保两Q费用。
收合后，(5)恰给
$$
\begin{aligned}
&u_4-v_4/t+\frac{s\,s_A}{2t}
+\frac{H_B-H_C/t}{z}a_{13}\\
&\qquad=
\lambda^4\mathsf J_4(Z_B-Z_C)-\frac{S_AT}{2z\kappa^2}
\quad\text{在精确nu0原商中。}
\end{aligned}
\tag{37}
$$
a13和未知beta0在右边消去；未反T、SA或J4。

为保ordinary的具体对象，定义实际
$$
\begin{aligned}
\varepsilon_4={}&\kappa^2
\left\{u_4-v_4/t+\frac{s\,s_A}{2t}
+\frac{H_B-H_C/t}{z}a_{13}\right\}\\
&-\tau_*^2\mathsf J_4(Z_B-Z_C)+\frac{S_AT}{2z}.
\end{aligned}
\tag{38}
$$
它的有限原表达固定按以下顺序返回：
先用真实(35)，再用(36)、(23)、(22)，
再用(6)的完整两个Q费用，最后用(13)–(14)的i1/2/4余商。
每一步只作乘法差/幂差/已付逆差；其操作数均在(4)–(38)列全。
因此 $\varepsilon_4\in J+(\nu)$，没有只给一个未绑定的“误差为零”旗标。

## 10. 正乘消去实际κλ²的新高源相容

定义纯低量
$$
\mathcal T=\mathcal N_2^\sharp-S_Az(F+z),\qquad
D_H=H_B-H_C/t.
$$
(32)–(38)完整合成，给
$$
\mathcal T+bk\,\tau_*^2\mathsf J_4(Z_B-Z_C)
=\Theta_4-bk\,\varepsilon_4,
$$
$$
\Theta_4=\kappa^2N_4+
\kappa N_2\left(\frac{\kappa^2a_{13}}z+\frac{S_A}{2z}\right),
\tag{39}
$$
首先按精确nu0像解读。
若用未取nu商的实际源，另加第11节的绑定nu差。

将(39)乘mathsfJ，再用(24)，然后正乘tE并用(19)。
全部操作不反E或J，字面终端是
$$
\boxed{
\mathcal C_A
=t\mathsf E\mathsf J\,\mathcal T
+bk\,z\ell\,\mathsf J_4\,D_H.
}
\tag{40}
$$
它的完整显示返回为
$$
\begin{aligned}
\mathcal C_A={}&t\mathsf E\mathsf J\,\Theta_4
-bk\,t\mathsf E\mathsf J\,\varepsilon_4\\
&+bk\,t\tau_*\mathsf E\mathsf J_4\,\varepsilon_2
+bk\,\mathsf J_4D_H\,\varepsilon_\ell.
\end{aligned}
\tag{41}
$$
(41)给每个原高/低来源的实际乘子，
也说明κlambda²虽然参与证明，却不留在(40)的必要相容式中。

因此
$$
\mathcal C_A\in I+(m_{\rm raw},\nu_{\rm raw}),\qquad
\boxed{\mathcal C_A^2\in J.}
\tag{42}
$$
(40)保ell0、E0、J0以及J4或T为零的所有情形，
不能从一个乘积必要式擅自删除因子。
旧八even、原N4以外全部高P/N、位置pureA平方和原R(t,c)/pure-t仍保。

## 11. nu平方、低恢复、所有inverse与真实尺度的原返回

所有精确nu0显示值都用同一有限差算子绑定：
$$
\partial_\nu^0\left(\sum_{j=0}^NH_j\nu^j\right)
=\sum_{j\ge1}H_j\nu^{j-1}.
$$
对原完整N4，操作数固定为(30)，含(29)的真实T3/T4、
完整D/d/F/trace和原T1；原N2、N(T2)同样全部随动。
故
$$
N_4-N_4^0=\nu\,\partial_\nu^0N_4
$$
及其它源的相应式都有实际操作数。
它们接回(39)–(41)，给
$\mathcal C_A=C_I+\nu C_\nu$，
其中 $C_I$ 是I、mraw和nu平方标签的明确有限组合。
最后字面
$$
\mathcal C_A^2=C_I(\mathcal C_A+\nu C_\nu)+\nu^2C_\nu^2
\tag{43}
$$
保整个nu平方厚度。

前篇五低恢复的实际差完整保留：
$$
b+ct^3=2P_0,\quad
C-C_*=\{(1-2B)(b+ct^3)-E_0\}/(2ct),
$$
$$
\ell-\ell_*=-2\sigma_2N_0/(c^2t^4),\quad
r_{\rm G}-tw+s\nu=2\sigma_3P_1/(3ct^2),
$$
$$
w-\omega\nu=-\sigma_3E_1/(2V)
+c(t-C)(r_{\rm G}-tw+s\nu)/V.
$$
全部D/d/trace和真实高行同步回填。
每一步使用有限幂差、乘法差和已付双操作数逆差
$$
U^{-1}-U_*^{-1}=-(U-U_*)U^{-1}U_*^{-1}.
$$
本篇新mathsfN、mathsfD的inverse必须分别换成(9)、(27)的实际见证，
余逆来自前篇完整ordinary证明；不留下未知norm inverse。

原u规范只取同Gram $K_\sigma=K/u$。
P/N及其真实高系数乘 $u^{-3}$，mean乘 $u^{-2}$；
κ及真实lambda在(18)保留，没有裸设κ1或开平方。
$\nu^2=\nu_{\rm raw}^2/u^2$ 返回原平方理想，m商保mraw标签。
所有由K的齐次相对向量构造的式子同时保B/C无穷远。
本篇的pureA支持、两头cover和(42)仅属于原J范围；
未声称整个X0、m0或一般311完成，未注册任何新数学执行。
