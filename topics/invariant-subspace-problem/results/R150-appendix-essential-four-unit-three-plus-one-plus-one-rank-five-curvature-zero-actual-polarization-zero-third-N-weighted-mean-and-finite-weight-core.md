# R150：311 曲率零且首交叉非零图的真实极化零面、原 N3／总 mean 与二十维纯权核

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：完整纯手推；数学程序、导入、AST、pilot、FIRST 与数学执行均为 0。

## 1. 准确原范围与结论边界

始终取原 essential-four、rank H5、全单位支撑 3A+B+C 的同一个普通理想 I311。
原固定 K、三个不同支撑、实际长度三 germ、全部十五低源和完整曲线 P16/N11、
五个活动 mean 以及所有 essential 条件都保留。

本篇只在整个 p=0、q 可逆命名图工作，使用原 u 单位同倍缩放 u=1、v=t。
trace、原 Gram、原五行和完整 P/N 定义沿：

- e75f291baea3e8b5fa317966a8672289845d81d4，原十五源及完整 D；
- 1a017ad5a62b261bcbdd01492a5f1ed74cc11035，特别 §7 全九个 even 原余式；
- 71cc4f1646cbe11362ee788d0e79c35b0b72230c，整个 p 零图的 m,V,L 和首行付款；
- 3059c924480e37d53948674d68b7824ea7d46cdb，六低源、完整 N2/P2 与两个实际 A 图；
- 72db9039868562c9d611782b88a94ae55d0eb225，整个本命名图 J 的 ordinary 付款；
- 7f66aef1813126262cab9063ba2ffb3c34f1d398，4191 的整个
  mathfrakA=t+1-3m 零面 ordinary 排除；已实际推送
  main f4d4ebab7c5accd7b8ebdfa656144a2ca1505ded。

后一个结论只在其已证明的 p 零范围使用。本文不使用 F−m 的单位见证，4195 不作为本篇依赖。
本篇的极化头 chi 与一般四邻三余子式覆盖中的同名字符没有关系。

定义原真实极化头
$$
\chi_{\rm raw}=\frac{B_N(T_0,\epsilon)}{\kappa\delta},
\qquad \delta=r-tw.
\tag{1}
$$
这里 BN 是未除二极化，BN(X,X)=2N(X)。
kappa、delta 的逆均是本图此前的原单位。

本篇在完整普通面 (I311,p,chi_raw) 上证明：

1. chi_raw 以完整原费用化为一条首一二次纯权曲线；
2. 该曲线在同一已付支持上有一个普通双向的一参数呈示，保所有 nil；
3. 真实曲线 N3 和原加权 mean 给该参数上一个明确非零、次数不超过20的原成员；
4. 因而纯权及合法 delta=1 坐标下的规范实际 Gram 必要核心是 QQ 上长度不超过20的 Artin 商。

不把这项长度界称为全部原物理位置的长度界。
三个实际支撑、germ、物理幅度与固定 K 的实现仍须满足全部原条件。
本篇不证明整个 chi_raw 零面为空，也没有运行这个有限核心。
其余七原 even、剩余高 P/N 以及所有尚未使用条件均继续保留。

## 2. 原六低源恢复与所用旧单位

记
$$
a+b+c=1,\quad m=b+ct,\quad S_2=b+ct^2,\quad
V=m^2-S_2/2,\quad L=2m-t-1,
$$
$$
P_0=m^3-\frac32m(b+ct^2)+\frac12(b+ct^3),\quad
Q=2V+t^2-2mt,\quad q_*=-\frac{cQ}{2V},\quad \alpha=c+q_*.
\tag{2}
$$
m,V,L,b,c,t,t-1,kappa,delta,q_* 已在同一原图付款。
后文还使用已刊的 J 和 mathfrakA 单位；不倒 F、F-m 或任何新的单头。

为避免与支撑 A 混淆，始终写
$$
\mathfrak A=t+1-3m,\qquad
J=\frac{m(1-2b)(1-2c)}{2tL}+q_*^2,\quad
J_0=\frac{V(1-2b)(1-2c)}{2tL}+mq_*^2 .
\tag{3}
$$

完整低恢复沿3059，定义
$$
Y_F=1-\frac{mF}{V},\quad
B_\bullet=\frac{Vt(1-2c)}{bL},\quad
C_\bullet=\frac{V(1-2b)}{ctL},
$$
$$
\ell_\bullet=-\frac{2[V+(t-m)C_\bullet]}b,\quad
B_*=F+B_\bullet Y_F,\quad C_*=F+C_\bullet Y_F,\quad
\ell_*=\ell_\bullet Y_F ,
$$
$$
\beta=\frac{(2F-3m)\alpha+c(t-C_*+m)}V.
\tag{4}
$$
五个实际差为
$$
\Delta_B=B-B_*,\quad\Delta_C=C-C_*,\quad
\Delta_\ell=\ell-\ell_*,\quad
\varepsilon_q=\kappa q-q_*\delta,\quad
\varepsilon_w=w-\beta\delta .
$$
其中3059(17)(25)的完整来源为
$$
ctL\Delta_C=2N_0-2ctg+(1-2m)E_0/2,\qquad
g=\frac{N_1-2wN_0-\eta E_0/2}{c\delta},
$$
$$
b\Delta_B=-E_0/2-ct\Delta_C,\qquad
b\Delta_\ell=2g-2(t-m)\Delta_C,\qquad \eta=\kappa q+c\delta,
$$
$$
\varepsilon_q=\frac{P_1}{3V}-\frac{P_0w}{V},\qquad
\varepsilon_w=
\frac{(2F-3m)\varepsilon_q-c\delta\Delta_C-E_1/2+wE_0/2}{V}.
\tag{5}
$$
它们和 P0 正反生成全部六低源，不是自由 Gram 的假定。

以后带星的 B,C,ell 进入恢复模型时暂略星号；F 尚不取值。
仍逐次形成
$$
w=\beta\delta,\quad r=(1+t\beta)\delta,\quad
q=q_*\delta/\kappa,\quad \nu=(\alpha+m\beta)\delta,
\qquad \mathcal D=\kappa\delta^2,
$$
$$
H_B=B-a-c\ell,\quad H_C=C-at-b\ell,\quad
M_2=2F-am-bB-cC,\quad S_A=M_2-bH_B-cH_C,
$$
$$
h=H_B/\kappa,\quad j=H_C/\kappa,\quad s=S_A/\kappa^2.
\tag{6}
$$
D、d、F 全由这个实际五行电路形成；不冻结 D 来改 G。
已刊完整两二阶源为
$$
\boxed{\kappa\widehat N_2=\mathcal D(J_0-JF),}
$$
$$
\boxed{\kappa\widehat P_2-3\mathcal D\beta^2P_0
=A_P(F)+\mathcal D d_P,}
\tag{7}
$$
$$
d_P=\frac32c(t-m)-3ct\alpha+3m\alpha^2,\qquad
A_P(F)=3VM_2+\frac32b(1-2m)H_B+
\frac32ct(t-2m)H_C .
$$
(7)保完整 N(T1) 和 P 的 T1 平方项。
以 J 的既刊逆恢复
$$
F_*=J_0/J,\qquad F-F_*=-\frac{J_0-JF}{J}.
\tag{8}
$$
F* 的像不另当作单位。

## 3. 两个全图普通单位及全权一阶消去

首先有字面身份
$$
\boxed{a+(t-1)q_*=-P_0/V.}
\tag{9}
$$
因此 a 由已付的 (t-1)q_* 普通付款，未用条件半权或新的 trace 头。

令 H_P=2m alpha-ct。中央三次
p(x,y,z)=x^3-3x(by^2+cz^2)/2+(by^3+cz^3)/2
在 (m,1,t) 的 Hessian/3 为
$$
\begin{pmatrix}
2m&-b&-ct\\
-b&b(1-m)&0\\
-ct&0&c(t-m)
\end{pmatrix}.
$$
按 point、tangent(alpha,0,1)、(1,0,0) 组成的行列式1基，
该矩阵变为
$$
\begin{pmatrix}
2P_0&0&2V\\
0&2d_P/3&H_P\\
2V&H_P&2m
\end{pmatrix}.
$$
前一矩阵行列式为 2bc(VL-P0)，所以完整未商身份是
$$
\boxed{4V^2d_P+3bcVL=P_0(4md_P-3H_P^2+3bc).}
\tag{10}
$$
例如取 eP=-4V/(3bcL)，其准确费用为
$$
1-e_Pd_P=\frac{P_0(4md_P-3H_P^2+3bc)}{3bcVL}.
\tag{11}
$$
这是整个本命名图的付款，不限先前的 mathfrakA 零面。

用已刊 mathfrakA 单位，P0 的线性 c 式给
$$
2P_0=m(m-1)(2m-1)+ct(t-1)\mathfrak A.
$$
因此定义
$$
c^\flat=-\frac{m(m-1)(2m-1)}{t(t-1)\mathfrak A},\quad
b^\flat=\frac{m(t-m)(t-2m)}{(t-1)\mathfrak A},
$$
$$
a^\flat=\frac{(m-1)(t-m)L}{t\mathfrak A},\qquad
V^\flat=\frac{m(2m-1)(t-2m)}{2\mathfrak A}.
\tag{12}
$$
完整差先有
$$
c-c^\flat=\frac{2P_0}{t(t-1)\mathfrak A},\qquad
b-b^\flat=-t(c-c^\flat),\qquad
a-a^\flat=(t-1)(c-c^\flat),
$$
而 V 的差按(2)直接返回。
由于 b,c,m,t,t-1,mathfrakA 的旧逆，(12)支付 m-1、2m-1、t-m、t-2m。
a 与 L 的旧付款也保留。所有恢复像的逆费用均按§10的两操作数式返回。

## 4. 完整 N 的真二次 normal form

定义恢复模型的极化头和二阶余源
$$
\chi=-V\beta+\frac{ct}2-m\alpha
=2(m-F)\alpha+c(C-m-t/2),\qquad
R_N=J_0-JF,\quad A_T=\alpha^2-c/2 .
\tag{13}
$$
未恢复的完整 N 直接给
$$
B_N(T_0,\epsilon)=\kappa\{(bw+ctr)/2-m\nu\},
$$
从而
$$
\boxed{\chi_{\rm raw}-\chi=-(V\varepsilon_w+m\varepsilon_q)/\delta.}
\tag{14}
$$
它说明零面定义本身的完整 ordinary 费用。

在本节的恢复模型中取任意代数元素
$$
X=(x_0+x_1\epsilon+x_2\epsilon^2;\ Y;\ tY+\Delta),\qquad
Z_1=\kappa x_1,\quad Z_2=\kappa x_2.
$$
这里 Delta 是 X 的坐标差，delta 仍为原首 Gram 行差。
令 d_A=m+nu epsilon+d2 epsilon^2，kappa d2=M2。
保留三个真实系数
$$
C_0=c[-a(C+m)-\kappa d_2+2aF+(at+\kappa j)/2],
$$
$$
C_{02}=(1-2a)(m-F)-\kappa d_2,\qquad
C_{01}=(1-a)\nu+\kappa q/2,
$$
$$
C_{00}=(1/2-a)(am+\kappa d_2-aF)+\kappa^2s/4 .
\tag{15}
$$
完整 N 是下列字面二次式：
$$
\begin{aligned}
\widehat N(X)={}&
(F-m)(Z_2-q_*\Delta)^2+
\chi(\delta Z_1Y-Z_2\Delta)+R_N\Delta^2\\
&+\delta[-A_T+\beta\chi+V\beta^2]Z_1\Delta
-\nu Z_1(Z_2-q_*\Delta)
+\frac{m-F}{2\kappa}Z_1^2\\
&-\frac V2 x_0Y+C_0x_0\Delta+
C_{02}x_0Z_2+C_{01}x_0Z_1+C_{00}x_0^2 .
\end{aligned}
\tag{16}
$$
这不是只显示所需的几项。它保了全部十五个二次系数。

核对来源如下。原六低式给
BN(T0,eB)=BN(T0,eC)=BN(T0,epsilon^2)=0、
BN(T0,1)=-V/2 及 BN(T0,epsilon)=kappa delta chi。
因此 simple 2×2 块为 N(eC)Delta^2，且
N(eC)=(F-m)q_*^2+R_N。
epsilon^2/simple 的交头为 c(2F-C-m+t/2)，它与 2(F-m)q_* 之和为 -chi。
epsilon/simple、epsilon epsilon^2 和 epsilon^2 自项随后分别给(16)的
Z1Delta、-nu Z1(Z2-q*Delta)、(m-F)Z1^2/(2kappa)。
剩余四个含 x0 的系数直接由完整 N 的四项得到(15)。
本过程不取 P0 商，不反 F-m，也没有删去原首 jet 平方。

## 5. 两个真实 A 图的 N3：没有增加外部 mean

3059 §9 已从真实 p,q 付款并普通分解
(A-2)(A+6)=0，差8给完整 CRT；无穷远 A 图亦由其真实导数回到这两图。
本篇只使用这项既刊来源，不重报该位置分类。

在各分量把 A 平移到0，同步运输固定 K。
令 v(T)=(1,T,...,T^5)^t、Ei 为其系数列、ki(T)=K(Ei,v(T))。
原两矩阵的实际低 jet 为
$$
q_0=K_{12}=-K_{03}=
\begin{cases}-16,&A=2,\\144,&A=-6,\end{cases}
$$
$$
k_0=-q_0T^3+O(T^4),\quad
k_1=q_0T^2+K_{13}T^3+O(T^4),\quad
k_2=q_0T+K_{22}T^2+O(T^3).
\tag{17}
$$
特别 q0 是非零有理常数，不是待付的位置头。

原三jet写为
$$
A_0=\gamma E_0,\quad A_1=\gamma\lambda(E_1+\beta_gE_0),\quad
A_2=\gamma\lambda^2(E_2+\alpha_gE_1+\delta_gE_0).
$$
仅用 epsilon_new=lambda epsilon_old 的合法单位坐标变化，
A1/A2 分别除 lambda/lambda^2、kappa 乘 lambda^2，以下记 lambda=1。
这保 trace 第一阶为零，未选平方根。

两个 simple 列保持原齐次 primitive 表示。
定义
$$
Y(T)=\sigma\gamma K(A_B,v(T)),\qquad
Y_C(T)=\sigma\gamma K(A_C,v(T)).
$$
它们是实际多项式，且 Y(0)=1、YC(0)=t；
不要求 B,C 在这个 A 帧中有限。B或C为无穷远时仍是同一齐次评价。
设
$$
G=\sigma\gamma^2,\quad \mathfrak k=\kappa G,\quad
e_1=k_1+\beta_gk_0,\quad
e_2=k_2+\alpha_gk_1+\delta_gk_0,\quad
\Delta=Y_C-tY .
$$
原 gamma 倍曲线列是
$$
\widehat Q(T)=(Gk_0+Ge_1\epsilon+Ge_2\epsilon^2;\ Y;\ Y_C).
\tag{18}
$$
令 Z1=mathfrakk e1、Z2=mathfrakk e2。
真实 Gram 的三个定义直接给
$$
[T]\Delta=\delta,\qquad [T]Y+\beta_g=w,\qquad
[T]Z_2=[T^2]Z_1=\mathfrak k q_0=\kappa q.
\tag{19}
$$
因此令
$$
Y_1=[T]Y,\quad d_2^{\rm pos}=[T^2]\Delta,\quad
z_1=\mathfrak kq_0,\quad z_2=[T^2]Z_2,
$$
$$
e_k=z_1-q_*\delta=\varepsilon_q,\quad
e_w=Y_1+\beta_g-\beta\delta=\varepsilon_w,\quad
h_2=z_2-q_*d_2^{\rm pos}.
\tag{20}
$$
也可直接由真实曲线 p1=[T]P(Qhat) 得
ek=p1/(3V)-P0Y1/V；
与(5)的原 P1 相差的只是完整 3beta_gP0 项。

置
$$
B_\beta=V\beta^2-A_T,\quad
\Gamma_\chi=V/2+\mathcal D B_\beta,
$$
$$
\mathcal J_{\rm geom}=
\delta\mathfrak k K_{13}+2\delta z_1Y_1
-z_1d_2^{\rm pos}-\delta z_2 .
\tag{21}
$$
在(16)中代入完全同一个实际 Qhat，记
n3hat=[T3]Nhat(Qhat)。完整系数差为
$$
\boxed{
\begin{aligned}
\widehat n_3-Gq_0\Gamma_\chi
={}&\chi(\mathcal J_{\rm geom}-\delta z_1e_w)
+2\delta d_2^{\rm pos}R_N\\
&+e_k[2(F-m)h_2-\nu z_1].
\end{aligned}}
\tag{22}
$$

逐项核对只需(17)：
(F-m)(Z2-q*Delta)^2 的三次系数为2(F-m)ek h2；
RN Delta^2 给2delta d2pos RN；
-nu Z1(Z2-q*Delta) 给-nu z1ek；
-Vx0Y/2 给VGq0/2。
两个含chi项的 beta_g 通过
-beta_g+Y1+beta delta=2Y1-ew 完整消合。
剩下 z1delta^2 Bbeta=Gq0 mathcalD Bbeta。
其余四个 x0 交项及 Z1^2 最低四阶，并未从完整 N 删除。

Nhat 仅是(5)的系数恢复像。实际 Nsc 与它的差必须保留：
$$
N_{G_{\rm actual}}(\widehat Q)-
N_{\widehat G}(\widehat Q)=N_{G_{\rm actual}-\widehat G}(\widehat Q).
\tag{23}
$$
N 对 G 线性，右侧每项都有(5)(6)的真实源。
如 Q 也带原定义差，另加完整
BN(Qstar,DeltaQ)+N(DeltaQ)，并同步回 D,d,F。
因此(22)的 n3hat 是原十一高系数中的真实 N3 加显式有限低源费用；
不是一个新自由 Gram 或假定已物理实现的恢复矩阵。

由 Gq0 的旧逆，(22)在整个 (I311,p,chi_raw) 中普通返回 Gamma_chi。
此处没有 S、R 等非活动点 mean，也没有用曲线值代全部系数。
任一合法另一帧只是同时运输原 K、Q 及 degree10 N；
其三阶系数相差原低 N 的三角组合，故返回同一原理想。
两个 A 分量的 CRT 与全部原 germ 恢复费用按§10接回，nil 不丢。

## 6. 原总 mean 给第二条纯权行

在同一恢复模型，直接分块乘真实 D 得
$$
\operatorname{tr}D^2=
-2aS_2+4(bB+ctC)+2\mathcal D W_2
+2bc[\ell^2-2(1+t)\ell],
$$
$$
W_2=b\beta^2+c(1+t\beta)^2,
$$
$$
\tau(d^2)=4mF-am^2-2m(bB+cC)+bB^2+cC^2
+\mathcal D(\alpha+m\beta)^2.
\tag{24}
$$
这里 eA 的二阶 trace 和完整 T1^2 均保留。
因 E0 恢复为零，原加权 mean 是
$$
\mathcal T=\kappa\widehat E_2+b\widehat E_B+c\widehat E_C
=\operatorname{tr}D^2-4\tau(d^2)+8F^2.
$$
定义纯权函数
$$
\begin{aligned}
A_w={}&-4(b+c)V-8mF+8m(bB+cC)-4(bB^2+cC^2)\\
&+8F^2+2bc[\ell^2-2(1+t)\ell].
\end{aligned}
\tag{25}
$$
直接用 chi=ct/2-m alpha-V beta 有
$$
2W_2-4(\alpha+m\beta)^2=4B_\beta+8\chi\beta,
$$
故
$$
\boxed{\mathcal T=A_w+4\mathcal D(B_\beta+2\chi\beta).}
\tag{26}
$$
结合(22)，得到完整普通身份
$$
\boxed{
A_w-2V=\mathcal T-\frac{4\widehat n_3}{Gq_0}
+\frac4{Gq_0}\mathcal E_3-8\mathcal D\chi\beta,}
\tag{27}
$$
其中 E3 是(22)右侧的完整三项。
所以 Aw-2V 在整个真实 chi_raw 零面有原 N3 和原 mean 来源，
不反 F-m、Bbeta 或任何 pure-weight 新头。

还保留由实际 P2 给出的第三条纯行：
$$
\Xi_\chi=\frac V2d_P-A_P(F)B_\beta.
$$
它的完整来源为
$$
\boxed{
\Xi_\chi=d_P\Gamma_\chi-\kappa\widehat P_2B_\beta
+3\mathcal D\beta^2P_0B_\beta.}
\tag{28}
$$
最后一项不可删掉。本文保全部这三条纯源；
后面仅用其中非零 Aw-2V 建立有限核心，并不把另外原行抛弃。

用(8)作 F 的有限差商，记
chi*=chi(F*)、Wchi*=(Aw-2V)(F*)、Xichi*=Xichi(F*)。
chi 对 F 一次、Aw 对 F 至多二次、Xichi 对 F 至多三次，
故所有差商都是有限多项式，费用均为 RN/J 的原来源。
(14)也给 chi_raw 与 chi* 定义零面的 ordinary 等价。

## 7. 正确极化分子的全因式与首一二次曲线

本节先将(12)代入，所有未代入费用仍按其显示差返回。
写 e=m-1、h0=2m-1、s0=t-1、D0=t s0 mathfrakA，并定义
$$
B_0=mt(t-m)(t-2m),\quad C_0^{\rm num}=-meh_0,\quad
Q_0=e(t-m)(t-h_0),\quad
S_0=mt(t-1)(t-2m^2).
$$
于是 b=B0/D0、c=C0num/D0、q*=Q0/D0、S2=S0/D0。
两个完整一半权分子为
$$
B_1=D_0-2B_0=-th_0(t-m-1)(t-h_0),
$$
$$
C_1=D_0-2C_0^{\rm num}=(t-h_0)(t-2m)(t+e).
\tag{29}
$$

从(13)和 F*=J0/J 直接收项，正确身份是
$$
\boxed{
4tL\,\chi_*J
=(1-2b)(1-2c)[2S_2q_*-bc(t-1)]
-2q_*^2[ct^2L+(1-2b)S_2].}
\tag{30}
$$
方括号最后只有一份 (1-2b)S2。
这是使用 m^2-V=S2/2 后的完整系数。

其分子为
$$
X=B_1C_1(2S_0Q_0-B_0C_0^{\rm num}s_0)
-2Q_0^2(C_0^{\rm num}t^2LD_0+S_0B_1).
$$
定义
$$
U_2=2(t-2m^2)(t-h_0)+mh_0(t-2m),
$$
$$
V_2=e t\mathfrak A-(t-2m^2)(t-m-1)
=(t-2m)[(m-2)t+m(m+1)].
$$
逐因子相乘给
$$
X=-meh_0t^2s_0(t-m)(t-h_0)^2 C_5,
$$
$$
C_5=(t-m-1)(t-2m)(t+e)U_2+
2e(t-m)(t-h_0)V_2.
$$
后者完整展开是
$$
C_5=t(t-2m)C_3,\qquad
C_3=2t^3+(2-11m)t^2+(20m^2-10m+2)t
-15m^3+20m^2-11m+2,
$$
$$
\boxed{
C_3=\mathfrak A Q_2,\qquad
Q_2=2t^2-5mt+5m^2-5m+2.}
\tag{31}
$$
所以真正简式为
$$
\boxed{
\chi_*J=
\frac{m(m-1)(2m-1)(t-m)(t-2m)(t-2m+1)}
 {4t^2(t-1)^3\mathfrak A^3}\ Q_2.}
\tag{32}
$$
右侧系数的每个因子均已在§2–3付款。
因此 chi_raw=0 的整个 ordinary 面与 Q2=0 等价，费用依次为
(14)、(8)、(12)及(30)–(32)，并非逐点的根集等价。

还有一个全未商的短身份
$$
\boxed{Q_2=(m-2)(m+t-1)-2(t-m)L.}
\tag{33}
$$
它直接支付 m-2；例如
e2=(m+t-1)/(2(t-m)L) 满足
1-(m-2)e2=-Q2/(2(t-m)L)。
本篇不用“m=2 特化无解”替代这条全球普通见证。

## 8. 整二次曲线的一参数 ordinary 恢复

现在仅在整个 Q2 面工作，仍保(33)的 m-2 费用。
定义
$$
z=\frac{t-2}{m-2},\qquad H=2z^2-5z+5 .
$$
因为 t=2+z(m-2) 是字面定义，
$$
Q_2=(m-2)[5-2z+H(m-2)],
$$
$$
\boxed{H[1-z(m-2)]=5-\frac{zQ_2}{m-2}.}
\tag{34}
$$
所以 H 有显示普通逆，不选择二次曲线的一个点或复嵌入。

写
$$
M=4z^2-8z+5,\quad T=6z^2-15z+10,\quad
S=4z^2-10z+5,\quad J_1=5-4z^2,
$$
$$
U=20z^2-48z+35,\quad R=(6z-5)(2z-1),\quad
K_F=25-16z-4z^2 .
\tag{35}
$$
首两个恢复值及精确差是
$$
m^\sharp=M/H,\qquad t^\sharp=T/H,\qquad
m-m^\sharp=\frac{Q_2}{(m-2)H},\qquad
t-t^\sharp=z(m-m^\sharp).
\tag{36}
$$
所有以下值先按(36)作有限差商，故不是只在约化点集上的参数化。

在这两个实际值中，原各量的完整像为
$$
\begin{aligned}
a&=-\frac{(2z-3)(2z-5)(4z-5)}{4TH},\\
b&=\frac{M(2z-5)(2z-1)}{4SH},&
c&=\frac{M(2z-3)(6z-5)}{4TS},\\
V&=\frac{MR}{8H^2},&
q_*&=\frac{(2z-3)(2z-5)(4z-5)}{4TS},\\
\alpha&=\frac{z(2z-3)}S,&
\beta&=-\frac{H(2z-3)(2z+5)}{SR}.
\end{aligned}
\tag{37}
$$
这是(2)(4)(12)的同一恢复，未替换成自由 Gram。
对应因子有
$$
\mathfrak A=-4z(z-1)/H,\quad
m-1=z(2z-3)/H,\quad
2m-1=(z-1)(6z-5)/H,
$$
$$
t-m=(z-1)(2z-5)/H,\quad
t-2m=-z(2z-1)/H,\quad
L=(4z-5)/H,\quad t-1=S/H.
\tag{38}
$$
由此前旧单位逐项支付这些所有因子；没有把一个乘积的零点删去而不回证。

原 J 和 F 的准确像特别简化为
$$
\boxed{
J=\frac{(4z-5)^2J_1U}{16T^2S^2},\qquad
F_*=\frac{MK_F}{4HJ_1}.}
\tag{39}
$$
所以 J1 和 U 在这个命名面的原商里均有 ordinary 逆。
不是先假设 J1 可逆再推出 J 的付款。
(39)的所有未恢复误差由(8)(12)(36)返回；
若用这些像给逆，仍保原 J 见证的两操作数差。

三个真实行值为
$$
\boxed{
\begin{aligned}
B&=\frac{MK_F+(4z-5)(2z-3)^2(2z-5)}{4HJ_1},\\
C&=\frac{MK_F-(2z-3)(2z-5)^2}{4HJ_1},\\
\ell&=\frac{S^2(2z-3)(2z-5)}{HMJ_1}.
\end{aligned}}
\tag{40}
$$
例如(4)中
YF=-(2z-3)^2(2z-5)^2/(J1 R)、
Bbullet=-R(4z-5)/(4H(2z-5))、
Cbullet=R/(4H(2z-3))；
逐项相乘正好得到(40)。
F、B、C、ell 的分子仍允许为零，本文不倒它们。

为明列纯支持，可取
$$
\mathcal S_0=
HMT S J_1U\,
z(z-1)(2z-1)(2z-3)(2z-5)(4z-5)(6z-5).
\tag{41}
$$
这些因子的实际来源是(33)–(39)及原 b,c,a,m,V,L,J,t,t-1,mathfrakA。
精确原逆乘积与其误差按§10返回。
额外物理条件若在有限核中要求其它像为单位，只能保留其原见证和该支持。

## 9. 真 N3／mean 的非零一元原成员与长度界

在(25)的完整 Aw 中代(35)–(40)，定义明确多项式
$$
\boxed{
\mathcal W(z)=64\,T S^2H^3M^2J_1^2\,[A_w-2V].}
\tag{42}
$$
这里 Aw 的定义就是(25)，B,C,ell,F,a,b,c,m,t,V 的全部具体式为
(35)–(40)；(42)是精确系数定义，不是一个待选择的多项式。

它确是 QQ[z] 多项式，次数不超过20。
逐项可用下面的分母表核对；均按总次数计：
- (b+c)V 的分母可取常数倍 T S H^3，次数10；
- mF 的分母 H^2J1，次数6；
- m(bB+cC) 的两个分母分别 S H^3J1 与 T S H^2J1，次数10；
- bB^2+cC^2 的分母分别 S H^3J1^2 与 T S H^2J1^2，次数12；
- F^2 的分母 H^2J1^2，次数8；
- bc ell^2 的分母 T S^2H^3M^2J1^2，次数20；
- bc(1+t)ell 的分母 T S^2H^3MJ1，次数16。

各分子次数不大于相应分母次数；常数64清掉全部2的幂。
(27)及完整差商因此把 W 作为普通成员返回
(I311,p,chi_raw)，并保原位置／尺度定义差。
没有用“必要零点”替代原成员身份。

### 9.1 一个完整非零见证，不是试取物理根

为证明 W 不是零多项式，只评价显示的精确有理式于 z=2，并模13。
所有本段显示分母和(41)支持都非零：
$$
(H,M,T,S,J_1,U)=(3,5,4,1,2,6)\quad\bmod13.
$$
完整实际恢复表是
$$
(a,b,c,m,t,V,F,B,C,\ell)
=(9,2,3,6,10,2,12,7,6,3)\quad\bmod13 .
\tag{43}
$$
于是(25)的六项按原顺序为
$$
(-4(b+c)V,\ -8mF,\ 8m(bB+cC),\
-4(bB^2+cC^2),\ 8F^2,\
2bc[\ell^2-2(1+t)\ell])
=(12,9,2,8,8,5).
$$
其和 Aw=5，而2V=4，故 Aw-2V=1。
(42)的前因子在此点为3，所以
$$
\boxed{\mathcal W(2)=3\pmod {13}.}
\tag{44}
$$
这是由全部 QQ 定义得到的有限手算非零证据。
本点不被称为原物理解，不以这个特化宣布整个原面为空，也没有运行任何数学程序。

### 9.2 整 Artin 核，不取约化或选根

QQ[z]/(W) 是长度不超过20的有限 QQ 代数；
若 W 是非零常数则该代数为零。
在该整代数中对(41)及任何进一步原单位像局部化，等于保留相应 Artin 分量，
长度不增加；W 的全部重数和 nil 保留。

因(33)–(40)是 ordinary 双向坐标恢复，
整个 chi_raw 零面的纯权数据必经这个有限核。
(28)的 Xichi、原七个 even 值和全部其它原条件继续作为新的商关系加入。
不以 W 一条替代它们。

由 dP 的(11)及实际 P2，进一步定义
$$
\mathcal D_*=-A_P(F_*)/d_P .
$$
其完整差为(7)及 F-F* 的有限差商。
由于原 mathcalD 是单位，只能在带这些原来源的商中支付 mathcalD*；
不能把它在裸 QQ[z] 中免费取逆。
在已经有限的 Artin 核中，此额外支持仍不增加长度。

若作合法 epsilon_new=delta epsilon_old，则 delta_new=1、kappa_new=mathcalD。
这一变化只使用旧 delta 的逆，不取平方根。
规范后的 trace 和实际 Gram 的恢复值为
$$
\tau_{\rm new}=(a,0,\mathcal D_*;b;c),
$$
$$
G_{\rm new}=
\begin{pmatrix}
0&0&0&1&t\\
0&0&q_*/\mathcal D_*&\beta&1+t\beta\\
0&q_*/\mathcal D_*&S_A/\mathcal D_*^2&H_B/\mathcal D_*&H_C/\mathcal D_*\\
1&\beta&H_B/\mathcal D_*&0&\ell\\
t&1+t\beta&H_C/\mathcal D_*&\ell&0
\end{pmatrix}.
\tag{45}
$$
所有条目仍由(6)和完整实际 trace 形成。
所以“长度不超过20”可同时用于这组规范权／Gram 必要核心；
它不是固定 K 的全部位置实现空间的免费长度界。

## 10. 全部原费用、反向关系及无穷远

列清本文的有限返回顺序：

1. 原 u 规范及 p=0 的(3059§8)恢复；
2. 原六低源的(5)五个差；D,d,F 每一步随当前完整 Gram 重建；
3. RN=J0-JF 的(7)(8)，以及实际 chi_raw 的(14)；
4. 原真实 A 位置的两图 CRT 和(17)的实际 jet，未使 B/C 有限；
5. 完整 N3 的(22)(23)，原总 mean 的(24)–(27)，原 P2 的(28)；
6. c/b/a/V 的(12)，正确分子(30)及(31)(32)；
7. m-2 的(33)、z/H 的(34)和两坐标差(36)；
8. 同一实际函数的(37)–(42)有限差商与旧支持逆费用。

对每个有限表达式，只使用实际两操作数的规则
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),
$$
$$
A^n-A_*^n=(A-A_*)\sum_{i=0}^{n-1}A^{n-1-i}A_*^i,\qquad
U^{-1}-U_*^{-1}=-(U-U_*)U^{-1}U_*^{-1}.
\tag{46}
$$
每个待恢复的依赖都已由(2)–(8)、(13)–(16)、(18)、(24)–(25)及
(35)–(40)指定；没有未命名的父理想标签。

若旧付款为1-UeU=EU，则恢复像准确满足
$$
1-U_*e_U=E_U+(U-U_*)e_U.
\tag{47}
$$
积与正幂用完整有限几何和返回。
因此文中只在原商付款的 J、mathfrakA、dP、m-2、H、J1/U 及
mathcalD* 都有原 ordinary 来源，不能用新符号或零余式代表冒充已付逆。

(22)(26)(28)也给需要的反向关系：
$$
\Gamma_\chi=
\frac{\Xi_\chi+\kappa\widehat P_2B_\beta
-3\mathcal D\beta^2P_0B_\beta}{d_P},
$$
$$
\widehat n_3=Gq_0\Gamma_\chi+\mathcal E_3,\qquad
\mathcal T=(A_w-2V)+4\Gamma_\chi+8\mathcal D\chi\beta .
\tag{48}
$$
所以在本命名面及完整前置源下，
实际 N3 与总 mean 的新增条件和纯 Xichi、Aw-2V 是 ordinary 双向的。
个别 E2/EB/EC 及全部其他七原值仍分别保留，绝不只用其一个加权和。

完整高 P/N 的变量变化始终是原齐次曲线的可逆 Sym15/Sym10 运输。
原 lambda、gamma、sigma 与 u 规范的幂保持；未取规范时
每个式子都是原真实系数或 mean 的旧单位倍数及定义误差。
B/C 的无穷远点已在(18)的齐次 primitive 多项式中包含，
不用先证明它们有限，也不把固定 K 换成相同数值的新矩阵。
A 的两分量只有既刊(52)的准确 CRT，所有跨分量与 nil 费用完整保留。

## 11. 可继续使用的完整有限输入

本篇提供的未执行输入是：

- 完整 QQ[z]/W，保 W 所有重数；
- 由(41)及实际 mathcalD* 原付款指定的支持；
- 纯 Xichi 与原七个 even 值
  PB、PC、NB、NC、kappa E2、EB、EC 的全部原像；
- 同一个真实 A=2/-6 CRT、全部实际 K／germ／物理尺度定义；
- 所有尚未使用的高 P/N 与其余原条件。

本篇没有形成或执行 FIRST，没有计算 W 的因式、gcd、矩阵秩或成员测试，
也没有挑选 z 的一个根。
任何后续有限计算必须另给完整源、输入、目标与原返回并由 root 登记。
此前其它失败／资源中断的冻结数学尾不被本篇重开。

## 12. 形成过程中的更正与审读边界

会话里曾有一条未成稿候选把(30)最后一项误写成两份 (1-2b)S2，
原因是使用 m^2-V=S2/2 时漏掉1/2。
作者随后自行发现并立即撤回；该候选没有 blob、没有发表、没有执行。
其错误 C5/V2 与 m2 三次特化全部不作为本文来源。

本稿只采用(30)中单份项、对应(31)因式和最后 Q2；
所有正文纯权表、z 参数化、原 W 和非零见证均由这条正确链得到。
同伴对早期“给定 X 的因式”局部核不被冒称为其上游 chi 来源已核。
本稿发出时仅请求按全文实际范围审读，不预称根或同伴已审全部。
