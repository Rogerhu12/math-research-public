# R150：311 整曲率零图的有序位置有理恢复与完整二十七条原源

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-12-01（UTC）。
性质：纯手证明；数学程序、导入、AST、pilot 与 FIRST 次数均为零。

## 1. 范围与本篇结论

始终在同一 essential-four、rank H5、全单位支撑 3A+B+C 的整个
$p=0$ 原图，记其完整普通理想为 $J_p=I+(p)$。
三重活动点的三个 jet、两个真实 simple 点、原全部十六个 P、
十一个 N、五个 mean、物理幅度及 essential/rank 条件全部保留。

本篇只接以下已经刊成的来源：

- 一般 311 的十五低源与实际 D/trace：
  1a017ad5a62b261bcbdd01492a5f1ed74cc11035；
- 同 p0 的六低恢复及实际两 A 分量：
  3059c924480e37d53948674d68b7824ea7d46cdb；
- 4202 的完整 N normal form 与同 p0 的原头：
  f768df8699a7b2970941c095368968fdd27702d1；
- 4212 的实际 germ、全部未取商费用及两位置开图：
  b88b5c59d67fe56b6a19c07b4d8f59f9e99a7bcd；
- 4225 的完整高源及真实两个节点：
  2f1d33613d8310ab8d0e2b2ec33a6a767f69a763；
- 4228 的一般 BN 付款和完整位置支持：
  41bd73baad1e0ae21531f8472adc2e853e61c39b；
- 4247 的整 p0 五 Gram、Phi 及实际六框：
  9413797175cdfbafde1db3a5acb1710a89ddfb60，
  已实际 main83c80bf985a6e988ba4c374740e0bcee4414a073。
  正式题名为
  R150-appendix-essential-four-unit-three-plus-one-plus-one-entire-curvature-zero-five-Gram-unit-two-position-head-pairs-and-full-normal-quadratic-bridge.md。

这里不用冻结的4215七低源尾，也不用冻结的4233两A二十位置子式/S81尾。
没有重新构造、扫描、求目标或运行任何旧入口。

新增结论是：在两个已付实际 A 分量上，用原低权参数 $(m,t)$ 与
对称位置参数 $(s,\pi)$，整个有序位置差 $\delta$ 都有一个普通有理恢复。
不必反4212的两个单独 theta 头，也不另选有序二次覆盖的一个根。
全部未取商费用保留后，原系统可用§10固定的二十七条显示余源表达，
另保原幅度、支撑、essential/rank 定义。

这不是整个 p0 已排空，也不称纯权或四参数基已经有限。
二十七条中可能存在普通代数依赖；本篇不声称其独立或给出余维。

## 2. 同一低源恢复与记号

作已经付款的原基边 $u=1,\ v=t$ 归一。
Frobenius 代数及 trace 为
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad
\tau(X)=aX_0+\kappa X_2+bX_B+cX_C,\qquad a+b+c=1.
\tag{1}
$$
$e_A=(1;0;0)$ 与全局单位 $1=e_A+e_B+e_C$ 明确区分。
$\epsilon,\epsilon^2$ 都嵌入 A 因子。

始终用大写 $V$ 表示原 moment，
$$
m=b+ct,\quad S_2=b+ct^2,\quad V=m^2-S_2/2,\quad L=2m-t-1.
\tag{2}
$$
任何物理列向量都另写 $\mathbf v$ 或 $\mathcal U$，不复用 $V$。

为使新输入完全明确，沿既刊普通恢复定义
$$
\mathfrak A=t+1-3m,\qquad
c=-\frac{m(m-1)(2m-1)}{t(t-1)\mathfrak A},\qquad
b=\frac{m(t-m)(t-2m)}{(t-1)\mathfrak A},\qquad a=1-b-c,
$$
$$
Q=2V+t^2-2mt,\qquad q_*=-\frac{cQ}{2V},\qquad \alpha=c+q_*,
$$
$$
J_N=\frac{m(1-2b)(1-2c)}{2tL}+q_*^2,\qquad
J_0=\frac{V(1-2b)(1-2c)}{2tL}+mq_*^2,\qquad F=J_0/J_N,
$$
$$
Y_F=1-\frac{mF}{V},\qquad
B_\bullet=\frac{Vt(1-2c)}{bL},\quad
C_\bullet=\frac{V(1-2b)}{ctL},\quad
\ell_\bullet=-\frac{2[V+(t-m)C_\bullet]}b,
$$
$$
\mathsf B=F+B_\bullet Y_F,\quad
\mathsf C=F+C_\bullet Y_F,\quad
\ell=\ell_\bullet Y_F,\qquad
\beta=\frac{(2F-3m)\alpha+c(t-\mathsf C+m)}V.
\tag{3}
$$
$\mathsf B,\mathsf C$ 是 trace 行值，不能与物理 simple 点混淆。
再令
$$
H_B=\mathsf B-a-c\ell,\quad H_C=\mathsf C-at-b\ell,\quad
H_\Delta=H_C-tH_B,
$$
$$
M_2=2F-am-b\mathsf B-c\mathsf C,\qquad
S_A=M_2-bH_B-cH_C,
$$
$$
d_P=\frac32c(t-m)-3ct\alpha+3m\alpha^2,\qquad
A_P=3VM_2+\frac32b(1-2m)H_B+\frac32ct(t-2m)H_C,
\qquad D=-A_P/d_P .
\tag{4}
$$
这里 $D$ 是旧 $\mathcal D=\kappa\delta^2$ 的纯低参数恢复像，
不是 Frobenius 算子；后者始终写 $D_{\rm op}$。

所有(3)(4)都使用旧原低源及其实际普通乘子，
不是把未满足的方程免费设成定义。
尤其 $F$ 来自完整 $N_2$，$D$ 来自完整 $P_2$；
每次换回未恢复参数时用§12的有限差规则。

本篇使用的纯权分母可以固定取为以下旧单位及其实际分母的乘积：
$$
b,c,m,V,L,t,t-1,q_*,J_N,d_P,D,\mathfrak A,Y_F .
\tag{5}
$$
4247已在整个 p0 普通支付 $Y_F$；此前原来源已经支付其余各项。
可以继续保留原其它已经付款支持，但不用任何未知 theta 头、
新位置子式、$x$、$y$ 或 $\pi$ 的逆。

在给定 $\kappa,\delta$ 时，规范五行是
$$
\begin{aligned}
T_0&=(0;\,1;\,t),\\
T_1&=(q\epsilon^2;\,\beta\delta;\,(1+t\beta)\delta),\\
T_2&=(q\epsilon+s_A\epsilon^2;\,H_B/\kappa;\,H_C/\kappa),\\
T_B&=(1+\beta\delta\epsilon+(H_B/\kappa)\epsilon^2;\,0;\,\ell),\\
T_C&=(t+(1+t\beta)\delta\epsilon+(H_C/\kappa)\epsilon^2;\,\ell;\,0),
\end{aligned}
\tag{6}
$$
其中
$$
q=q_*\delta/\kappa,\qquad s_A=S_A/\kappa^2,\qquad
\kappa\delta^2=D.
\tag{7}
$$
此处 $s_A$ 是 Gram 的 A 二阶自项，不是位置和 $s$。

## 3. 两个实际 K、原位置支持与 Phi

原曲率及 q 单位已经在全 p0 给出
$(A-2)(A+6)=0$，其差8的普通 CRT 保全部厚度。
这里只引用该既刊两分量，不重新分类。

把当前 A 平移到0，并作4212同一合法 germ 归一 $\lambda=1$。
固定常数为
$$
(q_0,s_0,r_0,b_3)=(-16,-42,3,16)\quad(A=2),
\qquad
(144,-234,-5,112)\quad(A=-6).
$$
同一原矩阵是
$$
K_A=
\begin{pmatrix}
0&0&0&-q_0&5&-r_0\\
0&0&q_0&b_3&5r_0&-1\\
0&q_0&s_0&-4r_0&5&0\\
-q_0&b_3&-4r_0&-8&0&0\\
5&5r_0&5&0&0&0\\
-r_0&-1&0&0&0&0
\end{pmatrix},\qquad \det K_A=-25600.
\tag{8}
$$
置 $\mathbf v(T)=(1,T,\ldots,T^5)^{\mathsf T}$，
$k_i(T)=K_A(E_i,\mathbf v(T))$。前三行明确为
$$
\begin{aligned}
k_0&=-q_0T^3+5T^4-r_0T^5,\\
k_1&=q_0T^2+b_3T^3+5r_0T^4-T^5,\\
k_2&=q_0T+s_0T^2-4r_0T^3+5T^4 .
\end{aligned}
\tag{9}
$$

真实 simple 点用倒数 primitive 坐标
$x=1/(B-A),\ y=1/(C-A)$ 表示，包括 $x=0$ 或 $y=0$。
记 $\mathbf v_{\rm hom}(x,1)=(x^5,x^4,\ldots,1)^{\mathsf T}$，
$$
d(X)=-q_0X^2+5X-r_0,\qquad
e(X)=q_0X^3+b_3X^2+5r_0X-1,
$$
$$
f_2(X)=q_0X^4+s_0X^3-4r_0X^2+5X .
\tag{10}
$$
实际归一 simple 列与查询为
$$
\mathbf v_B=\frac{\mathbf v_{\rm hom}(x,1)}{d(x)},\qquad
\mathbf v_C=\frac{t\mathbf v_{\rm hom}(y,1)}{d(y)},\qquad
Y_B(T)=K_A(\mathbf v_B,\mathbf v(T)),\quad
Y_C(T)=K_A(\mathbf v_C,\mathbf v(T)).
\tag{11}
$$
故 $Y_B(0)=1,\ Y_C(0)=t$。
原 $d(x),d(y),x-y,t,\delta$ 都是同 p0 已付单位。

写
$$
s=x+y,\quad \pi=xy,\quad r=y-x,\qquad
A_d=5-q_0s,\quad B_d=q_0\pi-r_0,
$$
$$
D_d=B_d^2+sA_dB_d+\pi A_d^2=d(x)d(y),
$$
$$
\begin{aligned}
W_A={}&-q_0^2\pi^2+5q_0s\pi-q_0r_0s^2
 +(5b_3+6q_0r_0)\pi\\
&-(b_3r_0+q_0)s+5(1-r_0^2).
\end{aligned}
\tag{12}
$$
4228的原差商字面给
$$
e(y)d(x)-e(x)d(y)=(y-x)W_A,\qquad
\delta=\frac{t rW_A}{D_d}.
\tag{13}
$$
所以 $D_d,W_A,s^2-4\pi=r^2$ 均为旧支持单位。

令 $f_{\rm nor}=(0,0,0,1,-s,\pi)^{\mathsf T}$，
$\Phi=f_{\rm nor}^{\mathsf T}K_A^{-1}f_{\rm nor}$。
4247已经普通支付其单位，并完整给出
$$
\Phi_+=16(\pi+2s/5+5/16)(\pi+3s/5+3/8),
$$
$$
\Phi_-=\frac{432}{25}(s-5\pi-5/24)(128s-655\pi-435/16).
\tag{14}
$$
本篇只用这个整 p0 单位；没有把先前一般 Dcal0 图的四框单位迁入。

## 4. 同一物理尺度下的两个行列式

设原共同物理幅度写作 $G=\sigma\gamma^2$。
这里不是令 $G=1$，也不从 $G$ 自由选一个平方根。
沿4212(7)的同一实际查询
$$
\widehat q=
(Gk_0+G(k_1+\beta_gk_0)\epsilon+
G(k_2+\alpha_gk_1+\delta_gk_0)\epsilon^2;\ Y_B;\ Y_C).
\tag{15}
$$
定义缩放后的实际五列
$$
\widetilde U=
\bigl[
GE_0,\quad G(E_1+\beta_gE_0),\quad
G(E_2+\alpha_gE_1+\delta_gE_0),\quad
\mathbf v_B,\quad\mathbf v_C
\bigr].
\tag{16}
$$
则 $\widehat q=\widetilde U^{\mathsf T}K_A\mathbf v$，且同一实际 Gram
满足
$$
\widetilde U^{\mathsf T}K_A\widetilde U=G\,G_{\rm geom}.
\tag{17}
$$
例如 $(0,B)$ 条目是 $G$、$(1,2)$ 条目是 $G^2q_0$，
所以 $q=Gq_0$；不能把(17)的共同因子误记为原物理 $\omega$。

(16)是原真实列经过已付对角尺度后的记账。
原物理查询仍是 $U^{\mathsf T}K\mathcal U/\omega$，
straight 参数时 $\mathcal U=\gamma\mathbf v$。
从该查询到(15)完全沿4212的同一尺度运输；
$\omega,\gamma,\sigma$ 的原关系与所有定义差继续保留。
本篇不把未归一的 $U^{\mathsf T}K\mathbf v$ 当成原 P/N 查询。

按删第 $j$ 行并乘 $(-1)^j$ 的 cofactor 次序，
4247的同一实际计算在(16)给
$$
\operatorname{cof}(\widetilde U)
=-\frac{G^3t(x-y)}{D_d}\,f_{\rm nor}.
$$
故 Cauchy--Binet/Jacobi 的字面身份为
$$
\boxed{\det G_{\rm geom}
=\det K_A\,G\,\frac{t^2r^2\Phi}{D_d^2}.}
\tag{18}
$$
除 $G^5$ 只是已付尺度乘回；没有反新的行列式。

另一方面，4247整原低恢复给
$$
\boxed{\det G_{\rm geom}
=-\frac{4\delta^2VLY_F}{\kappa^2m^2}+\mathcal E_G,}
\qquad \mathcal E_G\in J_p,
\tag{19}
$$
其原乘子是4247(30)(49)--(53)的全部当前有限差与逐列差。
特别保 $p$、$P_0$ 及实际 trace/F 费用，不是只在 reduced 点上的值。

## 5. 新的整个有序差恢复

先在原低恢复商内用
$$
\kappa=D/\delta^2,\qquad G=q_*\delta^3/(q_0D),
\qquad r=\delta D_d/(tW_A).
\tag{20}
$$
把(20)代入(18)(19)，只约去已经付款的因子，得到
$$
4q_0VLY_FW_A^2\,\delta+
\det K_A\,q_*D m^2\Phi=0.
$$
因此定义纯 $(m,t,s,\pi)$ 的
$$
\boxed{
\delta_*=
-\frac{\det K_A\,q_*D m^2\Phi}
       {4q_0VLY_FW_A^2}.}
\tag{21}
$$
分母每项已经有原普通单位证书；分子也全由已付单位组成。
故 $\delta_*$ 的原逆有明确乘积证书。

再定义
$$
d_*=\frac{\delta_*D_d}{tW_A},\qquad
x_*=\frac{s-d_*}{2},\qquad y_*=\frac{s+d_*}{2},
$$
$$
\boxed{Q_{\rm pair}=d_*^2-s^2+4\pi.}
\tag{22}
$$
$d_*$ 仍是旧单位像，且
$$
x_*+y_*=s,\qquad x_*y_*=\pi-Q_{\rm pair}/4.
\tag{23}
$$
在原系统中，$\delta-\delta_*$、$x-x_*$、$y-y_*$ 和
$Q_{\rm pair}$ 都有完整普通原源，而非只属于其 radical。

这没有选择复根。
对给定带标签的低参数与 $(s,\pi)$，原有序差由(21)恢复；
交换 B/C 时必须连同其权、幅度和 $u=1$ 规范一起运输。
本篇保该真实交换，不把两点当作无标记同一个点。

## 6. (21)(22)的全部未商费用

本节先在旧低坐标仍未完全恢复的同一定义环中写精确式。
此前 $b,c,F,D,\mathsf B,\mathsf C,\ell$ 的差另按§12依次接回；
这里的它们均指同一已固定当前像，不混用两个阶段。

保原实际误差
$$
E_\kappa=\kappa\delta^2-D,\qquad
E_g=q_0\kappa G-q_*\delta,\qquad
E_w=\delta D_d-trW_A.
\tag{24}
$$
前两由真实 $q=Gq_0$、原 $r_D,r_q$ 给；
第三由(13)给，若位置和查询尚独立则加入其实际定义差。

记
$$
\kappa^\circ=D/\delta^2,\quad
G^\circ=q_*\delta^3/(q_0D),\quad
r^\circ=\delta D_d/(tW_A).
$$
字面有
$$
\Delta\kappa=\kappa-\kappa^\circ=E_\kappa/\delta^2,
$$
$$
\Delta G=G-G^\circ
=\frac{E_g-q_0G\Delta\kappa}{q_0\kappa^\circ},
\qquad
\Delta r=r-r^\circ=-E_w/(tW_A).
\tag{25}
$$
另保
$$
E_H=\det G_{\rm geom}
-\det K_A\,G\,\frac{t^2r^2\Phi}{D_d^2}.
$$
在真实定义环 $E_H=0$；对原独立 Gram/曲线列，
其原乘子就是(17)的逐列行列式差和 cofactor 多项式差。

令
$$
A_{\det}=\det K_A\,t^2\Phi/D_d^2,
$$
$$
F_{\det}=A_{\det}Gr^2+\frac{4\delta^2VLY_F}{\kappa^2m^2}.
$$
由(19)，$F_{\det}=\mathcal E_G-E_H$。其全部差为
$$
\begin{aligned}
F_{\det}-F_{\det}^{\circ}
={}&A_{\det}\{\Delta G\,r^2+G^\circ\Delta r(r+r^\circ)\}\\
&-\frac{4\delta^2VLY_F}{m^2}
 \frac{\Delta\kappa(\kappa+\kappa^\circ)}
      {\kappa^2(\kappa^\circ)^2}.
\end{aligned}
\tag{26}
$$
这里 $\circ$ 只替换当前 $\kappa,G,r$；
(26)保所有交项，没有冻结依赖某个被换参数的父证书。

定义
$$
R_\delta=4q_0VLY_FW_A^2\delta+
\det K_A\,q_*D m^2\Phi .
$$
于是完整正乘身份为
$$
\boxed{
R_\delta=q_0D^2m^2W_A^2\delta^{-5}
\{\mathcal E_G-E_H-(F_{\det}-F_{\det}^{\circ})\}.}
\tag{27}
$$
(27)所用 $\delta$ 是原已付首 Gram 差，逆幂合法。
它不是用待证 $\delta_*$ 付款自身。

令 $\zeta=r-d_*$，则
$$
\delta-\delta_*=\frac{R_\delta}{4q_0VLY_FW_A^2},
$$
$$
\zeta=\frac{D_dR_\delta/(4q_0VLY_FW_A^2)-E_w}{tW_A}.
\tag{28}
$$
在 $s=x+y,\pi=xy$ 的字面定义环中，
$$
x-x_*=-\zeta/2,\qquad y-y_*=\zeta/2,\qquad
Q_{\rm pair}=-\zeta(r+d_*).
\tag{29}
$$
若 $s,\pi$ 独立，再分别加 $s-x-y$、$\pi-xy$ 的显式多项式差。
故(29)保全部有序位置与非约化厚度，不删任何重复因子。

## 7. 反向构造与两个 simple 分母的普通付款

从纯 $(m,t,s,\pi)$ 环出发，先局部化(5)与
$$
D_dW_A(s^2-4\pi)\Phi .
\tag{30}
$$
这些都已沿原图普通付款。随后保 $Q_{\rm pair}$，
不能直接把(23)右端的 $Q_{\rm pair}/4$ 漏掉。

令 $\pi_*=x_*y_*=\pi-Q_{\rm pair}/4$，
$$
D_d^*=d(x_*)d(y_*)=D_d(s,\pi_*),\qquad
W_A^*=W_A(s,\pi_*).
$$
定义明确多项式差商
$$
r_d=-\frac14\,
\frac{D_d(s,\pi_*)-D_d(s,\pi)}{\pi_*-\pi},\qquad
r_w=-\frac14\,
\frac{W_A(s,\pi_*)-W_A(s,\pi)}{\pi_*-\pi}.
\tag{31}
$$
分式只是差幂和记号，不反 $\pi_*-\pi$。
于是
$$
D_d^*=D_d+Q_{\rm pair}r_d,\qquad
W_A^*=W_A+Q_{\rm pair}r_w .
\tag{32}
$$

可在中间表达层局部化 $d(x_*),d(y_*)$，
但必须保其原 ordinary 支付：
$$
1-\frac{d(y_*)}{D_d}d(x_*)
=-Q_{\rm pair}r_d/D_d,\qquad
1-\frac{d(x_*)}{D_d}d(y_*)
=-Q_{\rm pair}r_d/D_d.
\tag{33}
$$
所以这只是由(30)和 $Q_{\rm pair}$ 付过的单位像，
不是另删一个位置零纤维。
任意表达式的有限分母幂按§12的几何和回到未局部化原环。

以(11)对 $x_*,y_*$ 定义 $Y_B^*,Y_C^*$，令
$$
\delta_{\rm query}=[T](Y_C^*-tY_B^*).
$$
由(12)(13)(22)(32)，准确有
$$
\boxed{
\varepsilon_Q:=\delta_{\rm query}-\delta_*
=Q_{\rm pair}\,
\frac{t d_*(r_wD_d-W_A r_d)}{D_d^*D_d}.}
\tag{34}
$$
这条费用不可略去；否则把星值节点放回原 K 时会误称一阶差字面相同。

## 8. 实际 germ 与完整 Gram 差

现在固定
$$
\kappa_*=\frac D{\delta_*^2},\qquad
G_*=\frac{q_*\delta_*^3}{q_0D},\qquad
u_*=\frac{e(x_*)}{d(x_*)},\qquad
v_{2,*}=\frac{f_2(x_*)}{d(x_*)},
$$
$$
\beta_{g,*}=\beta\delta_*-u_*,
$$
$$
\alpha_{g,*}=-\frac{s_0}{2q_0}+
\frac{S_A\delta_*}{2Dq_*},\qquad
\delta_{g,*}=\frac{H_B\delta_*^2}{D}
-v_{2,*}-\alpha_{g,*}u_* .
\tag{35}
$$
只在本节简写 $G=G_*,\kappa=\kappa_*,\delta=\delta_*$ 及三个 germ 星值。
原同名未恢复量的费用由(25)(28)、4212(20)和§12逐项返回。

以(16)的同一实际列定义 $G_{\rm geom}$。
另以(6)(7)定义规范 $G_{\rm low}$。
记
$$
R_{2C}=(G_{\rm geom})_{2C}-H_C/\kappa,\qquad
R_\ell=G\ell-K_A(\mathbf v_B^*,\mathbf v_C^*).
\tag{36}
$$
这里 $(0,1,2,B,C)$ 始终按这个次序编号。
完整字面矩阵差恰为
$$
\boxed{
G_{\rm geom}-G_{\rm low}
=\varepsilon_Q(E_{1C}+E_{C1})
+R_{2C}(E_{2C}+E_{C2})
-\frac{R_\ell}{G}(E_{BC}+E_{CB}).}
\tag{37}
$$
没有漏掉 simple 自项：本篇两列从一开始就是实际
$\mathbf v_{\rm hom}/d$，所以自项字面为0；
这与4225先从自由查询恢复两列时须另保自项的情况不同。

令 $d_2=[T^2](Y_C^*-tY_B^*)$，则
$$
R_{2C}=d_2+\alpha_g\delta_{\rm query}-H_\Delta/\kappa
=\delta_*R_C^{\rm old}+\alpha_g\varepsilon_Q,
$$
$$
R_C^{\rm old}
=\frac{d_2}{\delta_*}-\frac{s_0}{2q_0}
+\delta_*\left(\frac{S_A}{2Dq_*}-\frac{H_\Delta}{D}\right).
\tag{38}
$$
故本篇第二行只是4212真实 C 二阶父行的带费重写。
它不是把曲线 $P_2$ 当成免费成立。

为核实同一 trace，规范 $D_{\rm op}$ 完整定义为
$$
D_{\rm op}X=aX_0T_0+
\kappa(X_0T_2+X_1T_1+X_2T_0)+bX_BT_B+cX_CT_C.
\tag{39}
$$
在 $G_{\rm low}$，
$$
\boldsymbol d=D_{\rm op}1
=(m+\nu\epsilon+(M_2/\kappa)\epsilon^2;\mathsf B;\mathsf C),
\quad
\nu=(\alpha+m\beta)\delta,\quad \tau\boldsymbol d/2=F.
\tag{40}
$$
最后等式由 $M_2=2F-am-b\mathsf B-c\mathsf C$ 字面给。
在 $G_{\rm geom}$，仍以(39)重新形成
$D_{\rm op},\boldsymbol d,F_{\rm act}$。
由(37)还能逐项明确写成
$$
\begin{aligned}
\boldsymbol d_{\rm geom}-\boldsymbol d_{\rm low}
={}&c\varepsilon_Q\epsilon+cR_{2C}\epsilon^2
-\frac{cR_\ell}{G}e_B+
\left(\kappa R_{2C}-\frac{bR_\ell}{G}\right)e_C,\\
F_{\rm geom}-F={}&\kappa cR_{2C}-\frac{bcR_\ell}{G}.
\end{aligned}
\tag{40a}
$$
实际首行差是 $\delta_{\rm query}$，所以反向原恢复费用为
$$
\begin{aligned}
\kappa\delta_{\rm query}^2-D
 &=\kappa\varepsilon_Q(2\delta_*+\varepsilon_Q),\\
\kappa q-q_*\delta_{\rm query}&=-q_*\varepsilon_Q,\qquad
w-\beta\delta_{\rm query}=-\beta\varepsilon_Q,\\
\kappa h_A-H_B&=0,\qquad
\kappa j_A-H_C=\kappa R_{2C},\qquad
\kappa^2s_A-S_A=0,\\
\ell_{\rm geom}-\ell&=-R_\ell/G .
\end{aligned}
\tag{40b}
$$
这里 $h_A,j_A,s_A$ 在(40b)指实际 $G_{\rm geom}$ 条目。
故没有把星值 $\delta_*$ 当成未取商实际首差，也没有在变 Gram 时冻结 F。

## 9. 原 P/N/mean 与低系数的准确返回

对同一 trace，原定义为
$$
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N_G(X)=\frac12\tau((\boldsymbol d-F_{\rm act})X^2)
-\tau X\,\tau(\boldsymbol dX)+F_{\rm act}(\tau X)^2
+\frac14\tau(XD_{\rm op}X).
\tag{41}
$$
$B_{N,G}$ 是未除2交叉，即
$N_G(X+Y)=N_G(X)+B_{N,G}(X,Y)+N_G(Y)$。

完整 mean 向量为
$$
\boldsymbol E=
aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2
-2D_{\rm op}\boldsymbol d-2\boldsymbol d^2+4F_{\rm act}\boldsymbol d.
\tag{42}
$$
五个坐标按 $(e_A,\epsilon,\epsilon^2,e_B,e_C)$，全部保留。

令(15)在星值模型中的实际查询系数为 $W_j=[T^j]\widehat q$。
由(35)--(38)字面有
$$
W_0=T_0,\quad
W_1=T_1-\beta_gT_0+\varepsilon_Qe_C,
$$
$$
W_2=T_2-\alpha_gT_1+(\alpha_g\beta_g-\delta_g)T_0
+(R_{2C}-\alpha_g\varepsilon_Q)e_C.
\tag{43}
$$
记 $\varepsilon_2=R_{2C}-\alpha_g\varepsilon_Q$、
$W_1^\circ=T_1-\beta_gT_0$。
忽略(37)前先在同一 $G_{\rm low}$ 写全部低曲线差：
$$
\widehat p_0=P_0,\qquad
\widehat p_1=P_1-3\beta_gP_0+
\varepsilon_Q DP(T_0)[e_C],
$$
$$
\begin{aligned}
\widehat p_2={}&P_2-(\alpha_g+2\beta_g)P_1
 +3(\alpha_g\beta_g-\delta_g+\beta_g^2)P_0\\
&+\varepsilon_2DP(T_0)[e_C]
 +\varepsilon_QD^2P(T_0)[W_1^\circ,e_C]
 +\tfrac12\varepsilon_Q^2D^2P(T_0)[e_C,e_C].
\end{aligned}
\tag{44}
$$
同样
$$
\widehat n_0=N_0,\qquad
\widehat n_1=N_1-2\beta_gN_0+
\varepsilon_QB_N(T_0,e_C),
$$
$$
\begin{aligned}
\widehat n_2={}&N_2-(\alpha_g+\beta_g)N_1
 +(2\alpha_g\beta_g-2\delta_g+\beta_g^2)N_0\\
&+\varepsilon_2B_N(T_0,e_C)
 +\varepsilon_QB_N(W_1^\circ,e_C)
 +\varepsilon_Q^2N(e_C).
\end{aligned}
\tag{45}
$$
实际 $\widehat n_j$ 用 $G_{\rm geom}$ 时，再加
$[T^j]N_{G_{\rm geom}-G_{\rm low}}(\widehat q)$。
这是含实际 $D,\boldsymbol d,F$ 全变化的原线性 Gram 费用，
并非只比较一个固定 N 矩阵。

已刊低恢复使 $P_0,P_1,P_2,N_0,N_1,N_2,E_0,E_1$
各有原普通零式。
(44)(45)明确说明在本篇反向模型中实际曲线低系数如何返回这些父行；
没有把真实 $T_1$ 置零，也没有把 $Q_{\rm pair}$ 的二阶厚度删去。

## 10. 固定的完整二十七条余源

在每个实际 A 分量，定义以下固定列表。
第一组始终用同一 $G_{\rm low}$、(39)--(42)评价，
后两组高系数用同一真实 $\widehat q,G_{\rm geom}$ 评价。

1. 七个低余源
   $P_B,P_C,N_B,N_C,\kappa E_2,E_B,E_C$。
2. 三个真实相容行
   $Q_{\rm pair},R_{2C},R_\ell$。
3. 十一个实际高 P 系数
   $\widehat p_3,\widehat p_4,\ldots,\widehat p_{13}$。
4. 六个实际高 N 系数
   $\widehat n_3,\widehat n_4,\ldots,\widehat n_8$。

总数 $7+3+11+6=27$。
所有定义只用(2)--(42)有限多项式、有理运算与已付分母，
没有 theta 开图，也没有未知 Norm 或某个新主元逆。

原三条尚余 mean 正在第一组；
原 $E_0,E_1$ 经低恢复及(37)(42)返回。
初始原 K、支撑、幅度、germ、essential/rank 定义和其恢复像
仍作为同一物理范围保留，并非声称这27条足以刻画一个任意自由 Gram。

原 4228 的十个位置子式、4222 的必要纯权式和4225其它已成普通后果
仍可由其原乘子回返。本篇不把它们另数成新增假设，
也不使用任何冻结扫描或未返回证书。

## 11. 两个真实节点返回未列的最高四项

齐次约定固定为
$$
\widehat q^{\rm hom}(X,Y)=Y^5\widehat q(X/Y),\quad
\widehat P^{\rm hom}(X,Y)=Y^{15}P(\widehat q(X/Y)),\quad
\widehat N^{\rm hom}(X,Y)=Y^{10}N_{G_{\rm geom}}(\widehat q(X/Y)).
$$
定义
$$
k_B=Gd(x_*),\qquad k_C=Gd(y_*)/t.
$$
由实际列和(37)，
$$
\widehat q^{\rm hom}(1,x_*)=k_BT_B+\eta_B,\qquad
\widehat q^{\rm hom}(1,y_*)=k_CT_C+\eta_C,
$$
$$
\eta_B=-d(x_*)R_\ell e_C,
$$
$$
\eta_C=k_C(\varepsilon_Q\epsilon+R_{2C}\epsilon^2)
-\frac{d(y_*)}{t}R_\ell e_B.
\tag{46}
$$
这些是实际同 K 的完整节点费。
特别 C 行的一阶 $\varepsilon_Q\epsilon$ 和二阶
$R_{2C}\epsilon^2$ 都保留。

以规范 $G_{\rm low}$ 记第一组原节点源，令
$$
U_i^P=k_i^3P_i+
DP(k_iT_i)[\eta_i]+\tfrac12D^2P(k_iT_i)[\eta_i,\eta_i]+P(\eta_i),
$$
$$
U_i^N=k_i^2N_i+k_i^2N_{\Delta G}(T_i)
+B_{N,G_{\rm geom}}(k_iT_i,\eta_i)+N_{G_{\rm geom}}(\eta_i),
\quad \Delta G=G_{\rm geom}-G_{\rm low}.
\tag{47}
$$
于是 $U_i^P,U_i^N$ 分别准确等于相应齐次查询在 $(1,x_i^*)$ 的值。
若 trace 参数仍未恢复，另按§12保其实际有限差。

记 $x=x_*,y=y_*$。因为 $x-y=-d_*$ 已付，准确有
$$
\widehat p_{14}=
\frac{U_B^P-U_C^P-\sum_{j=0}^{13}\widehat p_j
 (x^{15-j}-y^{15-j})}{x-y},
$$
$$
\widehat p_{15}=U_B^P-x\widehat p_{14}
-\sum_{j=0}^{13}\widehat p_jx^{15-j}.
\tag{48}
$$
对 N，同样写
$$
\widehat n_9=
\frac{U_B^N-U_C^N-\sum_{j=0}^{8}\widehat n_j
 (x^{10-j}-y^{10-j})}{x-y},
$$
$$
\widehat n_{10}=U_B^N-x\widehat n_9
-\sum_{j=0}^{8}\widehat n_jx^{10-j}.
\tag{49}
$$
最高项被保为齐次次数15或10；不要求其实际系数非零。
没有反 $x$ 或 $y$，所以 simple 无穷远同样包括。

由(34)(37)(44)(45)(47)--(49)，第10节全27原行反向返回
全部 P16/N11/五 mean。
正向则每一条都由原低恢复、(27)--(29)、实际 K 定义
或本来就在原系统中的高系数给出。
因此是具有明确父乘子的普通双向恢复，不是逐点等价。

## 12. 原恢复 map、有限逆及尺度下降

完整 map 固定按以下顺序，避免未绑定的“旧源误差”：

第一步回原 $p$ 及 $u=1$ 的准确坐标。
随后沿(3)(4)替换 $c,b,a,V,F,\mathsf B,\mathsf C,\ell,D$，
其父证书分别是原 $P_0$、六低源、完整 $N_2,P_2$；
每一步的单位证书和 trace 参数同时代入。

第二步使用当前实际
$$
r_D=\kappa\delta^2-D,\quad r_q=\kappa q-q_*\delta,\quad
r_w=w-\beta\delta,\quad r_B=\kappa h_A-H_B,\quad
r_C=\kappa j_A-H_C,\quad r_S=\kappa^2s_A-S_A.
\tag{50}
$$
保 $q=Gq_0$、$s_A=G(s_0+2q_0\alpha_g)$、
$w=u+\beta_g$、$h_A=v_2+\alpha_gu+\delta_g$ 的实际定义差。
先形成4212(20)--(22)的全部 germ 费用，再接(24)--(29)的
$\delta,x,y$ 恢复，最后(35)的星值 germ 有理差。
这里实际 $u=e(x)/d(x)$ 是查询一阶比，不是已经归一为1的原基边。

例如旧 germ 相对于同一当前 $\delta$ 的准确差为
$$
r_\kappa=r_D/\delta^2,\qquad
r_G=\frac{r_q-q_0G r_\kappa}{q_0\kappa^\circ},
$$
$$
r_\alpha=
\frac{r_S-(\kappa^2G-(\kappa^\circ)^2G^\circ)
(s_0+2q_0\alpha_g^\circ)}{2q_0\kappa^2G},
$$
$$
\kappa^2G-(\kappa^\circ)^2G^\circ
=r_\kappa(\kappa+\kappa^\circ)G+(\kappa^\circ)^2r_G,
$$
$$
\beta_g-\beta_g^\circ=r_w,\qquad
\delta_g-\delta_g^\circ=
\frac{r_B}{\kappa}-\frac{H_Br_\kappa}{\kappa\kappa^\circ}
-u r_\alpha .
\tag{51}
$$
再对这些当前操作数用(28)(29)，不是将依赖被换变量的父乘子冻结。

每个多项式使用字面有限差
$$
H(z)-H(z^*)=\sum_i(z_i-z_i^*)\mathfrak D_iH,
$$
其中 $\mathfrak D_iH$ 是按固定坐标次序的单项式差幂和。
乘法、逆元节点明确用
$$
AB-A^*B^*=(A-A^*)B+A^*(B-B^*),\qquad
d^{-1}-(d^*)^{-1}=-d^{-1}(d-d^*)(d^*)^{-1}.
\tag{52}
$$
这里两个实际分母及其父证书都保留。
旧 $1-e_dd=\epsilon_d$ 运输为
$$
1-e_dd^*=\epsilon_d+e_d(d-d^*).
$$
若某个中间局部化用了分母有限幂 $N$，正乘回返使用
$$
1-(e_dd)^N=\epsilon_d\sum_{j=0}^{N-1}(e_dd)^j.
\tag{53}
$$
该 $N$ 是所写实际有限表达式的分母次数，不是一个自适应试幂目标。

对于独立原 $\Delta Q=Q_{\rm raw}-Q^*$、
$\Delta G=G_{\rm raw}-G^*$，完整 N 差为
$$
N_{G_{\rm raw}}(Q_{\rm raw})-N_{G^*}(Q^*)
=N_{\Delta G}(Q^*)+
B_{N,G_{\rm raw}}(Q^*,\Delta Q)+N_{G_{\rm raw}}(\Delta Q).
\tag{54}
$$
P 差保完整一次、二次和三次项。
固定 trace 时的 mean 差完整为
$$
\begin{aligned}
\Delta E={}&
\sum_{i,j}(H_\tau)_{ij}
(T_i^*\Delta T_j+\Delta T_iT_j^*+\Delta T_i\Delta T_j)\\
&-2D_{\rm op}^*\Delta d-2\Delta D_{\rm op}d^*
 -2\Delta D_{\rm op}\Delta d\\
&-4d^*\Delta d-2(\Delta d)^2\\
&+4F^*\Delta d+4\Delta Fd^*+4\Delta F\Delta d ,
\end{aligned}
\tag{55}
$$
$\Delta D_{\rm op}=\Delta GH_\tau$、
$\Delta d=\Delta D_{\rm op}1$、
$\Delta F=\tau(\Delta d)/2$。
trace 变化再按(52)；所以所有平方和混合费用均有原实际操作数。

最后撤归一：
$$
t=v_{\rm raw}/u_{\rm raw},\qquad
G_{\rm pr}=G_{\rm pr,raw}/u_{\rm raw},\quad
F=F_{\rm raw}/u_{\rm raw},
$$
$$
m=m_{\rm raw}/u_{\rm raw}-\kappa p,\qquad
\delta=\frac{u_{\rm raw}r_{\rm raw}-v_{\rm raw}w_{\rm raw}}
              {u_{\rm raw}^2}.
\tag{56}
$$
P/N 的旧尺度分别按原整体三次、mean按二次运输；
$\lambda=1$ 的合法 epsilon/germ 运输仍照4212同一实际坐标。
straight 物理查询归一的 Psc/Nsc 分别保原
$(\sigma\gamma)^3$ 与 $\sigma^3\gamma^2$ 倍及实际
$\mathrm{Sym}^{15}/\mathrm{Sym}^{10}$ 系数运输。
所有尺度本来就在原图付款，有限逆按(53)下降，
不选平方根、不替换物理曲线、不搬用别的 trace 型单位。

原幅度关系 $G=\sigma\gamma^2$ 可保为同一定义行。
本篇不声称四个纯参数决定一个唯一物理尺度，
也不把任意依赖尺度的支持局部化计作纯参数有限界。

## 13. 准确去重与剩余问题

本篇全文点读4212的实际 germ、其§9固定 R6 系数单位与§10
两 theta 位置开图；全文点读4225的两列恢复和真实节点压缩；
再读4228的完整 $D_d,W_A$ 支持及有序二次覆盖，
并使用4247已刊五Gram/Phi全文来源。

因此以下内容不当成新增结论：

- 4212的五个 germ 旧恢复与每 A 相对位置界；
- 4212固定 R6 的系数 ordinary 单位；
- 4225的 N6/N7 两次高源恢复及25条模型；
- 4228已给的初始有序二次覆盖和十个必要位置子式；
- 4247五Gram/Phi付款本身。

本篇新增的是用同一物理尺度把两个行列式合并成(27)，
在整个 p0 有费恢复 $\delta$ 与实际有序两点，
再给无 theta 单头的四参数全27原行及全部反向父式。

没有由两条方程、某个非零必要多项式或有理恢复声称空性。
原27条、两simple真实位置、完整高P/N、所有权与物理尺度仍待进一步相容。
本纯证明不改变任何已登记来源、目标、资源、成功或冻结边界，
亦未增加任何数学调用。
