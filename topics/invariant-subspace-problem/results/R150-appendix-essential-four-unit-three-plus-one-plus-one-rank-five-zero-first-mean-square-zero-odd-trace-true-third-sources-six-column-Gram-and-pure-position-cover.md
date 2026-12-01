# R150：一般311零首均值平方零面的真实三阶源、六列Gram付款与非零纯位置必要式

日期：2026-12-01（UTC）。会话 Astra-ISP-8542378f-20261127。  
作者：stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。

本篇只有原有限恒等式与纸面证明，数学程序、import、AST、pilot、FIRST均为0。
不改任何已登记来源、目标、资源或冻结尾。
下文的二次余商由首一除法明确给出，模7只证明一个字面整数多项式非零。
没有选根、数值拟合、符号程序或旧目标重放。

## 1. 范围、准确前置和新结论

$I$ 为同一全单位、rank $H_5$、实际支撑 $3A+B+C$ 的完整普通理想。
固定 $K$、三jet、两个simple点、全部trace/germ/尺度与原P/N/mean和高系数保留。

继续规范 $u=1,v=t$，只用同Gram除旧单位u，不取平方根。
trace $(a,0,\kappa;b;c)$ 不变。
取
$$
J=I+(m_{\rm raw},X),\qquad X=\kappa\nu^2.
\tag{1}
$$
以下 $\nu=\nu_{\rm raw}/u$，故X理想与原 $\nu_{\rm raw}^2$ 理想只差旧单位。
本篇始终区别 $\nu=0$ 与 $\nu^2=0$。

前置原证书如下：

- 原十五源：**e75f291baea3e8b5fa317966a8672289845d81d4**。
- 一般不等图的六低源与真实九余式：**1a017ad5a62b261bcbdd01492a5f1ed74cc11035**。
- 整m0五步恢复、P2一次F和首一nu三次：
  **994263f4d08b47b2a48acc3e1e13472f66a1d5e1**。
- X0三真二次与二十列必要pure-t：
  **de31d3dbd7bed98085edb8e23c46de5a0e5333cb**。
- 本范围真实B梯度头的整零面普通排除：
  **8d8ec465adb7fe92f65c5e0b32361831dd6a01af**。
- 同一原曲率及全部germ三角误差：
  **f7283f7f35985b62532ef9126d1a6f0af9806025** §2；
  裸曲线与核来源 **303ee02c675847995792a0c174d2312b88bd181c**。

本篇按8d8ec的证明在本面支付
$$
k_B=B-F+V+z/2+ct\ell/2.
\tag{2}
$$
这一步须先接其完整普通证书，不把kB迁到一般 $X\ne0$。

此前定向回读了上述m0、X0、曲率/germ原来源；
限定仓库检索 “three-plus-one-plus-one zero first mean normal third jet”
及 “three-plus-one-plus-one N3 P3 pure A”，命中旧索引快照和等边登记。
未在这些已读范围见到本篇同一m0/X0的N3/P3、六列Gram及纯位置必要式。
不重报旧曲率零点分类、p0高源或旧二十列pure-t结论。

新增结论是：

1. 在整个(1)，实际五列Gram行列式以及
$$
\mathcal G=(C-tB)^2+4tF\ell
\tag{3}
$$
有普通逆。
2. 精确 $\nu=0$ 原商中，B/C的实际相对位置由同一原K的完整首一二次约束，
保两根、B/C交换及simple无穷远。
3. 存在字面明确的非零整数多项式
$$
\mathcal R_A(A)\in\mathbb Z[A],\qquad \deg\mathcal R_A\le62,
$$
满足
$$
\mathcal R_A(A)\in I+(m_{\rm raw},\nu_{\rm raw}),\qquad
\boxed{\mathcal R_A(A)^2\in J.}
\tag{4}
$$
第二条是整个平方零厚面上的ordinary来源，不以第一条的约化点集代替。
本篇不声称整个X0、m0或一般311为空。

## 2. 同一五步模型及真实三阶原系数

使用994263的前五恢复，F暂保原变量：
$$
b=-ct^3,\quad a=1+c(t^3-1),\quad
s=t-1,\ h=t+1,\ z=\kappa p=ctsh,\quad V=ct^2s/2,
$$
$$
C=t^2B-ts/2,\qquad
\ell=s(F-z+tB-t/2)/(ct^2).
\tag{5}
$$
置
$$
H_B=B-a-c\ell,\quad H_C=C-at-b\ell,\quad
M=bB+cC,\quad M_2=2F-M,
$$
$$
S_A=M_2-az-bH_B-cH_C,
$$
$$
\omega=(2F+3z/2+2VB)/V,\quad \rho=t\omega-s,\quad
q_0=1-b\omega-c\rho.
$$
实际
$$
p=z/\kappa,\quad q=q_0\nu/\kappa,\quad
h_A=H_B/\kappa,\quad j_A=H_C/\kappa,\quad s_A=S_A/\kappa^2,
$$
$$
w=\omega\nu,\qquad r_{\rm G}=\rho\nu.
\tag{6}
$$
所有 $D,d,F,\tau$ 随(5)–(6)一起恢复。

令实际高Gram行写为
$$
T_3=(-q+a_{13}\epsilon+a_{23}\epsilon^2;u_3;v_3).
\tag{7}
$$
第一系数是 $-q$，来自同一个物理曲线的自极恒等式
$K_{03}+K_{12}=0$；它不是把三jet支撑误作高系数自动为零。
$a_{13},a_{23},u_3,v_3$ 始终取同一真实第四confluent列的配对。

原高系数定义为
$$
N_3=B_N(T_0,T_3)+B_N(T_1,T_2),
$$
$$
P_3=DP(T_0)[T_3]+D^2P(T_0)[T_1,T_2]+P(T_1).
\tag{8}
$$
这里使用原完整二次N与三次P，均由同一 $\mathsf D,d,F,\tau$ 定义。
没有给高系数添独立自由行或新的mean。

## 3. 真梯度、nu零像与完整nu差

在m0、$u=1,v=t$ 中，令 $n=b+c$。
未先删E0/N0时，原N梯度的五个坐标准确为
$$
\begin{aligned}
DN(T_0)[e_A]&=-V/2-bs\,k_B/t-2N_0/t-(1+2n)E_0/4,\\
DN(T_0)[\epsilon]&=\kappa(bw+ct\,r_{\rm G})/2,\\
DN(T_0)[\epsilon^2]&=\kappa E_0/2,\\
DN(T_0)[e_B]&=bk_B+bE_0/2,\\
DN(T_0)[e_C]&=-bk_B/t+2N_0/t+cE_0/2.
\end{aligned}
\tag{9}
$$
例如
$$
DN(T_0)[1]=\tau(dT_0)/2=-V/2-E_0/4,
$$
与后两simple行相减给第一行；完整交边项已在kB中保留。

在(5)–(6)准确像再取 $\nu=0$，
$$
T_1=(-2p\epsilon;0;0),\qquad
T_2=(p+s_A\epsilon^2;h_A;j_A).
$$
从完整极式有
$$
B_N(T_1,T_2)=0,\quad
D^2P(T_0)[T_1,T_2]=0,\quad P(T_1)=0.
$$
所以(8)的准确nu零像为
$$
N_3^0=bk_B(u_3-v_3/t),
$$
$$
P_3^0=3\kappa V a_{23}
+\frac{3b}{2}(1+2V)u_3+\frac{3c}{2}(t^2+2V)v_3.
\tag{10}
$$
这里仍保 $T_1=-2p\epsilon$，没有把该原行删除。

为把(10)用于整个X0，定义字面有限差算子
$$
\partial_\nu^0\!\left(\sum_{j=0}^NH_j\nu^j\right)
=\sum_{j=1}^NH_j\nu^{j-1}.
$$
其操作数固定为(8)的完整原P/N表达式，按(5)–(7)同步代入，
并保 $a_{13},a_{23},u_3,v_3$ 为实际高配对坐标。
原D/d和T3的 $-q$ 也一起变化。
令
$$
R_N=\partial_\nu^0N_3,\qquad R_P=\partial_\nu^0P_3.
$$
这是有限多项式的完整定义，不是未绑定的存在性误差。
于是字面
$$
\boxed{N_3=N_3^0+\nu R_N,\qquad P_3=P_3^0+\nu R_P.}
\tag{11}
$$
原低恢复之前另接第10节的五步差商。
(11)没有在X0里约去nu，也没有声称其线性费用自动为0。

设
$$
\delta_3=v_3-tu_3,\qquad C_P=3c(t^2+2V)/2.
$$
由(10)–(11)，仅用已付 $b,k_B,t,\kappa,V,p$，得到
$$
\delta_3=-\frac{t}{bk_B}N_3+\frac{t\nu}{bk_B}R_N,
$$
$$
a_{23}-pu_3=\frac{P_3-C_P\delta_3-\nu R_P}{3\kappa V}.
\tag{12}
$$
这给两条完整普通高来源。精确nu0上它们为零；
整个nu²0上它们属于原理想加nu，而不是被强行设为零。

## 4. 六个实际物理列与原五列Gram的ordinary逆

记同一物理曲线的实际列为
$$
W_0,W_1,W_2,W_3,W_B,W_C.
$$
全部配对取同一个 $K_\sigma=\sigma K$，$\sigma=u_{\rm raw}^{-1}$，
因此五列Gram恰为本篇规范G5。
定义实际向量
$$
N_*=W_3-u_3W_0+\frac{a_{13}}{2p}W_1.
\tag{13}
$$
这是真实六维向量；本篇不会把Gram行关系误称该向量为零。

按活动五列顺序 $(W_0,W_1,W_2,W_B,W_C)$，
其配对向量g为
$$
g=\left(
-q,\ 0,\ a_{23}-pu_3+\frac{a_{13}q}{2p},\
\frac{a_{13}w}{2p},\
\delta_3+\frac{a_{13}r_{\rm G}}{2p}
\right)^t.
\tag{14}
$$
由(6)、(12)，每项都有明确表达 $g_i=A_i+\nu B_i$，
其中 $A_i$ 是实际原低源、N3/P3及旧逆误差的普通组合。
不需要五列Gram已经可逆。

这六个实际confluent列的行列式是旧单位。
有限A/B/C图中，其字面Vandermonde因子是
$$
\gamma_A^4\gamma_B\gamma_C\lambda^6
(B_{\rm pos}-A)^4(C_{\rm pos}-A)^4(C_{\rm pos}-B_{\rm pos}).
\tag{15}
$$
所有尺度和不同支撑因子均为原单位。
其它射影图用同一齐次confluent矩阵运输，保simple点无穷远；
不改固定K，也不引入 $\sqrt\sigma$。
所以其实际六阶Gram行列式
$$
\Delta_6=\sigma^6\det K\,(\det\mathsf V_6)^2
\tag{16}
$$
有原普通逆。

把W3换成(13)是行列式1的基变换。
令 $\Omega=K_\sigma(N_*,N_*)$，整环恒等式为
$$
\boxed{\Delta_6=\Omega\det G_5-g^t\operatorname{adj}(G_5)g.}
\tag{17}
$$
(17)不反G5。
由(14)，最后一项的每一项都是
$$
\operatorname{adj}(G_5)_{ij}
\{A_iA_j+\nu(A_iB_j+B_iA_j)+\nu^2B_iB_j\},
$$
所以它在整个J中有普通来源。
更具体地，取旧普通见证 $d_6\Delta_6=1+E_6$，其中 $E_6$ 有旧原标签。
则字面
$
(\det G_5)(d_6\Omega)-1
=\Omega(d_6\det G_5)-1
=E_6+d_6g^t\operatorname{adj}(G_5)g\in J.
\tag{17a}
$
所以 $d_6\Omega$、$d_6\det G_5$ 分别给两个实际ordinary逆见证。
这一步依靠完整的第六个真实列及nu²标签；
没有从仅五列正交推出物理向量零。

再把G5的奇行A1放在首位。
(6)给其四个非对角元素均为nu的实际倍数，
所以整环分块行列式给
$$
\det G_5=-2p\det G_4-\nu^2v^t\operatorname{adj}(G_4)v,
$$
其中
$$
G_4=
\begin{pmatrix}
0&p&1&t\\
p&s_A&h_A&j_A\\
1&h_A&0&\ell\\
t&j_A&\ell&0
\end{pmatrix}.
$$
直接普通展开，并只用实际m0/trace定义，得到
$$
\begin{aligned}
\kappa^2\det G_4
&=(H_C-tH_B)^2
+2\ell\{S_At-z(H_C+tH_B)\}+z^2\ell^2\\
&=\boxed{(C-tB)^2+4tF\ell=\mathcal G.}
\end{aligned}
\tag{18}
$$
因此(3)在整个J中普通可逆。一个实际逆见证是
$-2p\kappa^{-2}d_6\Omega$；其乘积减1恰由(17a)
加上 $\nu^2d_6\Omega\,v^t\operatorname{adj}(G_4)v$ 返回。
未知F、ell、C−tB并没有被分别付款。

## 5. p单位使A进入有限图；同K的完整正交三阶法向量

原p与曲率section的真实尺度关系是
$$
p=\sigma\gamma_A^2\lambda^2 f(A),\qquad
f(A)=A^2(A-2)(A+6).
\tag{19}
$$
在无穷图 $\omega=1/A$，对应
$f_\infty=\omega^2(1-2\omega)(1+6\omega)$。
因为p已付，该图中omega普通可逆，故与有限A图重合。
所以本篇可在整个原m0图使用有限A，并支付f；
这不是丢掉无穷A的约化点。

写裸 divided jets
$$
V_i(A)=\frac1{i!}\frac{d^i}{dA^i}(1,A,\ldots,A^5)^t.
$$
记
$$
q=-f'/2,\quad s_b=54-24A-12A^2,
$$
$$
r_{13}=6A^2+12A-32,\qquad r_{23}=-4(A+1).
$$
它们来自实际K：
$$
K(V_0,V_2)=f,\quad K(V_1,V_1)=-2f,\quad
K(V_1,V_2)=q,\quad K(V_2,V_2)=s_b,
$$
$$
K(V_0,V_3)=-q,\quad
K(V_1,V_3)=r_{13},\quad K(V_2,V_3)=r_{23}.
\tag{20}
$$
例如 $q'=2s_b+3r_{13}$、$s_b'=6r_{23}$，保divided-jet常数。

前三列的Gram行列式为 $2f^3$。
仅用旧f定义
$$
a_2=-q/f,\qquad
a_1=-(q^2+fr_{13})/(2f^2),
$$
$$
a_0=\{q^3+fq(r_{13}+2s_b)+2r_{23}f^2\}/(2f^3).
$$
于是实际裸向量
$$
N_A=V_3-a_0V_0-a_1V_1-a_2V_2
\tag{21}
$$
恰与 $V_0,V_1,V_2$ 正交。
这些是完整逆矩阵身份，不只在残域定义法向方向。

实际W0/W1/W2与裸前三列有单位三角变化，
W3的最高裸项为 $\gamma_A\lambda^3V_3$。
因此W3对实际前三列的正交投影，准确等于
$$
N_A^{\rm phys}=\gamma_A\lambda^3N_A.
\tag{22}
$$
令 $g_A$ 为(14)的前三坐标，
$G_A$ 为实际前三列的Gram，则
$$
N_A^{\rm phys}
=N_*-(W_0,W_1,W_2)G_A^{-1}g_A,
$$
$$
K_\sigma(N_A^{\rm phys},N_A^{\rm phys})
=\Omega-g_A^tG_A^{-1}g_A.
\tag{23}
$$
$G_A$ 的行列式 $2p^3$ 为旧单位。
(14)、nu²普通来源和(17a)说明(23)的范数也在整个J中为单位：
以 $d_6\det G_5$ 乘(23)后减1，准确费用为
$
E_6+d_6g^t\operatorname{adj}(G_5)g
-d_6(\det G_5)\,g_A^tG_A^{-1}g_A\in J.
\tag{23a}
$
它与B/C的配对仍是明确的 $A+\nu B$，不被错误设为零。

## 6. 真实核的剩余二次及相对坐标，保simple无穷远

令
$$
k(A,T)=K(V_0(A),V_0(T)).
$$
定义完整整数多项式
$$
\begin{aligned}
\mathcal K_A(T)={}&
\frac{f^3}{3}k_{AAA}
+f(q^2+fr_{13})k_A+qf^2k_{AA}\\
&-\{q^3+fq(r_{13}+2s_b)+2r_{23}f^2\}\,k.
\end{aligned}
\tag{24}
$$
这是 $2f^3K(N_A,V_0(T))$。
(21)的三个正交等式给字面的三重因子：
$$
\boxed{\mathcal K_A(T)=(T-A)^3\,\widehat R_A(T),\qquad
\deg_T\widehat R_A\le2.}
\tag{25}
$$
按首一 $(T-A)^3$ 做完整普通除法，系数在 $\mathbb Z[A]$。
式(24)中的 $k_{AAA}/3$ 也是整数多项式。

写
$$
\widehat R_A(T)=\rho_2(A)T^2+\rho_1(A)T+\rho_0(A),
$$
$$
\rho_A=\widehat R_A(A),\qquad
b_A=\widehat R'_A(A),\qquad c_A=\rho_2(A).
$$
由(21)、(25)，
$$
\rho_A=2f^3K(N_A,N_A)
=\frac{2f^3}{\sigma\gamma_A^2\lambda^6}
K_\sigma(N_A^{\rm phys},N_A^{\rm phys}).
\tag{26}
$$
所以rhoA在整个J中有普通逆。
并未反未知二次首项rho2。

对任一真实simple点 $P=[X_P:Y_P]$，令
$$
\ell_A(P)=X_P-AY_P,\qquad Z_P=Y_P/\ell_A(P).
$$
$A\ne P$ 的旧支持正好支付ellA(P)，所以ZP在整个真实图中有定义；
P无穷远时准确 $Z_P=0$。
实际B/C仍有旧单位差 $Z_B-Z_C$。

只用已付rhoA定义完整首一二次
$$
Q_Z(Z)=Z^2+\beta Z+\gamma,\qquad
\beta=b_A/\rho_A,\quad \gamma=c_A/\rho_A.
\tag{27}
$$
齐次(25)和完整原尺度给
$$
Q_Z(Z_P)=
\frac{2f^3\,K_\sigma(N_A^{\rm phys},W_P)}
{\sigma\gamma_A\lambda^3\gamma_P\,\rho_A\,\ell_A(P)^5},
\qquad P=B,C.
\tag{28}
$$
右边由(14)、(22)–(23)是实际原来源加nu的明确倍数。
精确nu0商中两点都是同一个整首一二次的根，保全部允许根，不选嵌入。

为保整个nu²厚度，设实际两费用
$$
e_B=Q_Z(Z_B),\qquad e_C=Q_Z(Z_C).
$$
它们属于 $J+(\nu)$，而不是被宣布在J中为0。
字面
$$
e_s:=Z_B+Z_C+\beta=\frac{e_B-e_C}{Z_B-Z_C},
$$
$$
e_p:=Z_BZ_C-\gamma=Z_Be_s-e_B.
\tag{29}
$$
所有费用都已在(28)给出。
相应
$$
\beta^2-4\gamma
=(Z_B-Z_C)^2-2(Z_B+Z_C)e_s+e_s^2+4e_p.
\tag{30}
$$
因此二次判别式也在整个J中可逆：
若把(30)后四项与平方差之差写成eps，其平方属于J，
则乘 $(Z_B-Z_C)^{-2}[1-\mathrm{eps}(Z_B-Z_C)^{-2}]$
得到普通逆，保全部eps原标签。
这一步不删除二次任何一根或nu厚度。

初始精确nu0位置环境可以用 $Q_Z(Z_B)$ 的自由二基和
$Z_C=-\beta-Z_B$ 表示。
真实源、支持及germ/trace继续取商，不能把其称为整个原图自由二或绝对长度2。

## 7. 原w/r的同核导数给另一条pure-A相容

固定相对变量Z，只在定义K1时保T为原固定点再作A偏导：
$$
K_0(Z)=Z^5 k(A,A+Z^{-1}),
$$
$$
K_1(Z)=Z^5\,k_A(A,T)\big|_{T=A+Z^{-1}}.
\tag{31}
$$
第二式不是对第一式在固定Z下求全导数。

从同一个原K的六行直接有
$$
\boxed{K_0=fZ^3-qZ^2+5Z-(A+1),}
$$
$$
\boxed{K_1=-2fZ^4+qZ^3+r_{13}Z^2+5(A+1)Z-1.}
\tag{32}
$$
例如 $K(V_0,V_4)=5$、$K(V_1,V_4)=5(A+1)$，
与(20)使用的是同一divided-jet约定。

原germ运输的完整一阶配对给
$$
w=\sigma\gamma_A\gamma_B\lambda k_A(A,B_{\rm pos})
+\alpha_1u,\quad
r_{\rm G}=\sigma\gamma_A\gamma_C\lambda k_A(A,C_{\rm pos})
+\alpha_1t.
$$
因此相同alpha1严格抵消。
在整个(5)–(6)恢复像中，准确
$$
\begin{aligned}
&K_1(Z_B)K_0(Z_C)-K_0(Z_B)K_1(Z_C)\\
&\qquad=\frac{w-r_{\rm G}/t}{\lambda}K_0(Z_B)K_0(Z_C)
=\frac{s\nu}{t\lambda}K_0(Z_B)K_0(Z_C).
\end{aligned}
\tag{33}
$$
原未恢复w/r的差另按原P1/E1有限回填。
(33)不倒K0的未知norm；实际u/v已付，公式本身只正乘两个K0值。

对(32)按首一QZ除法，定义全部实际余商
$$
K_0=k_0+k_1Z+Q_ZH_0,\qquad
K_1=l_0+l_1Z+Q_ZH_1.
\tag{34}
$$
余式系数完整为
$$
k_1=f(\beta^2-\gamma)+q\beta+5,\qquad
k_0=\gamma(f\beta+q)-(A+1),
$$
$$
l_1=2f\beta^3-4f\beta\gamma+q\beta^2-q\gamma-r_{13}\beta+5(A+1),
$$
$$
l_0=2f\beta^2\gamma-2f\gamma^2+q\beta\gamma-r_{13}\gamma-1.
\tag{35}
$$
所有分母只是本篇实际付过的rhoA幂。

记 $R_0(Z)=k_0+k_1Z,\ R_1(Z)=l_0+l_1Z$，
$D_A=l_1k_0-l_0k_1$。
(34)逐乘给完整ordinary恒等式
$$
\begin{aligned}
D_A(Z_B-Z_C)={}&K_1(Z_B)K_0(Z_C)-K_0(Z_B)K_1(Z_C)\\
&-e_B\{H_1(Z_B)R_0(Z_C)-H_0(Z_B)R_1(Z_C)\}\\
&-e_C\{R_1(Z_B)H_0(Z_C)-R_0(Z_B)H_1(Z_C)\}\\
&-e_Be_C\{H_1(Z_B)H_0(Z_C)-H_0(Z_B)H_1(Z_C)\}.
\end{aligned}
\tag{36}
$$
所以由(28)、(33)，$D_A$ 有完整的 $J+(\nu)$ 来源。
这里保两模数余商和所有交费用，不能只把两个根代入后声称行列式为零。

## 8. 明确整数pure-A多项式、次数与非零见证

定义整多项式
$$
\begin{aligned}
K_1^\#&=f(b_A^2-c_A\rho_A)+qb_A\rho_A+5\rho_A^2,\\
K_0^\#&=c_A(fb_A+q\rho_A)-(A+1)\rho_A^2,\\
L_1^\#&=2fb_A^3-4fb_Ac_A\rho_A+qb_A^2\rho_A
-qc_A\rho_A^2-r_{13}b_A\rho_A^2+5(A+1)\rho_A^3,\\
L_0^\#&=2fb_A^2c_A-2fc_A^2\rho_A+qb_Ac_A\rho_A
-r_{13}c_A\rho_A^2-\rho_A^3.
\end{aligned}
$$
这些分别是 $\rho_A^2k_1,\rho_A^2k_0,\rho_A^3l_1,\rho_A^3l_0$。
令
$$
\boxed{\mathcal R_A=L_1^\#K_0^\#-L_0^\#K_1^\#
=\rho_A^5 D_A\in\mathbb Z[A].}
\tag{37}
$$
没有倒 $\mathcal R_A$ 或删掉它的未知零面。

原K总次数不超过6。
(24)总次数不超过15，除 $(T-A)^3$ 后
$$
\deg_A\rho_2\le10,\quad \deg_A\rho_1\le11,\quad \deg_A\rho_0\le12.
$$
于是
$$
\deg\rho_A\le12,\quad \deg b_A\le11,\quad \deg c_A\le10.
$$
(37)四个显示因子的次数分别至多26、25、37、36，
故
$$
\deg\mathcal R_A\le62.
\tag{38}
$$
这是全参数次数账，不使用特化后的降次。

在模7、$A=4$ 时，所有实际定义的分母非零。
逐项有
$$
f=5,\ q=6,\ s_b=4,\ r_{13}=0,\ r_{23}=1,\qquad
(a_2,a_1,a_0)=(3,6,6).
$$
由完整同K多项式，
$$
K(N_A,V(T))/(T-A)^3=T^2+2.
$$
因此
$$
\widehat R_A=2f^3(T^2+2)=5T^2+3,\quad
\rho_A=6,\quad b_A=5,\quad c_A=5,
$$
$$
Q_Z=Z^2+2Z+2.
$$
实际K0、K1为
$$
K_0=5Z^3+Z^2+5Z+2,\qquad
K_1=4Z^4+6Z^3+4Z+6.
$$
其完整首一二次余式为
$$
K_0\equiv6Z+6,\qquad K_1\equiv2Z\pmod{Q_Z}.
$$
故
$$
D_A=5,\qquad
\boxed{\mathcal R_A(4)=\rho_A^5D_A=2\ne0\pmod7.}
\tag{39}
$$
(39)是定义环境中的非零见证，不主张该A值满足全部物理源。
它证明明确的(37)非恒零，不选择两个二次根。

## 9. 整个nu²面的平方普通返回与位置范围

由(28)、(33)、(36)和旧 $(Z_B-Z_C)$ 逆，
实际有一个有限普通表达
$$
\mathcal R_A=R_I+\nu R_\nu,\qquad R_I\in J.
\tag{40}
$$
其中每个操作数都已在(8)、(11)、(14)、(23)、(28)、(34)、(36)定义；
原恢复费按下一节返回。
因此整环字面
$$
\boxed{\mathcal R_A^2
=R_I(\mathcal R_A+\nu R_\nu)+\nu^2R_\nu^2\in J.}
\tag{41}
$$
这正是(4)的whole-X0来源。
没有把 $R_I+\nu R_\nu$ 错当成 $R_I$，没有约去nu。

类似地，(28)给两原位置值的平方在J中，
而(29)的和/积费用也只先属于 $J+(\nu)$。
本篇不把这些平方普通来源冒称原首一二次在whole-X0已无误差地成立。

纯A必要基可取
$$
\mathbb Q[A,f^{-1},\rho_A^{-1}]/(\mathcal R_A^2),
$$
它是长度至多124的Artin代数，允许为零。
这仅是实际支撑位置A的必要基。
$\nu=0$ 的两个simple位置随后在完整二次(27)中，
whole-X0则保(28)–(30)、(40)–(41)的所有nil费用。
原trace、尺度、其它位置参数或依赖这些变量的任意局部化，
都不无条件算入124，也不据此宣布整个物理图有限或为空。

## 10. 原低源、真实K尺度和全部未取商费用

本篇所有正式等式首先沿(5)–(6)的五个实际恢复像。
当前差与原标签是994263的完整五条：
$$
b+ct^3=2P_0,\quad
C-C_*=\{(1-2B)(b+ct^3)-E_0\}/(2ct),
$$
$$
\ell-\ell_*=-2\sigma_2(N_0)/(c^2t^4),\quad
r_{\rm G}-tw+s\nu=2\sigma_3(P_1)/(3ct^2),
$$
$$
w-\omega\nu=-\sigma_3(E_1)/(2V)
+c(t-C)(r_{\rm G}-tw+s\nu)/V.
\tag{42}
$$
每一步的D、d、trace及高T3的 $-q$ 都同步随动。
kB逆来自8d8ec完整原证书，使用时保该ordinary逆误差，
不把它作为未付形式符号。

对所有实际有限表达式，单步差按幂差、乘法差和旧逆差定义：
$$
A^r-A_*^r=(A-A_*)\sum_{i=0}^{r-1}A^{r-1-i}A_*^i,
$$
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),
$$
$$
U^{-1}-U_*^{-1}=-(U-U_*)U^{-1}U_*^{-1}.
\tag{43}
$$
(43)用于(8)完整P/N、(17)完整det/adj、(24)的三次除法、
(34)两个首一余商和(37)全部乘子。
它保每个实际操作数，给全部原普通标签，非仅报告商中的等式。

关于真实germ，前三阶单位三角变化的全部系数来自同一
$$
W_A(\epsilon)=
(\gamma_A+\gamma_1\epsilon+\gamma_2\epsilon^2+\cdots)
V(A+\lambda\epsilon+\mu\epsilon^2+\cdots).
$$
$\gamma_A,\lambda$ 原已付，(22)只使用其最高项，
因为前三级的所有低项被同一 $G_A^{-1}$ 精确投影掉。
没有选新曲线或把裸高导数免费替换实际jet。
B/C的原尺度gammaP及不同支撑ellA(P)都在(28)明列。
各射影图保持同K的齐次式(25)，所以simple点无穷远和允许nil全保。

原m商按(43)保为 $m_{\rm raw}$ 标签；
原u尺度依同Gram运输使P/N乘 $u^{-3}$、mean乘 $u^{-2}$，
高系数仍来自同一P/N多项式的有理参数替换。
X以 $\kappa\nu_{\rm raw}^2/u^2$ 返回原平方零标签。
(17)使用 $\sigma^6$ 而非 $\sqrt\sigma$，所以没有未付款的根扩张。

最终(3)、(4)、(41)都是原 $I+(m_{\rm raw},\nu_{\rm raw}^2)$ 范围的普通结论。
旧八even、首一nu三次、必要 $R(t,c)$、de31的pure-t、
其它原高源和真实位置条件始终继续保留。
没有注册或执行新的FIRST；未宣全m0、全X0或全311完成。
