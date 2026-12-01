# R150：严格总和二 p=0 共同曲线线性头层的 rho 分离与整第一平移零面有限恢复

性质：完整纯数学后继；程序、导入、AST、试算、FIRST 与数学执行均为零。

## 1. 原范围、父来源与结论

只在严格总和二、唯一 2+2 四邻原图的一个真实 Ui=2m 互补分量中工作。
i,b 同块，c,d 同块。marked 点、四个实际活动点、全部权与幅度、原 P/H 和四 mean 始终同点。

本篇接以下准确原来源。

- 4244：完整 p=0 rest pencil、所有原 P/H/mean 和原尺度双向恢复。
  正文 [R150-appendix-essential-four-unit-four-reduced-points-strict-two-pair-sum-two-complement-p-zero-rest-pencil-full-recovery-and-pure-position-constraint.md](R150-appendix-essential-four-unit-four-reduced-points-strict-two-pair-sum-two-complement-p-zero-rest-pencil-full-recovery-and-pure-position-constraint.md)；
  canonical blob a02e6861c63883f962f72029da60f17d1b73de73。
- 4245 的全图 primitive 方向、真正首一 Z 二次及完整 28 行/56 列接口；
  canonical blob 34b024c86cb373e0cbcdb7ea25cc081ae8c879b3。
- 4246 的十个曲线线性头共同零面、完整常数位置核心与实际 i 二次；
  [R150-appendix-essential-four-unit-four-reduced-points-strict-two-pair-sum-two-complement-p-zero-RNC-linear-head-zero-finite-marked-and-active-position-core.md](R150-appendix-essential-four-unit-four-reduced-points-strict-two-pair-sum-two-complement-p-zero-RNC-linear-head-zero-finite-marked-and-active-position-core.md)；
  canonical blob 970a697d9ae38526a8b846e7793d620ea2894b2f。

令 I 是原物理来源理想，p 是原两 jet 低头。
4241 已普通排除整个 (p²,pq,q²-tp)，所以在准确的 p=0 面上 q 是旧单位。
本篇不重新研究该已闭厚面。

父稿把实际 i 列写成
$$
W=A+ZB,\qquad Q_Z=Z^2+\alpha_ZZ+\beta_Z,
$$
$$
Q_{ab}(W)=Q_{ab}(B)Q_Z+\ell_{ab}Z+c_{ab},
\qquad 0\le a<b\le4.
\tag{1}
$$
这里 Qab 是六坐标 RNC 的十个二阶 Hankel 子式。
记
$$
\mathfrak J=I+(p)+(\ell_{ab}:0\le a<b\le4).
\tag{2}
$$
每条 ell_ab 都是 (1) 中的实际系数，不是任意辅助线性头。
父稿的 FbarZ 定义余式仍完整保留。
不把实际一条 r0+r1Z=0 拆成两个无来源系数零条件。

本篇的第一新付款是
$$
\rho-\nu\quad\hbox{在 }\mathcal A/\mathfrak J\hbox{ 中普通可逆}.
\tag{3}
$$
nu 是同原 primitive 帧中的实际 d0/d1；不是另选几何根。

其次令
$$
\mathfrak a_1=[z]a(z)
$$
是原完整查询分解中的真实第一平移系数，见第 4 节。
研究准确的整闭面
$$
\mathfrak J_0=\mathfrak J+(\mathfrak a_1).
\tag{4}
$$
结论是：本面所有五个实际位置及 rho 有一个完整常数代数环境，
QQ 长度至多 2916；原所有有序根、重数和 nil 都保留。
这个位置界不计自由公共尺度。

此外，第 8 节在完整原恢复下给出：
对原公共尺度的任意 Artin 纤维，整个物理商长度至多该底环长度的 17496 倍。
它是支持局部化和额外原来源之后的上界，不是自由性或排空声明。
第 9 节另外处理 a1 的任意规定厚度，绝不把 a1=0 偷换成 a1^N=0。

## 2. 共同线性头层已经实际付款的范围

先用父稿两 primitive 图的完整普通桥，工作于
$$
M_w=\begin{pmatrix}w&-1\\1&0\end{pmatrix},\qquad
K_w=S_5(M_w)^tK_0S_5(M_w).
\tag{5}
$$
marked 点变为新无穷端；四个活动点在该帧全部有限。
原活动点的无穷端对应新有限坐标 0，不能反这个坐标。

固定矩阵为
$$
K_0=
\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
\tag{6}
$$
其有理逆与全部真实 Sym5 坐标差沿父稿返回。

置
$$
k(T)=K_w(e_5,v(T)),\qquad h(T)=K_w(e_4,v(T)),
\qquad v(T)=(1,T,\ldots,T^5)^t.
$$
真实曲线的自极和一阶自极给
$$
K_{55}=K_{45}=0,\qquad K_{44}=-2K_{35}.
\tag{7}
$$
记 k3=K35，则 k 的次数至多 3，h 的次数至多 4，
h 的四次头正是 -2k3。

在本帧
$$
k_2=w\,a_w,\quad k_3=w\,b_w,\quad
a_w=12-6w-2w^2,\quad b_w=w(w-2)(w+6).
$$
父稿已在整个 J 上普通付款 d1、w、b_w、k3；
在另一 primitive 图 sigma=0 的完整层，也由父稿原单位证书排除。
因此本篇使用的 k3 逆只属于同一个共同头条件面。
它不是整个 p=0 图的一个新全局逆。

实际方向是
$$
B=K_w^{-1}(d_0e_0+d_1e_1),\qquad
\nu=d_0/d_1.
$$
父稿给全部四个三阶 Hankel 子式
$$
M_I(B)\in\mathfrak J,\qquad |I|=3.
\tag{8}
$$
并由真正全 primitive 方向单位得到 DeltaB=Q01(B) 的普通逆。
所有这些费用已回原 I、p、ell_ab 及定义关系。

设父稿固定非零位置多项式的次数为 D，1<=D<=81。
其完整位置环境先是
$$
\mathbb Q[w,\nu]/(\mathcal R^{\rm monic}(w),\Phi(w,\nu)),
\qquad \deg_\nu\Phi=3,\quad \Phi\text{ 首一}.
$$
它的维数是 3D。
在原实际 tildeDelta 支撑上局部化后，再添完整 i 二次，
所得 A_i 满足
$$
\dim_{\mathbb Q}A_i\le6D\le486.
\tag{9}
$$
i 坐标记 xi；它的全部两个根和重根均保留。
父稿已经证明
$$
\Gamma_i k(\xi)=2,\qquad
(x_i^{\rm old}:y_i^{\rm old})=(w\xi-1:\xi).
\tag{10}
$$
所以 k(xi) 可只用原 Gamma_i 付款。
xi=0 保留；它正是原 i 的无穷端。

## 3. rho-nu 的完整普通付款

记
$$
n_\rho=K_w^{-1}(e_1+\rho e_0),\quad
n_\nu=K_w^{-1}(e_1+\nu e_0),\quad
n^{(0)}=K_w^{-1}e_0.
$$
于是
$$
n_\rho=n_\nu+(\rho-\nu)n^{(0)}.
\tag{11}
$$

用前三个 Hankel 列定义
$$
H_\rho=(n_{\rho,a+b})_{0\le a,b\le2},\quad
H_\nu=(n_{\nu,a+b})_{0\le a,b\le2},\quad
H^{(0)}=(n^{(0)}_{a+b})_{0\le a,b\le2}.
$$
令
$$
D_H=\sum_{j=1}^3
\det\bigl(H_{\nu,1},\ldots,H_{\nu,j-1},
H^{(0)}_j,H_{\rho,j+1},\ldots,H_{\rho,3}\bigr).
$$
逐列行列式差商是准确的普通恒等式
$$
\det H_\rho-\det H_\nu=(\rho-\nu)D_H.
\tag{12}
$$
这里不反 DH，也不要求它先在任何纯参数环上非零。

真实 rest 分解给
$$
n_{\rho,r}=\sum_{j=b,c,d}c_jx_j^r,\quad 0\le r\le5,
$$
$$
P_H:=c_bc_cc_d\prod_{j<l}(x_l-x_j)^2.
\tag{13}
$$
每个 cj 与点差都是同图已经付款的实际单位。
保留矩定义差时，置
$$
E_H=\det H_\rho-P_H.
$$
其每项按三列有限差商返回原 pencil 和实际 K/幅度/坐标误差。
因此 PH 是已有的真实单位乘积，EH 是原来源；没有倒入未知 Hankel norm。

另一方面 (8) 和 d1 的付款给 det Hnu 的普通来源。
更明确地，若
$$
E_B=K_wB-d_0e_0-d_1e_1,\qquad E_\nu=d_0-\nu d_1,
$$
则
$$
B-d_1n_\nu=K_w^{-1}(E_B+E_\nu e_0).
\tag{14}
$$
在 M012(B) 中逐列替换 (14)，
准确得到 d1³ det Hnu 加全部有限误差。
只正除已有 d1³，便回到原标签。

所以令
$$
(\rho-\nu)^\#=D_H/P_H,
$$
就有完整普通身份
$$
\boxed{
(\rho-\nu)(\rho-\nu)^\#-1
=\frac{E_H-\det H_\nu}{P_H}\in\mathfrak J.}
\tag{15}
$$
这包括 rho=nu 的全部幂零厚度。
它不是由两个不同几何点的直觉付款，也没有把 DH 另行取逆。

## 4. 真实第一平移系数与有限位置函数

原反向查询为
$$
\widehat q(z)=U+\sum_{r=1}^5V_rz^r,
\qquad
U=(2,-2/r,2(u-v)/r,2(u+v)/r).
$$
沿父稿，用两个真实 c,d 查询定义整个多项式
$$
b(z)=\frac{\widehat q_c-\widehat q_d}{U_c-U_d},\qquad
a(z)=\frac{U_c\widehat q_d-U_d\widehat q_c}{U_c-U_d}.
\tag{16}
$$
这里 r=2u-1，a(0)=0，b(0)=1。
在 p=0 的原低 P 恢复后
$$
V_1=\mathfrak a_1\,1+b_1U
\tag{17}
$$
有完整原乘子。
a1 不是 C 矩阵的自由系数，也不是父稿方向递推的某个常数余项。

定义有限位置函数
$$
f_i=\frac{h(\xi)}{k(\xi)}.
\tag{18}
$$
分母的普通来源是 (10)。
在独立呈示中应保 eps_f=k(xi)fi-h(xi)，不把它丢入零商。

列出 (17) 的完整查询误差：
$$
\epsilon_{1j}=V_{1j}-\mathfrak a_1-b_1U_j,\qquad
\epsilon_{4j}=V_{1j}-\Gamma_jh(x_j),\qquad
\epsilon_{5j}=U_j-\Gamma_jk(x_j).
$$
记
$$
\delta_j=\epsilon_{1j}-\epsilon_{4j}+b_1\epsilon_{5j}.
$$
则字面
$$
\Gamma_j\bigl(h(x_j)-b_1k(x_j)\bigr)
=\mathfrak a_1+\delta_j.
\tag{19}
$$

若 Ui=2+epsilon_Ui，则 i 行给
$$
\epsilon_f^{(1)}
:=2(f_i-b_1)-\mathfrak a_1
=\delta_i-(\epsilon_{Ui}-\epsilon_{5i})(f_i-b_1)
+\Gamma_i\epsilon_f.
\tag{20}
$$
其中 eps_f=k(xi)fi-h(xi) 是同一个真实位置的定义差。
若 (18) 字面定义 fi，这项为零；独立呈示时保完整 Gamma_i eps_f，
不能只保约化商中的 2 eps_f/k(xi) 而漏掉其定义差乘积。

实际低头关系为
$$
\rho+3b_1=\kappa_{\rm pos},\qquad
\kappa_{\rm pos}=\frac{6a_w}{b_w}-2\nu.
\tag{21}
$$
它来自同一 q、t、d0、d1：
t=q(rho+3b1)/2，nu=3aw/bw-t/q。
保留
$$
E_\rho=\rho+3b_1-\kappa_{\rm pos}
$$
及其全部 q/t/rho/方向定义费。
由于 bw 已在 J 付款，kappa_pos 是有限位置核心上的实际函数。

置
$$
\rho_*=\kappa_{\rm pos}-3f_i.
$$
由 (20)、(21) 有
$$
\boxed{
\rho-\rho_*
=E_\rho+\frac32\mathfrak a_1+\frac32\epsilon_f^{(1)}.}
\tag{22}
$$
所以在准确的 J0 上，rho 由有限 (w,nu,xi) 核直接恢复。
这是实际一次恢复，不是对一条含未知头的 norm 作泛型除法。
(15) 同时给 rho*-nu 在该条件面的普通逆；只作真实支持局部化。

## 5. 四次真实 polar 与全部三 rest 根

令
$$
H_i(T)=h(T)-f_i k(T),\qquad
\overline H_i(T)=-H_i(T)/(2k_3).
\tag{23}
$$
由 (7) 和 k3 的原付款，Hbar 是真正首一四次。
它关于 fi 的定义满足
$$
\overline H_i(\xi)=\epsilon_f/(2k_3).
$$

将 (19) 中 b1 改成 fi，按 (20) 得到
$$
\boxed{
\Gamma_j H_i(x_j)
=\mathfrak a_1\left(1-\frac{U_j-\epsilon_{5j}}2\right)
+\delta_j-\frac{\epsilon_f^{(1)}}2(U_j-\epsilon_{5j}).}
\tag{24}
$$
在独立 fi 呈示中，(20) 的 eps_f 项一并保留。
因此四个真实活动点都给 H_i(xj) 的原来源。
不从自由 dummy Z 代数引入额外 P/H 或 mean 方程。

用字面首一差商定义
$$
g_i(T)=
\frac{\overline H_i(T)-\overline H_i(\xi)}{T-\xi}.
\tag{25}
$$
gi 是首一三次，系数只依有限 (w,nu,xi) 核及其实际支持。
它不需要某个三次的判别式逆。

对 j=b,c,d，
$$
\boxed{
2k_3\Gamma_j(x_j-\xi)g_i(x_j)
=-\Gamma_j H_i(x_j)-\Gamma_j\epsilon_f.}
\tag{26}
$$
所有 Gamma_j 和 xj-xi 都是同一个真实 primitive 帧的旧单位。
故 g_i(xj) 普通属于 J0。

再比较 gi 与
$$
g_{\rm phys}(T)=(T-x_b)(T-x_c)(T-x_d).
$$
二者首项相同，差的次数至多 2。
在三个实际点上的差值分别为 gi(xj)，
用真实三点 Vandermonde 伴随及其旧差单位，得到
$$
g_i-g_{\rm phys}\in\mathfrak J_0[T].
\tag{27}
$$
这保全部有限误差，并非仅证明三点集合被包含。

反向的完整有序三根环境为：
先添 gi(xb)=0 的首一三次；
再对 T-xb 作首一除法，添 xc 满足所得首一二次；
最后 xd=-[T²]gi-xb-xc。
初始环境自由 6 元，全部六个排序都在其中。
随后原点差、k(xj)、实际幅度等支持只作 Artin 局部化，
不再称该局部化自由。

## 6. 所有实际位置及 rho 的有限常数环境

在 (9) 的完整 Ai 上，先保原 k(xi)、bw 等已经付款的纯位置支持。
令 rho=rho*，然后按 (25)–(27) 添整个有序三根环境。

其 QQ 长度至多
$$
\boxed{6\cdot6D=36D\le2916.}
\tag{28}
$$
每个未被原真实支持排除的 Artin 分量和其完整 nil 都保留。
任何进一步的原来源只能取商，不能增加该长度。

这个界所计的量恰为：
marked 位置 w，有限几何斜率 nu，一个实际 i 位置 xi，
三个有序实际 rest 位置 xb,xc,xd，以及已由 (22) 恢复的 rho。
不把未恢复的权或公共幅度计为已经消除。

全部原活动点坐标仍是
$$
(w x_j-1:x_j),\qquad j=i,b,c,d.
\tag{29}
$$
xj=0 是原活动点的无穷端，完整保留。
marked 点在另一 primitive 图的厚层已由父稿普通付款覆盖，
本篇没有把“所有点有限”扩成漏掉原无穷端的自由假设。

(28) 只给一个条件面上的有限位置环境。
它不证明 J0 为单位理想，更不证明整个严格总和二原图为空。
在 a1 非零或未定的部分，rho 的有限性仍未由本篇证明。

## 7. 同一点权与幅度的实际恢复，不重复添加 j2 根

在 (28) 的实际位置环境中，用 rho* 和真实 K 定义 nrho。
三个 cj 仍用父稿的全部前三矩 Vandermonde 恢复：
$$
c_j=
\frac{n_2-(x_k+x_l)n_1+x_kx_ln_0}
{(x_j-x_k)(x_j-x_l)}.
\tag{30}
$$
其余三矩与全部实际 pencil 关系继续作为原来源保留。
不因已经有三个位置，就把它们自动当作 nrho 的任意分解。

定义
$$
\omega_j=c_jk(x_j),\quad
\theta=\frac{\omega_c-\omega_d}{3\omega_b}.
$$
omega_b、1-theta² 的原付款沿 4244；先在有限 Artin 位置环境中保这些支持。
添整个首一二次
$$
v^2-\frac2{1-\theta^2}=0,\qquad
u=1+\theta v,\quad r=2u-1.
\tag{31}
$$
原 u、v、r、四权支持也完整保留。
两个根和所有 nil 不选择、不约化。

令
$$
U=(2,-2/r,2(u-v)/r,2(u+v)/r),\quad
\lambda_b=U_c-U_d,\quad
\lambda_c=U_d-U_b,\quad
\lambda_d=U_b-U_c,
$$
$$
\mathfrak a_4=\frac{8v}{r^2\omega_b},\qquad
\Gamma_j=\frac{\mathfrak a_4c_j}{\lambda_j}\quad(j=b,c,d),
\qquad
\Gamma_i=\frac2{k(\xi)}.
\tag{32}
$$
这些正是父稿的原实际恢复。
lambda_c lambda_d=-8/r+4Ev/r² 的完整误差保留；
不把 Ev 先免费置零。

现在所有真实归一列
$$
Z_j=\Gamma_jv(x_j)
$$
以及整个查询 qhat，均是位置与这一 v 根的实际表达。
a(z)、b(z)仍按 (16) 从同 c,d 查询定义。

特别
$$
j_2=[z^2]\bigl(\widehat q_i-a-2b\bigr)
\tag{33}
$$
现在直接是实际查询系数。
q=beta j2 的原 P2/两 jet 费用继续保留；
不得再添加父稿为恢复未知 i 列而用的一个独立 j2 二次，
也不能把已经用于恢复的 P2 再计作新次数来源。

原所有低 P、p=0、a1=0、十个共同线性头、
完整矩定义和真实幅度支持仍共同施加。
本节没有用必要的有限位置环境代替这些原条件。

## 8. 真 P6 一次恢复 chi、全余源与原尺度

共同线性头层已实际支付 k3。
令
$$
C_6=[z^6]P(\widehat q(z)).
$$
这里 P 是同一原加权三次，qhat 是第 7 节完整实际查询；
C6 不把任何此前低 jet 的省略项丢掉。

由于
$$
\widehat k(z)=z^2(k_3+k_2z+k_1z^2+k_0z^3),
$$
原真实第六系数恰为
$$
F_{P6}=C_6+\chi k_3^3.
\tag{34}
$$
于是
$$
\chi_*=-C_6/k_3^3,\qquad
\chi-\chi_*=F_{P6}/k_3^3.
\tag{35}
$$
这是实际原 P6 的一次恢复，未添加任何新的首项或 norm 逆。

所有剩余原 P 系数、全部十一条 H、四 mean 仍在同一点上评价。
若沿父稿 Z 呈示，则同时保 Z=cw chi 及 FbarZ，
而不是只留下那 27 条余式。
式 (35) 代入任一多项式源 F 时，使用字面有限差商
$$
F(\chi)-F(\chi_*)=(\chi-\chi_*)\Delta_\chi F.
\tag{36}
$$
其系数保真实 P6 标签；不要求 DeltaChiF 是单位。

令公共原尺度为 tau0=gamma_w。
完整保留
$$
\eta^3=\chi_*,\qquad
m=\tau_0^2/\eta,\qquad s_{\rm act}=\tau_0/\eta,\qquad
\gamma_j=s_{\rm act}\Gamma_j.
\tag{37}
$$
chi、eta、tau0 原单位支持均保留。
整个三次的所有根和 nil 都在其中，tau0 仍自由。

在给定 tau0 的任意 Artin 底环 T 上，
(28) 的有限位置环境先至多贡献 2916 倍；
(31) 贡献至多 2 倍；(37) 的完整三次贡献至多 3 倍。
其它量都已由实际表达恢复。
故整个物理商满足
$$
\boxed{
\operatorname{length}(A_{\rm phys})
\le17496\,\operatorname{length}(T).}
\tag{38}
$$
这里还须施全部原 P/H/mean、命名面与定义来源。
支持局部化是有限 Artin 模的 Fitting 直和因子，长度不增加。
这不是说物理环自由 17496 元，也不把自由 tau0 的维数计成有限。

第 7–8 节给完整保守反向：先恢复实际四列与同一个 K；
再由 (32) 恢复真实邻值和幅度；由 (35)、(37) 恢复 chi 与 m/gamma_w；
最后附回全部原剩余来源。
只要这些原来源成立，便是同一原物理图，未引入自由 Gram 或外部 mean。

## 9. a1 的规定厚层：另外的有限幂结论

(28) 的 2916 是准确 J+(a1) 的结论，
不能不加说明地用于 J+(a1^N)。

固定 N>=1。
由 (22)、(24)、(26) 的完整原乘子，在 J+(a1^N) 中有
$$
(\rho-\rho_*)^N=0,\qquad
g_i(x_b)^N=g_i(x_c)^N=g_i(x_d)^N=0.
\tag{39}
$$
这里每一幂用同一实际误差的有限展开返回原标签。
原点差、Gamma 和 k3 的逆属于 J 层，故这个提升不新加条件。

这给一个保守的完整位置环境：
在 Ai 上添 rho-rho* 的首一 N 次式，
再分别给三个实际 rest 坐标添首一 gi(T)^N，次数各为 3N。
因此该规定厚层的位置投影长度至多
$$
6D\cdot N(3N)^3=162D N^4\le13122N^4.
\tag{40}
$$
实际有序、不同点、全部原支持及其它相容只是继续取商或 Artin 局部化。
本式不声称最优，也不把其 N=1 上界替代更强的 (28)。
rho-nu 的普通付款 (15) 在所有这些厚层上都保持。

## 10. 原 K、自项、尺度与所有未取商费用

前述每个恢复都在同一个真实 K_w 上。
若暂时把 K、Sym5 坐标、查询和幅度当作独立变量，
需保它们与恢复表达的全部定义差。

具体而言，(7) 的误差为 K55、K45、K44+2K35 的实际 K 定义像；
h、k 的每一个系数差都线性回这些定义源。
不能在未替换的 K 上仍把 Hbar 称为字面首一而省略其最高项费用。

(14)、(19)、(20)、(24) 保全部查询、rho/nu、q/t、Gamma 与 Ui=2 的差。
(12)、(13)、(26)、(27) 中的行列式或多项式替换一律用有限差商。
同一单项式的普通差为
$$
X^n-Y^n=(X-Y)\sum_{r=0}^{n-1}X^{n-1-r}Y^r.
\tag{41}
$$
向量或矩阵多变量差按固定坐标逐一替换。
没有把一次误差商中的式子称作原自由环上的字面恒等式。

若恢复列与真实列的差为 DeltaZj，实际自项保完整二次：
$$
K(Z_j+\Delta Z_j,Z_j+\Delta Z_j)-K(Z_j,Z_j)
=2K(Z_j,\Delta Z_j)+K(\Delta Z_j,\Delta Z_j).
\tag{42}
$$
另有 DeltaK 时，再保其在完整 Zj+DeltaZj 上的二次值。
所有四个自项与六条实际 K 边都如此回返；
不把自由列的自项预先置零。

记 Gflat 是用恢复列形成并按真实自项定义修正的矩阵。
D=Gflat diag(a)，d=Gflat a，F=tau_a(d)/2。
N 始终是
$$
N_G(V)=
\frac12\tau_a(dV^2)-\frac F2\tau_a(V^2)
-(\tau_aV)\tau_a(dV)+F(\tau_aV)^2+\frac14\tau_a(VDV).
\tag{43}
$$
H 始终为 N_G(qhat)+chi khat²，没有额外因子 2。

若 G、d、D、F 的实际变化分别是 DeltaG、Deltad、DeltaD、DeltaF，
四 mean 的完整差是
$$
\begin{aligned}
\Delta E={}&\Delta e
-2D\,\Delta d-2(\Delta D)d-2(\Delta D)(\Delta d)\\
&-4d\,\Delta d-2(\Delta d)^2
+4F\,\Delta d+4(\Delta F)d+4(\Delta F)(\Delta d).
\end{aligned}
\tag{44}
$$
其中
$$
\Delta e_j=\sum_l a_l(2G_{jl}\Delta G_{jl}+(\Delta G_{jl})^2)
$$
并保独立权变化的对应有限差。
DeltaD、Deltad、DeltaF 取实际完整差，故全部随动，不固定旧 mean 矩阵。

写
$$
q_{\rm raw}/s_{\rm act}=q+\epsilon_q,\qquad
R_{\rm raw}/\gamma_w=k+\epsilon_R,\qquad
G_{\rm raw}/s_{\rm act}^2=G+\epsilon_G,
$$
以及 epsilon_chi=chi_phys-chi。
原 P 的归一差完整为
$$
3T(q,q,\epsilon_q)+3T(q,\epsilon_q,\epsilon_q)+P(\epsilon_q)
+\chi_{\rm phys}(3k^2\epsilon_R+3k\epsilon_R^2+\epsilon_R^3)
+\epsilon_\chi k^3.
\tag{45}
$$
原 H 的归一差完整为
$$
B_{N_G}(q,\epsilon_q)+N_G(\epsilon_q)+N_{\epsilon_G}(q+\epsilon_q)
+\chi_{\rm phys}(2k\epsilon_R+\epsilon_R^2)+\epsilon_\chi k^2.
\tag{46}
$$
此处 BN 是未除 2 的交叉项。
N 对 G 的线性使 epsilonG 的完整 d/F 变化都在其中。

原半权差、Ev、p、q/t、首五 P、rho/f4/f5、原 σ 帧、
Gamma 和公共尺度定义，沿 4244/4245 的实际来源逐项返回。
本篇没有用未知 norm 代替任何旧单位，也没有把 ρ∞ 的特殊行为外推到所有帧。

## 11. 当前准确进展

在原十曲线线性头共同零层，已经新增 rho-nu 的完整普通单位见证。
在进一步的真实第一平移零层 a1=0，
rho 从有限位置核一次恢复，全部三个 rest 点由同一真首一三次恢复，
因此完整五位置投影至多 2916。

规范幅度、权和原 P6/公共尺度还能接成 (38) 的 Artin 物理纤维上界，
全部实际 P/H/四 mean 及 FbarZ 都仍施加。
所有这些都是条件面的有限输入，不是排空证书。

a1 未知部分仍保留。
后继应在完整原来源中继续研究它，
而不是重开任何已冻结 FIRST，或把本篇条件有限性迁成整个原图有限。
