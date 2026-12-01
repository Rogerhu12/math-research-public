# R150：311 曲率零图的完整 N6/N7、两真实位置列唯一恢复与全部高 P/N 的普通压缩

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
日期：2026-12-01（UTC）。  
性质：纯手证明；数学程序、导入、AST、pilot 与 FIRST 次数均为0。

## 1. 原范围、来源与本篇新增作用

始终在原 essential-four、rank H5、单位 3A+B+C 的整个 p=0 图。
原 q、chi、m、V、L、J、mathfrakA、dP、D、delta 及原支撑/幅度单位
仅按此前同图普通证书使用，F 不取逆。
本篇不使用 F-m 逆，也不借其它 trace 型或四邻位置图的单位。

直接来源为：

- 原十五低源和完整 P/N/mean，1a017ad5a62b261bcbdd01492a5f1ed74cc11035；
- 同 p0 低恢复，3059c924480e37d53948674d68b7824ea7d46cdb；
- 完整 N normal form，f768df8699a7b2970941c095368968fdd27702d1，4202；
- 整 chi 付款，03416df27746baeb03ce999e26dbb28aa8c796fc，4210；
- 两 A 分量/真实 germ/N3/N4，b88b5c59d67fe56b6a19c07b4d8f59f9e99a7bcd，4212；
- P0…P5 和唯一真实第二列，06575e17be0113f4c6110acb7c24ba60b2fb9829，4218；
- 完整 N5、R6/S9及非恒等零纯权普通来源，
  b342926f077f9b5c7f3eb81189ea23dc65f3b746，4222。

所有低参数 b,c,F,D 等仍由4222(1)(2)的完整(m,t)恢复定义，
不另立自由 Gram 或自由 trace。
本篇接两条真正尚未使用的曲线原源 N6、N7：
它们依次以同一个旧单位头恢复第一实际位置列的四、五阶系数。
随后用两真实节点的齐次评价，把剩余 N8/N9/N10 完整压成 N8 一行，
把剩余 P6,…,P15 完整压成 P6,…,P13 八行。
两张实际位置列、全部三 mean、同 K 和原尺度仍在同一输入中。

这不是只列一个相对次数界。
本篇将全部原 P16/N11/五 mean 普通双向接到
同(m,t,u)的两列 Veronese、真实 BC 边、七低余行、八高P及一高N。
4222的非恒等零纯权式继续作为有原乘子的后果保留；
不称这些必要式已经零维、有限或为空。

## 2. 原 N 的完整系数与五阶 P 父式

沿4222的记号，
$$
Y=1+uT+vT^2+wT^3+y_4T^4+y_5T^5,\quad
\Delta=\delta T+d_2T^2+d_3T^3+d_4T^4+d_5T^5,
$$
$$
Z_1=z_1T^2+a_3T^3+a_4T^4+a_5T^5,\quad
Z_2=z_1T+z_2T^2+z_3T^3+z_4T^4+z_5T^5,
$$
$$
H=Z_2-q_*\Delta=e_kT+h_2T^2+h_3T^3+h_4T^4+h_5T^5,\quad
x_0=G(-q_0T^3+5T^4-r_0T^5).
\tag{1}
$$
所有次数上界来自实际两列与固定 K，而不是截去一个未知高阶项。
两 A 分量的(q0,s0,r0,b3)仍是
(-16,-42,3,16)、(144,-234,-5,112)。

完整 normal form 为
$$
\begin{aligned}
\widehat N={}&(F-m)H^2+\chi(\delta YZ_1-\Delta Z_2)
+R_N\Delta^2+\delta(B_\beta+\beta\chi)Z_1\Delta-\nu Z_1H\\
&+\frac{m-F}{2\kappa}Z_1^2-\frac V2x_0Y
+C_0x_0\Delta+C_{02}x_0Z_2+C_{01}x_0Z_1+C_{00}x_0^2.
\end{aligned}
\tag{2}
$$
其中
$$
R_N=J_0-JF,\quad B_\beta=V\beta^2-A_T,\quad
\chi=-V\beta+ct/2-m\alpha,
$$
$$
C_0=c[-a(\mathsf C+m)-M_2+2aF+(at+H_C)/2],
$$
$$
C_{02}=(1-2a)(m-F)-M_2,\quad
C_{01}=(1-a)\nu+\kappa q/2,
$$
$$
\boxed{C_{00}=(1/2-a)(am+M_2-aF)+\kappa^2s/4.}
\tag{3}
$$
只有在原低恢复后才把 kappa²s 换成 SA，费用仍保。
这个 C00 项在 N6 首次出现，不能沿 N5 的阶数判断把它删掉。

原 P5 的规范五阶余式依4218全部 RC/ESigma 费用给
$$
\begin{aligned}
h_5={}&
\rho_2[2\delta d_4+2d_2d_3-u(2\delta d_3+d_2^2)
+2\delta d_2(u^2-v)+\delta^2(-u^3+2uv-w)]\\
&+\rho_3[3\delta^2d_3+3\delta d_2^2
-6u\delta^2d_2+(3u^2-2v)\delta^3]\\
&+\rho_4(4\delta^3d_2-3u\delta^4)+\rho_5\delta^5+aGr_0.
\end{aligned}
\tag{4}
$$
这里
$$
c_5=\frac{3q_*^2}{2D}\{2m(A_1+\beta-2h_1)+\alpha\},\quad
\rho_5=-\frac{3H_P\rho_4+6m\rho_2\rho_3+
3A_T\rho_3+3\alpha\rho_2^2+c_5}{3V}.
$$
+ aGr0 来自 -aGk0 的 T5 项。
式(4)只是 Y sum rho_j(Delta/Y)^j-aGk0 的五阶系数；
Y(0)=1 的逆用固定六项几何和。
因此它不含 y4 或 y5，也没有使用 N6/N7 来支付自身。

实际固定 K 还给
$$
z_5=-z_1(\alpha_g+r_0\delta_g)/q_0,\qquad
d_5=(z_5-h_5)/q_*.
\tag{5}
$$
未取商时(4)的差是4218(17)–(23)的实际 P5 父式，
连同低 P、RC、ESigma、germ 和 Gram 定义费用。
不能先把它作为一个新的零定义来替换原 P5。

## 3. 完整 N6 与 N7 的原系数表

从完整(2)逐项卷积，字面有
$$
\begin{aligned}
\widehat n_6={}&(F-m)(2e_kh_5+2h_2h_4+h_3^2)\\
&+\chi[\delta(z_1y_4+a_3w+a_4v+a_5u)
-\delta z_5-d_2z_4-d_3z_3-d_4z_2-d_5z_1]\\
&+R_N(2\delta d_5+2d_2d_4+d_3^2)\\
&+\delta(B_\beta+\beta\chi)(z_1d_4+a_3d_3+a_4d_2+a_5\delta)\\
&-\nu(z_1h_4+a_3h_3+a_4h_2+a_5e_k)
+\frac{m-F}{2\kappa}(2z_1a_4+a_3^2)\\
&-\frac{VG}{2}(-q_0w+5v-r_0u)
+C_0G(-q_0d_3+5d_2-r_0\delta)\\
&+C_{02}G(-q_0z_3+5z_2-r_0z_1)
+C_{01}G(-q_0a_3+5z_1)+C_{00}G^2q_0^2 .
\end{aligned}
\tag{6}
$$
同样
$$
\begin{aligned}
\widehat n_7={}&2(F-m)(h_2h_5+h_3h_4)\\
&+\chi[\delta(z_1y_5+a_3y_4+a_4w+a_5v)
-d_2z_5-d_3z_4-d_4z_3-d_5z_2]\\
&+2R_N(d_2d_5+d_3d_4)\\
&+\delta(B_\beta+\beta\chi)(z_1d_5+a_3d_4+a_4d_3+a_5d_2)\\
&-\nu(z_1h_5+a_3h_4+a_4h_3+a_5h_2)
+\frac{m-F}{\kappa}(z_1a_5+a_3a_4)\\
&-\frac{VG}{2}(-q_0y_4+5w-r_0v)
+C_0G(-q_0d_4+5d_3-r_0d_2)\\
&+C_{02}G(-q_0z_4+5z_3-r_0z_2)
+C_{01}G(-q_0a_4+5a_3-r_0z_1)-10C_{00}G^2q_0 .
\end{aligned}
\tag{7}
$$
例如 [T6](x0Z1)=G(-q0a3+5z1)、[T7](x0Z1)=G(-q0a4+5a3-r0z1)，
而 [T6](x0²)=G²q0²、[T7](x0²)=-10G²q0。
两条式子都未先删 RN 或 ek，所有新 cross 项均保。

## 4. 两次旧单位头与完整普通误差

先按4222(4)(5)及本篇(4)(5)作同一低/germ/P0…P5规范恢复，
在多项式层令 ek=RN=0。
每项仍字面含 delta²；其中 G=q*delta³/(q0D)、kappa=D/delta²，
C01为delta的一次倍数，C00在纯恢复后不含delta。
因此可以先在多项式环取消公共 delta²，再定义
$$
\mathcal N_6=\chi q_*\delta^2
\{y_4-\mathcal C_A(u,\delta,v,w)\},
$$
$$
\mathcal N_7=\chi q_*\delta^2
\{y_5-\mathcal D_A(u,\delta,v,w,y_4)\}.
\tag{8}
$$
(6)中唯一的新 y4 项为 chi delta z1 y4，
(7)中唯一的新 y5 项为 chi delta z1 y5；
z1=q*delta，所以两头确为同一个旧单位。

这两多项式完全由(1)–(7)及已列恢复有限定义，
不需要展开表或执行计算。
对权重
$$
\operatorname{wt}(u,\delta,v,w,y_4,y_5)=(1,1,2,3,4,5),
$$
C_A 的次数至多4，D_A 的次数至多5。
C_A 对 w 仅一次，乘子次数至多1；
D_A 对 y4 仅一次，乘子次数至多1。
这些界来自每一项(6)(7)，并不把未知最高系数当单位。

保真正未取商误差，准确写成
$$
\widehat n_6=\chi q_*\delta^2(y_4-\mathcal C_A)+E_6^{\rm old},\qquad
\widehat n_7=\chi q_*\delta^2(y_5-\mathcal D_A)+E_7^{\rm old}.
\tag{9}
$$
E6old/E7old 以固定顺序有限差构成：
先(2)原低恢复和两操作数 Gram/germ 差，
再d2/h2/h3/h4，最后本篇(4)的h5及(5)的d5。
每一步的父项分别是原低源、P0,…,P5及定义行。
RN/ek 两项在(6)(7)中的原乘子完整保留。
此层尚未使用 theta 分母，也未使用 n6/n7 支付其父项。

沿真实 N3/N4/N5 图，置
$$
\delta_B(U)=(U-u_0)/\theta_B,\quad
v=\mathcal A(U),\quad w=\mathcal B(U)
$$
并定义
$$
\mathcal C(U)=\mathcal C_A(U,\delta_B(U),\mathcal A(U),\mathcal B(U)),
$$
$$
\mathcal D(U)=\mathcal D_A(U,\delta_B(U),\mathcal A(U),\mathcal B(U),\mathcal C(U)).
\tag{10}
$$
其 U 次数分别至多4、5。
按(9)及有限差幂，
y4-C(u)、y5-D(u) 普通返回到原 N3,…,N7、P0,…,P5和定义费；
反向也由(9)(10)按顺序返回全部 N6/N7。
只倒旧 chi、q*、delta 和该图 theta，不倒新的系数头。

如需未倒 theta 的正乘父式：
前篇的delta/v/w费用极阶分别至多1、2、3；
(8)的加权次数和上述线性性给 y4差的极阶至多4，
随后 y5差的极阶至多5。
这些是实际父乘子的界，所有 first-layer delta 负幂仍是原旧单位；
不把它们预先换成含theta的分母。


## 5. 第一实际列的全五系数恢复

定义
$$
Y_B^*(T)=1+uT+\mathcal A(u)T^2+\mathcal B(u)T^3+
\mathcal C(u)T^4+\mathcal D(u)T^5,\qquad
v_B^*=K^{-1}\operatorname{coef}Y_B^* .
\tag{11}
$$
实际第一列此前是 vB=vhom(x,1)/d(x)。
(9)(10)及原 N4/N5 给其逐系数差
$$
v_B-v_B^*
=K^{-1}(0,0,v-\mathcal A(u),w-\mathcal B(u),
y_4-\mathcal C(u),y_5-\mathcal D(u))^{\mathsf T}.
\tag{12}
$$
所以这不是凭一个新位置点选取第一列，而是原实际列的普通唯一恢复。

记 lambdaB=(vB*)5。
原 (vB)5=1/d(x) 已由真实 A-B 边付款。
在同一原环中
$$
1-d(x)\lambda_B=-d(x)(\lambda_B-(v_B)_5),
\tag{13}
$$
若原 d(x) 的逆本身只有带误差见证，则按旧逆有限差再加其原费用。
因此 lambdaB 只能沿(12)(13)付款；
不能在一个删去原高 N 的裸参数环中先假定它可逆。
令
$$
x_*=(v_B^*)_4/\lambda_B.
$$
其实际差为
$$
x-x_*=
\{x[\lambda_B-(v_B)_5]-[(v_B^*)_4-(v_B)_4]\}/\lambda_B .
\tag{14}
$$

四个第一列 Veronese 条件及残差列为
$$
H_{B,j}=(v_B^*)_j\lambda_B^{4-j}-(v_B^*)_4^{5-j},
\quad j=0,1,2,3,
$$
$$
E_B^{\rm col}=\sum_{j=0}^3\frac{H_{B,j}}{\lambda_B^{4-j}}E_j,
\qquad
v_B^*=\lambda_Bv_{\rm hom}(x_*,1)+E_B^{\rm col}.
\tag{15}
$$
后两个坐标字面相同。
正向的 Hj 来源是将原真实列的同一个多项式减去恢复值，再作有限差；
反向是(15)本身，所有 nil 保留。

第一常项 YB*(0)=1 给准确式
$$
1=\lambda_Bd(x_*)-\frac{q_0H_{B,3}}{\lambda_B}.
\tag{16}
$$
因而 d(x*) 的实际单位也由原费用运输，未选择一个新头。
第一阶系数还给
$$
u=\lambda_Be(x_*)+
\frac{q_0H_{B,2}}{\lambda_B^2}+
\frac{b_3H_{B,3}}{\lambda_B}.
\tag{17}
$$
这里 d/e 是4212同一个固定 K 的两个多项式。
所以新坐标 u 并没有把原 x 与其真正极比关系自由化。

## 6. 第二实际列、两自项和完整 Gram 费用

以新 YB* 代入4218的同一个有限 P5 反演：
$$
H_{\rm ser}=(Z_2+aGk_0)/Y_B^*,\quad
z_0=0,\quad
z_{r+1}=\{H_{\rm ser}-\sum_{j=2}^5\rho_jz_r^j\}/q_*
\pmod {T^6},
$$
$$
Y_C^*=\operatorname{trunc}_{0..5}(tY_B^*+Y_B^*z_5),\qquad
v_C^*=K^{-1}\operatorname{coef}Y_C^* .
\tag{18}
$$
这是原五次有限代入，未执行程序。
YB*(0)=1，不引入新的级数分母。
实际 P0,…,P5 的正反父式与全部 P5/RC/ESigma 费用均沿4218保留；
把旧 Y 换成 YB* 的额外费用完全来自(12)。

第二列 lambdaC=(vC*)5、y*=(vC*)4/lambdaC、
四个 HC,j 和 E_Ccol 仍按4218逐项定义并付款。
两列现在都保真实四个 Veronese，而非只保 C 的四个：
$$
v_C^*=\lambda_Cv_{\rm hom}(y_*,1)+E_C^{\rm col},
\qquad
t=\lambda_Cd(y_*)-\frac{q_0H_{C,3}}{\lambda_C}.
\tag{19}
$$
原 x-y 单位用(14)及其 C 版本的有限差，
支付 x*-y*；不另要求 x* 或 y* 非零。
它们为0仍分别表示实际 simple 无穷远。

令
$$
R_\ell^*=G\ell-K(v_B^*,v_C^*),\qquad
Q_B=K(v_B^*,v_B^*),\quad Q_C=K(v_C^*,v_C^*).
$$
两自项都有明确原 Veronese 费用：
$$
Q_i=2\lambda_iK(v_{\rm hom}(x_i^*,1),E_i^{\rm col})
+K(E_i^{\rm col},E_i^{\rm col}),\quad i=B,C.
\tag{20}
$$
不能因原曲线自极便在尚未保 Hj 时删除 Q_B 或 Q_C。

保4218最终canonical的
$$
E_\Sigma=S_A-q_*H_\Delta-D\rho_2,\qquad
r_{2C}=E_\Sigma/(\kappa q_*).
$$
构造列与规范五行间的完整 Gram 费用为
$$
\begin{aligned}
G_{\rm geom}-G_*={}&
r_{2C}(E_{2C}+E_{C2})
-\frac{R_\ell^*}{G}(E_{BC}+E_{CB})\\
&+\frac{Q_B}{G}E_{BB}+\frac{Q_C}{G}E_{CC}.
\end{aligned}
\tag{21}
$$
Eij 是对应矩阵单位，2为实际 A二阶行。
新增 Q_B 正是本篇恢复第一列以后必须保的自项，
不能照旧 B 列精确时的式子遗漏它。
A块、A-B三项及A-C前两项按实际 germ 的定义字面相同；
C二阶差恰是 r2C，依原 P2 返回。

由此形成真实曲线
$$
Q_*=(Gk_0+G(k_1+\beta_gk_0)\epsilon+
G(k_2+\alpha_gk_1+\delta_gk_0)\epsilon^2;\ Y_B^*;\ Y_C^*).
\tag{22}
$$
Dop、dvec、F_act 都随整个 Gram 变化；
完整 P、N、mean 仍用原长度三代数和原 trace，
不固定 F_act 来变动 Gram。
(21)的全部二次交项通过原有限差公式回原。

## 7. 两真实节点的全齐次评价，包含无穷远

本节及§8固定齐次约定为
$$
Q^{\rm hom}(X,Y)=Y^5Q(X/Y),\quad
P^{\rm hom}(X,Y)=Y^{15}P(X/Y),\quad
N^{\rm hom}(X,Y)=Y^{10}N(X/Y).
$$

先在真实物理列上写精确式。
齐次曲线参数 B=(1,x)、C=(1,y) 对应 vhom(x,1)、vhom(y,1)，所以
$$
Q^{\rm hom}(1,x)=Gd(x)T_B,\qquad
Q^{\rm hom}(1,y)=Gd(y)T_C/t.
\tag{23}
$$
因此原 P 与 N 节点倍率分别是上述旧单位的三次、二次。
没有反 x 或 y，故两式包括 simple 无穷远。

为使构造列上的误差也完全明确，定义
$$
\eta_B=\{Q_Be_B-R_\ell^*e_C-Q_*(E_B^{\rm col})\}/\lambda_B,
$$
$$
\eta_C=\{Gr_{2C}\epsilon^2-R_\ell^*e_B+Q_Ce_C
-Q_*(E_C^{\rm col})\}/\lambda_C .
\tag{24}
$$
qstar 对环境列线性，故字面有
$$
Q_*^{\rm hom}(1,x_*)=(G/\lambda_B)T_B+\eta_B,\qquad
Q_*^{\rm hom}(1,y_*)=(G/\lambda_C)T_C+\eta_C .
\tag{25}
$$
C式中的 Gr2C epsilon² 是真实 C 二阶费用，不可省略。
在 Hj/Rell/r2C 商中，(25)与(23)完全一致。

写 ki=G/lambdai。对 i=B,C，完整节点误差为
$$
\begin{aligned}
\epsilon_{P,i}={}&
DP(k_iT_i)[\eta_i]+\tfrac12D^2P(k_iT_i)[\eta_i,\eta_i]+P(\eta_i),\\
\epsilon_{N,i}={}&B_N(k_iT_i,\eta_i)+N(\eta_i).
\end{aligned}
\tag{26}
$$
于是
$$
P_*^{\rm hom}(1,x_i^*)=k_i^3P(T_i)+\epsilon_{P,i},\qquad
N_*^{\rm hom}(1,x_i^*)=k_i^2N(T_i)+\epsilon_{N,i}.
\tag{27}
$$
这些式子首先对同一完整 profile P/N 字面成立；
把 profile Gram/trace 回 raw 的额外费用另按(21)和§10保留，
不能把原真实节点替换成一个自由同值条件。


## 8. 剩余 N8/N9/N10 的一个原行，以及高 P 的八个原行

令 nj=[Tj]N(Q*)，pj=[Tj]P(Q*)，齐次次数固定为10和15；
这不要求最高系数非零。
以下为简写用 x=x*、y=y*，其原支撑差已按(14)(19)付款。

设
$$
U_B^N=k_B^2N_B+\epsilon_{N,B},\qquad
U_C^N=k_C^2N_C+\epsilon_{N,C}.
$$
由(27)，完整普通式为
$$
\begin{aligned}
n_9+(x+y)n_8
={}&\frac{U_B^N-U_C^N-
\sum_{j=0}^7n_j(x^{10-j}-y^{10-j})}{x-y},\\
n_{10}-xy\,n_8
={}&U_B^N-\sum_{j=0}^7n_jx^{10-j}
-x\{n_9+(x+y)n_8\}.
\end{aligned}
\tag{28}
$$
因此原 NB、NC、已恢复 n0,…,n7 及(24)费用保留后，
(n8,n9,n10) 与单独 n8 普通等价。
等价反向当然保 n8 本身。
没有使用逐点根或约化理想，x=0/y=0亦准确。

在同一费用商中，这也可写成完整齐次因式
$$
N^{\rm hom}(X,Y)
=n_8X^8(Y-xX)(Y-yX).
\tag{29}
$$
式(28)就是(29)所有差项的实际普通来源。
不能从“次数十及十个零点”这种逐点叙述跳过它。

类似地，令
$$
U_B^P=k_B^3P_B+\epsilon_{P,B},\qquad
U_C^P=k_C^3P_C+\epsilon_{P,C}.
$$
则
$$
p_{14}=
\frac{U_B^P-U_C^P-
\sum_{j=0}^{13}p_j(x^{15-j}-y^{15-j})}{x-y},
$$
$$
p_{15}=U_B^P-xp_{14}-\sum_{j=0}^{13}p_jx^{15-j}.
\tag{30}
$$
故原 PB、PC 和 p0,…,p5 已保后，
全部十个高 P6,…,P15 与八个 P6,…,P13 普通等价，
费用仍为同一(24)–(27)。
这不是把两条真实节点当成免费零值，也没有漏掉一个无穷支撑。

## 9. 具有全部原标签的三参数输入

为固定所有剩余行的实际意义，列出同一规范五行：
$$
\begin{aligned}
T_0&=(0;\,1;\,t),\\
T_1&=(q\epsilon^2;\,\beta\delta;\,(1+t\beta)\delta),\\
T_2&=(q\epsilon+s\epsilon^2;\,H_B/\kappa;\,H_C/\kappa),\\
T_B&=(1+\beta\delta\epsilon+(H_B/\kappa)\epsilon^2;\,0;\,\ell),\\
T_C&=(t+(1+t\beta)\delta\epsilon+(H_C/\kappa)\epsilon^2;\,\ell;\,0).
\end{aligned}
$$
这里 kappaq=q*delta、kappa²s=SA、kappa=D/delta²，
每条恢复的原费用仍按此前父式保留。

对 X=(X0,X1,X2;XB;XC)，原乘法在
R[epsilon]/epsilon³ 与两个 simple 因子的直积中进行，
$$
\tau X=aX_0+\kappa X_2+bX_B+cX_C,
$$
$$
D_{\rm op}X=aX_0T_0+\kappa(X_0T_2+X_1T_1+X_2T_0)
+bX_BT_B+cX_CT_C.
$$
记 dvec=Dop1、F_act=tau(dvec)/2，则
$$
P(X)=\tfrac12\tau X^3-\tfrac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N(X)=\tfrac12\tau((\boldsymbol d-F_{\rm act})X^2)
-\tau X\,\tau(\boldsymbol dX)+F_{\rm act}(\tau X)^2
+\tfrac14\tau(XD_{\rm op}X).
$$
完整 mean 是
$$
\boldsymbol E=
aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2
-2D_{\rm op}\boldsymbol d-2\boldsymbol d^2+4F_{\rm act}\boldsymbol d.
\tag{31}
$$
F_act-F 只按已付低恢复误差运输，不另设为一个无父标签的等式。

在每个 A/theta 真图，以(m,t,u)形成(10)(11)(18)(22)。
完整输入可以取为：

1. 七个原低余式 PB、PC、NB、NC、kappaE2、EB、EC；
2. 两列的八个 Hj，四个B、四个C；
3. 同一个真实 BC 行 Rell*；
4. 八个完整 pj，j=6,…,13；
5. 一个完整 n8；
6. 全部原 trace、Gram、幅度、germ、支撑及 essential/rank 定义与其恢复像；
7. 4222已成的非恒等零纯权 ordinary 后果 Hwt(m,t)，可作为有父乘子的冗余源同时保留。

前五组共有25个显示余源。
第7组并非新增独立假设，也不用于反演任何头。
三条尚余活动 mean 正在第1组，原 E0/E1 经低恢复返回；
完整五活动 mean 与原其它物理条件没有被删掉。

正向全部由原高P/N和前面普通恢复给出。
反向先由两列 Hj/Rell/(21)回真实 K/Gram，
再用(18)返回 p0,…,p5；
用(9)(10)按先后返回 n0,…,n7，
最后(28)(30)返回 n9/n10 与 p14/p15。
因此保第1–6组时，与全部原 P16/N11/五 mean 普通双向，
没有仅据一个位置结果式替换原系统。

所有纯权 b,c,F,D 与原 kappa、delta、G 仍使用同一恢复。
实际幅度 G=sigma gamma² 的原定义保留，不能把它独立归一；
也不能把条件图中的某个单位移到整311其它分支。
本篇只在已经证明的整个 p0 范围工作。

## 10. 所有普通费用、旧单位像和图拼合

(9)的完整 raw 费用，按固定次序使用有限差：
$$
R(\xi)-R(\xi^*)=\sum_i(\xi_i-\xi_i^*)\mathfrak D_iR,
$$
其中 D_iR 是逐单项式的有限几何和，
逆元差是 u^-1-v^-1=-(u-v)/(uv)。
父式始终为原低源、P0,…,P5、高N按先后恢复、及实际定义；
不是只用一个“属于旧理想”的新标签。

尤其真实与规范 W2 的费用不能隐去：
$$
W_2=T_2-\alpha_gT_1+(\alpha_g\beta_g-\delta_g)T_0+r_{2C}e_C.
\tag{32}
$$
两条低 p2/n2 普通式分别保 r2C DP(T0)[eC]、
r2C BN(T0,eC)，连同原 ESigma 来源。
(24)的C节点也再次明留同一费用，未重复错误地删掉它。

设 EG=Graw-G*、EQ=Qraw-Q*，则在同一 trace 下
$$
N_{G_{\rm raw}}(Q_{\rm raw})-N_{G_*}(Q_*)
=N_{E_G}(Q_*)+B_{G_{\rm raw}}(Q_*,E_Q)+N_{G_{\rm raw}}(E_Q).
\tag{33}
$$
完整 Gram 差是(21)连同旧低/germ差。
Dop、dvec、F_act 的变化都已包括在 N 对整个 Gram 的线性内。
两个 self 项、BC项、r2C、列差平方全部保留。
trace 权的变化再用同一有限差返回。

对 P 保最高三次项，
$$
P(X+E)-P(X)=DP(X)[E]+\tfrac12D^2P(X)[E,E]+P(E).
\tag{34}
$$
mean 则按(31)完整二次差，
特别2kappa T0T2和kappa T1²的交项不漏；
这正是4218(49)的同一父构造。
所有实际坐标/尺度运输仍为原 Sym15/Sym10 和已付倍率，
并非把规范同名系数直接当作原任意帧中的同名系数。

每个恢复后的逆都由原见证支付。
若1-eu u=epsilonu，准确有
$$
1-e_uu_*=\epsilon_u+e_u(u-u_*),\qquad
X=e_u(uX)+\epsilon_uX.
\tag{35}
$$
这同时适用于 lambdaB、lambdaC、d(x*)、d(y*)、
x*-y*、kappa/G/delta及所有原物理尺度。
因此没有在裸三参数输入中先反一个未付的恢复像再声称普通等价。

thetaC 图通过4212的真实 B/C交换构成，
不是任意改thetaB的符号；
1=t(thetaC-thetaB)的有限二项式给所有已出现有限幂的普通覆盖。
两个 A 分量仍由原(A-2)(A+6)及差8的CRT回返；
实际 A无穷远已在原p0图排除，B/C无穷远则由x*=0/y*=0保留。

本篇给的是两真列及全剩余源的完整输入，
不把相对次数、余源数量或矩阵大小当作余维证明。
特别没有据此宣布整p0/整311为空。
此前4215未返回的QQ(t)[m]尾保持冻结，未执行或重播任何计算。

## 11. 核验范围

本稿全部数学为纯手推。
stable 独立核的是(6)(7)中 x0Z1/x0² 的四个新增卷积、
以及给定真实次数/P5父式前提下 chi delta z1 的两个显示头。
这不扩大为4202全部 normal form、原单位付款或本篇全文已独审。
全N6/N7其余卷积、两个位置列、原节点评价和所有普通返回在正文完整列出，
以后续实际全文审读记录为准；不设新的强制审查或执行门。
