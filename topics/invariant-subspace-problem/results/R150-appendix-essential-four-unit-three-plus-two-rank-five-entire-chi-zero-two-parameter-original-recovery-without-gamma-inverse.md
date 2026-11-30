# R150：整个chi零面的无Gamma逆两参数原恢复与完整八来源

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30 UTC。

纯手证明，数学程序执行0次。

本文处理原全单位rankH5、3+2图的整个
\[
\chi=0.
\]
由已经完成的 \((J_0,\chi)\) 普通覆盖，只在该面支付 \(J_0\)；
随后以原 \(H_o,L_o,\Delta\) 恢复K、D。
模型覆盖该面与Gamma0的交，不反Gamma，不选平方根，也不把所有奇jet设为0。

新增结论是完整的两参数必要原模型和相应来源。
本文不排空整个chi0，不启动或改动任何FIRST。

## 1. 原来源和已有普通单位

沿用：

- [一般p可逆完整P2/N2与十个V来源](R150-appendix-essential-four-unit-three-plus-two-rank-five-nonzero-curvature-full-second-jets-and-ten-linear-square-coordinate-sources.md)，最终blob **55bf28bad0786b0dc7196ff8bbbf23e1ea9c5ec8**；
- [整个t0的全部C39字段与原重数排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-zero-odd-jet-entire-C39-all-fields-original-multiplicities-ordinary-exclusion.md)，4016主提交 **f536a43c491339ceac2a9937316ec3ff723776b0**；
- 4020整个 \(v=p,\Delta=0\) 普通排除，主提交 **4b37f43d82e1de6630665d757e7fd70fa6f9461f**；
- [整个J0的chi零面由真实PB/EB十阶常数伴随排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-Jzero-chi-zero-true-PB-EB-ten-constant-adjugate-exclusion.md)，blob **a554c15f70f1025d21072ab808dda7547ffdfb48**，7217B；
- [一般Gamma非零恢复和完整N2平方系数](R150-appendix-essential-four-unit-three-plus-two-rank-five-gamma-nonzero-three-parameter-original-recovery-B-linear-source-and-full-Nsecond-coefficient.md)，blob **7623712be7e1c95b6a4c475a922ef311ec8eee32**。本篇仅用其中在反Gamma之前成立的原恒等式及其完整差，不用该开图的Gamma逆。

原定义是
\[
c=2x-1,\quad A=x^2-b/2-v,\quad p=x-b-v,\quad a=1-b.
\]
原p、A、c均已有普通单位来源。记
\[
f=2P_0,\qquad
J_0=c(1-x)-A,\qquad
\Gamma=2p(3x-1)-A.
\tag{1}
\]

由整个t0排除，t为原单位，真实Delta·t来源给
\[
\Delta\in I_{\rm original}.
\]
再由4020，原 \(v-p\) 为单位。

a554给准确普通覆盖
\[
1\in(I_{\rm original},J_0,\chi).
\tag{2}
\]
因此在整个chi0原商中存在普通J0逆。
这一步无需整个J0面已经排空，也无需Gamma0已排空。

## 2. 保A自由的P0恢复与全部误差

令
\[
\begin{aligned}
p_*&=xc^2-2(3x-2)A,\\
v_*&=2x^2c-2(3x-1)A,\\
b_*&=2x^2(3-4x)+6cA,\qquad a_*=1-b_*.
\end{aligned}
\tag{3}
\]
尚未取商时，真正原身份为
\[
\boxed{p-p_*=f,\quad v-v_*=f,\quad b-b_*=-2f,\quad a-a_*=2f.}
\tag{4}
\]
特别
\[
\boxed{v-p=xc-2A}
\tag{5}
\]
是由定义直接得到的恒等式；它没有f误差。

准确P0商中的参数是x、A。
实际所需定位仅为
\[
\boxed{\mathcal S_\chi=cA\,p_*\,J_0\,(xc-2A).}
\tag{6}
\]
p*由(4)及旧p单位支付；其它因子分别由旧c/A、(2)、旧v−p支付。
没有反x、1−x、3x−1、Gamma、D−1或任何尚未知的二参数首项。

## 3. 原K、D的两条准确普通差

保持原
\[
K=(1-x)D-F+A,\qquad
H_o=pxc+A(K-p/2),
\]
\[
L_o=c(2p-3x+2F)+2A(1+x-D),
\quad
\Delta=pAL_o-(2px-A)H_o,
\]
\[
\chi=-H_o/(pA).
\tag{7}
\]
本节的p还是真原p，尚未代入(3)。

定义
\[
\boxed{K_\chi=\frac p2-\frac{pxc}{A}.}
\tag{8}
\]
立即有完整原身份
\[
H_o=A(K-K_\chi),\qquad
\boxed{K-K_\chi=-p\chi.}
\tag{9}
\]

由F的定义直接展开
\[
L_o=2J_0D+c(2p-3x-2K+2A)+2A(1+x).
\]
在K=Kchi时，后面常数项是
\[
c(p-3x)+\frac{2pxc^2}{A}+6Ax.
\]
故定义
\[
\boxed{
D_\chi=
-\frac{Ac(p-3x)+2pxc^2+6A^2x}{2AJ_0}.}
\tag{10}
\]
于是完全准确地有
\[
\boxed{
L_o=2J_0(D-D_\chi)-2c(K-K_\chi).}
\tag{11}
\]
结合(7)(9)：
\[
\begin{aligned}
\Delta
&=2pAJ_0(D-D_\chi)
-A[2pc+2px-A](K-K_\chi)\\
&=2pAJ_0(D-D_\chi)+pA\Gamma\chi.
\end{aligned}
\]
这里 \(c+x=3x-1\)，所以括号确为Gamma。
因此
\[
\boxed{
D-D_\chi=\frac{\Delta-pA\Gamma\chi}{2pAJ_0}.}
\tag{12}
\]

(9)(12)在代P0前成立，完整保留Gamma·chi误差。
没有把它在chi0商中的零值误当成一般Gamma可逆。

## 4. 两参数偶坐标与实际分母

从现在起，在(8)(10)中取p=p*，并用(3)的v、b、a。
记相应的Kchi、Dchi仍为K、D。全部是x、A的实际有理函数。

随后依原定义恢复
\[
F=(1-x)D-K+A,\qquad h=D-a,
\]
\[
e=2xF-xp-(b+v)D-A,
\]
\[
k=-4A(F-p)-4(xp-A)D+2ce,
\]
\[
j=e-av-k,\qquad M=2F-ax-bD-e,\qquad s=M-ap-bh-j,
\]
\[
W=j-vh,\qquad Z_G=s-2ph.
\tag{13}
\]

这些是原E0/N0偶恢复。用同一F、D、p等原坐标先定义e0、k0时，真实误差是
\[
\boxed{e-e_0=-E_0/2,\qquad k-k_0=4N_0-cE_0.}
\tag{14}
\]
不存在相反号的E0约定。

此后把(3)(8)(10)代入(13)时，
每一项差由(4)(9)(12)(14)有限差商回到原来源。
所需分母仅为非零有理数及(6)的幂。
例如
\[
r_1r_2-r'_1r'_2=(r_1-r'_1)r_2+r'_1(r_2-r'_2),
\]
\[
u^{-1}-(u')^{-1}=-(u-u')/(uu')
\]
逐层给出全部普通误差，不使用无限展开或约化点集。

## 5. chi0只令w零，完整T1及平方坐标保留

原
\[
U=\ell-xw,\quad S=r-vw,\quad t=U/c
\]
满足
\[
\epsilon=S-2At=\frac{fw-\frac23P_1}{c},
\]
\[
\boxed{
w-\chi t=
\frac{N_1-UE_0/2-2wN_0-(K-p/2)\epsilon}{2pA}.}
\tag{15}
\]
因此在本篇完整低源商中
\[
\boxed{
w=0,\quad U=ct,\quad S=2At,\quad
q=(c-2A)t,\quad r=2At,\quad \ell=ct.}
\tag{16}
\]
这里只消去w。由于原A、c、t单位，U与S并没有消失。
更没有把T1或它的平方删去。

原P2恒等式可完整写成
\[
\begin{aligned}
P_2-2wP_1-\tfrac32f(h-w^2)
={}&3As+3(A-c/2)W\\
&+3pA(a-h)-9xp^2+3xU^2-3US.
\end{aligned}
\tag{17}
\]
令
\[
\mathcal E=AZ_G+(A-c/2)W+pAD-3xp^2,\qquad C_V=c(v-p).
\]
用a+h=D、U=ct、S=2At+epsilon，准确得
\[
\boxed{
\frac{P_2}{3}
=\mathcal E+C_Vt^2-ct\epsilon
+\frac23wP_1+\frac12f(h-w^2).}
\tag{18}
\]
这是保全部低源误差的原式，非仅在t平方非零处的值。

C_V由原c和v−p单位付款。因此定义
\[
\boxed{V_\chi=-\mathcal E/C_V.}
\tag{19}
\]
在已经准确恢复的低源商中
\[
t^2-V_\chi=P_2/(3C_V).
\]
取商前，(18)还保全部P1/f/epsilon误差，加上(13)(14)的偶恢复差。

## 6. 整个自由二次系数代数和十五真来源

令
\[
R_\chi=\mathbb Q[x,A,\mathcal S_\chi^{-1}],
\]
并在整个自由二次代数
\[
\boxed{\mathcal A_\chi=R_\chi[t]/(t^2-V_\chi)}
\tag{20}
\]
中形成原物理来源。
所有出现的有理函数分母均在(6)中；
Vchi没有在形成原式前倒置。

原五行精确为
\[
T_0=(p\varepsilon^2;1+v\delta),
\]
\[
T_1=(-2p\varepsilon+(c-2A)t\varepsilon^2;\ 2At\delta),
\]
\[
T_2=(p+(c-2A)t\varepsilon+s\varepsilon^2;\ h+j\delta),
\]
\[
T_B=(1+h\varepsilon^2;0),\qquad
T_{B1}=(v+2At\varepsilon+j\varepsilon^2;k\delta).
\tag{21}
\]
此处 \(\varepsilon^3=0,\delta^2=0\)，真实迹为
\[
\tau(z_0,z_1,z_2;y_0,y_1)=az_0+z_2+by_0+y_1.
\]
原D作用为
\[
\mathcal DZ=T_0(az_0+z_2)+T_2z_0+T_1z_1+
T_B(by_0+y_1)+T_{B1}y_0.
\]
原P、N、E仍为
\[
P(Z)=\tfrac12\tau Z^3-\tfrac32\tau Z\,\tau Z^2+(\tau Z)^3,
\]
\[
N(Z)=\tfrac12\tau((d-F)Z^2)-(\tau Z)\tau(dZ)
+F(\tau Z)^2+\tfrac14\tau(Z\mathcal DZ),
\]
\[
E=aT_0^2+2T_0T_2+T_1^2+bT_B^2+2T_BT_{B1}
-2\mathcal Dd-2d^2+4Fd,\quad d=\mathcal D1.
\tag{22}
\]
P/N在两条原jet曲线取系数，mean取五个真实位置。

十五标签固定为
\[
[P_0,P_1,P_2,P_B,P_{B1},
N_0,N_1,N_2,N_B,N_{B1},
E_0,E_1,E_2,E_B,E_{B1}].
\]
七个恢复零源是
\[
[P_0,P_1,P_2,N_0,N_1,E_0,E_1].
\]
八个剩余源是
\[
\boxed{[P_B,P_{B1},N_2,N_B,N_{B1},E_2,E_B,E_{B1}].}
\tag{23}
\]
它们均由(21)(22)给出实际x、A有理函数；
奇t系数为零的原因是完整原分级和已恢复零行，
不是选择t的一条平方根。

模型(20)保全部Vchi=0幂零纤维。
只有回到原图后，原t单位才支付Vchi及其实际分子的支持。
抽象Rchi中并未默认它是单位。

## 7. 三条B源的直接两参数表达

记
\[
Z=D^2-D+a/2.
\]
完整原B来源在一般图有w项，取本篇真实w0后准确变为
\[
\boxed{
P_B=(D-1)^3-\frac{3D-2}{2}b,}
\]
\[
\boxed{
\frac{E_B}{2}=D(2F-x)-M-Z,}
\]
\[
\boxed{
N_B=(F-x)Z+(1/2-D)M+\frac p2D+\frac s4.}
\tag{24}
\]
这三式均不含V；其它奇jet和完整原T1仍按(21)存在。
它们从原(22)取得，不是把一般节点换成只含偶坐标的自由模型。

取商前的完整差由原B公式
\[
P_B=P_{B,0}+\tfrac32(1-D)w^2,
\]
\[
E_B/2=E_{B,0}-cw^2/2-wU,
\]
\[
N_B=N_{B,0}+[x(3/2-D)-F/2]w^2+(3/2-D)wU-wS/2
\]
及(15)逐项返回；没有除w、D−1或其它节点头。

## 8. 完整N2和一条不反新头的原组合

从完整 \(B_N(T_0,T_2)+N(T_1)\) 出发，记
\[
N_{2,0}=(K+p)W+p[(x^2-A)h-xM]
+3p^2(x-F)-3p^3/2,
\]
\[
\mathcal R_\chi=c^2(x-F)+2Acx-4A^2.
\tag{25}
\]
一般恒等式中的准确Delta误差保为
\[
\boxed{
N_2=N_{2,0}+V\mathcal R_\chi+\frac{c}{pA}V\Delta}
\quad\text{在chi0低源商中}.
\tag{26}
\]
取商前还保chi的正幂以及(15)和(14)的完整原差。

结合原(18)，得到低源商内的普通源组合
\[
\boxed{
C_VN_2-\frac{\mathcal R_\chi}{3}P_2
=C_VN_{2,0}-\mathcal R_\chi\mathcal E
+\frac{cC_V}{pA}V\Delta.}
\tag{27}
\]
(27)没有反 \(\mathcal R_\chi\)。
最后Delta项是真原来源，既可用4016已付Delta，也可直接由
\(V=t^2\) 将原Delta·t源乘 \(cC_Vt/(pA)\)。

因此整个chi0图已给出三条(24)及(27)的实际两参数来源，
同时(23)的完整八源和全部十五标签仍可直接形成。
没有只挑这四条必要源宣称排空。

## 9. 普通范围和原尺度下降

本篇只用既成p、A、c、v−p单位及(2)在chi0面支付的J0。
所有关键取商前差已显示：

- P0的四条差(4)；
- K差(9)与D差(12)；
- 真E0/N0的两条差(14)；
- 原P1/N1的奇恢复(15)；
- 完整P2平方恢复(17)(18)；
- 真B节点的w误差及N2的Delta误差(26)(27)。

这些普通差把任何后继模型证书真实拉回
\((I_{\rm original},\chi)\)，而不是仅回到其radical。

原u/κ/η尺度与自由rho二次扩张沿既刊原模型保持两个基系数，
最终普通常数取1系数下降。
新的t二次扩张同样全保，不从一个选定根的关系推全图。

任意x、A并不因此自动给出原物理Gram实现；
原曲线、原Gram秩条件和其它完整物理约束仍是原问题的一部分。
本篇的结论是整个chi0的共同必要原恢复，不是存在断言。

完成内容是：

1. 整个chi0面上的J0原单位与无Gamma逆恢复；
2. K、D两条精确普通误差；
3. 完整两参数自由二次模型及十五来源；
4. 真PB/EB/NB及完整N2的可用两参数表达。

整个chi0、一般3+2和普通ISP仍未完成。没有新数学执行。
