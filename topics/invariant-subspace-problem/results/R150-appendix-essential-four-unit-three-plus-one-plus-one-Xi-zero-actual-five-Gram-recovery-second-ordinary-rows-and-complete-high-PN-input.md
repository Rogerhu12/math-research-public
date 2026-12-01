# R150：整交差平方零的 Xi 面、三纯权与固定 K 的完整五列 Gram 相容及高 P/N 输入

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro。日期：2026-12-01（UTC）。  
性质：纯手推；数学程序、导入、AST、pilot、FIRST 和矩阵执行均为 0。

## 1. 范围及与已刊输入的区别

只在原 general-trace 3A+B+C、rank H5 的同一物理图工作。
I 保全部原 P16/N11、五 mean、固定 K、真实幅度及定义。
沿旧记号
$$
\delta=r_{\rm raw}-\frac vu w,\qquad
\mathcal D=\kappa\delta^2,\qquad J_X=I+(\mathcal D,\Xi).
\tag{1}
$$
不将 delta 平方零改为 delta 零，也不使用 p0 分支的五 Gram 单位。

直接来源：

- 4224，221bc7ba591aa206e6add3cd81f4ec57f793e388：
  整个交差平方零层的 m/p、三 odd 费用和 P2 两头。
- 4249，8bab52aa353788764ecad3a6fbb4451ecb689af5：
  真实四框、原 G 尺度、全部 BN 首两行、完整高 N 和有限 P 反演。
- 4259，079fd68f75fce0005bfe84f8b0aaee74b3b02d86：
  整个 J 上 V 的普通逆。
- 4262 的最终正文：完整 Xi0 双 P/N 与 L5 两头；
  本篇不反其 Theta5 单头。
- 4266 同一七 pure 源，50eea3e6063ea276eaeda99f5ddf0fa5c8ca678f：
  正式 832 行版本的(1)–(45)。
  本篇沿其精确六个 profile 误差，而不重新定义这些来源。
- 原 K，303ee02c675847995792a0c174d2312b88bd181c。

新的步骤是把这三个纯权变量接回同一个实际 K：
两条 second-Gram 在完整平方配方后已经是 ordinary 源，
不必再平方它们；第一 jet 的差仍保其平方零厚度。
随后全部五列及其 Gram 可显式恢复，原高 P/N 变成同一组
纯权和实际位置上的固定有限表达。

这里没有判断该六参数输入有限或为空。
所有已经结束的 FIRST 及其未返回尾均未使用。

## 2. 同一三纯权 profile

保持 4266 的定义
$$
U=u/m,\quad W=v/m,\quad
\sigma=U+W,\quad\pi=UW,\quad
\Delta=U-W,\quad D=\Delta^2,
$$
$$
Z=\kappa p/m,\quad \omega=V/m^2,\quad
q=1-Z,\quad Q=\sigma-2,\quad S_2=2(1-\omega).
$$
此处 q 不是原 q_raw，D 不是原 mathcalD。
原 P0 的普通消元为
$$
Z^\sharp=1-\frac{2Q+2(3-\sigma)\omega}{\pi},
\qquad Z-Z^\sharp=\frac{2P_0}{\pi m^3}.
\tag{2}
$$
本篇§2–9的全部字面定义、比较和误差身份先保实际
$Z=\kappa p/m$，不将它与 $Z^\sharp$ 混名。
因此这些中间式暂以 $(\sigma,\pi,\omega,Z)$ 书写。
只在§10形成最终(45)时，才按4266§10.1的固定顺序施
$Z\mapsto Z^\sharp$；该步骤的完整有限差见§10.1。
最后的三纯权结论使用这个已运输的输入，而不是提前删去(2)的费用。

首一 U 二次及两个真实权为
$$
U^2-\sigma U+\pi=0,\qquad W=\sigma-U,
$$
$$
n=\frac{\sigma q-S_2}{\pi},\quad a=1-n,\quad
E=nS_2-q^2=bcD,
$$
$$
c=\frac{(n\sigma-2q)U+2S_2-\sigma q}{D},
\qquad b=n-c.
\tag{3}
$$
整个二次环保留两个根，不选复嵌入。

为使输入自含，重列同一 profile 的有限定义：
$$
f_*=1-Z-\frac{\omega}{4Z},\quad
X_*=2f_*-Z-\omega,\quad
H_f=\frac{QX_*+2(f_*-Z)\omega}{\pi},\quad
K_f=f_*+Z-H_f,
$$
$$
\mathcal A_{\rm wt}=\pi+2\sigma-\sigma^2-2\omega,
$$
$$
R_Q=2\{H_f+a\omega-(1+Z)(f_*-Z/2)\},\qquad
R_A=6Z^2-2\omega K_f,
$$
$$
T_*=\frac{R_A+(Q+2\omega)R_Q}{\pi Z},
\qquad \mathcal C_*=\mathcal A_{\rm wt}R_Q-Q R_A .
\tag{4}
$$
这里 mathcalA_wt 仅是权组合，与§3起的实际位置参数 A 独立。
继续置
$$
S_3=\sigma S_2-\pi q,\quad
Y_*=2X_*-2(f_*-Z)\omega-\pi T_*,
$$
$$
H=\frac{qY_*-S_2X_*}{\pi E},\qquad
R=\frac{S_3X_*-S_2Y_*}{\pi E},
$$
$$
B_*=HU+R,\quad C_*=HW+R,\quad
l_*=\frac{DT_*}{E},\quad M_*=Hq+Rn,
$$
$$
h_*=B_*-aU-cl_*,\quad j_*=C_*-aW-bl_*,
$$
$$
d_*=2f_*-a-M_*,\qquad
S_*=2(f_*-M_*-aZ+T_*).
\tag{5}
$$
R 是 mean 的仿射常数，既不是 r_raw，也不是位置坐标。

这些恢复量与实际值的误差
epsilon_f、epsilon_l、epsilon_B、epsilon_C、epsilon_d、epsilon_S
精确沿 4266(14)–(19)。
特别
$$
\varepsilon_h=\varepsilon_B-c\varepsilon_l,\qquad
\varepsilon_j=\varepsilon_C-b\varepsilon_l,\qquad
\varepsilon_M=b\varepsilon_B+c\varepsilon_C,
$$
$$
\varepsilon_d=2\varepsilon_f-\varepsilon_M,\qquad
\varepsilon_S=2(\varepsilon_f-\varepsilon_M+\varepsilon_T).
\tag{6}
$$
全部有实际 P0/E0/N0/P2/N2/Xi 和 odd 平方的原父标签。

七 pure 是 4266 的两组节点 P/N 和 simple mean 的首一二次余式，
加上完整 weighted mean W_X。
它们仍完整保留，不由本篇两条 Gram 行替代。
真实 H4 的平方必要行也保留；本篇不把 H4 本身当作已返的 ordinary 源。

pi、D、Z、omega、E、T* 的逆全由原单位及 profile 误差支付。
n、q、1-omega、H、R、h*、j* 或任何新位置分子均不预付。

## 3. 实际有限 A 图及全部位置支持

沿 4249 的原付款，p unit 给 A 的有限图和
$$
k=K_A(E_0,E_2)=A^2(A-2)(A+6)
$$
为旧单位。
原 fixed K 的同步平移为 K_A；det K_A=det K=-25600。
本篇没有重新选择 K。

两个 simple 点写为
$$
v_x=v_{\rm hom}(x,1)=(x^5,x^4,x^3,x^2,x,1)^{\mathsf T},
\qquad v_y=v_{\rm hom}(y,1).
$$
x=0 或 y=0 都保留，表示相应的无穷远 simple 点。
原 B-C 支撑差支付 x-y。

定义真正的原配对
$$
d_A(X)=K_A(E_0,v_{\rm hom}(X,1)),\quad
e_A(X)=K_A(E_1,v_{\rm hom}(X,1)),\quad
f_A(X)=K_A(E_2,v_{\rm hom}(X,1)),
$$
$$
d_x=d_A(x),\quad d_y=d_A(y),\quad
k_{BC}=K_A(v_x,v_y),\quad
j_A=K_A(E_1,E_2),\quad h_A=K_A(E_2,E_2).
\tag{7}
$$
符号 e_A(X) 在(7)是标量多项式；Frobenius 的 A 幂等元以下仍写 e0。

实际列和尺度为
$$
U_0=\gamma E_0,\quad
U_1=\gamma\lambda(E_1+\beta_gE_0),\quad
U_2=\gamma\lambda^2(E_2+\alpha_gE_1+d_gE_0),
$$
$$
U_B=\Gamma_Bv_x,\quad U_C=\Gamma_Cv_y,\qquad
U^{\mathsf T}K_AU=G G_{\rm pr},\quad G=\sigma_{\rm ph}\gamma^2.
\tag{8}
$$
gamma、lambda、GammaB、GammaC、G 都是同一物理对象的旧单位。

原 u/v/ell 给字面
$$
u=\frac{\gamma\Gamma_B}{G}d_x,\quad
v=\frac{\gamma\Gamma_C}{G}d_y,\quad
\ell=\frac{\Gamma_B\Gamma_C}{G}k_{BC}.
\tag{9}
$$
所以 dx、dy、kBC 均有原 ordinary 逆。
这里 kBC 的付款明确来自整个 J 上已付的 ell；
不是从某个位置多项式在裸参数环非零推得。

若(8)(9)被作为独立变量呈示，其差就是原 Gram/幅度定义源。
以下每个恒等式均可先在实际定义环中成立，
再以固定次序的多项式差幂及
u^-1-v^-1=-(u-v)/(uv)
回到这些原定义源。
逆的像按 1-e_u u_new=(1-e_u u_old)+e_u(u_old-u_new) 顺序支付，
不会把新位置分母的费用遗漏。

## 4. 不含 germ 参数的 second-Gram 完整平方

设
$$
\rho_A(X)=e_A(X)/d_A(X),
$$
$$
\boxed{\mathcal J_A(X)=
\frac{f_A(X)}{d_A(X)}-\frac{h_A}{2k}
-\frac14\left(\rho_A(X)-\frac{j_A}{k}\right)^2.}
\tag{10}
$$
这里只用旧 k、dx、dy 的逆。

原四个 Gram 配对逐项是
$$
\frac{q_{\rm raw}}p
=\lambda\left(\frac{j_A}{k}+\beta_g-2\alpha_g\right),\qquad
\frac wu=\lambda(\rho_A(x)+\beta_g),
$$
$$
\frac{h_G}{u}=\lambda^2\left(
\frac{f_A(x)}{d_x}+\alpha_g\rho_A(x)+d_g\right),
$$
$$
\frac{s_A}{2p}=\lambda^2\left(
\frac{h_A}{2k}+\alpha_g\frac{j_A}{k}+d_g-\alpha_g^2\right).
\tag{11}
$$
使用的是 K_A11=-2k、K_A00=K_A01=0；
没有令 q_raw 或 w 为零。

令 D_rho=rho_A(x)-j_A/k。
因为 w/u-q_raw/p=lambda(D_rho+2alpha_g)，
(11)给字面完成平方：
$$
\boxed{
\frac{h_G}{u}-\frac{s_A}{2p}
=\lambda^2\mathcal J_A(x)
+\frac14\left(\frac wu-\frac{q_{\rm raw}}p\right)^2.}
\tag{12}
$$
同样，
$$
\boxed{
\frac{j_G}{v}-\frac{s_A}{2p}
=\lambda^2\mathcal J_A(y)
+\frac14\left(\frac {r_{\rm raw}}v-\frac{q_{\rm raw}}p\right)^2.}
\tag{13}
$$
alpha_g、beta_g、dg 的线性项在该平方差中准确抵消。
不是先在一个 reduced odd 商中推式再无来源地提升。

旧(4224) odd 恢复把右侧两个平方完整返 J。
例如若 w=w0 delta+u Rk，kappa q_raw=q0 delta+Reta+z Rk，
则
$$
\frac wu-\frac{q_{\rm raw}}p
=\left(\frac{w_0}{u}-\frac{q_0}{\kappa p}\right)\delta
+\left(1-\frac z{\kappa p}\right)R_k-\frac{R_\eta}{\kappa p}.
$$
其中 z=kappa p，故中间 Rk 项字面消失。
平方按有限差幂返回 Reta、原定义及 Dcal；另一个平方同理。
全部 delta 一次仍保留在后面的 first-Gram 行。

## 5. 两条 ordinary 的纯权／位置 Gram 行

从(9)和原 p 配对，字面
$$
\lambda^2=\frac{p\ell\,d_xd_y}{uv\,k\,k_{BC}}.
\tag{14}
$$
因此定义同一 profile 的两个旧单位像
$$
s_{\rm ph}=\frac{l_*d_xd_y}{\pi k_{BC}},\qquad
\kappa_\sharp=\frac{Zs_{\rm ph}}k.
\tag{15}
$$
在原对象上它们分别是 mG/gamma² 和 kappa lambda² 的恢复值，
不是令原 kappa 等于 1。

置
$$
\boxed{\begin{aligned}
\mathcal G_B&=\frac{h_*}{U}-\frac{S_*}{2Z}
-\kappa_\sharp\mathcal J_A(x),\\
\mathcal G_C&=\frac{j_*}{W}-\frac{S_*}{2Z}
-\kappa_\sharp\mathcal J_A(y).
\end{aligned}}
\tag{16}
$$
完整前向费用可直接写出。令
$$
c_l=\frac{Z d_xd_y}{k\pi k_{BC}},
$$
则(12)(13)与六个 profile 误差给
$$
\boxed{\begin{aligned}
\mathcal G_B={}&
\frac{\kappa}{4}\left(\frac wu-\frac{q_{\rm raw}}p\right)^2
-\frac{\varepsilon_h}{U}+\frac{\varepsilon_S}{2Z}
+c_l\varepsilon_l\mathcal J_A(x),\\
\mathcal G_C={}&
\frac{\kappa}{4}\left(\frac {r_{\rm raw}}v-\frac{q_{\rm raw}}p\right)^2
-\frac{\varepsilon_j}{W}+\frac{\varepsilon_S}{2Z}
+c_l\varepsilon_l\mathcal J_A(y).
\end{aligned}}
\tag{17}
$$
若保独立 Gram 变量，右端再加(11)–(14)的显示定义差商。
这些父源已在§3说明；没有额外未知误差标签。
所以两条 G_B/G_C 本身均属于 J_X，不只是其平方。

设 c(X)=c1 X+c0 是(3)的同一权多项式，
$$
h_0=R-c_0l_*.
$$
两条(16)的和与差分别为
$$
\boxed{\begin{aligned}
\mathcal G_B+\mathcal G_C
={}&2(H-a)+\frac{R\sigma-l_*q}{\pi}-\frac{S_*}{Z}\\
&-\kappa_\sharp\{\mathcal J_A(x)+\mathcal J_A(y)\},\\
\mathcal G_B-\mathcal G_C
={}&-\frac{\Delta h_0}{\pi}
-\kappa_\sharp\{\mathcal J_A(x)-\mathcal J_A(y)\}.
\end{aligned}}
\tag{18}
$$
第一行已不含有序根 U。
第二行保真正的 Delta，不倒 h0 或曲率差。
若只取必要的纯对称行，可正乘相反因子得到
$$
\frac{D h_0^2}{\pi^2}
-\kappa_\sharp^2\{\mathcal J_A(x)-\mathcal J_A(y)\}^2\in J_X .
\tag{19}
$$
反向呈示仍保(18)第二行或原(16)，不以(19)替代后丢掉符号和 nil。

### 5.1 四次曲率分子来自同一 K 的字面投影

原前三个裸列 E0/E1/E2 的 Gram 为
$$
B_A=\begin{pmatrix}0&0&k\\0&-2k&j_A\\k&j_A&h_A\end{pmatrix},
$$
$$
B_A^{-1}=
\begin{pmatrix}
-h_A/k^2-j_A^2/(2k^3)&j_A/(2k^2)&1/k\\
j_A/(2k^2)&-1/(2k)&0\\
1/k&0&0
\end{pmatrix}.
$$
令 P_A 为这个真实三维空间的正交投影，并记
n_i=(1-P_A)E_i，i=3,4,5。
所有分母仅旧 k。
于是
$$
(1-P_A)v_{\rm hom}(X,1)=X^2n_3+Xn_4+n_5 .
$$
因原曲线自极，逐项配对得到
$$
\boxed{
d_A(X)^2\mathcal J_A(X)
=-\frac{k}{2}
 K_A(X^2n_3+Xn_4+n_5,\ X^2n_3+Xn_4+n_5).}
\tag{20}
$$
右端至多四次；按(10)直接通分时出现的八至五次项都在同一原 K 下字面消去。
这不是在任意自由 Gram 上作次数猜测。

## 6. first-Gram 的完整平方零来源和首一六次

记
$$
\Delta_\rho=\rho_A(y)-\rho_A(x).
$$
原两个 first-Gram 给准确
$$
\boxed{\Delta_\rho=\delta/(v\lambda).}
\tag{21}
$$
没有预先令任一 odd 值为零。
因此
$$
\Delta_\rho^2=\mathcal D/(\kappa v^2\lambda^2)
$$
连同原定义差，是 J 的 ordinary 源。

定义多项式
$$
\mathcal W_A(X,Y)=
\frac{d_A(X)e_A(Y)-d_A(Y)e_A(X)}{Y-X}.
\tag{22}
$$
分子字面被 Y-X 整除；其固定单项式差幂就是商的定义，
不执行多项式除法。
W 对称，分别对 X/Y 的次数至多三。
故在
$$
s_{\rm pos}=x+y,\qquad p_{\rm pos}=xy
$$
中，它是总次数至多三的多项式。
由 d_A 的三次头 k、e_A 的四次头 -2k，准确
$$
[p_{\rm pos}^3]\mathcal W_A=-2k^2.
$$
除这个旧单位常数头，定义
$$
Q_{\rm pos}=-\mathcal W_A/(2k^2).
$$
Qpos 关于 ppos 首一三次。
(21)(22)给完整正乘式
$$
\boxed{
Q_{\rm pos}^2
=\frac{d_x^2d_y^2}{4k^4(y-x)^2\kappa v^2\lambda^2}\,
\mathcal D}
\tag{23}
$$
加回独立定义差时使用一次平方差，不删它的交项。

这只是 first-Gram 的平方零来源。
Qpos 本身不因此属于 J，不能将原 nil 分量约化。
在保 A、spos 作为底参数时，首一 Qpos² 给必要的六次环境；
随后有序 x 的首一二次 x²-spos x+ppos 可保两个位置。
这些是相对环境；不意味着底环或原物理位置有限。
ppos=0、x=0 或 y=0 均未删除。

## 7. 三 odd 的无单头恢复与一条必须保留的一次余源

为把实际 Gram 反向构成完整输入，本节只在已付 Z、omega 上解两条原 odd 行。
一切先在 m=1、trace kappa_sharp 的规范记号中书写。
定义
$$
\alpha_o=-\frac{cW(W-2)}{2\omega},
$$
$$
C_N=c\{\omega+(W-1)C_*-W(f_*+Z/2)+bUl_*/2\},
$$
$$
\beta_o=-\frac{2Z\alpha_o+C_N}{2Z\omega}.
\tag{24}
$$
再令
$$
q_o=\alpha_o+Z\beta_o-c,\quad
w_o=U\beta_o,\quad r_o=1+W\beta_o,\quad n_o=\alpha_o+\beta_o,
$$
$$
\Psi_o=(2f_*-3+2Z)\alpha_o+(2Z-\omega)\beta_o
+c(W+1-C_*).
\tag{25}
$$
所有分母只有旧 Z、omega；Psi_o 不倒。

这里使用的三个原 identity 完整为：令
k_o=w/U、eta_o=nu-k_o，
则
$$
\begin{aligned}
2P_1/3-2k_oP_0
 &=2\omega\eta_o+cW(W-2)\delta,\\
N_1-2k_oN_0-\eta_oE_0/2
 &=2Z\eta_o+2Z\omega k_o+C_N^{\rm act}\delta,\\
E_1/2-k_oE_0/2
 &=(2F-3+2Z)\eta_o+(2Z-\omega)k_o
   +c(W+1-C)\delta .
\end{aligned}
\tag{26}
$$
C_Nact 是(24)中 f*/C*/l* 改为实际 F/C/l 的值；
没有将 actual F、D 固定后改 Gram。

由首两行给
$$
\eta_o-\alpha_o\delta
=\frac{2P_1/3-2k_oP_0}{2\omega},
$$
$$
k_o-\beta_o\delta
=\frac{N_1-2k_oN_0-\eta_oE_0/2
      -2Z(\eta_o-\alpha_o\delta)
      -(C_N^{\rm act}-C_N)\delta}{2Z\omega}.
\tag{27}
$$
profile 差 C_Nact-C_N 由(6)逐次有限差返回。
第三行严格保留 Psi_o delta；其与(27)及 profile 差 ordinary 等价于原 E1。
所以本篇没有因为 delta² 已返而删去一个 odd 一次条件。

在后面由位置恢复 delta 时，
$$
\delta_\sharp=W\Delta_\rho.
\tag{28}
$$
因为 W 是旧单位，剩余一次行就是
Psi_o Delta_rho，而非自动为零的平方行。

## 8. 同一实际 K 的五列反向恢复

在三纯权、首一 U 二次和位置(A,x,y)的同一底环上，
仍用(15)的 sph、kappa_sharp，令 delta_sharp=W Delta_rho。
定义
$$
\beta_g^\sharp=\beta_o\delta_\sharp-\rho_A(x),
$$
$$
\alpha_g^\sharp=
\frac12\left(\beta_g^\sharp+\frac{j_A}{k}
-\frac{q_o\delta_\sharp}{Z}\right),
$$
$$
d_g^\sharp=
\frac{S_*}{2Z\kappa_\sharp}
-\frac{h_A}{2k}
-\alpha_g^\sharp\frac{j_A}{k}
+(\alpha_g^\sharp)^2,
$$
$$
a_B^\sharp=\frac{l_*d_y}{Wk_{BC}},\qquad
a_C^\sharp=\frac{l_*d_x}{Uk_{BC}} .
\tag{29}
$$
beta_g/alpha_g/dg 是 germ 参数；
它们与 alpha_o/beta_o 的 odd 恢复系数不同。

固定五列
$$
\boxed{
V^\sharp=
\left[
E_0,\ E_1+\beta_g^\sharp E_0,\
E_2+\alpha_g^\sharp E_1+d_g^\sharp E_0,\
a_B^\sharp v_x,\ a_C^\sharp v_y
\right],}
$$
$$
G^\sharp_{\rm pr}=(V^\sharp)^{\mathsf T}K_AV^\sharp/s_{\rm ph}.
\tag{30}
$$
这是由原 K 和同一点的位置实际构成的矩阵，不是自由 Gram。

目标原 Gram 的各量为
$$
p_\sharp=\frac{Z}{\kappa_\sharp},\quad
q_\sharp=\frac{q_o\delta_\sharp}{\kappa_\sharp},\quad
s_\sharp=\frac{S_*}{\kappa_\sharp^2},
$$
$$
w_\sharp=U\beta_o\delta_\sharp,\quad
r_\sharp=(1+W\beta_o)\delta_\sharp,\quad
\nu_\sharp=(\alpha_o+\beta_o)\delta_\sharp,
$$
$$
h_\sharp=h_*/\kappa_\sharp,\qquad
j_\sharp=j_*/\kappa_\sharp,\qquad \ell_\sharp=l_* .
\tag{31}
$$
令 Gtar 为原五阶对称矩阵
$$
G_{\rm tar}=
\begin{pmatrix}
0&0&p_\sharp&U&W\\
0&-2p_\sharp&q_\sharp&w_\sharp&r_\sharp\\
p_\sharp&q_\sharp&s_\sharp&h_\sharp&j_\sharp\\
U&w_\sharp&h_\sharp&0&l_*\\
W&r_\sharp&j_\sharp&l_*&0
\end{pmatrix}.
$$
原核自极使其两个 simple 对角无需额外条件。

逐项乘(30)，除(2,B)/(2,C)及对称项外，
Gprsharp-Gtar 的全部条目字面为零。
其中两个余项准确是
$$
\boxed{\begin{aligned}
e_h&=-\frac{U}{\kappa_\sharp}\mathcal G_B
+\frac U4\delta_\sharp^2
 \left(\beta_o-\frac{q_o}{Z}\right)^2,\\
e_j&=-\frac{W}{\kappa_\sharp}\mathcal G_C
+\frac W4\delta_\sharp^2
 \left(\beta_o+\frac1W-\frac{q_o}{Z}\right)^2 .
\end{aligned}}
\tag{32}
$$
这给全十五个对称 Gram 值的完整反向费用。
没有从三个必要式的行数猜测全 Gram 相容。

例如 first-C 配对是
$$
W(\rho_A(y)+\beta_g^\sharp)
=W\Delta_\rho+W\beta_o\delta_\sharp=r_\sharp,
$$
所以该行不是只在 Delta_rho=0 后才吻合。
q 配对由(29)的 alpha_gsharp 给；
s 配对由同一 dgsharp 给；
(32)则正是(12)(13)的两个完整平方。

### 8.1 实际 D/F 随动不能冻结

使用原 Frobenius 权矩阵
$$
H_{\tau,\sharp}=
\begin{pmatrix}
a&0&\kappa_\sharp&0&0\\
0&\kappa_\sharp&0&0&0\\
\kappa_\sharp&0&0&0&0\\
0&0&0&b&0\\
0&0&0&0&c
\end{pmatrix},
\qquad D^\sharp=G^\sharp_{\rm pr}H_{\tau,\sharp}.
$$
DeltaG 只有(32)两对条目时，字面
$$
\Delta D=\Delta G\,H_{\tau,\sharp},\quad
\Delta\mathbf d=\Delta D\,1,\quad
\Delta F=\tau_\sharp(\Delta\mathbf d)/2 .
$$
准确有
$$
\Delta B=\kappa_\sharp e_h,\quad
\Delta C=\kappa_\sharp e_j,\quad
\Delta M=\kappa_\sharp(be_h+ce_j),\quad
\Delta F=\Delta M.
\tag{33}
$$
A 的二次系数满足 kappa_sharp Delta d2=Delta M。
不能在改两条 Gram 后仍把 F 或 d2 固定为星值。

P 的全部差使用完整三次有限 Taylor；
N 的差固定为
$$
N_{D+\Delta D}(X+\Delta X)-N_D(X)
=B_{N,D}(X,\Delta X)+N_D(\Delta X)
 +N_{\Delta D}(X+\Delta X).
\tag{34}
$$
其中 N_D 对 D 线性。
mean 的差则沿 E=e-2Dd-2d²+4Fd 逐项展开，
保 DeltaD Delta d、Delta d² 和 DeltaF Delta d。
(32)(33)因此给所有节点和 high P/N/mean 的原 ordinary 费用，
而不是在约化的点集上检查一个代入值。

## 9. 原尺度与 trace 的准确运输

为说明(30)没有任意改变物理幅度，先从原对象作可逆变量变换。
设
$$
J_\lambda=\operatorname{diag}(1,\lambda,\lambda^2,1,1),
\qquad \eta=\lambda\epsilon.
$$
新 A 代数基仍是(1,eta,eta²)，所以
$$
\tau_\sharp=(a,0,\kappa\lambda^2;b;c),\qquad
\kappa_\sharp^{\rm act}=\kappa\lambda^2,
$$
$$
G_{\rm pr}^{\rm act,\sharp}
=\frac1mJ_\lambda^{-1}G_{\rm pr}J_\lambda^{-1},\qquad
D^{\rm act,\sharp}=\frac1mJ_\lambda^{-1}DJ_\lambda .
\tag{35}
$$
因此 msharp=1，实际归一量仍是 Z=z/m；此处不是(2)的 Zsharp。
这不是把 kappa 设为1。

原实际 primitive 列 gamma v(T) 给
$$
Q^{\rm act,\sharp}(T)
=\frac1mJ_\lambda^{-1}\widehat Q(\gamma v(T)).
$$
同时
$$
s_{\rm ph}^{\rm act}=mG/\gamma^2
=\frac{l^{\rm act}d_xd_y}{\pi k_{BC}},\qquad
\kappa_\sharp^{\rm act}=Zs_{\rm ph}^{\rm act}/k .
\tag{36}
$$
在本节保实际 Z 的阶段，(15)与实际 sph、kappa_sharp 的差仅来自 epsilon_l：
$$
s_{\rm ph}^{\rm act}-s_{\rm ph}
=\frac{d_xd_y}{\pi k_{BC}}\varepsilon_l,\qquad
\kappa_\sharp^{\rm act}-\kappa_\sharp
=\frac{Z d_xd_y}{k\pi k_{BC}}\varepsilon_l .
\tag{37}
$$
这些恢复像先由原 m/G/gamma/kappa/lambda 的单位见证支付。
最终改用 Zsharp 后，(37)还须加§10.1显写的 DeltaZ 有限差；不能沿用“仅 epsilon_l”的表述。

原 P、N 与 mean 的缩放准确为
$$
P_\sharp(Q^{\rm act,\sharp})
=\frac1{m^3}P(\widehat Q(\gamma v)),\qquad
N_\sharp(Q^{\rm act,\sharp})
=\frac1{m^3}N(\widehat Q(\gamma v)),
$$
$$
E^\sharp=\frac1{m^2}J_\lambda^{-1}E.
\tag{38}
$$
N 的 m^-3 包括 D/m，不可误写成只缩两个查询操作数的 m^-2。
原 gamma 的 P三次/N二次倍率均为旧单位。

反向可保原 m、gamma、kappa 为旧单位，
并保整个首一式
$$
\lambda^2-\kappa_\sharp/\kappa=0.
\tag{39}
$$
它在底环上自由秩二且忠实，两个 lambda 共轭都保留。
因为 kappa_sharp/kappa 已付，lambda 也由该式及旧单位支付。
再设
$$
G=s_{\rm ph}\gamma^2/m,\quad
\Gamma_B=\gamma a_B^\sharp,\quad
\Gamma_C=\gamma a_C^\sharp
$$
并逆用(35)，即恢复同一个物理模型的全部尺度。
因此没有新选一个平方根嵌入或删掉幅度方程。

### 9.1 germ 和全部定义误差的有限回返

实际 beta_g 与(29)的差来自(27)的 k_o 恢复；
实际 q/(p lambda) 与 q_o delta_sharp/Z 的差来自同两行和 kappa q 定义。
若这些差分别为 e_beta、e_q，则
$$
\alpha_g^{\rm act}-\alpha_g^\sharp=(e_\beta-e_q)/2 .
$$
记该差为 e_alpha。
由完整 s 配对，准确
$$
\begin{aligned}
d_g^{\rm act}-d_g^\sharp
={}&\frac{S^{\rm act}-S_*}{2Z\kappa_\sharp^{\rm act}}
-\frac{S_*(\kappa_\sharp^{\rm act}-\kappa_\sharp)}
       {2Z\kappa_\sharp^{\rm act}\kappa_\sharp}\\
&+e_\alpha\left(\alpha_g^{\rm act}+\alpha_g^\sharp-\frac{j_A}{k}\right).
\end{aligned}
\tag{40}
$$
两 amplitudes 的差分别为
epsilon_l dy/(W kBC)、epsilon_l dx/(U kBC)。
这些就是五列差的全部条目。

若 Vact、Vsharp 是对应五列，有限查询误差为
$$
Q^{\rm act,\sharp}-Q^\sharp
=\frac{(V^{\rm act}-V^\sharp)^{\mathsf T}K_Av}
       {s_{\rm ph}^{\rm act}}
-\frac{s_{\rm ph}^{\rm act}-s_{\rm ph}}
       {s_{\rm ph}^{\rm act}s_{\rm ph}}
 (V^\sharp)^{\mathsf T}K_Av .
\tag{41}
$$
同理 Gram 差按两个列操作数及 sph 的逆差展开，保所有交叉项。
若 trace kappa_sharp 也改变，使用
$$
\Delta D=\Delta G H_\tau+G\Delta H_\tau+\Delta G\Delta H_\tau,
$$
再在 P/N/mean 的完整定义中逐次取有限差。
这样(37)的 trace 费用不被一个固定 D 的计算吞掉。

所有这些差均通过(2)、(6)、(27)、(37)(40)回到具体原父源。
本篇没有以“某 ordinaryError 已属于 I”的新字符串代替其来源。

## 10. 固定 K 的完整高 P/N 输入

现在定义真正的 primitive 五次向量
$$
\boxed{
Q^\sharp(T)=(V^\sharp)^{\mathsf T}K_Av(T)/s_{\rm ph},
\qquad v(T)=(1,T,\ldots,T^5)^{\mathsf T}.}
\tag{42}
$$
它确实至多五次，因为 Vsharp 与 K_A 不随 T 变化。
非恒定 germ lift 没有被称为五次。

用同一原代数
R[eta]/eta³ × R × R、
trace(a,0,kappa_sharp;b;c)、
Dsharp=(Vsharp^t K_A Vsharp/sph)H_tau,sharp，
在以下完整原式形成所有系数：
$$
P(X)=\tau X^3/2-3\tau X\,\tau X^2/2+(\tau X)^3,
$$
$$
N(X)=\tau((d-F)X^2)/2-\tau X\,\tau(dX)
+F(\tau X)^2+\tau(XDX)/4,
$$
$$
E=e-2Dd-2d^2+4Fd .
\tag{43}
$$
d=D1、F=tau(d)/2 均从此实际 D 重算。
这些是固定有限定义，没有数学执行。

以同一原高源的完整系数
$$
[T^j]P(Q^\sharp(T)),\quad 3\le j\le15,\qquad
[T^j]N(Q^\sharp(T)),\quad 3\le j\le10
\tag{44}
$$
作为二十一条高余源。
P 的其余三个低系数和 N 的其余三个低系数，
由原 low 恢复、C*、Psi_o Delta_rho、
G_B/G_C、Delta_rho² 的完整费用返回。

准确地，(29)的前三列可由
gamma0(T)=1+beta_gsharp T+dgsharp T²、
psi0(T)=T+(alpha_gsharp-beta_gsharp)T²
形成同一前三 jet。
其常项与一次导数为1。
P/N 的低三系数运输因此是对角为1的有限三角矩阵。
整个 P16/N11 的真实 germ 运输则沿旧有限 T16/T11 逆；
不要求 gamma0 v(psi0) 具有五次。

### 10.1 最后才施 Z 消元的全部普通费用

设
$$
\varepsilon_Z=Z-Z^\sharp=\frac{2P_0}{\pi m^3},\qquad
\mathsf E_Z(F)=F(Z^\sharp).
\tag{44a}
$$
此处 $F$ 表示前文任意一个有限表达，不是原 trace 标量。
所有其它原坐标先保持不变；包括权 $a,b,c$、trace 矩阵、
六个 profile 和全部五列在内的 Z 依赖均随同运输。

有限差商不除 epsilonZ。对多项式逐单项式定义，
并依前文实际表达的固定顺序递归用
$$
\begin{aligned}
D_Z(FG)&=(D_ZF)G(Z)+F(Z^\sharp)D_ZG,\\
D_Z(F^{-1})&=-\frac{D_ZF}{F(Z)F(Z^\sharp)}.
\end{aligned}
\tag{44b}
$$
于是每个 $F(Z)-F(Z^\sharp)=\varepsilon_ZD_ZF$ 都是字面身份。
每次出现 $F(Z^\sharp)^{-1}$ 前，先由已有原单位见证
$1-e_FF(Z)=\epsilon_F$ 及差
$$
1-e_FF(Z^\sharp)=\epsilon_F+
 e_F\varepsilon_ZD_ZF
$$
支付恢复像；不反一个新参数头。这与4266§10.1的先后顺序相同。

明确列出(37)在最后阶段的真实差。记
$$
c_s=\frac{d_xd_y}{\pi k_{BC}},\qquad
\overline l_*=\mathsf E_Z(l_*),\quad
\Delta_Zl_*=l_*(Z)-\overline l_*,
$$
并对 sph、kappa_sharp 也用横线表示 $\mathsf E_Z$ 的像，则
$$
\begin{aligned}
s_{\rm ph}^{\rm act}-\overline s_{\rm ph}
 &=c_s(\varepsilon_l+\Delta_Zl_*),\\
\kappa_\sharp^{\rm act}-\overline\kappa_\sharp
 &=\frac{c_s}{k}\left[
 Z\varepsilon_l+\varepsilon_Zl_*(Z)
 +Z^\sharp\Delta_Zl_*\right].
\end{aligned}
\tag{44c}
$$
这里 $\Delta_Zl_*=\varepsilon_ZD_Zl_*$，所以多出的项全部带原 P0 父源。
在(40)还同时使用
$Z^{-1}-(Z^\sharp)^{-1}=-\varepsilon_Z/(ZZ^\sharp)$，
以及 S*、alpha_gsharp、kappa_sharp 的同一有限差。
(17)的两个 Gram 行也逐项添
$\varepsilon_ZD_Z\mathcal G_B$、
$\varepsilon_ZD_Z\mathcal G_C$ 的比较费用；
不是把它们省入 epsilon_l。

最终(45)的每个条目统一取 $\mathsf E_Z$ 后的表达。
从这一步到全部高 P/N/mean，继续使用(34)(41)及
$\Delta D=\Delta G H_\tau+G\Delta H_\tau+\Delta G\Delta H_\tau$，
因此改变 $a,b,c,\kappa_\sharp$ 的 trace 费用也完整保留。
系数提取与有限代入可交换，所有二十一条高行的差仍逐项带 epsilonZ；
相反方向由同一显示差加回原 P0，故不损失 ordinary 双向性。
§11先以 actual Z 写出的恒等式也按这同一规则接回最终输入。

完整入力保持为
$$
\boxed{\begin{gathered}
\mathcal C_*,\quad
\text{4266 的全部七 pure},\quad H_4^{*\,2},\\
\Delta_\rho^2,\quad \Psi_o\Delta_\rho,\quad
\mathcal G_B,\quad\mathcal G_C,\quad
\text{(44)的全部二十一条高余源}.
\end{gathered}}
\tag{45}
$$
H4平方在这里是已有高N父源的冗余必要行；
不反其值，也不把它改成 H4。

(26)(27)返回三 odd 一次行，(4)及4266的普通双向返回 P2/N2/Xi；
七 pure 返回两个实际 P/N 节点、两个 simple mean 和 kappa E2。
原 E0/N0 已在 profile 恢复中，E1 由 Psi_o Delta_rho 保留。
所以五条原 mean 都未删除。

前向由(17)(21)、4266的全部父差、(37)–(43)直接返(45)。
反向由(30)–(34)先恢复原完整 Gram/D/F，
再由(26)(27)和4266返回所有 low 来源，
最后(44)与低三角运输返回全部 P16/N11。
这给上述原来源的 ordinary 双向呈示。
原模型的其它独立归一或定义条件若尚未用于本稿，仍原样保留并同尺度运输。

在 B 或 C 为无穷远时，node 值一律使用
$$
P^{\rm hom}(X,Y)=X^{15}P(Q^\sharp(Y/X)),\qquad
N^{\rm hom}(X,Y)=X^{10}N(Q^\sharp(Y/X))
$$
的系数定义，并在(x,1)/(y,1)评价。
这些是多项式定义，不在 x=0 或 y=0 时作除法。
实际 aB/aC 均为旧单位，node 与原 primitive 系数的来源仍完整。

## 11. 五 Gram 行列式与同一位置法向

此段可作为(45)的普通必要组合，但不支付一个新 determinant。

把原 odd 列移至最后，记
$$
G_{\rm ev}=
\begin{pmatrix}
0&p&u&v\\p&s_A&h_G&j_G\\
u&h_G&0&\ell\\v&j_G&\ell&0
\end{pmatrix},\qquad o=(0,q_{\rm raw},w,r_{\rm raw})^{\mathsf T}.
$$
rank-one determinant identity 给字面
$$
\det G_{\rm pr}=-2p\det G_{\rm ev}-o^{\mathsf T}\operatorname{adj}(G_{\rm ev})o.
\tag{46}
$$
不反 det Gev。
最后项是有完整原父标签的 odd 二次式。

规范后的 even determinant 为
$$
g=Z^2l^2-2Zl(Uj+Wh)+(Uj-Wh)^2+2\pi lS.
$$
本段先以实际两 mean 的唯一仿射系数 Hact、Ract 书写，
B=Hact U+Ract、C=Hact W+Ract。
用 h=B-aU-cl、j=C-aW-bl 和 S=2(f-M-aZ+bc l)，逐项收成
$$
\boxed{g=l^2-2R_{\rm act}\sigma l+R_{\rm act}^2D+4\pi l(f-H_{\rm act}).}
\tag{47}
$$
再用
$$
H_{\rm act}-H=(\varepsilon_B-\varepsilon_C)/\Delta,\qquad
R_{\rm act}-R=(U\varepsilon_C-W\varepsilon_B)/\Delta
$$
和(6)返回星值；不固定 M/F。

令
$$
f_{\rm pos}(T)=T^3(1-xT)(1-yT),\qquad
\Phi=f_{\rm pos}^{\mathsf T}K_A^{-1}f_{\rm pos}
$$
（右式的 fpos 指其六个系数列）。
原五列的 signed cofactor 恰为
$$
-\gamma^3\lambda^3\Gamma_B\Gamma_C(x-y)
 \operatorname{coef}f_{\rm pos}.
$$
因此
$$
\det G_{\rm pr}
=\frac{\det K_A\,p^3\ell^2(x-y)^2}{k^3k_{BC}^2}\,\Phi .
\tag{48}
$$
该式已消去所有共同幅度，且在 simple 无穷远仍成立。

将(46)(48)和 det Gev=m^4 g/kappa² 合并，得到完整 actual 身份
$$
g+
\frac{\det K_A\,Z^2l^2(x-y)^2}{2k^3k_{BC}^2}\Phi
=-\frac{\kappa^2}{2pm^4}
 o^{\mathsf T}\operatorname{adj}(G_{\rm ev})o .
\tag{49}
$$
若改用星值 g、l，另加(6)确定的原 profile 差。
这把纯权 determinant 与同一真实法向相连，
没有反 g 或 Phi，也不迁用 p0 的 Phi 单位。

## 12. 准确结论与后续边界

(45)是同一实际 Xi0 系统上的新完整相容输入。
它只用三个纯权变量(sigma,pi,omega)、三个实际位置(A,x,y)，
及 U 的完整首一二次保存两个有序权。
原 m/gamma/kappa 与(39)的全 lambda 两根可保为可逆尺度运输；
不能据此声称原全部参数只有六个点坐标或已经零维。

实际 primitive 高源仍全部在(44)内。
第一位置行仅付 Qpos平方，Psi_o 一次行完整保留，
两条 second-Gram 则已在(17)给出 ordinary 来源。
p_pos、h0、J_A(x)-J_A(y)、det Gev、Phi 或任何新单头均不删除。

初始首一六次 ppos 环、以及首一二次有序位置，只是相对有限环境。
任何支持局部化和剩余原源都在其后进行；
没有从它们推出纯权底 Artin 或整个 J_X 为空。
本文也不创建或调用新的 FIRST。
