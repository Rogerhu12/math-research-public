# R150：共同 RNC 头层的真实三块权三次、第二平移头付款及高两查询的普通恢复

AI-assisted research note — 2026-12-01 UTC.

性质：纯数学静态推导；没有执行、导入、AST、pilot 或重播数学程序。

## 1. 原图、完整来源与结论范围

仍在严格总和二、唯一二加二四邻、指定 i 的 Ui=2m 补面工作。
本篇原理想是
$$
\mathfrak J=I+(p)+(\ell_{ab}:0\le a<b\le4).
\tag{1}
$$
I 保全部实际 P/H、四 mean、K/Gamma/query/self 及幅度定义。
二十八余式呈示中的 FbarZ 仍保留。
本篇没有删除已有原源，也不把自由必要模型冒充原物理商。

调用的完整父链：

- 4244：真实 rest pencil、全部六矩与原尺度，
  a02e6861c63883f962f72029da60f17d1b73de73，特别 §3、§11。
- 4246：全部方向递推、实际 i 的首一二次与完整定义误差，
  970a697d9ae38526a8b846e7793d620ea2894b2f。
- 4248：rho-nu 单位及同一实际四次、三个完整 rest 根，
  0b194b04e817516b93cac9265ffe626e4698aa9f。
- 4268/4270：全 J 上 j 单位、a1 普通为零、Da 单位，
  9fae74671de22a3741acd6f8394f89d8a4f8522d、
  a56fa8f4bc463491185bfe721d441c932c3670dd。
- 4274：同点四实际 K 与全部余 P/H/mean，
  74ffa8f0790dc3e94021f552ab2a7d62a4de7994。
- 4279：方向二次两根分离、C4 的实际旧单位、
  i 的一次恢复及两个完整纯位置来源，
  399731b5d7db3d8fcbaeb73ae96d57689e991d59。

以下全部新身份都按该命名面理解，不迁到一般四权、
一般四邻或三加一加一图。

本篇证明：

1. 同一实际二次方向的另一根与三 rest 点的三个 CRT 块，
   分别等价于三个明确的权/query 一次关系。
2. 实际标量 c=a2/j2 满足完整三次
   $$2(r+1)c^3+(r^3+3r+6)c^2+6c+2-r\in\mathfrak J.$$
3. 该式的常数项仅用本图旧权单位，普通支付 c、a2 及
   原 translation polar Li 的单位。
4. 原高两查询同时恢复一个完整的 shifted delta4，
   不丢同块 rest=b 的补偿项。
5. 所有 CRT 和单位身份保全部 nil。
   三次不是额外自由度计数，也不宣原图已空。

新的六源 AH/S48 包仍保持原字节；本篇不改其输入，
不预报其唯一实际运行结果。

## 2. 实际权与本篇使用的旧头

置
$$
r=2u-1,\qquad E_v=v^2-(u-1)^2-2,
$$
$$
U_i=2,\quad U_b=-2/r,\quad
U_c=2(u-v)/r,\quad U_d=2(u+v)/r.
\tag{2}
$$
原四权为
$$
a_i=\frac14+\frac3{8u},\quad a_b=\frac14-\frac3{8u},
\quad a_c=\frac14+\frac3{8v},\quad a_d=\frac14-\frac3{8v}.
$$
在本图，u,v,r 和四权都是旧单位；特别
$$
r-2=8u a_b,\qquad r+1=2u
\tag{3}
$$
都有已有普通逆。
原权若尚独立，(3) 第一式另保
$r-2-8u a_b$ 的原权恢复差；
第二式是 r 的定义。后文一律沿第 10 节把该差正乘返回。

本篇没有把 Ui-2m 从其它图迁来。
直接在 (2) 中，有完整字面身份
$$
U_cU_d=\frac{4(r-2-E_v)}{r^2},
$$
$$
(2-U_c)(2-U_d)=-\frac{8+4E_v}{r^2},
\qquad 2-U_b=\frac{2(r+1)}r,
$$
$$
U_c-U_d=-\frac{4v}r,\qquad
(U_b-U_c)(U_b-U_d)=\frac8r-\frac{4E_v}{r^2}.
\tag{4}
$$
因此所有 rest Uj、2-Uj 与 rest 两两 U 差都在本图普通可逆。

例如 Uc 的候选逆 Ud r²/[4(r-2)] 的逆误差为 Ev/(r-2)；
2-Uc 的候选逆 -r²(2-Ud)/8 的乘积为 1+Ev/2。
这些都是旧原 Ev 的倍数，不反未知多项式头。

令
$$
c=\frac{a_2}{j_2},\quad
\delta_4=a_4-cj_4,\quad \delta_5=a_5-cj_5,
$$
$$
D_a=\delta_5-\rho\delta_4.
\tag{5}
$$
这里下标 2、4、5 指同一个实际查询多项式的系数。
j2、Da、rho-nu、f4 是父链已经付款的真实头。
c 在本节尚未假定可逆。

## 3. 同一当前帧与全部前四查询费用

采用父链 marked 点为新无穷的实际帧，
$$
v(T)=(1,T,\ldots,T^5)^t,\qquad
k(T)=K(e_5,v(T)).
$$
系数基是升幂基；Jrev 反转六个系数。
定义
$$
\mathcal V(z)=J_{\rm rev}v(z),\qquad
P_x(z)=K(v(x),\mathcal V(z)).
$$
实际归一查询带全部定义误差写成
$$
\widehat q_j(z)=\Gamma_jP_{x_j}(z)+\epsilon^q_j(z),
$$
$$
\epsilon^0_j=\Gamma_jk(x_j)-U_j,\quad j=b,c,d,
\qquad
\kappa_i=\Gamma_i k(\xi)-2.
\tag{6}
$$
这些误差都在原 I 中：
K/Gamma/query 的定义、Ui=2 的原恢复与原共同幅度费用都包括在内。

同一实际低 P 恢复给
$$
\widehat q
=a(z)1+b(z)U+I(z)e_i+\mathcal B(z)e_b+\epsilon^{\rm dec}(z),
$$
$$
I(z)=j_2z^2+j_3z^3+j_4z^4+j_5z^5,\qquad
\mathcal B(z)=f_4z^4+f_5z^5,
\quad f_5=\rho f_4+\epsilon_f.
\tag{7}
$$
a0=0、b0=1，且 a1 在全 J 中已普通为零。
epsilondec 是完整 4244 §11.1 两行左逆及低 P 的返回，
并非新增自由误差。
其第二系数明确记为
$$
D_i^{(2)}=[z^2]\widehat q_i-a_2-2b_2-j_2,
$$
$$
D_j^{(2)}=[z^2]\widehat q_j-a_2-U_jb_2,\quad j=b,c,d.
\tag{8}
$$
这两类定义差都保原 P2 的平方/极化费、Ev 及 Ui=2 费。
已用于恢复的 P2 不再计算一次独立方程。

原 raw 向量与这里的 query 只通过既刊完整公式
$$
s_{\rm act}^{-1}Q_{\rm raw}S J_{\rm rev}
=\operatorname{diag}(\Gamma)V^tKJ_{\rm rev}+\mathcal E_q
\tag{9}
$$
相接。S=Sym5(M)，K/Gamma 都已经处于同一当前帧。
不能在右边再乘一次 S。
全部公共尺度、逆矩阵及 (9) 的定义差沿 4270 §6、
4274 §11 正乘返回。

## 4. 全二次方向的实际两列分解

父链给
$$
b^\circ=K^{-1}(e_1+\nu e_0),
$$
$$
\Delta=b^\circ_0b^\circ_2-(b^\circ_1)^2,\quad
Q(T)=T^2-ST+P,
$$
$$
e_r=b^\circ_{r+2}-Sb^\circ_{r+1}+Pb^\circ_r,\quad0\le r\le3.
\tag{10}
$$
Delta、全部 er、实际 i 的 eQ=Q(xi) 及其 ordinary 来源
均为 4246/4279 的同一点数据。
不换成一条未知方向或自由 secant。

置
$$
\xi'=S-\xi,\qquad d_\xi=\xi'-\xi.
$$
由 4279，dxi 已有真正普通单位见证；
并且 Q(xi')=Q(xi) 字面。
两个量
$$
u_\xi=b^\circ_1-\xi b^\circ_0,\qquad
u_{\xi'}=b^\circ_1-\xi'b^\circ_0
$$
都已由完整 Delta 费用付款。
定义
$$
\lambda_+=-\frac{u_{\xi'}}{d_\xi},\qquad
\lambda_-=\frac{u_\xi}{d_\xi},
$$
$$
V_r=\lambda_+\xi^r+\lambda_-(\xi')^r,\qquad
R_r=b^\circ_r-V_r.
\tag{11}
$$
lambda+、lambda- 是实际旧单位。
R0=R1=0 字面；完整未取商递推为
$$
R_{r+2}=SR_{r+1}-PR_r+e_r-e_QV_r,\qquad0\le r\le3.
\tag{12}
$$
所以六个 Rr 的普通原系数都由四步有限递推给出。
没有只在两个几何点上识别这个方向。

设
$$
\Lambda=-\Gamma_i/\lambda_+,\qquad
\Gamma'=\Lambda\lambda_-,\qquad
\epsilon_5=K(e_5,R).
\tag{13}
$$
这里 e5 是标准坐标向量，epsilon5 是完整标量残差。
则有完整向量身份
$$
\boxed{\Gamma'v(\xi')-\Gamma_i v(\xi)-\Lambda b^\circ=-\Lambda R.}
\tag{14}
$$
特别 Gamma' 是由原 Gamma_i 和两个已付 lambda 给出的旧单位；
不反任何新曲线范数。

由于 Kb°=e1+nu e0，
$$
\Gamma' k(\xi')-2=\kappa_i-\Lambda\epsilon_5,
\quad \epsilon_5=K(e_5,R).
\tag{15}
$$
所以若需要 k(xi') 的逆，可以直接取 Gamma'/2 并保 (15) 误差。
下节的真实 rest 付款甚至只用原 k(xj)，不靠这一步新头选择。

将 (14) 配上完整 V(z)，得到
$$
\Gamma'P_{\xi'}(z)-\widehat q_i(z)
-\Lambda z^4(1+\nu z)
=-\Lambda K(R,\mathcal V(z))-\epsilon^q_i(z).
\tag{16}
$$
这保全部五次项；前四个系数为零的来源由右边明确给出。


## 5. 三个真实 rest 块的全 ordinary 两查询身份

对 j=b,c,d，置
$$
d_j=x_j-\xi',\qquad k_j=k(x_j),\qquad P_j(z)=P_{x_j}(z).
$$
k_j 的单位来自实际 Gamma_j k_j=Uj+epsilon0j 与 (4)；
其逆由 Gamma_j/Uj 和原 epsilon0j 返回，不倒未知 norm。

所有除以 dj 的符号在以下都指有限差商多项式：
$$
K_j=\frac{k(x_j)-k(\xi')}{x_j-\xi'},\qquad
V_j=\frac{v(x_j)-v(\xi')}{x_j-\xi'}.
\tag{17}
$$
例如 Vj 的第 r 坐标是
sum_{a=0}^{r-1} xj^{r-1-a}(xi')^a；
dj=0 的全部厚层仍保留。

记
$$
A_j=\kappa_i-\Lambda\epsilon_5-\frac{2\epsilon^0_j}{U_j}.
$$
由 (15)，有字面式
$$
\left(\Gamma'-\frac{2\Gamma_j}{U_j}\right)k_j
=A_j+d_j\Gamma'K_j.
\tag{18}
$$
于是定义完整原误差多项式
$$
\mathcal E_j(z)=
-\Lambda K(R,\mathcal V(z))-\epsilon^q_i(z)
-k_j^{-1}A_jP_j(z)+\frac2{U_j}\epsilon^q_j(z),
$$
$$
\mathcal T_j(z)=
\Gamma'\left[K(V_j,\mathcal V(z))-k_j^{-1}K_jP_j(z)\right].
\tag{19}
$$
每个 Ej 系数都已有原 J 乘子；Tj 只是有限普通乘子。
直接把 (18) 代入 (16)，得到
$$
\boxed{
\frac2{U_j}\widehat q_j-\widehat q_i-\Lambda z^4(1+\nu z)
=\mathcal E_j+d_j\mathcal T_j.}
\tag{20}
$$
没有倒 dj；没有把另一根擅自选为某个 rest 点。
(20) 同时保前四项及高两项，其普通源是实际 K/query 与
(12) 的全部递推，而不是从几何点集插值得来的额外方程。

令
$$
h_j=(2-U_j)c-U_j.
\tag{21}
$$
由 (8)(20) 的 z² 系数，
$$
\boxed{
h_j=\varepsilon_j+d_j t_j,}
$$
$$
\varepsilon_j=
\frac{U_j}{j_2}
\left([z^2]\mathcal E_j-\frac2{U_j}D_j^{(2)}+D_i^{(2)}\right),
\qquad
t_j=\frac{U_j}{j_2}[z^2]\mathcal T_j.
\tag{22}
$$
epsilonj 是完整普通原源。
若 c 独立呈示，另保 epsilonc=a2-cj2，则 epsilonj 右侧再减
(2-Uj)epsilonc/j2。
这是一条明确的定义差，不能遗漏。

式 (22) 的准确理想范围是
$$
h_j\in\mathfrak J+(x_j-\xi').
\tag{23}
$$
它不是不分三个块便同时令所有 hj 为零。

## 6. 不选根的三块 CRT 与完整权三次

令
$$
g_{\rm rest}(T)=\prod_{j=b,c,d}(T-x_j),\qquad
G_*=g_{\rm rest}(\xi').
$$
4279 从全部六矩、同一 g/Q 短除及实际根差已经给 G* 的
普通 J 来源；这里不重做或预设另一个根方程。

因为 d_b d_c d_d=-G*，对 (22) 作有限乘法得到字面式
$$
\begin{aligned}
h_bh_ch_d={}&
\varepsilon_bh_ch_d+d_bt_b\varepsilon_ch_d
+d_bt_bd_ct_c\varepsilon_d\\
&-G_*t_bt_ct_d.
\end{aligned}
\tag{24}
$$
因此整个乘积属于 J，保所有 nil；这不是只给其 radical。

以下三次是实际 scalar c 的新原后果：
$$
F_c=[(r+1)c+1]\,[2c^2+(r^2-r+4)c+2-r].
\tag{25}
$$
直接由 (2)(21) 展开，完整未商式为
$$
\boxed{
F_c=-\frac{r^3}{8}h_bh_ch_d
-E_v[(r+1)c+1](c+1)^2.}
\tag{26}
$$
其展开恰为
$$
\boxed{
F_c=2(r+1)c^3+(r^3+3r+6)c^2+6c+2-r.}
\tag{27}
$$
(24)(26) 给 Fc 的全部原来源，
没有从一个模素数点或一个二次扩张的单根推断它。

若只看同块 rest=b 与另两块，令
$$
F_b=(r+1)c+1,\qquad
F_o=2c^2+(r^2-r+4)c+2-r.
$$
定义
$$
Q_o(c)=\frac2{r+1}c+
\frac{r^2-r+4}{r+1}-\frac2{(r+1)^2}.
$$
有完整有理常数环身份
$$
F_o=Q_oF_b-\frac{2r^3}{(r+1)^2},
$$
$$
1=\frac{(r+1)^2}{2r^3}(Q_oF_b-F_o).
\tag{28}
$$
这些分母只有原 u、r。
因此两因子普通 comaximal，所有零头和厚度保留。

更细地，以下c_j只记查询标量，不是4279六矩中的同名矩系数。三个实际值为
$$
c_j=\frac{U_j}{2-U_j},\quad j=b,c,d,
$$
$$
c_j-c_k=
\frac{2(U_j-U_k)}{(2-U_j)(2-U_k)}.
\tag{29}
$$
(4) 已给这里每个差的实际普通逆，
故三个一次因子之间也普通 comaximal。

## 7. 两种 CRT 标记真正对应，而非自由选支

设
$$
\pi_j(T)=
\frac{\prod_{k\ne j}(T-x_k)}
{\prod_{k\ne j}(x_j-x_k)},\qquad
\pi_j=\pi_j(\xi').
\tag{30}
$$
sum pij=1 是次数至多2的字面插值身份；
并且
$$
d_j\pi_j=-\frac{G_*}{g_{\rm rest}'(x_j)}.
$$
故由 (22) 得明确 ordinary 返回
$$
\boxed{
\pi_j(c-c_j)=
\frac{\pi_j\varepsilon_j-G_*t_j/g_{\rm rest}'(x_j)}
{2-U_j}.}
\tag{31}
$$
所有 pi²-pi、pi pj 都是 G* 的有限首一短除倍数；
这在非约化底环中同样成立。

特别
$$
c-\sum_{j=b,c,d}c_j\pi_j
=\sum_{j=b,c,d}\pi_j(c-c_j)\in\mathfrak J.
\tag{32}
$$
因而对权变量 c 作三个 Lagrange 幂等元，
与 (30) 的位置幂等元同点相等模 J。
可逐项证明：先用 (32) 的一次差商替换 c，
再以 pi²-pi、pi pj、sum pi-1 展开任何次数至多2多项式。
全部差都为 (31) 和 G* 的有限普通组合。

两个分块理想也完整相等：
$$
\boxed{
\mathfrak J+(h_j)=\mathfrak J+(x_j-\xi').}
\tag{33}
$$
一个方向是 (22)。
反向，对 k≠j 用 (31) 写
$$
\pi_k=
\frac{\pi_k h_j}
{(2-U_j)(c_k-c_j)}
-\frac{\pi_k(c-c_k)}{c_k-c_j}.
$$
又 xj-xi'=sum_k(xj-xk)pik 字面，便得反向 ordinary 乘子。
没有从 bijection of points 推断理想相等。

在同块/另两块分解中，可以特别取
$$
e_b=-\frac{(r+1)^2}{2r^3}F_o(c).
\tag{34}
$$
由 (28)，
$$
1-e_b=\frac{(r+1)^2}{2r^3}Q_o(c)F_b,\qquad
e_b^2-e_b=\frac{(r+1)^4}{4r^6}Q_o(c)F_c.
\tag{35}
$$
所以 eb 是全 J 商中的实际幂等元，且 eb-pib 有完整普通来源。
此处 eb 是本篇 CRT 标量，不是四向量基里的原 e_b；
后面写为 ebCRT 以区分。

## 8. c、第二平移头与真实 Li 的整面付款

由 (27)(3)，定义
$$
c^\#=
\frac{2(r+1)c^2+(r^3+3r+6)c+6}{r-2}.
$$
则
$$
\boxed{1-cc^\#=-\frac{F_c}{r-2}\in\mathfrak J.}
\tag{36}
$$
没有反三次的未知根，也没有要求三个 c 值事先为非零简单点。
常数项 r-2 的逆来自同图原 a_b、u。

由 a2=j2c，候选
$$
a_2^\#=c^\#/j_2
\tag{37}
$$
给 a2 的 ordinary inverse。
若定义差 epsilonc 独立，
则 1-a2 a2# 在 (36) 之外另减 epsilonc c#/j2。

4274 的完整低 H2 行是
$$
e_L=L_i+cj,\qquad
L_i=C_N(U,e_i),\qquad j=C_N(1,U),
$$
$$
e_L=
\frac{H_2-(2b_2+b_1^2)H_0}{j_2}.
\tag{38}
$$
j 已由 4268 在整个 J 上付款。
取 Li#=-c# j#，有字面原费
$$
1-L_iL_i^\#
=(1-cc^\#)+cc^\#(1-jj^\#)+e_Lc^\#j^\#.
\tag{39}
$$
所以 Li 也在全 J 上普通成为单位。
这不付款任何其它未给来源的 polar 或单 mean 头。


## 9. 同一两高查询的完整恢复及 shifted delta4

令
$$
\mathcal L_\nu(F)=[z^5]F-\nu[z^4]F.
$$
它消去 (20) 中的完整方向项 $\Lambda z^4(1+\nu z)$，
而不是分别删去两个系数。

记
$$
T_j^{\rm hi}
=\mathcal L_\nu\left(\frac2{U_j}\widehat q_j-\widehat q_i\right).
$$
(20) 给全普通式
$$
T_j^{\rm hi}
=\mathcal L_\nu(\mathcal E_j)
+d_j\mathcal L_\nu(\mathcal T_j).
\tag{40}
$$
这一步不反 nu，也不反任一高查询头。

用 (7) 定义完整高差
$$
\epsilon_j^{\rm hi}
=\mathcal L_\nu\left(\frac2{U_j}\epsilon_j^{\rm dec}
-\epsilon_i^{\rm dec}\right).
$$
则逐项有
$$
\begin{aligned}
T_j^{\rm hi}={}&
\left(\frac2{U_j}-1\right)(a_5-\nu a_4)
-(j_5-\nu j_4)\\
&+\frac2{U_j}\mathbf1_{j=b}
\bigl[f_4(\rho-\nu)+\epsilon_f\bigr]
+\epsilon_j^{\rm hi}.
\end{aligned}
\tag{41}
$$
这里 same-block b 的全部 Bq 项保留；
对 c,d 也没有加入不存在的 Bq 项。

定义
$$
F_j=D_a+(\rho-\nu)
\left[\delta_4+\frac{2c}{U_j}f_4\mathbf1_{j=b}\right].
\tag{42}
$$
直接利用 hj=(2-Uj)c-Uj、(5)，得到字面身份
$$
\boxed{
F_j=cT_j^{\rm hi}
-\frac{h_j}{U_j}(a_5-\nu a_4)
-\frac{2c}{U_j}\mathbf1_{j=b}\epsilon_f
-c\epsilon_j^{\rm hi}.}
\tag{43}
$$
所以有明确 ordinary 分解
$$
F_j=E_j^{\rm hi}+d_j A_j^{\rm hi},
$$
$$
\begin{aligned}
E_j^{\rm hi}={}&
c\mathcal L_\nu(\mathcal E_j)
-\frac{\varepsilon_j}{U_j}(a_5-\nu a_4)
-\frac{2c}{U_j}\mathbf1_{j=b}\epsilon_f
-c\epsilon_j^{\rm hi},\\
A_j^{\rm hi}={}&
c\mathcal L_\nu(\mathcal T_j)
-\frac{t_j}{U_j}(a_5-\nu a_4).
\end{aligned}
\tag{44}
$$
若 Da、delta4 尚独立，则 (43)(44) 另加
$$
\epsilon_{D_a}+(\rho-\nu)\epsilon_{\delta_4},
$$
其中
epsilonDa=Da-[a5-rho a4-c(j5-rho j4)]，
epsilondelta4=delta4-(a4-cj4)。
这是完整的定义误差，不可把它们先置零再声称未取商恒等式。

按 (30) 将三个 (44) 合成，得到全 J 上一个实际行
$$
\boxed{
D_a+(\rho-\nu)
\left[\delta_4+\frac{2c}{U_b}f_4\pi_b\right]
=
\sum_j\pi_j E_j^{\rm hi}
-G_*\sum_j\frac{A_j^{\rm hi}}{g_{\rm rest}'(x_j)}.}
\tag{45}
$$
右边是完整原源。
所有三位置 CRT、nil、Gamma/查询定义费和旧逆误差都在内。

可用 ebCRT 替换 pib，因为 (32)–(35) 已给两者的普通差。
定义
$$
\Delta_4^\flat
=\delta_4+\frac{2c}{U_b}f_4e_b^{\rm CRT},
\qquad
E_4^\flat=D_a+(\rho-\nu)\Delta_4^\flat.
\tag{46}
$$
E4flat 在 (45) 外只增加
(ρ-nu)(2c/Ub)f4(ebCRT-pib)，仍为同点原来源。

由于 Da 和 rho-nu 都已是本图真实旧单位，
$$
(\Delta_4^\flat)^\#=-\frac{\rho-\nu}{D_a},
$$
$$
\boxed{
1-\Delta_4^\flat(\Delta_4^\flat)^\#
=\frac{E_4^\flat}{D_a}.}
\tag{47}
$$
故 shifted delta4 在整个 J 上普通成为单位。

在两个大 CRT 块上的准确内容为：

- rest'=b 块：delta4+2c f4/Ub 由 (45) 恢复；
- rest' 属于 c,d 块：delta4 由 (45) 恢复，故此块 delta4 自身成为单位。

不能把第二块的 delta4 单头付款迁到第一块。
本篇只支付整个 (46) 的真实 shifted 头。

## 10. ordinary 逆误差的有限下降

前文的逆可先在已付头的有限局部化中使用。
这并不把它们当作原自由环上的新单位。
以下统一说明有限普通下降，避免省略原分母误差。

设已付款的头 h 有固定原见证 hh#=1-epsilonh，
epsilonh 属于 J。
若有限身份经正清给
$$
h^N F=\sum_\lambda A_\lambda E_\lambda,\qquad E_\lambda\in\mathfrak J,
$$
则字面
$$
F=(h^\#)^N\sum_\lambda A_\lambda E_\lambda
+F\epsilon_h\sum_{r=0}^{N-1}(hh^\#)^r.
\tag{48}
$$
所以每个有限分母都普通返回，未假定 epsilonh 约化或为零。
多头乘积沿同一有限乘法逐头使用 (48)。

本篇所有分母的准确来源为：

- u,v,r,r+1,r-2：本图四权及 (3)(4)，并保 Ev；
- j2、Da、rho-nu、f4：4244、4248、4270 的完整原见证；
- Delta、dxi、u_xi、u_xi'：4246/4279 全方向递推；
- Gamma_i、Gamma_j、k(xj)：实际幅度/邻值与 (6)，不是 norm；
- 三 rest 根差与 g_rest'(xj)：同一完整有序根和原差值；
- 新 c 与 a2：仅在第 8 节之后使用 (36)(37)；
- 原 Li：仅在第 8 节之后使用 (38)(39)；
- (47) 的 shifted delta4：只通过本篇 (45) 返回。

式 (17) 的差商没有 dj 分母。
(12)、(18)、(20)、(22)、(24)、(26)、(31)、(43)、(45)
都是有限可逐式构造的 ordinary 组合，
不要求某个三次判别式、未知 norm 或单参数首项为非零。

## 11. 全 P/H/四 mean、自项和两 primitive 的费用

本篇在原 J 上增加的是已证明的 ordinary 后果。
因此全部原 P/H、四 mean、四 K、FbarZ、自项和尺度定义仍保，
不是用三次 Fc 代替整个原系统。

若在某一完整 CRT 块把 c 替换成 cj，
其余实际源统一使用有限多项式差商：
对于任意有限多项式 F，
$$
F(x_1,\ldots,x_n)-F(y_1,\ldots,y_n)
=\sum_{\ell=1}^n(x_\ell-y_\ell)\Delta_\ell F,
\tag{49}
$$
其中 DeltaellF 由依次替换变量和单项式幂差定义。
它包含全部二次、三次及交项，不是仅一阶线性化。
(31)(33) 保证这里的差正是同一点实际原源。

特别若 qphys=q+epsilonq、Gphys=G+epsilonG，则
$$
P(q+\epsilon_q)-P(q)
=3\mathcal T(q,q,\epsilon_q)
+3\mathcal T(q,\epsilon_q,\epsilon_q)+P(\epsilon_q).
\tag{50}
$$
原 chi k³ 的差另保
$$
\chi_{\rm phys}(3k^2\epsilon_k+3k\epsilon_k^2+\epsilon_k^3)
+\epsilon_\chi k^3.
$$
完整原 H 用 N 对 G 一次、对 q 二次：
$$
N_{G+\epsilon_G}(q+\epsilon_q)-N_G(q)
=C_{N_G}(q,\epsilon_q)+N_G(\epsilon_q)
+N_{\epsilon_G}(q+\epsilon_q),
\tag{51}
$$
并保 chi 的二次 k 差。
CN 是未除 2 的对称极化，与 4270/4274 一致。

四 mean 的全部平方费用也保。
写 D=D0+deltaD、d=d0+deltad、F=F0+deltaF。
对 Ei=ei-2(Dd)i-2di²+4Fdi，
$$
\begin{aligned}
E_i-E_i^0={}&\delta e_i
-2(D_0\delta d)_i-2(\delta Dd_0)_i
-2(\delta D\delta d)_i\\
&-4d_{0,i}\delta d_i-2(\delta d_i)^2
+4F_0\delta d_i+4\delta Fd_{0,i}
+4\delta F\delta d_i.
\end{aligned}
\tag{52}
$$
同权下 deltaei=2sum aj G0ij deltaGij+sum aj(deltaGij)²；
原权也独立时再加 sum deltaaj (G0ij+deltaGij)²。
原自项 Gii 的定义差因此没有被删除。

本篇没有使用原 Gram 在未取 self 商时的免费零对角身份。
调用的 H2 与所有早先低 P 来源都沿父链的完整 self、
moment、Ui、raw m、Gamma 和尺度差返回。

两个原 primitive 帧使用各自真实 Sym5/K/Gamma 及 (9)。
本篇只用标记点的新无穷端、四活动点在当前帧有限、
实际旧 Gamma 与点差；没有反任何活动坐标 xj 或 xi。
两帧的前四查询都是 (16) 的同一协变配对，
故所有向量、ordinary 乘子和原单位误差随实际帧同步运输。
不从一个帧的有限点集合推断遗漏无穷层已经关闭。

最终精确结论是：

- Fc、a2、Li 和 (46) 的 shifted 头具有上述同图 ordinary 来源；
- 三个权一次块与另一根的三个实际 rest 标记块普通等价；
- 全部原二十八余式及所有余 P/H/mean 必须仍在同一点施加；
- 本篇不新增自由三次塔的长度因子，不宣位置源独立或原图已空；
- 新 AH6/S48 单次计算包不因本篇而改变或重播。
