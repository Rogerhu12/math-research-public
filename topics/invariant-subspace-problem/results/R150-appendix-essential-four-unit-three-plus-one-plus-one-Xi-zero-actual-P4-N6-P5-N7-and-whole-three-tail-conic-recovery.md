# R150：整交差平方零的 Xi 面上，真实 P4/N6、P5/N7 与三条实际 tail-conic 系数的全图恢复

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro。日期：2026-12-01（UTC）。  
性质：纯手证明和静态文本；数学程序、import、AST、pilot、FIRST 与矩阵执行均为0。

## 1. 原图、已付单位和本篇新增来源

只在同一 general-trace、rank H5、真实3A+B+C的完整原理想 I 上工作。
记
$$
\delta=r-\frac vu w,\qquad
\mathcal D=\kappa\delta^2,\qquad
J_X=I+(\mathcal D,\Xi).
\tag{1}
$$
I 仍包含原P16/N11、五条mean、原K、全部实际尺度和germ定义。
保留整个delta平方零层；不改成delta零。

准确前置为：

- 4224，221bc7ba591aa206e6add3cd81f4ec57f793e388，
  整Dcal0的m/p及三个odd普通恢复。
- 4249，8bab52aa353788764ecad3a6fbb4451ecb689af5，
  实际四框、BN前两行、原G尺度与完整合流mean。
- 4259，079fd68f75fce0005bfe84f8b0aaee74b3b02d86，
  整Dcal0的V普通逆。
- 4262，0e8f4a10f27b28d2c22f8bcfbb205df8e3609dbd，
  完整N4/P2、L5、K5及两个真实头的普通单位理想。
- 4266，50eea3e6063ea276eaeda99f5ddf0fa5c8ca678f，
  六profile费用、七pure及最后Z消元。
- 4269，09459053b7a9176420d1ded73afd159bcf72b6c9，
  同一实际K的全部五Gram、完整高P/N输入和全部物理反向运输。
- 4240，82fb5d6efcf86eac28f4591acbe02a1a30d58bff，
  只引用§7–8的通用三conic投影与七行定义。
  该旧稿的ell0权恢复、normal自配对eta单位和四minor付款不迁入本篇。

本图已付kappa、m、p、u、v、u-v、V、ell和原实际germ尺度。
Theta5、det Gpr、Phi、normal自配对以及某个位置子式均不预付。

新增的实际原来源是P4/N6与P5/N7。
它们给两个旧单位头，三角恢复前两个真实tail系数。
第三个系数由原bare三阶Gram与中心给一个字面content逆，
无需旧ell0上的eta，也不选某个normal坐标。
所有恢复保一次delta误差；后文给精确反向的两个P行和全部平方厚度返回。
不宣称权底、位置或整个J_X有限或为空。

## 2. 原五行和完整低费用

采用
$$
\mathscr A=R[\epsilon]/(\epsilon^3)\times R\times R,\qquad
\tau=(a,0,\kappa;b;c),\qquad a+b+c=1.
$$
标准基为e0=eA、e1=epsilon、e2=epsilon平方、eB、eC。
实际五行是
$$
\begin{aligned}
T_0&=(p\epsilon^2;u;v),&
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s_A\epsilon^2;h;j),&
T_B&=(u+w\epsilon+h\epsilon^2;0;\ell),\\
T_C&=(v+r\epsilon+j\epsilon^2;\ell;0).
\end{aligned}
\tag{2}
$$
这里q是原odd坐标，不是4266的1-Z。
同一实际D为
$$
DX=(aX_0+\kappa X_2)T_0+\kappa X_1T_1+
 \kappa X_0T_2+bX_BT_B+cX_CT_C.
$$
写
$$
\begin{gathered}
d=D1=(m+\nu\epsilon+d_2\epsilon^2;B;C),\\
m=\kappa p+bu+cv,\quad z=\kappa p,\quad \nu=\kappa q+bw+cr,\\
B=au+\kappa h+c\ell,\quad C=av+\kappa j+b\ell,\\
d_2=ap+\kappa s_A+bh+cj=\tau T_2,\qquad
2F=am+\kappa d_2+bB+cC,\\
V=m^2-(bu^2+cv^2)/2,\quad \Delta=u-v.
\end{gathered}
\tag{3}
$$
特别d2等于实际tau T2，不能与归一后的kappa d2混名。

原完整三次、二次和未除二polar是
$$
P(X)=\tau X^3/2-3\tau X\,\tau X^2/2+(\tau X)^3,
$$
$$
N(X)=\tau((d-F)X^2)/2-\tau X\,\tau(dX)
 +F(\tau X)^2+\tau(XDX)/4,
$$
$$
\begin{aligned}
B_N(X,Y)={}&\tau((d-F)XY)-\tau X\,\tau(dY)-\tau Y\,\tau(dX)\\
&+2F\tau X\tau Y+\tau(XDY)/2.
\end{aligned}
\tag{4}
$$
BN(X,X)=2N(X)。HN始终是这个BN的矩阵。

旧odd回返逐项为
$$
\begin{aligned}
\kappa q&=q_o\delta+R_\eta+zR_k,\\
w&=w_o\delta+uR_k,\quad r=r_o\delta+vR_k,\\
\nu&=n_o\delta+R_\eta+mR_k,\qquad R_\eta,R_k\in I.
\end{aligned}
\tag{5}
$$
以下每次odd一次或二次都指代入(5)后的有限展开；
二次用delta平方=Dcal/kappa返回，不删odd坐标。

令
$$
\Xi=(m+z)(F-z/2)-m(bB+cC)-aV+\frac12bc(u+v)\ell,\quad
\Lambda=-V/2,
$$
$$
\chi_o=\kappa\{(buw+cvr)/2-m\nu\},\quad
L(X)=\Delta X_0+vX_B-uX_C,
$$
$$
B_0(X)=\frac{2N_0}{\Delta}(X_B-X_C)
+E_0\left[\frac{2a-1}{4}X_0+
\frac{(av-z)X_B-(au-z)X_C}{2\Delta}+\frac{\kappa}{2}X_2\right].
$$
完整首行是
$$
B_N(T_0,X)=\Lambda X_0-\Xi L(X)/\Delta+B_0(X)+\chi_oX_1 .
\tag{6}
$$
尤其chi_o X1仍是一次odd来源，不能写成已经在J_X内。

定义
$$
\lambda_1=-2z(m-F-z),\quad
F_1(X)=B_N(T_1,X)-\lambda_1X_1,
$$
$$
Z_o=q e_2+w e_B+r e_C,\qquad T_{10}=-2p e_1,
$$
$$
R_{11}=N(T_1)+p\lambda_1
=-2pB_N(e_1,Z_o)+N(Z_o),\quad
L_2=\Delta p+vh-uj,
$$
$$
e_\lambda=N_2-B_0(T_2)-\chi_oq-R_{11}
=p(\Lambda-\lambda_1)-\Xi L_2/\Delta .
\tag{7}
$$
N2含原N(T1)，R11与chi_o q都是有(5)费用的odd二次。

置
$$
a_n=\frac{\Xi uv}{\Delta p},\quad
\ell_n(X)=\left(\frac hu-\frac jv\right)X_0-\frac puX_B+\frac pvX_C,
\quad F_0(X)=B_0(X)+(e_\lambda/p)X_0+\chi_oX_1.
$$
于是两个原行都为字面
$$
\boxed{
B_N(T_0,X)=\lambda_1X_0+a_n\ell_n(X)+F_0(X),\qquad
B_N(T_1,X)=\lambda_1X_1+F_1(X).}
\tag{8}
$$
F0、F1的所有坐标属于J_X+(delta)，其原父标签由(5)–(8)给出。

同一V逆支付lambda1，不用任何外图F-m逆。
若1-eV V=epsilonV，则
$$
\boxed{
1-(-2e_V)\lambda_1
=\epsilon_V-\frac{2e_V}{p}\left(e_\lambda+\frac{\Xi L_2}{\Delta}\right).}
\tag{9}
$$
后面的乘积逆只沿(9)和既有kappa、G、gamma、lambda付款。

## 3. L5的全图分解，不选择Theta5头

沿4262定义
$$
L_5(X)=2\kappa B_N(T_2,X)-2\kappa\lambda_1X_2-DP(T_0)X,
$$
$$
\ell_i=L_5(e_i),\quad
E_L=L_5(T_0)-p\ell_2,\quad
\Theta_5=\ell_B/v .
$$
真实T0给字面ellC=-u Theta5+EL/v。

记原自极四阶费用
$$
k_4=(T_4)_0+(T_3)_1+s_A/2,
$$
以及
$$
\mathcal T_4=N_4-\lambda_1k_4-a_n\ell_n(T_4)-F_0(T_4)-F_1(T_3)
=N(T_2)-\lambda_1s_A/2.
$$
令
$$
H_{\rm odd}=\frac12D^2P(T_0)[Z_o,Z_o],\qquad
H_5=4\kappa\mathcal T_4-P_2+H_{\rm odd}.
$$
4262的完整原式为
$$
\boxed{L_5(T_2)=-6\kappa mp^2+H_5.}
\tag{10}
$$
H5属于J_X+(delta)，不是在未取商环先删为零。

置
$$
\upsilon_5=6\kappa mp,\qquad
\ell_\Theta(X)=vX_B-uX_C-\frac{vh-uj}{p}X_0,
$$
$$
e_{\ell0}=\frac{H_5-q\ell_1-s_A\ell_2-jE_L/v}{p},\qquad
E_5(X)=e_{\ell0}X_0+\ell_1X_1+\ell_2X_2+(E_L/v)X_C .
$$
逐项代入L5(T2)给未取商身份
$$
\boxed{L_5(X)=-\upsilon_5X_0+\Theta_5\ell_\Theta(X)+E_5(X).}
\tag{11}
$$
这在Theta5零面和开面同时成立。

为固定E5的原来源，两个原低值是
$$
\begin{aligned}
L_5(T_0)&=2\kappa N_2-2\kappa R_{11}-3P_0,\\
\ell_2&=2\kappa\Xi\left(1+\frac{2L_2}{\Delta p}\right)
+\frac{4\kappa e_\lambda}{p}+\frac{\kappa E_0}{2}
+\kappa^2E_2-2\kappa F_1(e_1).
\end{aligned}
\tag{12}
$$
F1(e1)是odd二次；ell1是完整一次odd，4262(9)(18)给其逐项式。
故EL、ell2、q ell1属于J_X，其余E5项仍完整保一次delta。
(11)没有把K5单位误换成Theta5单位。

若不使用旧页缩写，上述一次费用可直接写为
$$
\begin{aligned}
b_\epsilon&=\kappa(m-F-z),\\
Z_\epsilon(X)&=\kappa[(1-a)\nu+\kappa q/2]X_0-\kappa^2\nu X_2\\
&\quad+b\kappa(w/2-\nu)X_B+c\kappa(r/2-\nu)X_C,\\
F_1(X)&=-2pZ_\epsilon(X)+B_N(Z_o,X),\\
\ell_1&=2\kappa\{b_\epsilon q+Z_\epsilon(T_2)\}.
\end{aligned}
\tag{13}
$$
这也明确了E5不反任何新的奇部系数。

## 4. 与原前三列相同的固定germ及全部高原标签

实际位置A由旧p付款为有限，k=K_A(E0,E2)为旧单位。
物理前三列写为
$$
U_0=\gamma E_0,\quad
U_1=\gamma\lambda(E_1+\beta_gE_0),\quad
U_2=\gamma\lambda^2(E_2+\alpha_gE_1+d_gE_0).
$$
gamma、lambda都是原实际单位。本节不重定物理幅度。

为形成高系数，使用与这前三列相同的固定germ
$$
\begin{aligned}
g(t)&=1+\beta_g\lambda t+d_g\lambda^2t^2,\\
\psi(t)&=\lambda t+(\alpha_g-\beta_g)\lambda^2t^2,\\
\Omega(t)&=\gamma g(t)v(\psi(t)),\qquad
U_j=[t^j]\Omega(t),\quad T_j=\widehat Q(U_j),\\
\widehat Q(X)&=U^{\mathsf T}K_AX/G.
\end{aligned}
\tag{14}
$$
这里U表示完整五列(U0,U1,U2,UB,UC)。
同一个原Gram是U^t K_AU=G Gpr。
非恒定germ Omega不被称为五次。

置c_g=alpha_g-beta_g、g0=1、g1=beta_g、g2=d_g。
所有所用列j=0,...,7有固定有限定义
$$
U_j=\gamma\lambda^j\mathsf V_j,\qquad
\mathsf V_j=\sum_{i=0}^5\sum_{r=0}^2
 g_r\binom{i}{j-i-r}c_g^{\,j-i-r}E_i .
\tag{15}
$$
越界二项式整项取零，故不会出现负次幂。
这是文本中的有限系数定义，没有运行展开程序。
特别
$$
\begin{aligned}
\mathsf V_3={}&E_3+(2\alpha_g-\beta_g)E_2+
 (\beta_gc_g+d_g)E_1,\\
\mathsf V_4={}&E_4+(3\alpha_g-2\beta_g)E_3+
 (c_g^2+2\beta_gc_g+d_g)E_2+d_gc_gE_1,\\
\mathsf V_5={}&E_5+(4c_g+\beta_g)E_4+
 (3c_g^2+3\beta_gc_g+d_g)E_3+
 (\beta_gc_g^2+2d_gc_g)E_2 .
\end{aligned}
\tag{16}
$$

记原直参数五次查询的完整多项式为
mathcalP(T)=P(Qhat(gamma v(T)))、
mathcalN(T)=N(Qhat(gamma v(T)))。
本篇Pj、Nj指(14)germ上的系数；它们准确为
$$
P_j=[t^j]g(t)^3\mathcal P(\psi(t)),\qquad
N_j=[t^j]g(t)^2\mathcal N(\psi(t)).
\tag{17}
$$
到任意所需有限阶，变换矩阵为下三角且对角lambda^j。
有限几何和及psi的有限逆给普通反向。
因此这里P4/P5/N6/N7都是同一原完整系数的实际组合，
不是另造高jet或删掉其它原系数。

## 5. 原P4/P5的完整Taylor费用

以下D²P、D³P分别是原中央三次的完整二阶、三阶微分。
三阶微分对底点常数，所有系数按(4)定义。

完整系数恒等式是
$$
\begin{aligned}
P_4-DP(T_0)T_4={}&D^2P(T_0)[T_1,T_3]
+\frac12D^2P(T_0)[T_2,T_2]
+\frac12D^3P[T_1,T_1,T_2],\\
P_5-DP(T_0)T_5={}&D^2P(T_0)[T_1,T_4]
+D^2P(T_0)[T_2,T_3]\\
&+\frac12D^3P[T_1,T_1,T_3]
+\frac12D^3P[T_1,T_2,T_2].
\end{aligned}
\tag{18}
$$
没有删除P5里的最后一个三阶交项。

直接由(4)，对任意X有
$$
D^2P(T_0)[T_{10},X]=6\kappa mp X_1,\qquad
\frac12D^3P[T_{10},T_{10},X]
=6\kappa p^2(X_0-\tau X).
\tag{19}
$$
又因T2含实际q epsilon，
$$
\frac12D^3P[T_{10},T_2,T_2]
=6\kappa pq(d_2-p).
\tag{20}
$$
这一项只有在q零的辅助商中才为零，本篇保它。

定义两条完整odd费用
$$
\begin{aligned}
O_4={}&D^2P(T_0)[Z_o,T_3]+D^3P[T_{10},Z_o,T_2]
+\frac12D^3P[Z_o,Z_o,T_2],\\
O_5={}&D^2P(T_0)[Z_o,T_4]+D^3P[T_{10},Z_o,T_3]
+\frac12D^3P[Z_o,Z_o,T_3]\\
&+\frac12D^3P[Z_o,T_2,T_2]+6\kappa pq(d_2-p).
\end{aligned}
\tag{21}
$$
每项至少一个原odd因子，故(5)给I+(delta)中的实际乘子。
保所有二次和三次odd交项。

令
$$
\begin{aligned}
J_4={}&\frac12D^2P(T_0)[T_2,T_2]
 +6\kappa p^3-6\kappa p^2d_2-3\kappa mp s_A,\\
J_5(X)={}&D^2P(T_0)[T_2,X]
 +6\kappa p^2(X_0-\tau X)-6\kappa mp X_2 .
\end{aligned}
\tag{22}
$$
d2在此仍是tau T2。因而(18)准确写成
$$
\begin{aligned}
P_4-DP(T_0)T_4
 &=\upsilon_5(T_3)_1+J_4+3\kappa mp s_A+O_4,\\
P_5-DP(T_0)T_5
 &=\upsilon_5(T_4)_1+J_5(T_3)+\upsilon_5(T_3)_2+O_5.
\end{aligned}
\tag{23}
$$
这两式没有取Xi、Theta5或delta商。
其中J5(T0)=2P2-2Hodd也由Euler字面成立，
故使用原三阶投影时不会丢一个新的T0主项。

## 6. N6/N7、自极项及真实高P的有限消项

原自极关系给四条实际费用
$$
\begin{aligned}
k_4&=(T_4)_0+(T_3)_1+s_A/2,\\
k_5&=(T_5)_0+(T_4)_1+(T_3)_2,\\
k_6&=(T_6)_0+(T_5)_1+(T_4)_2+K_A(U_3,U_3)/(2G),\\
k_7&=(T_7)_0+(T_6)_1+(T_5)_2+K_A(U_3,U_4)/G .
\end{aligned}
\tag{24}
$$
在实际定义环中它们字面为零；若列或Gram另写成独立变量，
§12的有限差逐项将其接回原定义标签。
不能省去k6/k7的后一个真实Gram项。

置
$$
\begin{aligned}
\mathcal N_6={}&N_6-\lambda_1k_6-a_n\ell_n(T_6)-F_0(T_6)-F_1(T_5),\\
\mathcal N_7={}&N_7-\lambda_1k_7-a_n\ell_n(T_7)-F_0(T_7)-F_1(T_6).
\end{aligned}
\tag{25}
$$
完整二次卷积与(8)给
$$
\begin{aligned}
\mathcal N_6
 &=B_N(T_2,T_4)-\lambda_1(T_4)_2
  +N(T_3)-\lambda_1 K_A(U_3,U_3)/(2G),\\
\mathcal N_7
 &=B_N(T_2,T_5)-\lambda_1(T_5)_2
  +B_N(T_3,T_4)-\lambda_1 K_A(U_3,U_4)/G .
\end{aligned}
\tag{26}
$$
这里包括完整N(T3)与BN(T3,T4)，不只保它们的最高项。

为保持真实尺度，定义
$$
C_{\rm amb}=K_AUH_NU^{\mathsf T}K_A,\quad
\widehat C=C_{\rm amb}/G,\quad
E_{\rm amb}=\widehat C-\lambda_1K_A .
$$
由Qhat定义有
$$
2N(T_3)-\lambda_1 K_A(U_3,U_3)/G
=U_3^{\mathsf T}E_{\rm amb}U_3/G,
$$
$$
B_N(T_3,T_4)-\lambda_1 K_A(U_3,U_4)/G
=U_3^{\mathsf T}E_{\rm amb}U_4/G .
\tag{27}
$$
HN是未除二BN，所以第二式没有1/2。

最后定义两条有完整父源的高余式
$$
\begin{aligned}
R_6&=2\kappa\mathcal N_6-P_4+\upsilon_5 k_4-E_5(T_4)+O_4,\\
R_7&=2\kappa\mathcal N_7-P_5+\upsilon_5 k_5-E_5(T_5)+O_5 .
\end{aligned}
\tag{28}
$$
将(11)(23)(26)逐项代入，得到两个字面身份
$$
\boxed{\begin{aligned}
\Theta_5\ell_\Theta(T_4)
+\frac{\kappa}{G}U_3^{\mathsf T}E_{\rm amb}U_3-J_4&=R_6,\\
\Theta_5\ell_\Theta(T_5)
+\frac{2\kappa}{G}U_3^{\mathsf T}E_{\rm amb}U_4-J_5(T_3)&=R_7 .
\end{aligned}}
\tag{29}
$$
左边不含任意选择的新高germ参数，所有列由(14)–(16)固定。
右边每项都在J_X+(delta)且原乘子已完整显示。
特别Theta5仍只是实际L5值，没有被倒置，也没有先令它为零。

## 7. 全部原费用下的三conic投影

在同一实际位置图定义
$$
W_{\rm amb}=\widehat C/\lambda_1-K_A .
\tag{30}
$$
本节的Wamb是矩阵，不是4266的第二simple归一值W。

若把Gram定义差另保为
E_G=U^t K_AU-GGpr，令V0、V1分别是
a_n ell_n+F0、F1的五个线性系数。
则准确列误差为
$$
\mathcal R_i=K_AUV_i+K_AUH_NE_Ge_i/G,\qquad i=0,1.
$$
由(8)得到
$$
\begin{aligned}
k_0^{\rm col}=W_{\rm amb}E_0&=\mathcal R_0/(\gamma\lambda_1),\\
k_1^{\rm col}=W_{\rm amb}E_1
 &=\mathcal R_1/(\gamma\lambda\lambda_1)
   -\beta_g\mathcal R_0/(\gamma\lambda_1).
\end{aligned}
\tag{31}
$$
两列均只先属于J_X+(delta)。
F0中的chi_o X1没有被误报为整个J_X的零行。

采用固定有限投影
$$
E_{\rm ker}=\sum_{i=0}^1(E_i(k_i^{\rm col})^{\mathsf T}
+k_i^{\rm col}E_i^{\mathsf T})
-\sum_{i,j=0}^1(W_{\rm amb})_{ij}E_iE_j^{\mathsf T}.
$$
于是Wamb-Eker前两行列字面为零。
记
$$
\epsilon_r=[T^{r+4}]\,v(T)^{\mathsf T}
 (W_{\rm amb}-E_{\rm ker})v(T),\quad 0\le r\le6.
$$
Ecurve只在以下位置非零，并按对称性补齐：
$$
\begin{array}{c|ccccccc}
(i,j)&(2,2)&(2,3)&(3,3)&(3,4)&(4,4)&(4,5)&(5,5)\\ \hline
(E_{\rm curve})_{ij}
 &\epsilon_0&\epsilon_1/2&\epsilon_2&\epsilon_3/2&
 \epsilon_4&\epsilon_5/2&\epsilon_6 .
\end{array}
$$
设Eerr=Eker+Ecurve，theta=(W24,W25,W35)。
则完全字面
$$
\boxed{W_{\rm amb}=\mathcal T(\theta)+E_{\rm err},}
$$
$$
\mathcal T_{2..5,2..5}(\theta)=
\begin{pmatrix}
0&0&\theta_1&\theta_2\\
0&-2\theta_1&-\theta_2&\theta_3\\
\theta_1&-\theta_2&-2\theta_3&0\\
\theta_2&\theta_3&0&0
\end{pmatrix},
\tag{32}
$$
而mathcalT的前两行列为零。
这三个theta是原矩阵的实际条目，不是另立的自由Gram。

为明确Eerr的原N父费，注意
$$
v^{\mathsf T}W_{\rm amb}v
=\frac{2G}{\lambda_1}N(\widehat Q(v))
=\frac{2G}{\lambda_1\gamma^2}\mathcal N(T).
\tag{33}
$$
这里G在分子；因为本篇Qhat已除G，且HN采用未除二BN。
(31)(33)及固定系数截面给Eerr每个坐标的完整原乘子。
所以Eerr属于J_X+(delta)，保全部一次nil项。

## 8. 两条实际高源给两个旧单位头

(16)(32)逐项相乘，得到不取任何q或delta商的两个身份
$$
\boxed{\begin{aligned}
\mathsf V_3^{\mathsf T}\mathcal T\mathsf V_3&=-2\theta_1,\\
\mathsf V_3^{\mathsf T}\mathcal T\mathsf V_4
 &=c_{34}\theta_1-\theta_2,\qquad
 c_{34}=-4\alpha_g+3\beta_g .
\end{aligned}}
\tag{34}
$$
dg、E2的其它系数均因mathcalT的相应零项消去。
没有将一个自由curvature代入真实K。

定义
$$
\mathfrak a_6=\frac{2\kappa\lambda_1\gamma^2\lambda^6}{G},
\qquad \mathfrak a_7=\lambda\mathfrak a_6 .
\tag{35}
$$
这两个都是(9)及原尺度的普通单位；并非需要排除的新头面。
令
$$
\boxed{\begin{aligned}
\theta_1^*&=\frac{\Theta_5\ell_\Theta(T_4)-J_4}{\mathfrak a_6},\\
\theta_2^*&=c_{34}\theta_1^*
 +\frac{\Theta_5\ell_\Theta(T_5)-J_5(T_3)}{\mathfrak a_7}.
\end{aligned}}
\tag{36}
$$
这些表达只含实际低参数、固定K、germ和真实列；
Theta5的值一直保留，没有为此选择某个L5头。

将(32)(34)代入(29)，精确得到
$$
\boxed{\begin{aligned}
\mathfrak a_6(\theta_1-\theta_1^*)
 &=\frac{\mathfrak a_6}{2}
    \mathsf V_3^{\mathsf T}E_{\rm err}\mathsf V_3-R_6,\\
\mathfrak a_7(\theta_2-\theta_2^*)
 &=\mathfrak a_7c_{34}(\theta_1-\theta_1^*)
   +\mathfrak a_7\mathsf V_3^{\mathsf T}E_{\rm err}\mathsf V_4-R_7 .
\end{aligned}}
\tag{37}
$$
这是两级三角普通恢复，右端仍含其一次delta费用。
不将theta_i-theta_i*无费写成J_X成员。

也给出两个原高P行的准确反向，避免只报必要式。
定义不使用P4/P5标签的表达
$$
\begin{aligned}
\mathcal B_4={}&\frac{\mathfrak a_6}{2}
 \mathsf V_3^{\mathsf T}E_{\rm err}\mathsf V_3
 -2\kappa\mathcal N_6-\upsilon_5k_4+E_5(T_4)-O_4,\\
\mathcal B_5={}&\mathfrak a_7
 \mathsf V_3^{\mathsf T}E_{\rm err}\mathsf V_4
 -2\kappa\mathcal N_7-\upsilon_5k_5+E_5(T_5)-O_5 .
\end{aligned}
$$
Eerr的曲线费用只使用完整N11和已显示低行；
E5使用P2、N4及旧低行，故没有把P4/P5偷偷放回B4/B5的父标签。
完整字面返回为
$$
\boxed{\begin{aligned}
P_4&=\mathfrak a_6(\theta_1-\theta_1^*)-\mathcal B_4,\\
P_5&=\mathfrak a_7(\theta_2-\theta_2^*)
 -\mathfrak a_7c_{34}(\theta_1-\theta_1^*)-\mathcal B_5 .
\end{aligned}}
\tag{38}
$$
B4/B5中一次odd项必须一起保留。
所以(38)不能被缩写成“只令两个theta差为零即返回P4/P5”。
保同一完整N和原low/definition后，(37)(38)是精确两向的高行改写。

## 9. 第三个系数的全图content逆，不用normal自配对

写spos=x+y、Pi=xy，二者与纯权sigma、pi分开。
令
$$
f(T)=T^3-s_{\rm pos}T^4+\Pi T^5,\qquad
n_f=K_A^{-1}\operatorname{coef}f,\qquad n_i=(n_f)_i.
$$
实际五列被coef f杀掉，因此Chat nf=0字面。
不反Pi或x/y。

原bare前三Gram为
$$
G_3=
\begin{pmatrix}0&0&k\\0&-2k&j_A\\k&j_A&h_A\end{pmatrix},
\quad
G_3^{-1}=
\begin{pmatrix}
-h_A/k^2-j_A^2/(2k^3)&j_A/(2k^2)&1/k\\
j_A/(2k^2)&-1/(2k)&0\\
1/k&0&0
\end{pmatrix}.
\tag{39}
$$
其det=2k³，仅用原曲率k逆。
用这个实际逆将E3投影到span(E0,E1,E2)，定义
$$
N_A=E_3-\operatorname{proj}_{012}E_3,\qquad
r_i=K_A(N_A,E_i),\quad i=3,4,5.
$$
由f0=f1=f2=0、f3=1，直接有
$$
K_A(N_A,n_f)=1,\qquad
\boxed{r_3n_3+r_4n_4+r_5n_5=1.}
\tag{40}
$$
这是原定义环中的字面content身份。
它不使用f^t K_A^-1 f，不使用det Gpr，也不选择某个n_i非零。
即使r3、r4或r5降头，它仍成立。

由(32)和Chat nf=0，定义四个中心误差
$$
\begin{aligned}
e_0&=n_4\theta_1+n_5\theta_2,\\
e_1&=-2n_3\theta_1-n_4\theta_2+n_5\theta_3+1,\\
e_2&=n_2\theta_1-n_3\theta_2-2n_4\theta_3-s_{\rm pos},\\
e_3&=n_2\theta_2+n_3\theta_3+\Pi .
\end{aligned}
$$
它们的完整来源就是
$$
(e_0,e_1,e_2,e_3)^{\mathsf T}=-(E_{\rm err}n_f)_{2..5}.
\tag{41}
$$
因此不是另添四个没有父源的线性方程。

定义
$$
\begin{aligned}
A_3&=2r_5n_3+r_4n_2/2,\\
B_3&=r_5n_4-r_4n_3/2-r_3n_2,\\
C_3&=-r_5-r_4s_{\rm pos}/2-r_3\Pi,\\
\theta_3^*&=A_3\theta_1^*+B_3\theta_2^*+C_3.
\end{aligned}
$$
用(40)收集r5 e1-r4 e2/2+r3 e3，得到字面式
$$
\boxed{
\theta_3-\theta_3^*
=A_3(\theta_1-\theta_1^*)+B_3(\theta_2-\theta_2^*)
 +r_5e_1-r_4e_2/2+r_3e_3.}
\tag{42}
$$
第三个头是1，前两个头是(35)的已付单位。
所以全部三条实际tail系数都有原费用完全明确的全图恢复。
本篇没有引用4240在ell0上用eta²支付四个3minor的步骤。

## 10. 代入恢复系数后的全部七个实际位置/mean行

本节把新恢复接回所有中心和mean，不只保三个有利行。
设J_A=K_A^-1，另令
$$
\bar n=J_A\operatorname{coef}(f/T),\qquad
t_1=2(J_{24}-J_{33}),\quad
t_2=2(J_{25}-J_{34}),\quad
t_3=2(J_{35}-J_{44}).
$$
bar n的分量不是原函数迹m。
固定七行四列为
$$
\mathscr M=
\begin{pmatrix}
n_4&n_5&0&0\\
-2n_3&-n_4&n_5&1\\
n_2&-n_3&-2n_4&-s_{\rm pos}\\
0&n_2&n_3&\Pi\\
t_1&t_2&t_3&6\\
\bar n_4&\bar n_5&0&3\\
-\bar n_3&n_3-\bar n_4&n_4&-s_{\rm pos}
\end{pmatrix}.
\tag{43}
$$
矩阵本身是4240§8的通用定义；本篇的新内容不是重复登记这个矩阵，
而是(35)–(42)从两个真实新高源给全部三个系数的全图恢复。

完整差商仍取
$$
\begin{aligned}
A_C&=J_AC,\qquad d_l(T)=\sum_{r>l}f_rT^{r-l-1},\\
\mathcal R_f(C;T)
&=\sum_{l,j}(A_C)_{lj}d_l(T)T^j
 -f(T)\sum_{j>l}(A_C)_{lj}T^{j-l-1}.
\end{aligned}
\tag{44}
$$
第二个减项保留。特别Rf(K_A)=f'，
且最高项为Pi trace(J_A C)-(C nf)5。
因此(43)最后一行确是Rf三次行加spos/2倍trace行，
不是漏掉superdiagonal项的截断。

记rho=mathscrM(theta,1)。
前四行由(41)给出，后三行的精确普通来源为
$$
\begin{aligned}
\rho_4&=\operatorname{tr}(J_A\widehat C)/\lambda_1
        -\operatorname{tr}(J_AE_{\rm err}),\\
\rho_5&=[T^2]\{\mathcal R_f(\widehat C)/\lambda_1
                    -\mathcal R_f(E_{\rm err})\},\\
\rho_6&=[T^3]\{\mathcal R_f(\widehat C)/\lambda_1
                    -\mathcal R_f(E_{\rm err})\}
        +(s_{\rm pos}/2)\rho_4 .
\end{aligned}
\tag{45}
$$

所有五条实际mean的尺度都保留。令epsilon_i=E_G e_i/G，
并定义
$$
\begin{aligned}
t_G&=\sum_{i=0,1,2,B,C}B_N(e_i,\epsilon_i),\\
A_G&=\sum_{i=0}^2B_N(e_i,\epsilon_i),\\
B_G&=\lambda\{B_N(e_1,\epsilon_0)+B_N(e_2,\epsilon_1)\}
 +\lambda^2(\alpha_g-\beta_g)B_N(e_2,\epsilon_0),\\
C_G&=\lambda^2B_N(e_2,\epsilon_0),\\
E_R(T)&=A_G f/T+B_G f/T^2+C_G f/T^3\\
&\quad-xB_N(e_B,\epsilon_B)f/(1-xT)
-yB_N(e_C,\epsilon_C)f/(1-yT).
\end{aligned}
$$
则一般311的完整合流mean给
$$
\operatorname{tr}(J_A\widehat C)
=(aE_0+\kappa E_2+bE_B+cE_C)/2+t_G,
$$
$$
\begin{aligned}
\mathcal R_f(\widehat C)=\frac12\big[
 &(aE_0+\kappa E_2)f/T\\
 &+\kappa\{\lambda E_1+\lambda^2(\alpha_g-\beta_g)E_0\}f/T^2
 +\kappa\lambda^2E_0f/T^3\\
 &-bxE_Bf/(1-xT)-cyE_Cf/(1-yT)\big]+E_R .
\end{aligned}
\tag{46}
$$
所有商都是显式因子的多项式整商，不反x或y。

这几条合流式的原依据依次是
$$
B_N(e_2,T_0)=\kappa E_0/2,\quad
B_N(e_1,T_0)+B_N(e_2,T_1)=\kappa E_1/2,
$$
$$
\sum_{i=0}^2B_N(e_i,T_i)=(aE_0+\kappa E_2)/2,
\qquad B_N(e_B,T_B)=bE_B/2,\quad B_N(e_C,T_C)=cE_C/2.
$$
它们包含原p、q、nu及所有odd项，不只适用于p0。
原E_G费用已经在(46)逐项保留。

Rf(mathcalT)的0、1次项字面为零；
0、1次原mean仍由Eerr及(46)携带，不能在原环免费删掉。
第四次项由
$$
[T^4]\{\mathcal R_f(\mathcal T)+f'\}
=\Pi\rho_4-\rho_3
$$
完整返回。
(46)的0、1、2次项与trace、三次项反向恢复五mean时，
只用旧kappa、lambda、b、c和x-y。
因此(43)–(46)没有偷偷丢一个活动mean或挑simple根。

现在定义不含另立theta变量的七行
$$
\boxed{\rho^*=\mathscr M(\theta_1^*,\theta_2^*,\theta_3^*,1)^{\mathsf T}.}
\tag{47}
$$
若mathscrL是前三列，则精确
$$
\boxed{\rho^*=\rho-\mathscr L(\theta-\theta^*).}
\tag{48}
$$
(37)(42)(45)(46)给右端的全部实际原乘子和一次delta费用。
同一ambient矩阵本身也有字面恢复
$$
\boxed{
\widehat C=\lambda_1\{K_A+\mathcal T(\theta^*)\}
+\lambda_1\{E_{\rm err}+\mathcal T(\theta-\theta^*)\}.}
\tag{49}
$$
右侧第二括号没有被丢弃；它是完整原N/P/mean与一次delta的有限返回。

## 11. 原平方厚度与准确两向范围

设G_j为同一原I的全部标签以及Dcal、Xi。
用(5)在(37)(42)(48)逐项代入，
每个显示残差R均得实际有限表达
$$
R=\sum_j a_jG_j+\delta b_R .
\tag{50}
$$
这里a_j和b_R按已经写出的有限式收集；
没有新增一个“ordinaryError属于I”的自由标签。
尤其三条theta差和七条rho*都同时使用这个来源。

对任意两个这样的残差R、S，令R_I=sum a_jG_j，S_I=sum c_jG_j，
有字面
$$
\boxed{
RS=R_IS_I+\delta(b_RS_I+b_SR_I)
+\frac{\mathcal D}{\kappa}b_Rb_S.}
\tag{51}
$$
所以这些残差的整个乘积理想平方在J_X内，
包括所有混合乘积；不是只报告每条残差的平方。
如果要形成完整原输入，必须仍保(37)(42)(48)(50)的一次delta费用，
不能仅用裸平方理想替代原系统。

本篇的精确两向部分是(38)：它返回两个原P4/P5，
并且只除(35)两个原单位。
其余P系数、完整N11、五mean和实际定义沿4269全保。
(47)–(49)是从这些同一原源得到的显式实际相容行；
没有把“七行多于若干变量”当作余维或有限性证明。

若将theta作为辅助系数引入，(32)规定它们必须是实际Wamb条目，
不是自由选择的二次型。
(37)(42)与原父误差给所有三项恢复；
反向同时带回这些显示费用，(38)再返回真正的两个高P源。
不允许只设theta=theta*后忽略delta一次项来冒充全厚度等价。

## 12. 与三纯权、物理定义和全部无穷远支撑的接合

所有(14)–(49)先在同一实际定义环书写。
为了进入4269的三纯权/三位置输入，
先用其完整十五Gram以及六profile误差，
再按其§10.1最后施Z到Zsharp。
这个顺序同时作用于lambda1、Theta5、J4、J5、G、
全部germ系数和新的两个单位头。
任何逆元的恢复像都先用旧实际见证支付，不反未知分子。

特别Theta5并不是新自由变量：
它始终等于同一原D/N的L5(eB)/v。
J4与J5也由同一T0/T2和完整中央P定义。
代入4266/4269的实际profile以后，它们是相同纯权和物理位置的有限表达。
没有将三个星系数与实际HN分开自由化。

为使所有定义费用可复核，固定按下面的普通有限规则运输。
对独立列Uraw=Uactual+DeltaU、尺度Graw=Gactual+DeltaGscale，
$$
\begin{aligned}
\Delta Q(X)
={}&\frac{(\Delta U)^{\mathsf T}K_AX}{G^{\rm raw}}
-\frac{\Delta G_{\rm scale}}{G^{\rm raw}G^{\rm act}}
 (U^{\rm act})^{\mathsf T}K_AX,\\
(U+\Delta U)^{\mathsf T}K_A(U+\Delta U)-U^{\mathsf T}K_AU
={}&(\Delta U)^{\mathsf T}K_AU+U^{\mathsf T}K_A\Delta U
+(\Delta U)^{\mathsf T}K_A\Delta U .
\end{aligned}
\tag{52}
$$
变动Gram和trace时始终保
$$
\Delta D=\Delta G_{\rm pr}H_\tau+G_{\rm pr}\Delta H_\tau+
\Delta G_{\rm pr}\Delta H_\tau,\quad
\Delta d=\Delta D\,1,\quad
\Delta F=\{\tau\Delta d+(\Delta\tau)d+(\Delta\tau)\Delta d\}/2 .
$$
P的差用完整三次Taylor，
N在固定trace下用完整
$$
N_{D+\Delta D}(X+\Delta X)-N_D(X)
=B_{N,D}(X,\Delta X)+N_D(\Delta X)+N_{\Delta D}(X+\Delta X).
\tag{53}
$$
若trace也改变，再对(4)逐运算用有限乘积差，
保所有Delta tau与DeltaD/DeltaX交项。
mean则按e-2Dd-2d²+4Fd逐项展开，
不固定D/F来改变Gram。
这些同样覆盖(24)(27)里独立Tj或Gram定义的误差。

一般有限表达的乘积差、逆差固定为
$$
(F+\Delta F)(H+\Delta H)-FH
=F\Delta H+H\Delta F+\Delta F\Delta H,
$$
$$
(F+\Delta F)^{-1}-F^{-1}
=-\Delta F/[F(F+\Delta F)].
\tag{54}
$$
每个新评价逆先有其实际父见证，再使用逆差。
因此(52)–(54)给(31)(33)(37)(42)和所有输入行的有限原系数，
并不需要程序生成、零头试算或存在性理想成员判断。

原有序simple位置仍是
$$
v_{\rm hom}(x,1)=(x^5,x^4,x^3,x^2,x,1)^{\mathsf T},
$$
允许x=0或y=0。
f=T³(1-xT)(1-yT)以及f/T、f/T²、f/T³和两个simple整商
全部是多项式恒等，不倒x、y或Pi。
A有限及bare k逆来自同一原p单位，
不是把p0的A=2/-6带入本图。
K_A与其逆保持原Sym5运输；不使用自由Gram或另选曲率。

最后的相容输入保4269全部三pure权底、有序二次、
第一位置平方行、两条实际second-Gram及全部剩余高P/N，
并加入(37)(42)(47)的实际系数恢复与原费用。
本篇的新内容是两个真正高源给出的全图三角恢复及(40)的无头content回返；
没有新FIRST，没有继跑任何冻结尾，也没有断言原Xi面为空。

审读范围：geometry仅独立手核(42)的显示中心组合，
stable仅独立手核(19)的显示Taylor尾及(20)(21)实际q项；
本文全部其它原来源和普通费用仍由正文逐项给出，未将这两条局部核扩称全文审。
