# R150：311 整交差平方零层的真实四框、五 conic 位置输入与无新头的全 P 反演

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：纯手证明。数学程序、import、AST、pilot、因式及新 FIRST 均为 0。  
版本说明：本文从已完成手核但因临时环境重置而丢失的草稿恢复；这是新的完整文本，不冒称恢复了旧稿字节或旧哈希。恢复同时纳入已确认的显示修订和 triple mean 的逐项推导。

## 1. 原范围、已付单位与本篇结论

令 I 为原 essential-four、rank H5、支撑 3A+B+C 的完整 ordinary 理想。
保留原固定 K、真实三 jet、两个真实 simple 点、十六个最高系数、
十一个二次系数、五条 mean、物理幅度、实际位置与全部定义条件。

本篇只在
$$
\delta=r-\frac vu w,\qquad
\mathcal D=\kappa\delta^2,\qquad J=I+(\mathcal D)
\tag{1}
$$
上工作。没有把交差平方零层换成 delta=0 的约化层。

原 kappa、b、c、u、v、Delta=u-v 的普通逆沿同一原图保留。
4224 在整个 J 上支付 m、p；4243 在整个 J 上支付 ell。
这些付款均使用已刊原证书的实际乘子，不新设自由逆。
V、Xi、det Gpr 以及位置矩阵的某一个子式在本篇都没有被支付为单位。

固定原来源：

- e75f291baea3e8b5fa317966a8672289845d81d4：一般 311 的原有限代数、D/P/N/mean。
- 1a017ad5a62b261bcbdd01492a5f1ed74cc11035：同一十五低源、三个 minor 左逆及六低源双向恢复。
- 221bc7ba591aa206e6add3cd81f4ec57f793e388：4224，整个交差平方零层的 m、p 付款及完整 odd 一次费用。
- fc7dc8a0d781063430e1769645f368a0bfd91000：4243，整个 Jell 的原 ordinary 排除及整个 J 上的 ell 普通逆。
- 41bd73baad1e0ae21531f8472adc2e853e61c39b：4228，一般 311 的 BN 系数单位、实际 Hermite 右逆、三重 A 的完整 mean 留数。
- 303ee02c675847995792a0c174d2312b88bd181c：原固定 K。
- f6e1c09663e80c1145437984568d85dfc3dacc38：仅引用通用 conic 与 Rf 的定义；其四邻付款不迁入本篇。

本篇给出三个相容的新接口：

1. 全 J 上的真实四维非退化框、完整 BN 首两行及 N3–N5/P3 的实际高 jet 原来源；
2. 首 jet 的完整五 conic 族、全部 9×5 位置矩阵和 126 个子式，以及这些位置源的整个平方理想回到 J；
3. 不反 V 或 Xi 的真实 P 正常方向，和原十六个 P 系数的完整有限隐函数反演。

固定模 3 见证证明一个相应位置子式在正确首 jet 支持上非零。
本文不由此声称全部子式互素、位置零维或整个 J 为空。
4233 的全 20 子式/S81 冻结尾和 4215 的未返 Euclid 尾均未使用。

## 2. 同一实际代数、原五行与全部形式

原代数和 trace 是
$$
\mathscr A=R[\epsilon]/(\epsilon^3)\times R\times R,\qquad
\tau=(a,0,\kappa;b;c),\qquad a+b+c=1.
\tag{2}
$$
a 可以为零。以下 e0=eA、e1=epsilon、e2=epsilon²、eB、eC
是这一个原代数的实际有序基。

保留完整五行
$$
\begin{aligned}
T_0&=(p\epsilon^2;u;v),\\
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s_A\epsilon^2;h_G;j_G),\\
T_B&=(u+w\epsilon+h_G\epsilon^2;0;\ell),\\
T_C&=(v+r\epsilon+j_G\epsilon^2;\ell;0).
\end{aligned}
\tag{3}
$$
因此
$$
G_{\rm pr}=
\begin{pmatrix}
0&0&p&u&v\\
0&-2p&q&w&r\\
p&q&s_A&h_G&j_G\\
u&w&h_G&0&\ell\\
v&r&j_G&\ell&0
\end{pmatrix}.
$$
对 X=(X0+X1 epsilon+X2 epsilon²;XB;XC)，
$$
\mathsf DX=(aX_0+\kappa X_2)T_0+\kappa X_1T_1+
 \kappa X_0T_2+bX_BT_B+cX_CT_C.
\tag{4}
$$
记
$$
\begin{gathered}
\boldsymbol d=\mathsf D1=(m+\nu\epsilon+d_2\epsilon^2;B;C),\\
m=\kappa p+bu+cv,\quad \nu=\kappa q+bw+cr,\quad z=\kappa p,\\
B=au+\kappa h_G+c\ell,\quad C=av+\kappa j_G+b\ell,\\
d_2=ap+\kappa s_A+bh_G+cj_G,\qquad
2F=am+\kappa d_2+bB+cC .
\end{gathered}
\tag{5}
$$
B、C 在(5)中是实际 mean 值；位置另用 x、y。

完整 P、N 和未除二 polar 固定为
$$
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N(X)=\frac12\tau((\boldsymbol d-F)X^2)
-\tau X\,\tau(\boldsymbol dX)+F(\tau X)^2+\frac14\tau(X\mathsf DX),
$$
$$
\begin{aligned}
B_N(X,Y)={}&\tau((\boldsymbol d-F)XY)
-\tau X\,\tau(\boldsymbol dY)-\tau Y\,\tau(\boldsymbol dX)\\
&+2F\tau X\tau Y+\frac12\tau(X\mathsf DY).
\end{aligned}
\tag{6}
$$
定义 HN 为 BN 的矩阵。因此 N(X)=X^t HN X/2，不是 X^t HN X。

完整 mean 为
$$
\boldsymbol e=aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2,
\qquad
\boldsymbol E=\boldsymbol e-2\mathsf D\boldsymbol d-2\boldsymbol d^2+4F\boldsymbol d.
\tag{7}
$$
十五个低标签是
(P0,P1,P2,PB,PC,N0,N1,N2,NB,NC,E0,E1,E2,EB,EC)，
特别 N2=BN(T0,T2)+N(T1)。

置
$$
S_2=bu^2+cv^2,\quad S_3=bu^3+cv^3,\quad
V=m^2-S_2/2,\quad M=bB+cC,\quad \Delta=u-v.
$$
直接原常数身份是
$$
\begin{aligned}
P_0&=m^3-\frac32mS_2+\frac12S_3,\\
E_0/2&=-V-zm-buB-cvC+2Fm,\\
N_0&=\frac12(bu^2B+cv^2C)+(F-z)V-m(buB+cvC)+bcuv\ell/2.
\end{aligned}
\tag{8}
$$
以下没有删掉 q、w、r、nu 的一次或平方费用。

## 3. 原 odd 恢复及实际四框

沿 4224 的同一三 minor 左逆，记其实际已定义多项式
Reta、Rk 和 qo、wo、ro、no。它们满足未取商身份
$$
\boxed{\begin{aligned}
\kappa q&=q_o\delta+R_\eta+zR_k,\\
w&=w_o\delta+uR_k,\qquad r=r_o\delta+vR_k,\\
\nu&=n_o\delta+R_\eta+mR_k,\qquad R_\eta,R_k\in I .
\end{aligned}}
\tag{9}
$$
其实际父源是六低源稿的三个 qP/qE/qN、P0 和 E0/N0 恢复差。
没有反单个 minor。于是任意两个 odd 坐标的乘积都按(9)有限展开回到 J，
但各个 odd 坐标只回到 I+(delta)，不能删掉其一次厚度。

令实际 ambient 五列为 U0,U1,U2,UB,UC。
保持其原共同尺度
$$
U^{\mathsf T}KU=G\,G_{\rm pr},\qquad G=\sigma\gamma^2,
\qquad \widehat K=K/G,\qquad \widehat Q(X)=U^{\mathsf T}\widehat KX.
\tag{10}
$$
G 是原已付单位，不是新的 Gram 参数。
于是 Qhat(Uj)=Tj。
下面的 Gram 行列式均用 Khat；若用 K，则乘相应 G 的正幂。

真实四框 (U0,U1,UB,UC) 的矩阵为
$$
G_4=
\begin{pmatrix}
0&0&u&v\\
0&-2p&w&r\\
u&w&0&\ell\\
v&r&\ell&0
\end{pmatrix},
\qquad
d_4=(ur-vw)^2-4puv\ell
=\frac{u^2}{\kappa}\mathcal D-4puv\ell.
\tag{11}
$$
若 ep、eu、ev、eell 是各已刊普通逆，则
ed4=-ep eu ev eell/4 给
$$
1-e_{d_4}d_4
=1-(pe_p)(ue_u)(ve_v)(\ell e_\ell)
+\frac{e_pe_ue_ve_\ell u^2}{4\kappa}\mathcal D.
\tag{12}
$$
第一项按四个旧逆误差逐次展开。因此 d4 在整个 J 上普通可逆。

前三 jet 的 Gram 是
$$
G_3=\begin{pmatrix}0&0&p\\0&-2p&q\\p&q&s_A\end{pmatrix},
\quad \det G_3=2p^3,
$$
$$
G_3^{-1}=
\begin{pmatrix}
-s_A/p^2-q^2/(2p^3)&q/(2p^2)&1/p\\
q/(2p^2)&-1/(2p)&0\\
1/p&0&0
\end{pmatrix}.
\tag{13}
$$
故前三 jet 在同 J 中也非退化；这不支付五阶 det Gpr。

记
$$
J_2=h_G/u-j_G/v,\qquad
n=J_2U_0-\frac puU_B+\frac pvU_C,
$$
$$
n^\circ=n-\frac{\delta q}{2pv}U_0+\frac{\delta}{2v}U_1 .
$$
从原五行直接得到
$$
\begin{gathered}
\widehat K(n,U_0)=\widehat K(n,U_2)=0,\qquad
\widehat K(n,U_1)=p\delta/v,\qquad
\widehat K(n,n)=-2p^2\ell/(uv),\\
\widehat K(n^\circ,U_j)=0\quad(j=0,1,2),\qquad
\boxed{\widehat K(n^\circ,n^\circ)=\frac{p\,d_4}{2u^2v^2}.}
\end{gathered}
\tag{14}
$$
(14)保全部 delta 一次和二次项，不把 n 先当作正交列。
最后一项由(12)(13)支付，给真实四维非退化子空间及其秩二正交补。

## 4. 完整 BN 首两行及其原费用

定义
$$
\Xi=(m+z)(F-z/2)-mM-aV+\frac12bc(u+v)\ell,\qquad
\Lambda=-V/2,
$$
$$
L(X)=\Delta X_0+vX_B-uX_C,\qquad
\chi_o=\kappa\{(buw+cvr)/2-m\nu\}.
\tag{15}
$$
本篇没有支付 Xi、Lambda 或 chi_o。

定义已经带全部原低源的线性形式
$$
B_0(X)=\frac{2N_0}{\Delta}(X_B-X_C)
+E_0\left[
\frac{2a-1}{4}X_0+
\frac{(av-z)X_B-(au-z)X_C}{2\Delta}
+\frac{\kappa}{2}X_2\right].
$$
完整(6)逐坐标给
$$
\boxed{B_N(T_0,X)=\Lambda X_0-\frac{\Xi}{\Delta}L(X)+B_0(X)+\chi_oX_1.}
\tag{16}
$$
这可按五个实际坐标分别核：epsilon² 系数为 kappa E0/2，
epsilon 系数为 chi_o，两个 simple 系数分别为
$$
-\frac{v\Xi}{\Delta}+\frac{2N_0}{\Delta}
+\frac{av-z}{2\Delta}E_0,\qquad
\frac{u\Xi}{\Delta}-\frac{2N_0}{\Delta}
-\frac{au-z}{2\Delta}E_0.
$$
eA 系数是 Lambda-Xi+(2a-1)E0/4。
这些都是原 identity，不仅是零集上的等式。

另直接有
$$
\begin{aligned}
Z_\epsilon(X)
&=B_N(\epsilon,X)-\kappa(m-F-z)X_1\\
&=\kappa[(1-a)\nu+\kappa q/2]X_0-\kappa^2\nu X_2\\
&\qquad+b\kappa(w/2-\nu)X_B+c\kappa(r/2-\nu)X_C .
\end{aligned}
\tag{17}
$$
令
$$
\lambda_1=-2z(m-F-z),\qquad Z_o=q\epsilon^2+we_B+re_C.
$$
因 T1=-2p epsilon+Zo，
$$
\boxed{
F_1(X):=B_N(T_1,X)-\lambda_1X_1
=-2pZ_\epsilon(X)+qB_N(e_2,X)+wB_N(e_B,X)+rB_N(e_C,X).}
\tag{18}
$$
所有 BN 操作数都是原 actual 值，没有把它们固定后改变 Gram。

为使 delta 一次费用完全可追踪，把(9)代入(18)：
$$
F_1=\delta F_\delta+R_\eta F_\eta+R_kF_k.
\tag{19}
$$
其中
$$
\begin{aligned}
F_\eta(X)={}&-2p\kappa[(3/2-a)X_0-\kappa X_2-bX_B-cX_C]
+\kappa^{-1}B_N(e_2,X),\\
F_k(X)={}&-2p\kappa\{[(1-a)m+z/2]X_0-\kappa mX_2\\
&\qquad+b(u/2-m)X_B+c(v/2-m)X_C\}\\
&+(z/\kappa)B_N(e_2,X)+uB_N(e_B,X)+vB_N(e_C,X),
\end{aligned}
\tag{20}
$$
$$
\boxed{\begin{aligned}
F_\delta(X)={}&-2p\kappa\bigl[
((1-a)n_o+q_o/2)X_0-\kappa n_oX_2\\
&\qquad{}+b(w_o/2-n_o)X_B+c(r_o/2-n_o)X_C\bigr]\\
&+(q_o/\kappa)B_N(e_2,X)+w_oB_N(e_B,X)+r_oB_N(e_C,X).
\end{aligned}}
\tag{21}
$$
(21)的 X2 项与 XB 项之间明确是加号。

最后
$$
R_{11}:=N(T_1)+p\lambda_1
=-2pB_N(\epsilon,Z_o)+N(Z_o)
\tag{22}
$$
是完整 odd 二次式，按(9)回 J。
第一项的三个系数也都是 odd：
BN(epsilon,e2)=-kappa²nu、
BN(epsilon,eB)=b kappa(w/2-nu)、
BN(epsilon,eC)=c kappa(r/2-nu)。
因此没有把 BN(T1,T1) 的曲率主项误删。

## 5. 真高 N3–N5、P3 及 triple mean 的完整连接

置
$$
L_2=\Delta p+vh_G-uj_G=\Delta p+uvJ_2,
$$
$$
e_\lambda=N_2-B_0(T_2)-\chi_oq-R_{11}
=p(\Lambda-\lambda_1)-\frac{\Xi L_2}{\Delta}.
\tag{23}
$$
chi_o q 及 R11 的全部 odd² 费用由(9)返回，故 e_lambda 属于 J。
定义
$$
a_n=\frac{\Xi uv}{\Delta p},\qquad
\ell_n(X)=J_2X_0-pX_B/u+pX_C/v,\qquad
F_0(X)=B_0(X)+(e_\lambda/p)X_0+\chi_oX_1 .
$$
由(16)(23)字面得到
$$
\boxed{B_N(T_0,X)-\lambda_1X_0=a_n\ell_n(X)+F_0(X).}
\tag{24}
$$
其中 ell_n(Qhat(Y))=Khat(n,Y)，所以它保同一真实 ambient 列。

令 Omega(T)=sum Uj T^j 是实际局部 lift，Tj=Qhat(Uj)。
它允许非恒定 germ 权；此处不称 Omega 是五次。
真实自极给
$$
\begin{aligned}
k_3&=(T_3)_0+q,\\
k_4&=(T_4)_0+(T_3)_1+s_A/2,\\
k_5&=(T_5)_0+(T_4)_1+(T_3)_2.
\end{aligned}
\tag{25}
$$
在实际定义环它们为零；若以独立列书写，它们逐项是原 K 自极和定义误差。

记
$$
E_2^{\rm lin}(X)=B_N(T_2,X)-\lambda_1X_2 .
$$
完整二次卷积逐项给
$$
\boxed{\begin{aligned}
N_3-\lambda_1k_3
 &=a_n\ell_n(T_3)+F_0(T_3)+F_1(T_2),\\
N_4-\lambda_1k_4
 &=a_n\ell_n(T_4)+F_0(T_4)+F_1(T_3)+N(T_2)-\lambda_1s_A/2,\\
N_5-\lambda_1k_5
 &=a_n\ell_n(T_5)+F_0(T_5)+F_1(T_4)+E_2^{\rm lin}(T_3).
\end{aligned}}
\tag{26}
$$
这保 N(T2)、BN(T1,T3)、BN(T1,T4) 等全部项。

P 的三阶 Taylor 费用为
$$
E_{P3}=D^2P(T_0)[T_1,T_2]+\frac16D^3P[T_1,T_1,T_1],
\qquad P_3=DP(T_0)T_3+E_{P3}.
\tag{27}
$$
令 L5=2kappa E2lin-DP(T0)，则
$$
\boxed{\begin{aligned}
L_5(T_3)={}&2\kappa N_5-P_3-2\kappa\lambda_1k_5
-2\kappa a_n\ell_n(T_5)\\
&-2\kappa F_0(T_5)-2\kappa F_1(T_4)+E_{P3}.
\end{aligned}}
\tag{28}
$$
两个原低值为
$$
\boxed{\begin{aligned}
L_5(T_0)&=2\kappa N_2-2\kappa R_{11}-3P_0,\\
L_5(e_2)&=
2\kappa\Xi\left(1+\frac{2L_2}{\Delta p}\right)
+\frac{4\kappa e_\lambda}{p}
+\frac{\kappa E_0}{2}+\kappa^2E_2-2\kappa F_1(e_1).
\end{aligned}}
\tag{29}
$$

为固定(29)第二式的全部系数，这里列出原 triple mean 到最终式的逐项身份。
4228 的未除二 polar 合流式是
$$
B_N(e_0,T_0)+B_N(e_1,T_1)+B_N(e_2,T_2)
=(aE_0+\kappa E_2)/2 .
$$
因此
$$
2\kappa B_N(T_2,e_2)
=\kappa aE_0+\kappa^2E_2
-2\kappa B_N(T_0,e_0)-2\kappa B_N(T_1,e_1).
$$
又
$$
DP(T_0)e_2=3\kappa V,\quad
B_N(T_0,e_0)=\Lambda-\Xi+(2a-1)E_0/4,\quad
B_N(T_1,e_1)=\lambda_1+F_1(e_1).
$$
代入 L5 定义，得到
$$
L_5(e_2)=2\kappa\Xi-2\kappa V-4\kappa\lambda_1
+\kappa E_0/2+\kappa^2E_2-2\kappa F_1(e_1).
$$
最后
$$
e_\lambda/p=\Lambda-\lambda_1-\Xi L_2/(\Delta p),\qquad \Lambda=-V/2
$$
将前三项准确变为(29)所列两项。F1(e1) 的 odd² 费用没有删除。

## 6. 真实尺度、曲率支持与首 jet 的五 conic 族

原固定矩阵为
$$
K=
\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix},\qquad \det K=-25600.
$$
在 A 的有限图作同一 Sym5 平移，K_A=S_A^t K S_A，
(S_A)ij=binom(i,j)A^(i-j)。
这是原固定 K 的运输，不是自由 Gram。

记实际 ambient 二次型及其标量分拆
$$
C_{\rm amb}=KUH_NU^{\mathsf T}K,\qquad
\mu=G\lambda_1,\qquad E=C_{\rm amb}-\mu K .
\tag{30}
$$
因为 K 沿原五次曲线自极，v^tEv=v^tCambv=2G²N(Qhat(v))。
所以 E 的十一个曲线系数都是原完整 N 的正乘来源。

实际前三列写成
$$
\begin{aligned}
U_0&=\gamma E_0,\\
U_1&=\gamma\lambda(E_1+\beta_gE_0),\\
U_2&=\gamma\lambda^2(E_2+\alpha_gE_1+\delta_gE_0).
\end{aligned}
\tag{31}
$$
gamma、lambda 和 G 都是同一物理对象的旧单位。
由 K_A(E0,E0)=K_A(E0,E1)=0，准确有
$$
p=\frac{\gamma^2\lambda^2}{G}\,k(A),\qquad
k(A)=K_A(E_0,E_2)=A^2(A-2)(A+6).
\tag{32}
$$
若有独立列定义，(32)另加对应有限 Gram 差。
齐次原式是 S²T²(T-2S)(T+6S) 的同一单位倍数；
本 J 上 p 已付，因此 S=0 的 A 无穷远整面不在支持内。
这合法支付有限 A 图及 k(A)，包括所有相关厚度。
两个 simple 点仍允许无穷远，不反其倒数位置 x 或 y。

由(18)(30)(31)的实际配对，
$$
E(E_1+\beta_gE_0)
=\frac{G^2}{\gamma\lambda}
\operatorname{coef}\{F_1(\widehat Q(\,\cdot\,))\}.
\tag{33}
$$
右端按(19)精确属于 I+(delta)。

先固定 conic 系数的一个无歧义截面。
对六个标准列 E0,...,E5，定义
$$
S_{2j}=E_jE_j^{\mathsf T}\quad(0\le j\le5),\qquad
S_{2j+1}=\frac{E_jE_{j+1}^{\mathsf T}+E_{j+1}E_j^{\mathsf T}}2
\quad(0\le j\le4).
$$
于是 v^tSr v=T^r。令 cr=[T^r](v^tEv)，并置
Ebar=E-sum cr Sr。Ebar 是字面的 conic，减去的每项都有原 N 父标签。
令 beta=beta_g，r_i=[Ebar(E1+beta E0)]_i，i=1,...,5。
r0 字面为零，其余五项均属于 I+(delta)。

设
a*=Ebar04、b*=Ebar05、d*=Ebar25、e*=Ebar35、
c*=Ebar24-2beta b*。
对应的五 conic 族为
$$
\boxed{
\mathcal E_\beta(a_*,b_*,c_*,d_*,e_*)=
\begin{pmatrix}
0&0&0&0&a_*&b_*\\
0&0&0&0&-\beta a_*&-\beta b_*\\
0&0&-2a_*&-b_*+\beta a_*&c_*+2\beta b_*&d_*\\
0&0&-b_*+\beta a_*&-2c_*-2\beta b_*&-d_*&e_*\\
a_*&-\beta a_*&c_*+2\beta b_*&-d_*&-2e_*&0\\
b_*&-\beta b_*&d_*&e_*&0&0
\end{pmatrix}.}
\tag{34}
$$
这是完整五维族，没有反 a*、b* 或任何单头。

为明确普通误差，Ebar-Ebeta 的非零可能条目及其对称项为
$$
\begin{aligned}
(11)&=r_1,& (02)&=-r_1/2,\\
(12)&=r_2+\beta r_1/2,& (03)&=-r_2-\beta r_1/2,\\
(13)&=r_3+\beta r_2+\beta^2r_1/2,&
(22)&=-2r_3-2\beta r_2-\beta^2r_1,\\
(14)&=r_4,&(23)&=-r_4,\\
(15)&=r_5,&(33)&=-2r_5.
\end{aligned}
$$
其余条目字面为零。因此，连同固定截面，
$$
\boxed{E=\mathcal E_\beta(\eta)+E_{\rm err},\qquad
E_{\rm err}=E_I+\delta E_\delta,\quad E_I\in I,\quad
\eta=(a_*,b_*,c_*,d_*,e_*)^{\mathsf T}.}
\tag{35}
$$
这给出有限、显式的误差来源，不是由约化点集推测存在乘子。

## 7. 完整 9×5 位置矩阵与全部 126 个子式

把原 simple B、C 写成倒数位置 x、y：
$$
U_B=\Gamma_Bv_{\rm hom}(x,1),\quad
U_C=\Gamma_Cv_{\rm hom}(y,1),\qquad
f(T)=T^3-sT^4+\pi T^5,\quad s=x+y,\quad\pi=xy .
$$
这里 vhom(x,1)=(x5,x4,...,1)^t。
保 x=0 或 y=0；它们分别是 simple 无穷远。原 B-C 差支付 x-y。

令 nf=K_A inverse coef(f)。实际 U^t coef(f)=0，故 Camb nf=0。
由于 f3=1，(30)(35)第3行精确给
$$
\mu_*=-[\mathcal E_\beta(\eta)n_f]_3,\qquad
\mu-\mu_*=-[E_{\rm err}n_f]_3.
$$
定义
$$
\boxed{C_*(\eta)=\mathcal E_\beta(\eta)
-[\mathcal E_\beta(\eta)n_f]_3K_A,}
$$
$$
\boxed{C_{\rm amb}=C_*(\eta)+\Omega,\qquad
\Omega=E_{\rm err}-[E_{\rm err}n_f]_3K_A.}
\tag{36}
$$
Omega 仍属于 I+(delta)，没有删掉其一次项。

对 Cstar nf，第3行字面为零，第1行等于 -beta 倍第0行。
所以完整中心只须第0、2、4、5四行，反向无新逆。
原完整差商固定为
$$
\begin{aligned}
A_C&=K_A^{-1}C,\qquad d_l(T)=\sum_{r>l}f_rT^{r-l-1},\\
\mathcal R_f(C;T)
&=\sum_{l,j}(A_C)_{lj}d_l(T)T^j
-f(T)\sum_{j>l}(A_C)_{lj}T^{j-l-1}.
\end{aligned}
\tag{37}
$$
第二个减项必须保留。

五条 mean 与 trace 加 Rf 的0、1、2、3次系数普通双向。
为同时保(31)中的 lambda 尺度，可把4228的合流式写成
$$
\begin{aligned}
\operatorname{tr}(K_A^{-1}C_{\rm amb})
 &=\frac G2(aE_0+\kappa E_2+bE_B+cE_C),\\
\mathcal R_f(C_{\rm amb})
 &=\frac G2\bigg[
 A_E\frac fT+\kappa B_E\frac f{T^2}+\kappa C_E\frac f{T^3}
 -bxE_B\frac f{1-xT}-cyE_C\frac f{1-yT}\bigg],
\end{aligned}
$$
其中
$$
A_E=aE_0+\kappa E_2,\qquad
B_E=\lambda E_1+\lambda^2(\alpha_g-\beta_g)E_0,\qquad
C_E=\lambda^2E_0 .
$$
这直接由实际 U0/U1/U2 的 rank-one 留数计算得到：
f/T 系数是三个 BN 合流项之和；
f/T² 系数为
G lambda[BN(e1,T0)+BN(e2,T1)]
+G lambda²(alpha_g-beta_g)BN(e2,T0)；
f/T³ 系数为 G lambda² BN(e2,T0)。
所以没有默设 germ 尺度为1。

若 rj=[T^j]Rf(Camb)、rtr=trace(KinvCamb)，反向是
$$
\begin{aligned}
2r_0/G&=\kappa C_E,\\
2r_1/G&=\kappa(B_E-sC_E),\\
2r_2/G&=A_E-\kappa sB_E+\kappa\pi C_E,\\
2r_3/G&=-sA_E+\kappa\pi B_E-bxE_B-cyE_C,\\
2r_{\rm tr}/G&=A_E+bE_B+cE_C .
\end{aligned}
$$
前三行恢复 E0、E1、E2，只反旧 G、kappa、lambda。
最后两行以旧 b、c、x-y 恢复 EB、EC。
普遍最高项
[T4]Rf(C)=f5 trace(KinvC)-(Cnf)5
返回未列的第四次系数。
上述全部 f 的商都是显示因子所给多项式，在 x=0/y=0 也成立。

以 eta 的标准五列定义完整矩阵
$$
\boxed{\mathcal M(A,\beta,s,\pi)=
\left[\begin{array}{c}
(C_*(e_j)n_f)_{0,2,4,5}\\
\operatorname{tr}(K_A^{-1}C_*(e_j))\\
[T^0]\mathcal R_f(C_*(e_j))\\
[T^1]\mathcal R_f(C_*(e_j))\\
[T^2]\mathcal R_f(C_*(e_j))\\
[T^3]\mathcal R_f(C_*(e_j))
\end{array}\right]_{j=1}^5.}
\tag{38}
$$
全部九行保留。条目对 beta 至多一次。
K_A inverse 仅含固定有理分母，来自原 Sym5 运输。

由(36)(37)，M eta=rI+delta rdelta。
四个中心费用是 -Omega nf；trace/Rf 费用是原五 mean 减相应 Omega 项。

本篇使用4228的一般311原 BN 系数单位，不迁四邻 Omega_w。
准确地说，原4188证书 1=AI+pUp+qUq 和
$$
p=-\frac{B_{22}+2\kappa B_{11}}{2\kappa^3},\qquad
q=\frac{2B_{01}}{\kappa^2}+\frac{2(1-a)B_{12}}{\kappa^3}
$$
给固定线性泛函 LambdaC，使
1=AI+LambdaC(Camb)。
这里 Bij=BN(ei,ej)，并用原实际 Hermite 右逆把 Bij 写成 Camb 的线性配对。
其分母只含原 gamma、lambda、kappa 及原支撑差；旧原乘子保留。
故
$$
\boxed{1=\sum_j\Lambda_C(C_*(e_j))\eta_j+e_I+\delta e_\delta,\qquad e_I\in I.}
\tag{39}
$$
LambdaC 是已刊具体证书的实际泛函，不是新增未知线性形式。

对全部126个五行子集 J5，记 DeltaJ=det M_J。
令 uj=LambdaC(Cstar(ej))。伴随字面给
$$
\boxed{\Delta_J=u^{\mathsf T}\operatorname{adj}(M_J)r_J
+(e_I+\delta e_\delta)\Delta_J=I_J+\delta d_J,\qquad I_J\in I.}
\tag{40}
$$
每个 IJ、dJ 的有限来源由(35)–(39)固定给出。
因此任意两个子式满足
$$
\boxed{\kappa\Delta_J\Delta_L-\mathcal Dd_Jd_L
=\kappa\{I_J\Delta_L+\delta d_JI_L\}\in I.}
\tag{41}
$$
不把平方层误改成单个子式已属于 J。
本矩阵不是4233的 p0 两张固定 A 平面10×9输入。

## 8. 首 jet quartic、beta 的全头恢复与纯位置源

记真实 polars
$$
k_0(X)=K_A(E_0,v_{\rm hom}(X,1)),\quad
k_1(X)=K_A(E_1,v_{\rm hom}(X,1)),\quad
R_\beta(X)=k_1(X)+\beta k_0(X).
$$
deg k0 至多3；deg k1 为4，其最高头为 -2k，已由(32)付款。
原实际 Gram 给
$$
\boxed{R_\beta(x)=k_0(x)w/(\lambda u),\qquad
R_\beta(y)=k_0(y)r/(\lambda v).}
\tag{42}
$$
它们按(9)属于 I+(delta)，保全部一次费用。

令 qpos=X²-sX+pi，做固定首一短除
$$
k_0=A_0X+B_0+q_{\rm pos}H_0,\qquad
k_1=A_1X+B_1+q_{\rm pos}H_1 .
$$
本节 A0/B0/A1/B1 仅是余式系数，不是活动权或 germ。
原 x-y 逆给两余式
$$
r_1=A_1+\beta A_0=\frac{R_\beta(x)-R_\beta(y)}{x-y},\qquad
r_0=B_1+\beta B_0=\frac{xR_\beta(y)-yR_\beta(x)}{x-y}.
\tag{43}
$$
没有删降头或某个实际二次根。

由原 A-B/A-C 边、幅度和 u/v，
$$
\boxed{D_d=B_0^2+sA_0B_0+\pi A_0^2=k_0(x)k_0(y)}
\tag{44}
$$
是同图旧单位。定义
$$
W=B_0A_1-A_0B_1,\qquad
\beta_*=-\frac{(B_0+sA_0)B_1+\pi A_0A_1}{D_d}.
$$
四条两向身份全为字面：
$$
\boxed{\begin{aligned}
\beta-\beta_*&=\{(B_0+sA_0)r_0+\pi A_0r_1\}/D_d,\\
W&=B_0r_1-A_0r_0,\\
r_0&=B_0(\beta-\beta_*)-\pi A_0W/D_d,\\
r_1&=A_0(\beta-\beta_*)+(B_0+sA_0)W/D_d.
\end{aligned}}
\tag{45}
$$
不反 A0、B0、W 或某个新头。

把 beta 替成 beta*，并正乘
$$
\widehat M(A,s,\pi)=D_d\mathcal M(A,\beta_*,s,\pi).
\tag{46}
$$
所有条目都在 QQ[A,s,pi] 中，因为 M 对 beta 一次。
固定有限差商和(45)返回替换费。
令 Hpos 为 W 及 Mhat 的全部126个五阶子式生成的纯位置理想。
由(40)(41)(45)和 Dd 的原逆见证，
$$
\boxed{\mathcal H_{\rm pos}^{2}\subset J.}
\tag{47}
$$
这里包括 W 与子式以及子式之间的所有混合乘积。

完整位置支持保持
$$
k(A),\qquad s^2-4\pi,\qquad D_d(A,s,\pi),\qquad Q_{BC}(A,s,\pi),
\tag{48}
$$
其中
K_A(vhom(x,1),vhom(y,1))=-(x-y)²QBC。
QBC 只由4243的原 ell 普通逆、两幅度和 B-C 差付款。
不反 pi、V、Xi、det Gpr 或某个 minor。
有序位置恢复仍保整个首一 qpos(x)=0、y=s-x，两个共轭和全部 nil 均保。

## 9. 在正确首 jet 支持上的固定非零见证

本节只手算未局部化系数多项式的非零性，不执行矩阵程序。
取模3的 A=1、beta=0、s=0、pi=1。
原 K 的同一平移及其逆为
$$
K_1=\begin{pmatrix}
0&0&2&2&2&1\\
0&2&1&1&1&2\\
2&1&0&1&2&0\\
2&1&1&1&0&0\\
2&1&2&0&0&0\\
1&2&0&0&0&0
\end{pmatrix},\quad
J_1=\begin{pmatrix}
2&2&0&0&0&1\\
2&2&0&0&0&0\\
0&0&0&0&2&2\\
0&0&0&1&1&2\\
0&0&2&1&1&1\\
1&0&2&2&1&2
\end{pmatrix}.
\tag{49}
$$
两矩阵逐行相乘为单位矩阵。
此时 f=T³+T5，nf=(1,0,2,0,2,1)^t。

实际 polars 为
$$
\begin{aligned}
k_0(X)&=2X^3+2X^2+2X+1,\\
k_1(X)&=2X^4+X^3+X^2+X+2
=2(X+1)^2(X^2+1).
\end{aligned}
\tag{50}
$$
在完整 qpos=X²+1 上，k0 余式为2，k1 余式为0。
因此 beta*=0、W=0、Dd=1。
另 k=2、位置差平方=2、QBC=1，所以该点位于(48)的全部支持上。
它不是原全部物理源的解，也没有被用作物理解。

仍按 (a*,b*,c*,d*,e*) 排列五个 conic 系数。
直接乘(34)(49)给
(Ebeta nf)3=b*+d*+e*。
Cstar nf 的0、2、4、5行和完整 Rf(Cstar) 的 T3 行，准确组成
$$
\boxed{\begin{pmatrix}
2&1&0&0&0\\
2&0&2&1&0\\
1&0&2&0&2\\
0&0&0&1&2\\
0&0&2&0&2
\end{pmatrix}.}
\tag{51}
$$
最后一行使用完整(37)。
Rf(K)=f' 的 T3 系数为零；若 A=J1 Ebeta，则
$$
[T^3]\mathcal R_f(E_\beta)
=A_{10}+A_{21}+A_{32}+A_{43}-A_{34}-A_{45}=2c_*+2e_* .
\tag{52}
$$
这保了 -f superdiagonal 和的贡献。

沿(51)唯一的 b* 列展开，再沿 a* 列消去，
余三阶矩阵为
$$
\begin{pmatrix}1&1&2\\0&1&2\\2&0&2\end{pmatrix}.
$$
其 det 为2；两个交换符号抵消，原五阶 det 也是2模3。
因为 Dd=1，这也是 Mhat 的同一固定 minor 的值。
因此相应 QQ[A,s,pi] 多项式非零，并且在正确 W=0 支持上不恒零。
本节没有证明全126子式互素、位置有限或原图空。

## 10. 不反 V 或 Xi 的全 P 正常方向

本节甚至不需要 D0；只使用一般311已付的 kappa、b、c、u、v、Delta。
定义原代数中的实际向量
$$
e_*=\frac{2\epsilon^2}{3\kappa uv}
+\frac{2e_B}{3\Delta bu}-\frac{2e_C}{3\Delta cv}.
\tag{53}
$$
三个字面 moment 为
$$
\tau e_*=0,\qquad \tau(T_0e_*)=0,\qquad
\tau(T_0^2e_*)=2/3 .
$$
完整中央三次于是给
$$
\boxed{DP(T_0)e_*=1.}
\tag{54}
$$
没有取 P0 商，没有反 m、V、Xi 或 F。

这里改用直参数 primitive 五次查询
$$
\mathscr Q(T)=\widehat Q(\gamma v(T)),\qquad
\mathscr Q(0)=T_0,\qquad \deg\mathscr Q\le5.
\tag{55}
$$
它与§5的非恒定 germ lift 是同一物理曲线的两个明确不同查询。
若实际 lift 是
Omega(t)=gamma rho(t)v(psi(t))，rho(0)=1、psi(0)=0、psi'(0)=lambda，
则原 P 和 N 的有限系数运输分别为
rho(t)^3 P(mathscrQ(psi(t))) 和 rho(t)^2 N(mathscrQ(psi(t)))。
加上先前 Qhat 的 G 正幂尺度，这些有限三角变换的对角均为已付单位。
所以原16/11来源与(55)的16/11系数完整普通双向。
不能把非恒定 rho 的查询仍称作五次；以下只对(55)使用五次界。

定义五个实际线性坐标
$$
x_0=(\mathscr Q)_0,\quad x_1=(\mathscr Q)_1,\quad
M_Q=\tau\mathscr Q,\quad L_Q=\tau(T_0\mathscr Q),\quad
\eta_Q=\frac32\tau(T_0^2\mathscr Q).
\tag{56}
$$
它们都是同一个真实 K、同一五列给出的五次多项式。
令 VQ=LQ-z x0。原坐标从它们字面恢复为
$$
\boxed{\begin{aligned}
(\mathscr Q)_B&=\frac{2\eta_Q/3-vV_Q}{bu\Delta},\\
(\mathscr Q)_C&=\frac{uV_Q-2\eta_Q/3}{cv\Delta},\\
(\mathscr Q)_2&=\frac{M_Q-a x_0-b(\mathscr Q)_B-c(\mathscr Q)_C}{\kappa}.
\end{aligned}}
\tag{57}
$$
由 tau(T0 Q)=z x0+bu QB+cv QC 可逐项核验。
因此改变 eta、保持前四坐标不变的实际方向正是 e*。
这四个保留坐标仍带原 K、germ 与位置来源；没有把它们改成自由 simple 列。

令
$$
\eta_0=\frac32S_3,\quad y(T)=\eta_Q(T)-\eta_0,\quad
X_\perp(T)=\mathscr Q(T)-T_0-y(T)e_* .
$$
于是 y、Xperp 均在 (T)。这里不要求 DP(T0)Xperp 为零；后面的固定正常方向只用(54)。
在 R[T]/(T16) 中定义
$$
\mathcal F(T,Y)=P(T_0+X_\perp(T)+Ye_*)-P_0
=F_0(T)+F_1(T)Y+F_2(T)Y^2+F_3(T)Y^3 .
\tag{58}
$$
本节的 Fj 只指该固定三次在 Y 上的系数，与§4的线性 F1 无关。
有 F(0,0)=0、FY(0,0)=1。

固定从 y0=0 起做十五次形式替换
$$
y_{j+1}=y_j-\mathcal F(T,y_j)\pmod{T^{16}},
\qquad 0\le j<15,\qquad y_*=y_{15}.
\tag{59}
$$
这是有限多项式定义，不是执行程序。
因为 1-FY 属于 (T,Y)，每一步将误差的 T 阶数至少升1。
故 F(T,y*)=0 mod T16，且其常项为零。
它在任意含 nil 的底环中成立，不需要约化。

准确的有限差商为
$$
D_Y=F_1+F_2(y+y_*)+F_3(y^2+yy_*+y_*^2).
$$
其常项是1，故
$$
D_Y^{-1}=\sum_{j=0}^{15}(1-D_Y)^j\pmod{T^{16}}.
$$
两个方向均为字面：
$$
\boxed{\begin{aligned}
y-y_*&=D_Y^{-1}\{P(\mathscr Q)-P_0\}\pmod{T^{16}},\\
P(\mathscr Q)&=P_0+D_Y(y-y_*)\pmod{T^{16}}.
\end{aligned}}
\tag{60}
$$
因此原全部十六 P 源普通等价于：
P0、实际五次 y 的第1至5系数恢复，以及 y* 的第6至15十个高系数。
后十项为真实位置/列相容源，不是凭次数估计抛弃的系数。

这给实际 P 消列，无需 V 或 Xi 的任何头。
它没有删除原 primitive 五次 Q 的 K 表示：
恢复后仍须保(55)(56)的全部原六列/五次定义和实际支撑条件。

## 11. 同一 N、mean 与全部定义的有限回返

置
$$
\mathscr Q_*=T_0+X_\perp+y_*e_*,\qquad d_Y=y-y_* .
$$
完整二次型给
$$
\boxed{
N(\mathscr Q)=N(\mathscr Q_*)+
d_Y B_N(\mathscr Q_*,e_*)+d_Y^2N(e_*).}
\tag{61}
$$
因此在保(60)全部原 P 来源后，原 N0,...,N10
与(61)相应系数普通双向。
Qstar 可能在 T6 以后有形式项；本文只使用原 N0 至 N10，
没有把 Qstar 的任意更高系数免费升级为新原 N 标签。

为清楚保留实际 G/D/F 随动，设独立原列和 Gram 与真实代表之差为
DeltaU、DeltaG，并令
$$
\Delta D=\Delta G\,H_\tau,\qquad
\Delta\boldsymbol d=\Delta D\,1,\qquad
\Delta F=\tau(\Delta\boldsymbol d)/2 .
$$
所有差均由同一原定义父标签给出。
对任意 X、DeltaX，完整 N 的有限差为
$$
\begin{aligned}
N_{G+\Delta G}(X+\Delta X)-N_G(X)
={}&B_{N,G}(X,\Delta X)+N_G(\Delta X)\\
&+N_{\Delta G}(X+\Delta X).
\end{aligned}
\tag{62}
$$
这里 N 对 G 线性；最后一项必须包含改变后的整个 X+DeltaX。
对 P，固定原 tau 下的完整差是
$$
P(X+\Delta X)-P(X)
=DP(X)\Delta X+\frac12D^2P(X)[\Delta X,\Delta X]+P(\Delta X).
\tag{63}
$$

若 Tj 也以独立列书写，原 e 的完整差为
$$
\begin{aligned}
\Delta\boldsymbol e={}&
a(2T_0\Delta T_0+(\Delta T_0)^2)\\
&+2\kappa(T_0\Delta T_2+T_2\Delta T_0+\Delta T_0\Delta T_2)\\
&+\kappa(2T_1\Delta T_1+(\Delta T_1)^2)\\
&+b(2T_B\Delta T_B+(\Delta T_B)^2)
+c(2T_C\Delta T_C+(\Delta T_C)^2).
\end{aligned}
$$
乘法是原 dual 代数的乘法，不是把 A0/A1/A2 三坐标逐点相乘。
完整 mean 差为
$$
\begin{aligned}
\Delta\boldsymbol E={}&\Delta\boldsymbol e
-2\{D\Delta\boldsymbol d+\Delta D\,\boldsymbol d+
 \Delta D\,\Delta\boldsymbol d\}\\
&-4\boldsymbol d\,\Delta\boldsymbol d-2(\Delta\boldsymbol d)^2\\
&+4F\Delta\boldsymbol d+4\Delta F\,\boldsymbol d
+4\Delta F\,\Delta\boldsymbol d .
\end{aligned}
\tag{64}
$$
这保 A1 的全部交项及两 simple mean，不固定 d 或 F 来改变 G。

若 ambient 列另有定义误差，则
$$
\Delta\widehat Q=
G^{-1}\{(\Delta U)^{\mathsf T}KX+
U^{\mathsf T}K\Delta X+(\Delta U)^{\mathsf T}K\Delta X\}
$$
连同原 G 逆误差逐次展开。
Camb、中心、Rf 和所有高 jet 的差同样用各实际矩阵操作数有限展开。
没有将已经取商的规范零代表当成原定义证书。

## 12. 普通单位费用、全厚度和准确结论

文中每个 1/u 表示该原单位已刊的实际普通见证。
若其见证为 1-u eu=epsilon_u，则任意正整数 n 的完整回填为
$$
1-(ue_u)^n=\epsilon_u\sum_{j=0}^{n-1}(ue_u)^j.
\tag{65}
$$
因此每一处有限有理式均可先正清分母，再按(65)回到原普通理想。
本篇用到的分母只有：

- 同图原 kappa、b、c、u、v、u-v、G、gamma、lambda 与实际幅度/支撑差；
- 4224 在整个 J 支付的 m、p；
- 4243 在整个 J 支付的 ell；
- 由这些原见证和(11)–(14)支付的 d4、det G3、n°平方；
- 由(32)(42)(44)支付的 k(A)、D_d 及同一真实位置支持。

没有倒 V、Xi、chi_o、det Gpr、单个 conic 系数、单个位置 minor、
quartic 余式单头或某一个二次根。

其中仅在 J 而非 I 支付的单位，其 epsilon_u 本来就带 D 的明确父项。
在(35)–(45)使用时，D=kappa delta² 可并入 I+(delta) 的一次表示；
在最后(41)(47)回填时则保持完整平方厚度。

更一般地，若两个有限恢复量为
F=FI+delta Fd、H=HI+delta Hd，FI、HI 属于 I，则
$$
\kappa FH-\mathcal D F_dH_d
=\kappa(F_IH+\delta F_dH_I)\in I.
\tag{66}
$$
这就是整个 Hpos 平方理想的原返回，不依赖约化、幂零删除或点集空性。

本篇完成的结论是：

1. J 上的真实四框与前三 jet 均非退化，正交列 n° 有完整普通平方单位；
2. BN 的首两行、N3–N5 与 P3/triple mean 的连接有全原来源，包括 odd 一次层；
3. 首 jet 与原 conic 给完整五系数族、完整九行位置矩阵及全部126子式，
   经 beta 的全头恢复后，Hpos 的整个平方理想普通包含于 J；
4. 一个固定正确支持点证明其中一个必要位置多项式非零；
5. 原 P16 在真实五次查询上可用旧单位的固定正常方向完整反演，
   并与 N11、五条 mean、实际 K/germ/位置定义保持普通双向。

完整原图仍保其余所有物理源。
本文不宣称单个位置子式单位、位置有限或整个 J 普通排空。
没有数学执行，也没有提出或调用任何新的 FIRST。
