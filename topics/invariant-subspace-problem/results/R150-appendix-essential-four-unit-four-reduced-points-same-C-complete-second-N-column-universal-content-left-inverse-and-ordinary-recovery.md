# R150：唯一 2+2 总和二面的真实 N 第二列、全厚度内容左逆与同九元 C 的普通恢复

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：完整纯证明；数学程序、导入、AST、pilot 和执行均为 0。

## 1. 准确范围与新增结果

本篇只在 essential-four、rank H4、四个约化活动单位点与孤立零点的四邻原图，
实际零点均值 m 已付，唯一 2+2 半权分拆且总和二的同一命名面工作：
$$
a+b=c+d_{\rm wt}=\frac12,\qquad
\sum_{i=A}^D U_i=4m.
\tag{1}
$$
保实际固定 K、全部物理列/幅度、原 P16、H11、mean 及定义差。
本篇不把块公式迁到一般四权，不从裸 marked∞ 十四行免费取得真实 N 的其它方向。

直接来源：

- 同图原完整 P/N 字典，blob **87572107bdd84efa7ee8f70be8fd2535d4c61a30**，§1–2。
- 总和二原七值，blob **4c00165d90364e2dd2f443de877fddaa2ed9e43b**。
- 全同块零差普通排除，canonical **0b71e65d3ebcb7a83ea3ae83cf23c9dd7f05638b**。
- 同九元真实 P16 接口，blob **2feb72ea75d35ab2b37d6a7433b95e63b76a0961**。
- marked∞ 原十四行及全部 Δm/ΔC 费用，canonical **ac8c7f4e2358234ba8a10e4244014efec557045e**。
- 六步正乘 P 伪除、真实自项/块项与六方向恢复，完整前稿
  **efb247da3c531a103dc7495ded7b409ecec52a21**，尤其 (8)–(13)、(21)、(25)、(30)–(33)、(40)–(49)。

新增结论有三项：

1. 完整 N 给出整个第二列 $C^\circ h_E$，不只给旧的一个块配对。
2. 在真实差值单位的原见证下，曲线限制对剩余三个对称系数有全底环普通左逆；
   不选多项式头、不倒未知 minor、不要求底环约化。
3. 由这两个列值、原中心/零列和曲线二次式，可显式恢复同一个辅助 C。
   新恢复式只含原位置、权、幅度、旧伪除数据和 λ，不再含辅助 C 未知系数。

这些结果不证明位置有限、参数零维或原图为空。
旧必要位置簇的纯三维结论不被重新作为待证的降维目标。

## 2. 同一实际帧、完整 N 与旧误差

在 marked∞ 帧写
$$
v(T)=(1,T,\ldots,T^5)^{\mathsf T},\qquad
u_i=\gamma_i v(x_i),\qquad w=\gamma_we_5,
$$
$$
g(T)=\prod_i(T-x_i)=T^4+g_3T^3+g_2T^2+g_1T+g_0,
$$
$$
n_f=K^{-1}\operatorname{coef}g,\qquad
n_w=K^{-1}\operatorname{coef}(Tg).
\tag{2}
$$
K 是由原固定 K 同步运输的实际矩阵。
全部 γ、四点差与原支撑图费用沿前稿支付；不反某个新 K 条目。
支撑约定保持正 Yg。

记
$$
q_i(X)=K(u_i,X),\quad R(X)=K(w,X),\quad
G^\circ_{ij}=K(u_i,u_j),\quad U_i^\circ=K(u_i,w),
$$
$$
m^\circ=\tau U^\circ,\quad
D^\circ=G^\circ\operatorname{diag}(a,b,c,d_{\rm wt}),\quad
\mathbf d=D^\circ1,\quad F=\tau\mathbf d/2.
\tag{3}
$$
以下 q 都是精确圆列；原独立 q/Gram 的差另保在 $\mathcal E$ 与 $E_P$ 中。

完整二次型及未除二的极化是
$$
N(Z)=\frac12\tau((\mathbf d-F)Z^2)
-\tau Z\,\tau(\mathbf dZ)+F(\tau Z)^2+\frac14\tau(ZD^\circ Z),
$$
$$
B_N(Z,Y)=N(Z+Y)-N(Z)-N(Y).
\tag{4}
$$
真实 C 的定义为
$$
X^{\mathsf T}C^\circ Y
=B_N(q(X),q(Y))+2m^\circ R(X)R(Y).
\tag{5}
$$

保前稿同一个辅助九元及尺度：
$$
C^\flat=\lambda\sum_{\nu=1}^9c_\nu D^\nu,\qquad
\lambda=2m\gamma_w^2,\qquad
C^\flat=C^\circ+\mathcal E,
$$
$$
\mathcal E=\Delta C-\Xi_C,\qquad \Delta m=m-m^\circ.
\tag{6}
$$
$\mathcal E$ 不是任意免费零项；它带前稿全部原 H/mean、列、Gram、幅度及定义差。
其中完整列差的二次项、$B_{N,\Delta G}$ 和 Δm 均保。
Cflat 所用九个实际基矩阵在曲线上为零，因此
$$
v(T)^{\mathsf T}C^\flat v(T)=0
\tag{7}
$$
是该辅助呈示的字面式；这不是说任意原未恢复 C 都已免费满足 H。

取原活动对偶
$$
z_i=\frac{K^{-1}\operatorname{coef}(g(T)/(T-x_i))}
{\gamma_i g'(x_i)},\qquad
h_1=z_A+z_B+z_C+z_D,\qquad
h_E=z_A+z_B-z_C-z_D.
\tag{8}
$$
它们满足
$$
q_j(z_i)=\delta_{ij},\quad R(z_i)=0,\qquad
q(h_1)=1,\quad q(h_E)=(1,1,-1,-1).
\tag{9}
$$
分母仍只是原幅度和支撑差。

## 3. 从完整 N 逐项取得第二列

置
$$
A=ab,\quad B=cd_{\rm wt},\quad
I_A=AG^\circ_{AB},\quad I_B=BG^\circ_{CD},\quad
\mathfrak u=I_A-I_B.
\tag{10}
$$
记四块符号 $\varepsilon_A=\varepsilon_B=1$、
$\varepsilon_C=\varepsilon_D=-1$，并令
$$
\ell_i=z_i^{\mathsf T}C^\circ h_1,\qquad
e_i=z_i^{\mathsf T}C^\circ h_E .
$$

原 $\tau1=1$、$\tau\mathbf d=2F$ 直接给
$$
B_N(Z,1)=\frac12\tau(\mathbf dZ)-F\tau Z,\qquad
\ell_i=a_i(\mathbf d_i/2-F).
\tag{11}
$$
由两半权和实际零对角 Gram，
$$
\tau\varepsilon=0,\qquad \tau(\mathbf d\varepsilon)=2\mathfrak u.
$$
(4) 的所有四项因此准确合成
$$
B_N(Z,\varepsilon)
=\tau\left[
\left((\mathbf d-F)\varepsilon+\frac12D^\circ\varepsilon-2\mathfrak u\right)Z
\right].
\tag{12}
$$
例如
$$
(D^\circ\varepsilon)_A=2bG^\circ_{AB}-\mathbf d_A,\qquad
(D^\circ\varepsilon)_C=\mathbf d_C-2d_{\rm wt}G^\circ_{CD}.
$$
另两项真实交换相同。
由于 R(h1)=R(hE)=0，(5) 的零点项在这些列上字面为零。
于是四个完整值是
$$
\begin{aligned}
e_A&=\ell_A+I_A-2a\mathfrak u,&
e_B&=\ell_B+I_A-2b\mathfrak u,\\
e_C&=-\ell_C-I_B-2c\mathfrak u,&
e_D&=-\ell_D-I_B-2d_{\rm wt}\mathfrak u.
\end{aligned}
\tag{13}
$$
这里未施原 P 或 mean 零商，也没有新添导数条件。

定义实际线性算子与协向量
$$
\mathsf T=\sum_i\varepsilon_i(Ku_i)z_i^{\mathsf T},
$$
$$
\mathsf V=
 I_AK(u_A+u_B)-I_BK(u_C+u_D)
 -2\mathfrak u\,K\left(\sum_i a_i u_i\right).
\tag{14}
$$
两边在四个 z_i 的值由(13)一致，在 nf、nw 上都为零；
使用(8)的完整六方向对偶便得字面身份
$$
\boxed{C^\circ h_E=\mathsf T C^\circ h_1+\mathsf V.}
\tag{15}
$$
完整未取商运输为
$$
\boxed{
C^\flat h_E-\mathsf T C^\flat h_1-\mathsf V
=\mathcal E h_E-\mathsf T\mathcal E h_1.}
\tag{16}
$$
若把 Cflat 作为自由辅助矩阵，必须连同右侧原费用保(16)。
它不是裸十四行的无条件推论。

## 4. 与原 P 伪除数据及真实零列接合

沿前稿，令
$$
\xi=q_A-q_B,\qquad \upsilon=q_C-q_D,\qquad
Q=A\xi^2-B\upsilon^2,\qquad q=[T^{10}]Q .
\tag{17}
$$
q 只有已经完成的原见证
$$
1-qe_q=\epsilon_q,
\tag{18}
$$
其中 epsilonq 是前稿真实邻值差/总和二/定义差的有限原组合。
本篇不在裸位置商中把 q 的规范代表当成新单位。

六步正乘伪除产生前稿同一协向量 ellsharp，并保
$$
\rho=q^6C^\flat h_1-\ell^\#.
\tag{19}
$$
前稿 (31) 的完整来源为
$$
\rho=q^6\mathcal E h_1+
 \frac{\mathfrak u}{3}\operatorname{coef}_{0..5}
 D^\#(\mathcal P-E_P),
\tag{20}
$$
其中 $\mathcal P$ 是完整原 P15，$E_P$ 保 Δq 的一、二、三次项及 ΔR 三次差。
故 rho 的六个分量均有明确原来源；原十个伪余式和其它未用源仍保。

置 $\mathsf A=q^6C^\flat$，定义四个不含辅助 C 的目标列
$$
B_3=\ell^\#,\quad
B_4=\mathsf T\ell^\#+q^6\mathsf V,\quad
B_5=0,\quad B_6=q^6\lambda Ke_5.
\tag{21}
$$
与实际方向 $F_3=h_1,F_4=h_E,F_5=n_f,F_6=n_w$ 对应的完整列误差为
$$
\begin{aligned}
\delta_3&=\mathsf A h_1-B_3=\rho,\\
\delta_4&=\mathsf A h_E-B_4
=\mathsf T\rho+q^6(\mathcal E h_E-\mathsf T\mathcal E h_1),\\
\delta_5&=\mathsf A n_f=q^6\mathcal E n_f,\\
\delta_6&=\mathsf A n_w-B_6
=q^6(\mathcal E n_w-2\Delta m\,\gamma_w^2Ke_5).
\end{aligned}
\tag{22}
$$
最后一项特意保 Δm。
四列的目标与费用都属于同一 C、同一 λ 与同一实际尺度。

## 5. 六方向的字面矩阵投影

记六个方向及其实际对偶协向量为
$$
(F_1,\ldots,F_6)=(z_A,z_C,h_1,h_E,n_f,n_w),
$$
$$
(\zeta_1,\ldots,\zeta_6)=
\left(
 \xi,\upsilon,\frac{q_B+q_D}{2},\frac{q_B-q_D}{2},
 K(e_4-g_3e_5),Ke_5
\right).
\tag{23}
$$
这里 q_i、ξ、υ 同时表示它们的六个升幂系数协向量。
前稿完整六方向式直接给
$$
\zeta_i^{\mathsf T}F_j=\delta_{ij},\qquad
\sum_j\zeta_jF_j^{\mathsf T}=I_6.
\tag{24}
$$
该帧只用旧支撑/尺度以及有理数2的逆。

对任意四个协向量 $B=(B_3,\ldots,B_6)$，定义对称矩阵
$$
\mathscr C(B)=
\sum_{j=3}^6(\zeta_jB_j^{\mathsf T}+B_j\zeta_j^{\mathsf T})
-\frac12\sum_{j,k=3}^6
 (F_j^{\mathsf T}B_k+F_k^{\mathsf T}B_j)\zeta_j\zeta_k^{\mathsf T}.
\tag{25}
$$
它对 B 线性，并且完全不要求目标列先满足对称相容条件。

对任意对称矩阵 $\mathsf A$，置
$$
\alpha=F_1^{\mathsf T}\mathsf A F_1,\quad
\beta=F_1^{\mathsf T}\mathsf A F_2,\quad
\gamma=F_2^{\mathsf T}\mathsf A F_2,
$$
$$
\Phi(\alpha,\beta,\gamma)=
\alpha\,\xi\xi^{\mathsf T}
+\beta(\xi\upsilon^{\mathsf T}+\upsilon\xi^{\mathsf T})
+\gamma\,\upsilon\upsilon^{\mathsf T}.
\tag{26}
$$
以(24)在左右各展开一次，得字面
$$
\boxed{
\mathsf A=\mathscr C(B)+\Phi(\alpha,\beta,\gamma)
                     +\mathscr C(\delta),\qquad
\delta_j=\mathsf AF_j-B_j.}
\tag{27}
$$
例如 $\mathscr C(\mathsf AF_j)$ 就是
$\mathsf A-(\xi F_1^{\mathsf T}+\upsilon F_2^{\mathsf T})
\mathsf A(F_1\xi^{\mathsf T}+F_2\upsilon^{\mathsf T})$。
因此(27)不从几何纤维的维数推全基结论。

应用(7)(22)，令
$$
L(T)=\alpha\xi(T)^2+2\beta\xi(T)\upsilon(T)+\gamma\upsilon(T)^2,
$$
$$
C_0=\mathscr C(B),\qquad E_0=\mathscr C(\delta),\qquad
c_0(T)=v(T)^{\mathsf T}C_0v(T),\quad
e_0(T)=v(T)^{\mathsf T}E_0v(T).
$$
则精确有
$$
\boxed{L=-c_0-e_0.}
\tag{28}
$$
每个 E0 条目都由(22)给出完整原乘子。

## 6. 真邻差支付 primitive 内容，而不是支付某个最高头

记
$$
a_\infty=[T^5]\xi,\qquad b_\infty=[T^5]\upsilon.
$$
真实邻值定义给
$$
\gamma_w b_\infty=U_C^\circ-U_D^\circ.
$$
用本图已经支付的原实际差 $\Delta=U_C-U_D$，
取它的原普通逆见证 $v_\Delta$：
$$
1-\Delta v_\Delta=\epsilon_\Delta.
$$
令
$$
e_b=\gamma_wv_\Delta,\qquad
\epsilon_b=\epsilon_\Delta+
 v_\Delta\bigl[(U_C-U_C^\circ)-(U_D-U_D^\circ)\bigr].
$$
于是未取定义商就有
$$
\boxed{e_bb_\infty=1-\epsilon_b.}
\tag{29}
$$
epsilonb 的每项都有旧普通来源；没有另反 b∞ 的几何代表。

定义
$$
H(T)=b_\infty\xi(T)-a_\infty\upsilon(T)=\sum_{i=0}^4 H_iT^i.
\tag{30}
$$
T5 系数字面抵消，所以保所有 H4/H3 等降头面。
由(9)，
$$
\sum_{i=0}^4(z_A)_iH_i=b_\infty.
$$
置
$$
e_i=e_b(z_A)_i,\qquad
\omega=\sum_{i=0}^4 e_iH_i=1-\epsilon_b.
\tag{31}
$$
在原误差商内 H 的内容理想为1；(31)还保了未取商误差。
不选某个非零 H 系数，不反 H 的多项式 norm。

## 7. 固定整数矩阵给全底环内容左逆

这里使用任意交换环上的 Dedekind–Mertens 内容公式：
对 deg f≤4、deg l≤5，
$$
c(f)^6c(l)=c(f)^5c(fl).
\tag{32}
$$
准确文献为 W. Heinzer–C. Huneke,
*The Dedekind–Mertens Lemma and the Contents of Polynomials*,
Proc. AMS 126 (1998), 1305–1309, (1.1)；
以及作者公开的 Swanson–Huneke,
*Integral Closure of Ideals, Rings, and Modules*, §1.7, pp.17–19：
https://www.math.purdue.edu/~iswanso/book/SwansonHuneke.pdf 。
这里只使用该任意交换环内容公式；以下有限矩阵和恢复是本篇的明确构造。

在普遍环 $\mathbb Z[h_0,\ldots,h_4,l_0,\ldots,l_5]$ 中，
令 $f=\sum h_iT^i,l=\sum l_jT^j,c_k=[T^k](fl)$。
定义固定整数矩阵 $\mathcal M$：

- 行指标为 $(\beta,k)$，$|\beta|=5,\ 0\le k\le9$；
- 列指标为 $(\alpha,j)$，$|\alpha|=6,\ 0\le j\le5$；
- 条目为 $h^\beta c_k$ 中单项式 $h^\alpha l_j$ 的整数系数。

两边个数分别是 $126\cdot10=1260$ 和 $210\cdot6=1260$。
条目只有0或1。固定各组字典序，就完整确定了这个矩阵。

(32)在双次数(6,1)上说明：每个 $h^\alpha l_j$ 是这些 $h^\beta c_k$
的整数线性组合。原因是各生成元已有相同双次数，取该齐次部分后乘子只能在 $\mathbb Z$。
故 $\mathcal M$ 在 $\mathbb Z$ 上满射，且为方阵，于是
$$
\boxed{\det\mathcal M=\pm1.}
\tag{33}
$$
这不是仅在某个域上无核。其逆由
$\mathcal M^{-1}=(\det\mathcal M)^{-1}\operatorname{adj}\mathcal M$
给出固定整数矩阵，不需要执行或展开1260阶行列式，也没有任何参数分母。

定义下列有限多项式系数：
$$
A_{jk}(H,e)=
\sum_{|\alpha|=6}\binom6\alpha e^\alpha
\sum_{|\beta|=5}
(\mathcal M^{-1})_{(\alpha,j),(\beta,k)}H^\beta.
\tag{34}
$$
对任意 degree≤5 多项式 $M(T)=\sum_{j=0}^5M_jT^j$，
普遍矩阵身份收缩后准确给
$$
\boxed{
\omega^6M_j=\sum_{k=0}^9A_{jk}(H,e)[T^k](HM).}
\tag{35}
$$
因此未取商的完整恢复是
$$
M_j=\sum_kA_{jk}(H,e)[T^k](HM)
+\epsilon_b\left(\sum_{r=0}^5\omega^r\right)M_j.
\tag{36}
$$
这逐项给普通乘子，保全部 nil。即使某些或全部高次 H_i 为零，矩阵定义和(35)都不改变。

## 8. 剩余三个二次系数的显式普通左逆

对任意 degree≤10 多项式 $R(T)$，定义
$$
E_R=[T^{10}]R,\qquad
B_R(T)=b_\infty^2R-E_R\upsilon^2.
$$
其最高次字面抵消，故 degree BR≤9。
置
$$
J_j(R)=\sum_{k=0}^9A_{jk}(H,e)[T^k]B_R,\qquad
s_R=\frac{e_b}{2}J_5(R),
$$
$$
\begin{aligned}
\alpha_R&=\sum_{j=0}^4 e_j\bigl[J_j(R)-2s_R[T^j]\upsilon\bigr],\\
\beta_R&=e_b(s_R-a_\infty\alpha_R),\\
\gamma_R&=e_b^2(E_R-a_\infty^2\alpha_R-2a_\infty b_\infty\beta_R).
\end{aligned}
\tag{37}
$$
记这一对 R 系数线性的操作为 $\mathscr R(R)=(\alpha_R,\beta_R,\gamma_R)$。
所有操作为有限和/积；唯一数值分母2是本题原有有理常数。

若 $R=L$ 是(28)中的三个系数形式，记
$s=\alpha a_\infty+\beta b_\infty$。直接乘开：
$$
\boxed{
b_\infty^2L-E_L\upsilon^2
=H\,[\alpha H+2s\upsilon].}
\tag{38}
$$
由(35)，$J_j(L)=\omega^6[\alpha H+2s\upsilon]_j$。
特别
$$
s_L=\omega^7s.
$$
令 $\nu=\sum_{j=0}^4e_j[T^j]\upsilon$，
$S_r(\omega)=\sum_{j=0}^{r-1}\omega^j$。
逐项得到全部未取商误差
$$
\mathscr R(L)=(\alpha,\beta,\gamma)+\epsilon_b(D_\alpha,D_\beta,D_\gamma),
$$
$$
\begin{aligned}
D_\alpha&=-S_7(\omega)\alpha+2\omega^6s\nu,\\
D_\beta&=-S_8(\omega)\beta-2a_\infty e_b\omega^6s\nu,\\
D_\gamma&=-(1+\omega)\gamma
-e_b^2(a_\infty^2D_\alpha+2a_\infty b_\infty D_\beta).
\end{aligned}
\tag{39}
$$
这也可逐序由(36)、T5系数、(31)和(29)得到。
(39)没有以 epsilonb 为除数；右端三个 D 都已经给成有限多项式。
因此三系数恢复在整个底环成立，保 b∞ 的旧单位误差和 H 的所有退化头。

## 9. 不含辅助 C 的实际恢复矩阵与全误差

用(21)的四个目标列形成
$$
C_0=\mathscr C(B),\qquad c_0(T)=v(T)^{\mathsf T}C_0v(T).
$$
定义
$$
\boxed{
C_{\rm rec}=C_0+\Phi\bigl(\mathscr R(-c_0)\bigr).}
\tag{40}
$$
Crec 的构造只含实际 q_i、K、支撑/权/幅度、λ、q、ellsharp 与旧单位见证；
没有任何辅助 cν 或 Cflat。

令 $\theta=(\alpha,\beta,\gamma)$ 是(26)对 $\mathsf A=q^6C^\flat$ 的实际值，
$E_0=\mathscr C(\delta)$、$e_0(T)=v^{\mathsf T}E_0v$。
(28)是 $-c_0=L+e_0$。利用 $\mathscr R$ 的线性和(39)，精确有
$$
\boxed{
q^6C^\flat-C_{\rm rec}
=E_0-\Phi(\mathscr R(e_0))
-\epsilon_b\Phi(D_\alpha,D_\beta,D_\gamma).}
\tag{41}
$$
这是逐矩阵条目的普通原身份。
E0 的父标签由(22)(25)完全给出；epsilonb 来自(29)；
所有原 P/H、ΔC、Xi 与 Δm 费用仍在，不通过约化纤维上的唯一性反推理想成员。

最后设
$$
C_* = e_q^6C_{\rm rec}.
$$
由(18)，保全 q 的原误差得到
$$
\boxed{
C^\flat-C_*=
e_q^6(q^6C^\flat-C_{\rm rec})
+\epsilon_q\left(\sum_{j=0}^5(qe_q)^j\right)C^\flat.}
\tag{42}
$$
没有反一个尚未付费的 q 代表。原见证若只存在于旧单位商，
其有限乘积和幂按前稿同一几何级数恒等式返回原环。

## 10. 同一原系统的合法替换和限制

(41)(42)给同辅助 C 的完整恢复，不能单靠它宣称任意物理参数产生一个可行 C。

具体地，令 $\mathcal J_{\rm full}$ 保前稿原系数、定义差、
中心/完整零列、真实 N 第二列、P 全部伪余式与各纯值，以及其它原实际条件。
(22)(41)(42)证明 Cflat−Cstar 的每个条目属于这个普通理想。
对其中任一有限原表达式 $\mathcal F$，逐坐标有限差给
$$
\mathcal F(C^\flat)-\mathcal F(C_*)
=\sum_{i\le j}(C^\flat-C_*)_{ij}\,Q_{ij}.
\tag{43}
$$
Qij 是同一个有限多项式的真实差商；二次或更高的 C 交项不得只取线性近似。
因此可将全部含辅助 C 的行同步代入 Cstar，并保矩阵定义 Cflat=Cstar，
得到同一普通理想的双向呈示。

特别须保 Cstar 属于原同九元空间的全部线性条件、中心/零列/归一、
真实两列相容及所有未用源。
曲线限制与无迹条件不能因构造了 Crec 而从最终兼容系统删除。
前稿十四个无 C 值也不能因两列恢复而省略。
所有行仍共用原 λ 和实际尺度；没有自由选择新 C 或新 Gram。

若仅比较两份同点 C，(27)(36)–(39)说明：
相同中心/零列、第一列、完整第二列和曲线限制，在这些原误差商内强制二者相同。
这是全 nil 的普通恢复，不只是一条在域上成立的维数计数。

所有六个原 R 图和 marked∞ 基变换继续按 ac8c 同步运输。
旧块内邻差的使用仅限已经完整支付的唯一 2+2 同图；
本篇没有迁入 unit211、311 或其它支撑的单位。
所有数学执行及新 FIRST 次数为0，旧冻结尾不动。
