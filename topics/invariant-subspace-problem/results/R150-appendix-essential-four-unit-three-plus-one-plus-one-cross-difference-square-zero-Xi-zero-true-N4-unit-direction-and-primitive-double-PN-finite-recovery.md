# R150：整 cross-square 零图的 Xi 零面、真实 N4 非零方向及 primitive 双 P/N 有限恢复

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root（AI-assisted）。  
日期：2026-12-01（UTC）。  
性质：纯手证明；数学程序、导入、AST、pilot、矩阵执行与新 FIRST 均为 0。

## 1. 同一原图、准确范围和新增来源

仅在原 essential-four、rank H5、3A+B+C 的 general-trace 图工作。
原代数、固定 K、实际五列、物理幅度和所有原 P/N/mean 继续保留。
记原理想为 I，并置
$$
\Delta=u-v,\qquad
\delta=r-\frac vu w,\qquad
\mathcal D=\kappa\delta^2,\qquad
J=I+(\mathcal D),\qquad J_X=J+(\Xi).
\tag{1}
$$
这里 Xi 是 4249 的同一实际 trace 多项式，定义见(7)；
不是旧四邻的某个同名子式。

直接来源为：

- 4224 的原三个 minor 左逆和整 J 上 m、p 的普通付款；
- 4243，blob fc7dc8a0d781063430e1769645f368a0bfd91000，整 J 上 ell 的普通付款；
- 4249，blob 8bab52aa353788764ecad3a6fbb4451ecb689af5，
  完整五行、未除二 BN、四框、N3–N5、triple mean 和 primitive P 反演；
- 4253，blob 5b1547d86160ee817a8c9b4e64f21b54037f795d，
  实际 N_A、完整三阶 germ、P3/N3 及 H3 的原位置费用；
- 整 V=0 普通排除稿，blob 079fd68f75fce0005bfe84f8b0aaee74b3b02d86，
  22680 B，889 换行，SHA256
  69d298b1c19bdda32fa944b859201e23a29c07908ec61b5d000606f32714179b。
  此纯证明给整 J 上 V 的普通逆；对应结论 4259。

以下只使用同图旧单位
kappa、b、c、u、v、Delta、m、p、ell、V，
以及其实际尺度、支撑差和原有限 A 图的已付曲率。
不支付 Xi、L5(eB) 或新位置二次头。

4249 已经给不反 V/Xi 的单一 P 正常反演。
本文不重复该结论；新增的是：

1. N4 与 P2 的同一完整费用支付 L5(T2)，并给真实两头普通覆盖；
2. 在 Xi 零面，用 N5 代替退化的 N3，得到第二实际 normal 行及其完整厚度；
3. 对真正 primitive 五次查询，同时恢复 A0、A2 两个实际坐标，
   给全部 P16/N11 的普通双向有限定义，包括所有高系数和结构依赖；
4. N 中真实 epsilon 平方系数的付款与一次 odd 余项，
   给不删原 q1 平方的全 P/N 消项。

这些结论不宣称 J_X 为空、权有限或位置已经零维。
新高系数仍同原 fixed K、germ、全部 mean 联立。

## 2. 原五行、未除二 polar 和 odd 的平方厚度

原代数为
$$
\mathscr A=R[\epsilon]/(\epsilon^3)\times R\times R,\qquad
\tau=(a,0,\kappa;b;c),\qquad a+b+c=1.
$$
实际有序基写作 e0=eA、e1=epsilon、e2=epsilon²、eB、eC。
保完整五行
$$
\begin{aligned}
T_0&=(p\epsilon^2;u;v),\\
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s_A\epsilon^2;h_G;j_G),\\
T_B&=(u+w\epsilon+h_G\epsilon^2;0;\ell),\\
T_C&=(v+r\epsilon+j_G\epsilon^2;\ell;0).
\end{aligned}
\tag{2}
$$
对 X=(X0+X1 epsilon+X2 epsilon²;XB;XC)，
$$
\mathsf DX=(aX_0+\kappa X_2)T_0+\kappa X_1T_1+
\kappa X_0T_2+bX_BT_B+cX_CT_C.
$$
记
$$
\begin{gathered}
\boldsymbol d=\mathsf D1=(m+\nu\epsilon+d_2\epsilon^2;B;C),\\
m=\kappa p+bu+cv,\quad z=\kappa p,\quad \nu=\kappa q+bw+cr,\\
B=au+\kappa h_G+c\ell,\quad C=av+\kappa j_G+b\ell,\\
d_2=ap+\kappa s_A+bh_G+cj_G,\qquad
2F=am+\kappa d_2+bB+cC,\\
V=m^2-\frac12(bu^2+cv^2).
\end{gathered}
$$
P、N 与 BN 始终采用
$$
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N(X)=\frac12\tau((\boldsymbol d-F)X^2)
-\tau X\,\tau(\boldsymbol dX)+F(\tau X)^2
+\frac14\tau(X\mathsf DX),
$$
$$
\begin{aligned}
B_N(X,Y)={}&\tau((\boldsymbol d-F)XY)
-\tau X\,\tau(\boldsymbol dY)-\tau Y\,\tau(\boldsymbol dX)\\
&+2F\tau X\tau Y+\frac12\tau(X\mathsf DY).
\end{aligned}
\tag{3}
$$
所以 BN(X,X)=2N(X)。实际 HN 是 BN 的矩阵。

原 mean 为
$$
\boldsymbol e=aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2,\qquad
\boldsymbol E=\boldsymbol e-2\mathsf D\boldsymbol d-2\boldsymbol d^2+4F\boldsymbol d.
\tag{4}
$$
原十五个低标签与全部高系数沿 4249 不变。

同一原三个 minor 左逆给字面
$$
\begin{aligned}
\kappa q&=q_o\delta+R_\eta+zR_k,\\
w&=w_o\delta+uR_k,\qquad
r=r_o\delta+vR_k,\\
\nu&=n_o\delta+R_\eta+mR_k,\qquad R_\eta,R_k\in I.
\end{aligned}
\tag{5}
$$
所有 qo、wo、ro、no、Reta、Rk 都是旧稿已定义的实际表达，
不是本篇另立的自由变量。
把(5)逐项代入任意有限多项式，就明确分出原 I 项、delta 一次项和 delta² 项。
后者由 kappa delta²=mathcalD 及旧 kappa 逆返回。
以下每次“odd 二次”均指这个有限展开，而不是删除 odd 坐标。

令
$$
Z_o=q e_2+w e_B+r e_C,\qquad T_{10}=-2p e_1.
$$
完整 P2 为
$$
P_2=DP(T_0)T_2+\frac12D^2P(T_0)[T_1,T_1].
$$
由于
$$
D^2P(T_0)[e_1,e_1]=-3\kappa m,\qquad
D^2P(T_0)[e_1,Z_o]=0,
$$
有字面
$$
\boxed{
\frac12D^2P(T_0)[T_1,T_1]
=-6\kappa mp^2+H_{\rm odd},\qquad
H_{\rm odd}=\frac12D^2P(T_0)[Z_o,Z_o]\in J.}
\tag{6}
$$
曲率主项 -6kappa m p² 没有丢掉。

## 3. 首行、N2 费用及真实 epsilon 平方头

沿 4249 定义
$$
\Xi=(m+z)(F-z/2)-m(bB+cC)-aV+\frac12bc(u+v)\ell,\qquad
\Lambda=-V/2,\qquad
\chi_o=\kappa\{(buw+cvr)/2-m\nu\}.
\tag{7}
$$
置
$$
L(X)=\Delta X_0+vX_B-uX_C,
$$
$$
B_0(X)=\frac{2N_0}{\Delta}(X_B-X_C)
+E_0\left[
\frac{2a-1}{4}X_0+
\frac{(av-z)X_B-(au-z)X_C}{2\Delta}
+\frac{\kappa}{2}X_2\right].
$$
原完整身份为
$$
B_N(T_0,X)=\Lambda X_0-\frac{\Xi}{\Delta}L(X)+B_0(X)+\chi_oX_1.
\tag{8}
$$
又
$$
\begin{aligned}
Z_\epsilon(X)
&=B_N(e_1,X)-\kappa(m-F-z)X_1\\
&=\kappa[(1-a)\nu+\kappa q/2]X_0-\kappa^2\nu X_2\\
&\quad+b\kappa(w/2-\nu)X_B+c\kappa(r/2-\nu)X_C .
\end{aligned}
\tag{9}
$$
每个系数均有(5)的完整一次 odd 费用。

记
$$
\lambda_1=-2z(m-F-z),\qquad
F_1(X)=B_N(T_1,X)-\lambda_1X_1,
$$
$$
R_{11}=N(T_1)+p\lambda_1
=-2p B_N(e_1,Z_o)+N(Z_o),
$$
$$
L_2=\Delta p+vh_G-uj_G,\qquad
e_\lambda=N_2-B_0(T_2)-\chi_oq-R_{11}.
$$
原 N2 含完整 N(T1)，所以
$$
\boxed{
e_\lambda=p(\Lambda-\lambda_1)-\frac{\Xi L_2}{\Delta}\in J.}
\tag{10}
$$
R11 和 chi_o q 是(5)的 odd 二次；
F1 依 4249(18)–(21)有逐项的一次 delta 及 Reta/Rk 费用。

设
$$
b_\epsilon=B_N(e_1,e_1)=\kappa(m-F-z).
$$
因为 lambda1=-2p b_epsilon，(10)给准确未取商式
$$
\boxed{
4p\,b_\epsilon-V=\frac{2e_\lambda}{p}
+\frac{2\Xi L_2}{\Delta p}.}
\tag{11}
$$
因此 b_epsilon 在 J_X 上普通可逆。
若旧 V 的实际见证为 1-eV V=epsilonV，
则本头的完整见证为
$$
1-(4pe_V)b_\epsilon
=\epsilon_V-e_V\left(\frac{2e_\lambda}{p}
+\frac{2\Xi L_2}{\Delta p}\right).
\tag{12}
$$
这不使用 F-m 或 m-F-z 的外图付款，也不先取 delta=0。

## 4. N4 与 P2 支付同一实际 L5(T2)

定义
$$
a_n=\frac{\Xi uv}{\Delta p},\qquad
\ell_n(X)=\left(\frac{h_G}{u}-\frac{j_G}{v}\right)X_0
-\frac puX_B+\frac pvX_C,
$$
$$
F_0(X)=B_0(X)+(e_\lambda/p)X_0+\chi_oX_1,
$$
$$
E_2^{\rm lin}(X)=B_N(T_2,X)-\lambda_1X_2,\qquad
L_5=2\kappa E_2^{\rm lin}-DP(T_0).
\tag{13}
$$
这里 F0/F1 都是实际原 linear form，不是本篇后面的形式反演变量。

实际 germ Omega(t)=sum Uj t^j、Tj=Qhat(Uj) 保持原定义；
它可以带非恒定权，不称五次。
原自极给
$$
k_4=(T_4)_0+(T_3)_1+s_A/2.
$$
如 Tj 独立书写，k4 是相同 K 和原定义差的明确组合。
4249 的完整 N4 身份为
$$
\boxed{
\mathcal T_4:=
N_4-\lambda_1k_4-a_n\ell_n(T_4)-F_0(T_4)-F_1(T_3)
=N(T_2)-\lambda_1s_A/2.}
\tag{14}
$$
其原 N(T1,T3) 交项已在 F1(T3) 保留。

直接评价(13)，再代(6)(14)，得到
$$
\boxed{
L_5(T_2)=-6\kappa mp^2+4\kappa\mathcal T_4-P_2+H_{\rm odd}.}
\tag{15}
$$
在 J_X 上，mathcalT4 只剩可追踪的一次 delta 费用；
所以有按(5)(8)–(14)逐项定义的 I5、A5，使
$$
K_5:=L_5(T_2)=-u_5+I_5+\delta A_5,\qquad
u_5=6\kappa mp^2,\quad I_5\in J_X.
\tag{16}
$$
I5 包含所有 delta²、Xi、原 P/N/mean 和原定义费用。
A5 是完成(5)替换后 delta 一次的系数；这只是有限多项式定义，
不是除 delta，也没有运行系数程序。

只用旧 u5 逆，令 d5=delta A5/u5。
则
$$
\boxed{
1-\left[-u_5^{-1}(1+d_5)\right]K_5
=d_5^2+(1+d_5)I_5/u_5\in J_X.}
\tag{17}
$$
旧 u5 逆本身的误差按有限乘积式接回。
因此真实 K5 在整个 J_X 上普通可逆，包括 delta²=0 的全部厚度。

同一 4249 triple mean 给
$$
\begin{aligned}
L_5(T_0)&=2\kappa N_2-2\kappa R_{11}-3P_0,\\
L_5(e_2)&=2\kappa\Xi\left(1+\frac{2L_2}{\Delta p}\right)
+\frac{4\kappa e_\lambda}{p}+\frac{\kappa E_0}{2}
+\kappa^2E_2-2\kappa F_1(e_1).
\end{aligned}
\tag{18}
$$
这里字面
$$
F_1(e_1)=-\kappa^2q\nu+
b\kappa w(w/2-\nu)+c\kappa r(r/2-\nu)
$$
是 odd 二次，所以(18)两行均在 J_X。
又由(9)，
$$
L_5(e_1)=2\kappa b_\epsilon q+2\kappa Z_\epsilon(T_2)
$$
有明确一次 odd 费用，因此 qL5(e1) 在 J。

置
$$
\ell_j=L_5(e_j),\quad
\ell_B=L_5(e_B),\quad\ell_C=L_5(e_C),\quad
\Theta_5=\ell_B/v,\qquad
E_L=L_5(T_0)-p\ell_2 .
$$
则有字面
$$
u\ell_B+v\ell_C=E_L,\qquad
\ell_C=-u\Theta_5+E_L/v ,
$$
$$
\boxed{
K_5=p\ell_0+(vh_G-uj_G)\Theta_5
+q\ell_1+s_A\ell_2+j_GE_L/v .}
\tag{19}
$$
后三项在 J_X，(17)于是给 (ell0,Theta5) 的完整普通单位理想。
它不支付 Theta5 或 ell0 中某一个单头。

## 5. P3/N5 的第二 actual normal 行及其零头

沿 4253 的同一实际有限 A 图，令
$$
N_A=E_3-a_0E_0-a_1E_1-a_2E_2,\qquad
K_A(N_A,E_j)=0\quad(j=0,1,2).
$$
全部 a0/a1/a2 仍是 4253(6) 仅用旧曲率 k 的明确式。
记
$$
Z_A=\widehat Q(N_A)=(0+0\epsilon+0\epsilon^2;\eta_B;\eta_C).
$$
原实际三阶列给字面
$$
T_3=\gamma\lambda^3 Z_A-\frac qpT_2+c_1T_1+c_0T_0.
\tag{20}
$$
gamma、lambda、c0、c1 与原 germ 同步；没有重新选择三阶曲率。

设
$$
E_{P3}=D^2P(T_0)[T_1,T_2]+P(T_1),\qquad
k_5=(T_5)_0+(T_4)_1+(T_3)_2 .
$$
由完整 P3/N5，
$$
\begin{aligned}
L_5(T_3)={}&2\kappa N_5-P_3-2\kappa\lambda_1k_5
-2\kappa a_n\ell_n(T_5)\\
&-2\kappa F_0(T_5)-2\kappa F_1(T_4)+E_{P3}.
\end{aligned}
\tag{21}
$$
E_P3 的每项至少含一个 odd 参数，准确有限展开见 4253(20)。
因此(21)给 L5(T3) 属于 I+(Xi,delta)，并保其所有原乘子。

定义两个实际 simple 线性余行
$$
\begin{aligned}
R_P={2\over3\gamma\lambda^3}
\left[P_3-E_{P3}+\frac qp\left(P_2-\frac12D^2P(T_0)[T_1,T_1]\right)
-c_1P_1-3c_0P_0\right],\\
R_5={L_5(T_3)+(q/p)K_5-c_1L_5(T_1)-c_0L_5(T_0)
\over\gamma\lambda^3}-{E_L\over v}\eta_C .
\end{aligned}
\tag{22}
$$
它们都是 I+(Xi,delta) 中的明确普通源。
尤其 qK5/p 项含未消失的 K5 主值，不能因为 q 是 odd 就先置零。

令
$$
U_P=u^2-2mu+2V,\qquad W_P=v^2-2mv+2V.
$$
用(19)(20)逐坐标，得到两个字面式
$$
\boxed{
R_P=bU_P\eta_B+cW_P\eta_C,\qquad
R_5=\Theta_5(v\eta_B-u\eta_C).}
\tag{23}
$$
未取商的原 P0 恒等仍是
$$
buU_P+cvW_P=2P_0-2zV .
$$
故
$$
\boxed{\begin{aligned}
2zV\Theta_5\eta_B
&=2\Theta_5P_0\eta_B-u\Theta_5R_P-cW_PR_5,\\
2zV\Theta_5\eta_C
&=2\Theta_5P_0\eta_C-v\Theta_5R_P+bU_PR_5 .
\end{aligned}}
\tag{24}
$$
只用同图已付 z、V 及物理幅度逆，就将两式回到实际 normal 二次
$$
q_A(X)=K_A(N_A,v_{\rm hom}(X,1))=q_2X^2+q_1X+q_0
$$
在两个真实 simple 点的评价。
即有(22)–(24)定义的普通费用
$$
\Theta_5q_A(x)=I_x+\Xi A_x+\delta B_x,\qquad
\Theta_5q_A(y)=I_y+\Xi A_y+\delta B_y,\qquad I_x,I_y\in I.
\tag{25}
$$
此处 x=0 或 y=0 仍代表允许的 simple 无穷远点；
不反 x、y 或 q2。

写 s=x+y、pi=xy，并置
$$
r_1=q_1+s q_2,\qquad r_0=q_0-\pi q_2 .
$$
同一旧 x-y 逆给
$$
\Theta_5r_1={\Theta_5q_A(x)-\Theta_5q_A(y)\over x-y},\qquad
\Theta_5r_0={x\Theta_5q_A(y)-y\Theta_5q_A(x)\over x-y}.
\tag{26}
$$
由两个右端的实际一次 delta 费用，全部三个两两乘积均有普通返回：
$$
\Theta_5^2(r_0,r_1)^2\subset J_X .
\tag{27}
$$
这不是只给 r0²、r1²，更不是先去约化。

4253 的固定伪除式
H3-Q2^5 Wjet=C0(Q0-pi Q2)+C1(Q1+s Q2)
和真实 Wjet 的原 odd 费用，可以原样正乘(26)。
所以
$$
\Theta_5\mathscr H_3(A)=I_H+\Xi A_H+\delta B_H,
\qquad
\boxed{\Theta_5^2\mathscr H_3(A)^2\in J_X.}
\tag{28}
$$
H3 是旧稿同一个非零、次数至多68的有理整数多项式；
这里没有重新计算它，也没有把 4197 的 m=0 单位移入本图。

(19)(27)(28)给准确分工：
Theta5 开部有原 normal 二次及纯 A 的完整有限厚度接口；
Theta5 的整个零面仍保，并由(19)支付 ell0。
本文不把 Theta5 单头付成全图单位，也不凭行数宣称该余面空。

## 6. 真正 primitive 五次查询与两个原偏导

沿 4249 的实际四框，令
$$
U^{\mathsf T}K_AU=G\,G_{\rm pr},\qquad
\widehat Q(X)=U^{\mathsf T}K_AX/G,\qquad
\mathscr Q(T)=\widehat Q(\gamma v(T)).
\tag{29}
$$
这里 G 是原实际尺度单位。
mathscrQ 是直参数 primitive 查询，故它的五个坐标都真正至多五次。
它的常项是 T0。
写
$$
\mathscr Q(T)=x_0(T)e_0+x_1(T)e_1+x_2(T)e_2
+Y_B(T)e_B+Y_C(T)e_C,
$$
$$
x_0(0)=x_1(0)=0,\quad x_2(0)=p,\quad
Y_B(0)=u,\quad Y_C(0)=v .
\tag{30}
$$
以下保持 x1、YB、YC 为这三个原 fixed K 多项式；
不以三个自由五次多项式替换它们。

完整原式(3)(8)给
$$
\begin{aligned}
DP(T_0)e_0&=3aV-3mz=:g_0,&
DP(T_0)e_2&=3\kappa V=:g_2,\\
B_N(T_0,e_0)&=-V/2-\Xi+(2a-1)E_0/4,&
B_N(T_0,e_2)&=\kappa E_0/2.
\end{aligned}
\tag{31}
$$
特别不是先把这个 Jacobian 在原商中的值当成预商逆。

对任意 X，定义带全部原父费用的仿射修正
$$
\boxed{
N^\flat(X)=N(X)-N_0+\Xi X_0
-E_0\left[\frac{2a-1}{4}X_0+\frac{\kappa}{2}(X_2-p)\right].}
\tag{32}
$$
它在 T0 的值为零，且字面有
$$
DN^\flat(T_0)e_0=-V/2,\qquad DN^\flat(T_0)e_2=0 .
$$
于是令
$$
\boxed{
\mathcal F_0(X)=-2N^\flat(X)/V,\qquad
\mathcal F_2(X)=\frac{P(X)-P_0-g_0\mathcal F_0(X)}{g_2}.}
\tag{33}
$$
在有序方向(e0,e2)上，D(F0,F2)(T0) 字面为单位矩阵。
这里只反旧 V、kappa 与非零有理数。
所有 E0、Xi 费用已经在(32)，并未隐藏于“模理想可逆”的一句话。

原 P、N 的反向式同样字面：
$$
\boxed{\begin{aligned}
P(X)&=P_0+g_0\mathcal F_0(X)+g_2\mathcal F_2(X),\\
N(X)&=N_0-\frac V2\mathcal F_0(X)-\Xi X_0\\
&\quad+E_0\left[\frac{2a-1}{4}X_0+\frac{\kappa}{2}(X_2-p)\right].
\end{aligned}}
\tag{34}
$$

## 7. 两坐标的固定有限反演；不产生新高 N 标签

在 R[T]/(T16) 中，保留(30)的 x1、YB、YC，
令
$$
X(T;Y_0,Y_2)=Y_0e_0+x_1(T)e_1+(p+Y_2)e_2
+Y_B(T)e_B+Y_C(T)e_C .
$$
写
$$
\mathcal F(T,Y)=
(\mathcal F_0(X(T;Y)),\mathcal F_2(X(T;Y))),\qquad Y=(Y_0,Y_2).
$$
有 F(0,0)=0、D_YF(0,0)=I 字面。
固定十五次纯多项式定义
$$
Y^{(0)}=(0,0),\qquad
Y^{(j+1)}=Y^{(j)}-\mathcal F(T,Y^{(j)})\pmod{T^{16}},
\quad0\le j<15,\qquad
Y^*=Y^{(15)} .
\tag{35}
$$
没有执行此递推。每一步只是一份有限公式。

因为 I-D_YF 在 (T,Y0,Y2) 中，
相邻两次迭代的 T 阶数每次至少增加1；
故 F(T,Y*)=0 mod T16，且 Y* 的常项为零。
这一论证对任意含 nil 的底环成立。

把实际两个多项式写作
$$
Y^{\rm act}=(x_0,x_2-p),\qquad dY=Y^{\rm act}-Y^* .
$$
按先改变 Y0、再改变 Y2 的固定顺序，
以单项式有限差商定义二阶矩阵 M：
$$
\mathcal F(T,Y^{\rm act})-\mathcal F(T,Y^*)=M\,dY .
$$
例如 M 的第 i 行第一项由
Fi(T,Y0act,Y2act)-Fi(T,Y0*,Y2act)
除以形式差 Y0act-Y0* 的单项式和定义；
第二项按 Y2 的同一规则定义。
这里不反两个差。M(0)=I，因此有限逆为
$$
M^{-1}=\sum_{j=0}^{15}(I-M)^j\pmod{T^{16}} .
$$
得到完整双向
$$
\boxed{
dY=M^{-1}\mathcal F(T,Y^{\rm act}),\qquad
\mathcal F(T,Y^{\rm act})=M\,dY\pmod{T^{16}}.}
\tag{36}
$$

对真正的 mathscrQ：
P(mathscrQ) 至多15次，N(mathscrQ) 至多10次，
而(32)的两个修正多项式至多5次。
所以(36)右端所有0至15系数都由
原 P0,…,P15、N0,…,N10、E0、Xi 明确返回。
F0 在次数11至15的值是原 primitive 次数给出的字面结构零；
它们不是新 N11,…,N15 标签。

因此在保同一 E0、Xi 和全部原定义后，
原全部 P16/N11 普通等价于：

- 原 P0、N0；
- x0 与 x2-p 的实际第1至5系数分别等于 Y0*、Y2* 的同阶系数；
- Y0* 与 Y2* 的全部第6至15系数为零。

最后二十条是同一实际三列 x1/YB/YC 的高相容源。
这三十条显示恢复/高余式存在五条由原 N 次数界引起的依赖；
本文不称它们独立，不用计数推余维或有限性。
也不把形式恢复 X* 的更高 N 系数免费当成原标签。
全部普通正反乘子已经由(32)–(36)的有限矩阵给出。

## 8. 真实 epsilon 平方的消项；一次 odd 项仍在

这里仍以同一个 primitive X=mathscrQ(T) 为操作数。
令
$$
X_{\rm ev}=X-X_1e_1,\qquad \mu=\tau X_{\rm ev}-X_0 .
$$
原 dual 代数的乘法给两个字面分解
$$
\boxed{\begin{aligned}
P(X)&=P(X_{\rm ev})-\frac{3\kappa}{2}\mu X_1^2,\\
N(X)&=N(X_{\rm ev})+X_1Z_\epsilon(X_{\rm ev})
+\frac{b_\epsilon}{2}X_1^2 .
\end{aligned}}
\tag{37}
$$
例如 P 的平方系数是
3kappa X0/2-3kappa tau(Xev)/2；
不能漏掉实际 A0 部分后错写成 -3kappa tauX/2。

于是实际纯 even 三次
$$
\mathscr C_{\rm ev}(X_{\rm ev})
=b_\epsilon P(X_{\rm ev})+3\kappa\mu N(X_{\rm ev})
$$
满足完整 ordinary 身份
$$
\boxed{
\mathscr C_{\rm ev}
+3\kappa\mu X_1Z_\epsilon(X_{\rm ev})
=b_\epsilon P(X)+3\kappa\mu N(X).}
\tag{38}
$$
这里 b_epsilon 在 J_X 的逆来自(11)(12)，不是新假定。
所以连同全部原 N，(38)可普通双向替换原 P。
中间项的每个系数均有(5)(9)的明确一次 delta 费用；
全厚度中不得删掉它。

若只取 Cev 的系数作为必要输入，
则每项在 I+(delta)，两两乘积才由(5)回到 J。
这条平方必要式甚至不需要 Xi=0；
但原 P 的双向恢复始终使用(38)的完整 odd 项。
本篇没有把这个必要平方理想代替原全部 P/N。

## 9. 原 germ、实际 K 列和两恢复坐标的连接

以实际局部参数写
$$
\Omega(t)=\gamma\rho(t)v(\psi(t)),\qquad
\rho(0)=1,\ \psi(0)=0,\ \psi'(0)=\lambda,
$$
$$
U_0=\gamma E_0,\quad
U_1=\gamma\lambda(E_1+\beta E_0),\quad
U_2=\gamma\lambda^2(E_2+\alpha E_1+d_gE_0).
$$
primitive 查询的前三系数准确为
$$
\boxed{\begin{aligned}
[\!T^0\!]\mathscr Q&=T_0,\\
[\!T^1\!]\mathscr Q&=T_1/\lambda-\beta T_0,\\
[\!T^2\!]\mathscr Q&=T_2/\lambda^2-\alpha T_1/\lambda
+(\alpha\beta-d_g)T_0 .
\end{aligned}}
\tag{39}
$$
因此实际 x0 的一次项为零、二次项为 p/lambda²，
x1 的一次项为 -2p/lambda。
simple 两列的一次项分别为 w/lambda-beta u、
r/lambda-beta v，不在未取商环先置零。
(35)(36)恢复的是这些实际 primitive 坐标；
所有(39)的原 germ 参数继续与同一 U、K、G 联立。

准确的有限系数运输是
$$
P(\widehat Q(\Omega(t)))=\rho(t)^3P(\mathscr Q(\psi(t))),\qquad
N(\widehat Q(\Omega(t)))=\rho(t)^2N(\mathscr Q(\psi(t))).
\tag{40}
$$
截断到16阶和11阶，它们分别是三角矩阵：
第 j 条对角为 lambda^j，因为 rho(0)=1。
完整逆可以依次做有限代入求 psi 的截断逆和 rho 的有限几何逆；
其所有分母仅是旧 lambda 的正幂及实际原尺度。
因此原16/11标签与 primitive16/11标签普通双向。
这没有把 rho(t) 或非线性 psi(t) 后的局部 lift 称作五次。

在实际五列定义环，(29)本身保留全部六个 ambient 坐标。
若把恢复值另记为 x0*、x2*，必须同时保
$$
x_0-x_0^*=0,\qquad x_2-p-Y_2^*=0
$$
的第1至5系数和(29)原 fixed K 表达，
以及(35)两组第6至15相容系数。
本篇没有把 x1、YB、YC 自由化，也没有任意重新选择原 gamma/G。

## 10. 原定义、G/D/F 随动和全部 mean

若独立原变量与实际五列代表存在定义差 DeltaX、DeltaG，
则完整 N 差仍是
$$
\boxed{
N_{G+\Delta G}(X+\Delta X)-N_G(X)
=B_{N,G}(X,\Delta X)+N_G(\Delta X)
+N_{\Delta G}(X+\Delta X).}
\tag{41}
$$
N 对 G 线性；最后一项必须使用改变后的整个 X+DeltaX。
完整 P 差是
$$
P(X+\Delta X)-P(X)
=DP(X)\Delta X+\frac12D^2P(X)[\Delta X,\Delta X]+P(\Delta X).
\tag{42}
$$
(32)(33)中所有 G、m、V、Xi、E0 同步按相同变量作有限差商；
不能固定 D/F 后改变 Gram。

具体地，置
$$
\Delta D=\Delta G H_\tau,\quad
\Delta\boldsymbol d=\Delta D\,1,\quad
\Delta F=\tau(\Delta\boldsymbol d)/2.
$$
保持(4)的完整 dual 乘法展开 Deltae 后，
$$
\begin{aligned}
\Delta\boldsymbol E={}&\Delta\boldsymbol e
-2\{D\Delta\boldsymbol d+\Delta D\,\boldsymbol d+
\Delta D\,\Delta\boldsymbol d\}\\
&-4\boldsymbol d\,\Delta\boldsymbol d-2(\Delta\boldsymbol d)^2\\
&+4F\Delta\boldsymbol d+4\Delta F\,\boldsymbol d
+4\Delta F\,\Delta\boldsymbol d .
\end{aligned}
\tag{43}
$$
全部五个原 mean 继续原样保留，或将(36)恢复值代入后用(41)–(43)
逐项返回。本文没有用一个 weighted mean 代替五个原 mean。

实际查询的定义差同样保
$$
\Delta\widehat Q=
G^{-1}\{(\Delta U)^{\mathsf T}KX+
U^{\mathsf T}K\Delta X+(\Delta U)^{\mathsf T}K\Delta X\}
$$
以及 G 逆本身的父误差。
实际 K 的帧变换使用同步的 Sym5 运输；
所有支撑差、曲率、gamma、lambda、G 都沿原已付图返回，
没有把任何新系数头当成单位。

所有有限式中的旧单位逆都可统一普通回返。
若 1-eu·u=epsilon_u 是实际已刊见证，
则对任何正整数 r，
$$
1-(ue_u)^r=\epsilon_u\sum_{j=0}^{r-1}(ue_u)^j.
\tag{44}
$$
有限表达出现的每个 u 的负幂都先正清，再按(44)回原标签。
(35)十五次递推、(36)十六项矩阵逆以及(17)二项 nil 逆都是固定有限式；
本文未执行任何一个递推或大系数展开。
它们的每个操作数已经在原变量中给出，不以规范零代表替代父标签。

## 11. 完整结论和保留的真实余图

在同一整个 J_X=I+(mathcalD,Xi) 上，已经得到：

1. b_epsilon 与 K5=L5(T2) 的实际普通逆，分别由 N2 与 N4/P2 返回；
2. (ell0,Theta5) 的普通单位理想；Theta5 零面不删除；
3. P3/N5 的两个实际 normal 线性行，Theta5²(r0,r1)² 和
   Theta5²H3(A)² 的完整原源返回；
4. 真正 primitive 查询的两个 A 坐标同时有限恢复；
   原全部 P16/N11 与(36)的低恢复及二十个高相容系数普通等价；
5. (38)不漏真实 epsilon 平方的全 P/N 消项，保所有一次 odd 费用。

Theta5 开部可接既刊同 normal 二次的全部支撑/纯 A 接口；
其整个零面有实际 ell0 逆以及上述双 P/N 恢复，
但仍须满足原 fixed K、全部 mean 和高相容源。
两边都没有选择一个有利复根、单头或 simple 有限图。

本篇不把这些恢复公式或行数解释为原图有限或空。
它给下一步 actual 高 P/N 与同一位置/权/尺度相容的完整普通输入；
所有 delta² 厚度、Xi 零头、原 simple 无穷远和定义费用均保留。
