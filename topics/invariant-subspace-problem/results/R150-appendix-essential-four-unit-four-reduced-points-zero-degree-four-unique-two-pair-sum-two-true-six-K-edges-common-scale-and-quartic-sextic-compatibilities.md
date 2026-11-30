# R150：唯一 2+2 总和二面的真实六条 K 边、共同尺度与完整原系数的四次—六次相容

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。  
性质：完整纯证明。数学程序、导入、AST、预试、执行次数均为 0。

## 1. 准确原范围与新增内容

本篇仍只在原 essential-four、rank H4、四个约化活动点与一个孤立零点、四条零点邻边非零、m 非零、唯一 2+2 半权分拆，以及额外整面
$$
\sum_{i=A,B,C,D}U_i-4m_{\rm phys}=0
\tag{1}
$$
内工作。不是原整个四邻图的恒等式。

原权与单位记号为
$$
a+b=c+d_{\rm wt}=\frac12,\qquad
A=ab,\quad B=cd_{\rm wt},\quad h=b-a,\quad k=d_{\rm wt}-c.
$$
全部实际活动点及零点的互异支撑、原 rank 条件和已付支持继续保留。特别不反任一活动边 $K_{ij}$；这些边的零面可以存在于本篇的初始呈示。

准确来源：

- 原五点全部梯度字典，blob **87572107bdd84efa7ee8f70be8fd2535d4c61a30**。
- 总和二完整七值及实际原恢复，blob **4c00165d90364e2dd2f443de877fddaa2ed9e43b**。
- 已刊真实五 P、三 H jet 及全部定义差，canonical **1eadcaa465b01b0b32bbebb42551baf1e2070593**，以下简称五加三稿。
- 配套完整二十四值与实际幅度平方匹配，blob **13d8b31fac962edfda941a5c9f310f5690c4084f**，以下简称幅度稿。

本篇新增的是把尚保留的全部真实 K 边与五个实际尺度接回去。归一 Gram 不再是可任择的六个数：它由同一位置、权及一个已恢复邻值参数明确给定。全部原二十七系数有一个无额外幅度的普通呈示；共同物理尺度保留，另一个相对尺度保整个首一三次。两个 primitive 原高系数组合进一步给关于同一个邻值参数的至多四次和六次必要式。

本篇不排空该面，不声称位置有限，不把任何初始自由环境等同于完整物理商，也不注册或执行新 FIRST。

## 2. 同一点的真实列与邻值恢复误差

选实际射影代表
$$
\mathbf z_i=\mathbf v(P_i),\qquad
\mathbf z_w=\mathbf v(P_w),\qquad
\mathsf u_i=\gamma_i\mathbf z_i,\qquad
\mathsf w=\gamma_w\mathbf z_w.
$$
$\mathbf v(X:Y)=(Y^5,XY^4,\ldots,X^5)^{\mathsf T}$；实际 K 与射影帧同时运输。五个 $\gamma$ 都是原实际尺度单位，不把它们独立设为 1。

置
$$
\kappa_i=K(\mathbf z_i,\mathbf z_w),\qquad
\kappa_{ij}=K(\mathbf z_i,\mathbf z_j).
\tag{2}
$$
因为 $U_i=\gamma_i\gamma_w\kappa_i$ 是当前四邻旧单位，$\kappa_i$ 有原付款。若 U 暂作独立坐标，准确保
$$
E_{U,i}=U_i-\gamma_i\gamma_w\kappa_i,\qquad
\kappa_i\frac{\gamma_i\gamma_w}{U_i}=1-\frac{E_{U,i}}{U_i}.
\tag{3}
$$
没有据此付款 $\kappa_{ij}$。

同一原定义为
$$
G^{\rm phys}_{ij}=K(\mathsf u_i,\mathsf u_j),\qquad
g=\frac{A G^{\rm phys}_{AB}-B G^{\rm phys}_{CD}}2,\qquad
G=G^{\rm phys}/g.
$$
暂保独立 M，并保
$$
u=U/g,\quad J_0=\tau u-M,\quad
v=u/(2M),\quad
T_N=\tau_iN_G(G_{i\bullet}),\quad q_M=M^3+T_N/2.
\tag{4}
$$
实际 $m_{\rm phys}=g(M+J_0)$。g、M、TN 都使用同图既有原付款。

沿五加三稿，记
$$
q=(1,1,-1,-1),\quad e_A=(b,-a,0,0),\quad
e_B=(0,0,d_{\rm wt},-c),\quad
t_*=\frac q3-\frac{e_A}{h}+\frac{e_B}{k}.
$$
令
$$
\nu=v^*=\frac12\mathbf1+\omega_*t_*,
\qquad \omega_*=\Delta_N/T_N.
\tag{5}
$$
本篇的 $\nu_i$ 不是新的自由邻值。若后继把 $\omega$ 作为独立参数，必须保 $T_N\omega-\Delta_N$，并以同一原 H 奇差返回；不得删该定义。

完整恢复差已经普通给定：
$$
e_v:=v-\nu
=\epsilon_\lambda\mathbf1+\epsilon_\mu q+
\frac{\omega\epsilon_r}{h}e_A+\epsilon_\omega t_*.
\tag{6}
$$
其中 $\epsilon_\lambda=J_0/(2M)$，$\epsilon_r=r+1$，
$\epsilon_\omega=-E_\Delta/T_N$，$\epsilon_\mu$ 由五加三稿(9)的完整 Pw/命名面误差给出。所有这些原来源、qM 和四个 Hi 均继续保留。

定义
$$
e_i=U_i-2gM\nu_i=2gM(e_v)_i.
\tag{7}
$$
由半权及(5)，字面
$$
\tau\nu=\frac12,\qquad \sum_i\nu_i=2.
\tag{8}
$$
$\nu_i$ 的原单位也有显示式：
$$
\nu_i\frac{2gM}{U_i}=1-\frac{e_i}{U_i}.
\tag{9}
$$
后文这些 inverse 只按(3)、(9)及旧证明使用；不在裸位置环预删它们的零像。

## 3. 两个真实尺度，全部四活动列的线性恢复

定义同一实际单位
$$
\boxed{
\lambda_{\rm sc}=\frac{2gM}{\gamma_w},\qquad
\eta_{\rm sc}=\frac{\gamma_w}{\lambda_{\rm sc}}.}
\tag{10}
$$
这不是 conic 稿的旧 eta 参数。字面有
$$
\lambda_{\rm sc}\gamma_w=2gM,\qquad
\lambda_{\rm sc}^2\eta_{\rm sc}=2gM,\qquad
\gamma_w=\lambda_{\rm sc}\eta_{\rm sc}.
$$

取
$$
\gamma_i^\circ=\lambda_{\rm sc}\frac{\nu_i}{\kappa_i},\qquad
\delta_i=\gamma_i-\gamma_i^\circ.
$$
全部普通误差准确为
$$
\boxed{
\delta_i=\frac{e_i-E_{U,i}}{\gamma_w\kappa_i}.}
\tag{11}
$$
在实际定义环 $E_{U,i}=0$；在独立坐标环中按(3)保它，不把规范邻值等式当原字面值。

定义同一固定 K 的位置矩阵
$$
\boxed{
\mathbb G_{ij}=
\frac{\nu_i\nu_j\kappa_{ij}}{\kappa_i\kappa_j},
\qquad \mathbb G_{ii}=0.}
\tag{12}
$$
它没有待选的 Gram 参数。零边 $\kappa_{ij}=0$ 完整保留。

若物理 Gram 暂为独立坐标，保
$$
E_{G,ij}=G^{\rm phys}_{ij}-\gamma_i\gamma_j\kappa_{ij}.
$$
令
$$
G_\lambda=G^{\rm phys}/\lambda_{\rm sc}^2,\qquad
\Delta_G=G_\lambda-\mathbb G.
$$
由乘积差，逐边字面
$$
\boxed{
(\Delta_G)_{ij}
=\frac{E_{G,ij}
+\kappa_{ij}(\delta_i\gamma_j+\gamma_i^\circ\delta_j)}
{\lambda_{\rm sc}^2}.}
\tag{13}
$$
对角的原曲线自极定义误差同样保在 E_G 中。因此六条真实边都有完整 ordinary 返回；没有反任何边值、行列式或参数 norm。

## 4. 原 g 定义付款同一位置组合，恢复归一 Gram

置
$$
\boxed{\mathfrak q=A\mathbb G_{AB}-B\mathbb G_{CD}.}
\tag{14}
$$
若 g 的定义暂为独立，保
$$
E_g=2g-A G^{\rm phys}_{AB}+B G^{\rm phys}_{CD}.
$$
则精确
$$
\boxed{
q_g:=\lambda_{\rm sc}^2\mathfrak q-2g
=-E_g-\lambda_{\rm sc}^2
\{A(\Delta_G)_{AB}-B(\Delta_G)_{CD}\}.}
\tag{15}
$$
这条来源只用原实际两内边的同一 g 定义；不是把未知 norm 作为单位。

所以
$$
\mathfrak q\frac{\lambda_{\rm sc}^2}{2g}
=1+\frac{q_g}{2g}.
\tag{16}
$$
它普通付款 $\mathfrak q$ 的整个原像。后继所有 $\mathfrak q^{-1}$ 都由此支付。

在同一个未取商环，以下三条差完整为
$$
\boxed{
\begin{aligned}
G-\frac{2\mathbb G}{\mathfrak q}
&=\frac{\lambda_{\rm sc}^2}{g}\Delta_G
+\frac{q_g}{g\mathfrak q}\mathbb G,\\
M-\frac{\eta_{\rm sc}}{\mathfrak q}
&=\frac{Mq_g}{\lambda_{\rm sc}^2\mathfrak q},\\
g-\frac{\lambda_{\rm sc}^2\mathfrak q}{2}
&=-q_g/2.
\end{aligned}}
\tag{17}
$$
第一式中的 G 仍为同一个实际 $G^{\rm phys}/g$。若另外保自由 G 坐标，置 $E_{\rm norm}=G^{\rm phys}-gG$，则第一式右边准确再减 $E_{\rm norm}/g$，不能只用已约化矩阵。

因此完整真实恢复是
$$
G^\circ=\frac{2\mathbb G}{\mathfrak q},\quad
g^\circ=\frac{\lambda_{\rm sc}^2\mathfrak q}{2},\quad
M^\circ=\frac{\eta_{\rm sc}}{\mathfrak q},\quad
\gamma_i^\circ=\lambda_{\rm sc}\frac{\nu_i}{\kappa_i},\quad
\gamma_w^\circ=\lambda_{\rm sc}\eta_{\rm sc}.
\tag{18}
$$
所有边的恢复均同时进行，不只挑一个非零边定尺度。

## 5. 真实加权节点迹给同一个首一三次尺度

对任意对称零对角矩阵 X，仍用原完整公式定义
$$
D_X=X\operatorname{diag}(a_i),\quad d_X=D_X1,\quad
f_X=\tau d_X/2,
$$
$$
N_X(V)=\frac12\tau[(d_X-f_X)V^2]
-\tau V\,\tau(d_XV)+f_X(\tau V)^2+\frac14\tau(VD_XV).
\tag{19}
$$
N 对 X 一次、对 V 二次。定义齐次三次多项式
$$
\mathfrak T(X)=\tau_iN_X(X_{i\bullet}),\qquad
\boxed{\mathfrak t=\mathfrak T(\mathbb G).}
\tag{20}
$$
这是同一个原加权节点迹，不是新外部 mean。

令 $\mathfrak t_3$ 为 $\mathfrak T$ 的对称三线性极化，按
$$
6\mathfrak t_3(X,Y,Z)=
\mathfrak T(X+Y+Z)-\mathfrak T(X+Y)-\mathfrak T(X+Z)
-\mathfrak T(Y+Z)+\mathfrak T(X)+\mathfrak T(Y)+\mathfrak T(Z)
$$
定义。则完整有限差为
$$
\Delta_{\mathfrak T}:=\mathfrak T(G_\lambda)-\mathfrak t
=3\mathfrak t_3(\mathbb G,\mathbb G,\Delta_G)
+3\mathfrak t_3(\mathbb G,\Delta_G,\Delta_G)
+\mathfrak T(\Delta_G).
\tag{21}
$$
每项至少含一个(13)的原误差。若保第4节的独立 G 坐标，则在(21)及下一式中准确改用
$$
\widetilde G_\lambda=(g/\lambda_{\rm sc}^2)G
=G_\lambda-E_{\rm norm}/\lambda_{\rm sc}^2,\qquad
\widetilde\Delta_G=\Delta_G-E_{\rm norm}/\lambda_{\rm sc}^2.
$$
这只是加入原归一矩阵定义差。第6节实际 H 的极化仍用真实 $G_\lambda$ 与(13)，不能把两者混记。

因为 $T_N=(\lambda_{\rm sc}^2/g)^3\mathfrak T(G_\lambda)$，
以及(10)，字面
$$
\boxed{
q_\eta:=\eta_{\rm sc}^3+4\mathfrak t
=\frac{8g^3}{\lambda_{\rm sc}^6}q_M
-4\Delta_{\mathfrak T}.}
\tag{22}
$$
这保原 qM 的全部 Hi/Ew/J0 来源，不把其缩放另设成假均值。

$\mathfrak t$ 在同一原商中也有普通付款：
$$
\boxed{
\mathfrak t\left(-\frac4{\eta_{\rm sc}^3}\right)
=1-\frac{q_\eta}{\eta_{\rm sc}^3}.}
\tag{23}
$$
只使用已经在(10)付清的实际尺度。没有对 $\mathfrak T$ 的未知多项式头或 norm 取逆。

反向初始尺度关系就是整个首一三次
$$
\eta_{\rm sc}^3+4\mathfrak t=0.
\tag{24}
$$
全部三个共轭及任意参数底环厚度都保留；不选择一个立方根。

## 6. 全部原二十七系数的无幅度位置表达

以同一个实际齐次查询向量 $\mathbf v(X:Y)$ 定义
$$
\rho_i(X:Y)=\frac{K(\mathbf z_i,\mathbf v(X:Y))}{\kappa_i},\quad
V(X:Y)=(\nu_i\rho_i(X:Y))_i,\quad
S_w(X:Y)=K(\mathbf z_w,\mathbf v(X:Y)).
\tag{25}
$$
这些都是实际五次截面，不是任择多项式。$\rho_i(P_w)=1$，而 S_w 在 w 至少二重，曲率进一步为零的整面仍保留。

原完整多项式为
$$
\mathcal P_{\rm phys}=P_\tau(q)+R^3,\quad
\mathcal H_{\rm phys}=N_{G^{\rm phys}}(q)+m_{\rm phys}R^2,
$$
$$
q_i=K(\mathsf u_i,\mathbf v(X:Y)),\qquad
R=K(\mathsf w,\mathbf v(X:Y)).
$$
由(10)–(11)，
$$
q/\lambda_{\rm sc}=V+\mathcal E,\qquad
\mathcal E_i=\frac{\delta_i}{\lambda_{\rm sc}}
K(\mathbf z_i,\mathbf v(X:Y)),\qquad
R=\lambda_{\rm sc}\eta_{\rm sc}S_w.
\tag{26}
$$
若 q 本身另保独立坐标，再加入其实际列定义差除以 $\lambda_{\rm sc}$。

固定 P 的对称三线性极化 p3，并令 $\mathsf B_X=D^2N_X$ 为完整 cross polar，不除以 2。定义
$$
\Delta_P=3p_3(V,V,\mathcal E)+3p_3(V,\mathcal E,\mathcal E)+P(\mathcal E),
$$
$$
\Delta_N=\mathsf B_{\mathbb G}(V,\mathcal E)
+N_{\mathbb G}(\mathcal E)+N_{\Delta_G}(V+\mathcal E).
\tag{27}
$$
它们分别是 $P(V+\mathcal E)-P(V)$ 和
$N_{G_\lambda}(V+\mathcal E)-N_{\mathbb G}(V)$，全部有显示原误差。

实际均值的遗漏项单独保为
$$
\boxed{
\epsilon_m=\frac{m_{\rm phys}}{\lambda_{\rm sc}^2}
-\frac{\eta_{\rm sc}}2
=\frac g{\lambda_{\rm sc}^2}J_0
=\frac{\tau e}{\lambda_{\rm sc}^2}.}
\tag{28}
$$
末式用(7)(8)。不能在独立 M 环提前令它为零。

新的两个纯位置多项式为
$$
\boxed{
\mathscr P=P_\tau(V)-4\mathfrak t\,S_w^3,\qquad
\mathscr H=N_{\mathbb G}(V)-2\mathfrak t\,S_w^2.}
\tag{29}
$$
它们仍分别齐次十五次、十次。全部未取商来源准确为
$$
\boxed{
\begin{aligned}
\mathscr P
&=\lambda_{\rm sc}^{-3}\mathcal P_{\rm phys}
-\Delta_P-q_\eta S_w^3,\\
\mathscr H
&=\lambda_{\rm sc}^{-4}\mathcal H_{\rm phys}
-\Delta_N-\frac{q_\eta}{2}S_w^2
-\epsilon_m\eta_{\rm sc}^2S_w^2.
\end{aligned}}
\tag{30}
$$
特别 H 保留实际 J0 费用和整个 $S_w^2$；P 保整个 $S_w^3$，没有删掉曲率、三次头或原最高系数。

反向直接将(30)乘回旧 $\lambda_{\rm sc}^3,\lambda_{\rm sc}^4$。故在保(6)、物理定义、qM及(21)来源的原理想 $\mathcal J$ 中，
$$
\boxed{
\mathcal J+([\mathcal P_{\rm phys}],[\mathcal H_{\rm phys}])
=\mathcal J+([\mathscr P],[\mathscr H]).}
\tag{31}
$$
方括号指全部十六、十一系数。这里 qeta 已由(22)在 J 内，不是另用一个未经原支付的方程。

(31)全局使用齐次原截面；不需要先倒自极三次 r 的任何系数，也不需要先选幅度稿的 a2 图。

## 7. 其余原 mean、节点与零点来源也同时运输

本篇不以(31)代替其它原条件。所有 D、d、f 随同同一个实际矩阵替换。

记 $E_i(X)$ 为原四活动 mean 的完整二次多项式：
$$
E_i(X)=\tau_jX_{ij}^2-2(D_Xd_X)_i-2(d_X)_i^2+4f_X(d_X)_i.
$$
其精确来源是
$$
E_i(\mathbb G)=\lambda_{\rm sc}^{-4}E_i^{\rm phys}
-\{E_i(\mathbb G+\Delta_G)-E_i(\mathbb G)\}.
\tag{32}
$$
括号是含(13)的有限二次差，不能只替换 Gram 而固定旧 d/f。

令 $b_i=e_i/\lambda_{\rm sc}^2$，则
$$
U_i/\lambda_{\rm sc}^2=\eta_{\rm sc}\nu_i+b_i.
$$
原零点第二矩准确为
$$
\begin{aligned}
E_w^{\rm phys}={}&
\lambda_{\rm sc}^4\eta_{\rm sc}^2(\tau\nu^2-\tfrac12)\\
&+2\lambda_{\rm sc}^2\eta_{\rm sc}
\{\tau(\nu e)-\tau e\}+\tau(e^2)-2(\tau e)^2.
\end{aligned}
\tag{33}
$$
原 Pw 与 Nw 分别按三次极化及(27)对
$\nu+b/\eta_{\rm sc}$ 展开，外因子准确为
$\lambda_{\rm sc}^6\eta_{\rm sc}^3$、
$\lambda_{\rm sc}^6\eta_{\rm sc}^2$，都是已付单位。没有在零点另加自由均值。

完整节点的纯值为
$$
\mathscr C_i=P(\mathbb G_{i\bullet})-4\mathfrak t\,\nu_i^3,\qquad
\mathscr H_i=N_{\mathbb G}(\mathbb G_{i\bullet})-2\mathfrak t\,\nu_i^2.
\tag{34}
$$
设
$$
D_{P,i}=P(\mathbb G_{i\bullet}+(\Delta_G)_{i\bullet})
-P(\mathbb G_{i\bullet}),
$$
$$
D_{N,i}=
\mathsf B_{\mathbb G}(\mathbb G_{i\bullet},(\Delta_G)_{i\bullet})
+N_{\mathbb G}((\Delta_G)_{i\bullet})
+N_{\Delta_G}(\mathbb G_{i\bullet}+(\Delta_G)_{i\bullet}).
$$
前者按与(27)相同的三线性式展开。则逐点普通身份为
$$
\begin{aligned}
\lambda_{\rm sc}^{-6}C_i^{\rm phys}
={}&\mathscr C_i+q_\eta\nu_i^3+D_{P,i}
+3\eta_{\rm sc}^2\nu_i^2b_i+3\eta_{\rm sc}\nu_i b_i^2+b_i^3,\\
\lambda_{\rm sc}^{-6}H_i^{\rm phys}
={}&\mathscr H_i+\tfrac12q_\eta\nu_i^2+D_{N,i}
+\eta_{\rm sc}^2\nu_i b_i+\tfrac12\eta_{\rm sc}b_i^2
+\epsilon_m(\eta_{\rm sc}\nu_i+b_i)^2.
\end{aligned}
\tag{35}
$$
这保全部真实四 Ci、四 Hi、四活动 mean 和零点三值，不只保节点的比值。

原命名面由(8)及(7)准确给
$$
\sum_iU_i-4m_{\rm phys}=\sum_i e_i-4\tau e.
\tag{36}
$$
因此它也随同原恢复返回。所有节点及 mean 仍只在原五点上评价；没有引入外部节点条件。原全部六个 mean 梯度仍按 875 的同一真实五列左逆与这四个活动 mean、原 Ew 双向相接；在(43)恢复后，左逆及其实际尺度均须一同运输，不把四个标量孤立地当成全部原梯度。

若使用原七值而非(32)–(35)作为实现输入，应将七值的每个 G、TN、DeltaN、d/f 按(17)(21)有限替换。特别把 omega 作为独立坐标时，
$$
\mathfrak\Delta=
k^2\frac{N_{\mathbb G}(\mathbb G_C)-N_{\mathbb G}(\mathbb G_D)}{2k}
-h^2\frac{N_{\mathbb G}(\mathbb G_A)-N_{\mathbb G}(\mathbb G_B)}{2h}
$$
给恢复行 $\mathfrak t\,\omega-\mathfrak\Delta$；在准确恢复商中，它是原 $T_N\omega-\Delta_N$ 乘 $\mathfrak q^3/8$。未取商的差由(17)(21)同一个三次有限差给出。不能删除这条实际邻值恢复关系。

## 8. 两个真正低次的高系数相容：至多四次与六次

这一节只在幅度稿已保的完整 a2 图覆盖上写两个短式。前面(29)–(31)不依赖该选择。

取零点局部参数 T，写
$$
S_w(T)=T^2r(T),\qquad
r=a_0+a_1T+a_2T^2+a_3T^3.
$$
有限图 a2=5；反向图 a2=-1-7s²，其零面通过原 s 单位回有限图。曲率 a0、a1、a3 和反向全部 nil 厚度仍保。以下只用幅度稿已经给出的 a2 单位图。

记 $p_j=[T^j]r^3,\ h_j=[T^j]r^2$。两个字面 primitive 行是
$$
\ell_P(p)=
\frac{p_6-(2a_1/a_2)p_7+(2a_1^2/a_2^2-a_0/a_2)p_8}{a_2^3}=1,
$$
$$
\ell_H(h)=\frac{h_4-(a_1/a_2)h_5}{a_2^2}=1.
\tag{37}
$$
不除 a3 或任何新高次头。

定义同一点的实际两个系数值
$$
\alpha_*=-\ell_P\bigl(\operatorname{quo}_{T^6}(4P(V))\bigr),\qquad
\beta_{\mathbb G}=-\ell_H\bigl(\operatorname{quo}_{T^4}N_{\mathbb G}(V)\bigr).
\tag{38}
$$
alpha* 与幅度稿同值；betaG 使用本篇已经由真实 K 定义的矩阵，不是另选 N。

由(29)(37)，普通返回为
$$
\boxed{
\begin{aligned}
F_6&:=\beta_{\mathbb G}+2\mathfrak t
=-\ell_H(\operatorname{quo}_{T^4}\mathscr H),\\
F_4&:=\alpha_*-8\beta_{\mathbb G}\\
&=-\ell_P(\operatorname{quo}_{T^6}(4\mathscr P))
+8\ell_H(\operatorname{quo}_{T^4}\mathscr H).
\end{aligned}}
\tag{39}
$$
两式均是原全系数的显示组合，不是从任意自由 Gram 矩阵推出的附加假设。

固定位置、原权、h/k，并把同一个 omega 保为带恢复行的变量时，
$$
\deg_\omega\nu_i\le1,\quad
\deg_\omega\mathbb G_{ij}\le2,\quad
\deg_\omega\mathfrak t\le6,\quad
\deg_\omega\alpha_*\le3,\quad
\deg_\omega\beta_{\mathbb G}\le4.
$$
因此
$$
\boxed{\deg_\omega F_4\le4,\qquad \deg_\omega F_6\le6.}
\tag{40}
$$
这是可逐项复核的次数界：N 对 Gram 一次、对活动元二次；节点迹对 Gram 三次。没有付款这两个多项式的首项，没有把次数降低时的整面删除，也没有声称它们独立、互素或排空任何位置。

更普遍，(29)所有二十七系数对 omega 均至多六次；四个(32)纯活动 mean 至多四次。(34)尚未除邻值的节点，其直接次数界分别为 $\deg_\omega\mathscr C_i\le9$、$\deg_\omega\mathscr H_i\le8$。只有使用(7)的真实 $\nu_i$ 单位付款后，才有等价归一
$$
\frac{\mathscr C_i}{\nu_i^3}
=P\!\left(\left(\nu_j\frac{\kappa_{ij}}{\kappa_i\kappa_j}\right)_j\right)-4\mathfrak t,
\qquad
\frac{\mathscr H_i}{\nu_i^2}
=N_{\mathbb G}\!\left(\left(\nu_j\frac{\kappa_{ij}}{\kappa_i\kappa_j}\right)_j\right)-2\mathfrak t.
$$
这两种归一节点才均至多六次；原未归一节点仍按(34)(35)及(7)保全部普通费用。位置与权的其它变量及全部原支持仍在底环中，不据此宣称全局有限。

为对齐旧幅度接口，在(17)的恢复商中，
$$
N_G=\frac2{\mathfrak q}N_{\mathbb G},\quad
T_N=\frac8{\mathfrak q^3}\mathfrak t,\quad
\beta_*=\frac2{\mathfrak q}\beta_{\mathbb G}.
$$
故旧
$\Gamma_*=T_N\alpha_*^2+32\beta_*^3$
准确变成
$$
\boxed{
\Gamma_*=\frac8{\mathfrak q^3}
\{\mathfrak t F_4(\alpha_*+8\beta_{\mathbb G})
+32\beta_{\mathbb G}^2F_6\}.}
\tag{41}
$$
未商时再保(17)的 N 线性差及(21)的三次差。这说明本篇从同一个真实六边/尺度增加了相容，不把旧 Gamma 的裸范数当足以逆推所有原系数。

## 9. 完整反向物理恢复与初始尺度环境

可以采用如下纯参数输入：原两半权块、真实五个射影点、同一个 omega、矩阵(12)、全部旧恢复和支持的实际像，以及(29)的全部系数和其它原 mean/节点来源。此时(16)(23)支付 qfrak、tfrak 的原像；不能把这些付款转成裸参数环的处处可逆断言。

在保这些来源的基环上，先添整个
$$
\mathcal B[\eta_{\rm sc},\lambda_{\rm sc},\lambda_{\rm sc}^{-1}]
/(\eta_{\rm sc}^3+4\mathfrak t).
\tag{42}
$$
仅这个初始尺度扩张在
$\mathcal B[\lambda_{\rm sc},\lambda_{\rm sc}^{-1}]$
上自由秩三，基为 1、eta、eta²。因为 tfrak 已由原源支付，eta 的逆由
$-\eta^2/(4\mathfrak t)$ 普通给出。

按(18)恢复全部五个实际尺度，并取实际向量
$$
\boxed{
\mathsf u_i=\lambda_{\rm sc}\frac{\nu_i}{\kappa_i}\mathbf z_i,\qquad
\mathsf w=\lambda_{\rm sc}\eta_{\rm sc}\mathbf z_w.}
\tag{43}
$$
字面得到
$$
G^{\rm phys}=\lambda_{\rm sc}^2\mathbb G,\qquad
U_i=\lambda_{\rm sc}^2\eta_{\rm sc}\nu_i,\qquad
m_{\rm phys}=\lambda_{\rm sc}^2\eta_{\rm sc}/2,
$$
以及(18)的真实 g/M、(1)命名面。反向字面有
$$
J_0^\circ=0,\qquad
T_N^\circ=8\mathfrak t/\mathfrak q^3,\qquad
q_M^\circ=q_\eta/\mathfrak q^3.
$$
全部六条 K 边同时满足，不以某一条边定号或选择平方根。

原 D/d/f、节点和均值由(19)(32)–(35)回填；原全二十七系数由(30)反向回填。任何其它 rank/支持条件仍须施于这些同一实际列，不能省略。实际后继商不自动自由、非零或有限，不把(42)的三生成元当作原 ISP 的长度。

原 omega*=DeltaN/TN 若保为定义而非独立坐标，(43)中仍用该定义值；若改为 omega 变量，必须同步保第7节末的实际恢复行。两种呈示用已付 T_N 或 tfrak 的有限普通乘子相接，不产生自由邻值。

## 10. 两图、实际代表、全厚度与使用边界

(25)(29)先以齐次截面定义，故保所有原无穷远。更换活动代表
$\mathbf z_i\mapsto c_i\mathbf z_i$ 时，rho、Gcal、qfrak、tfrak 字面不变，实际 gamma_i 乘 $c_i^{-1}$。

更换零点代表 $\mathbf z_w\mapsto c_w\mathbf z_w$，而齐次查询向量暂固定时，
$$
\rho\mapsto c_w^{-1}\rho,\quad
\mathbb G\mapsto c_w^{-2}\mathbb G,\quad
\mathfrak q\mapsto c_w^{-2}\mathfrak q,\quad
\mathfrak t\mapsto c_w^{-6}\mathfrak t,
$$
$$
\lambda_{\rm sc}\mapsto c_w\lambda_{\rm sc},\quad
\eta_{\rm sc}\mapsto c_w^{-2}\eta_{\rm sc},\quad
S_w\mapsto c_w S_w.
$$
于是 $\mathscr P,\mathscr H$ 分别乘 $c_w^{-3},c_w^{-4}$，(24)乘 $c_w^{-6}$；(30)的实际多项式不变。若射影查询坐标也改变，则同时施实际 Sym5、Sym15、Sym10 的可逆系数变换和同一 K，不能移动点后继续用旧数值核。

所有定义、矩阵恢复、平方/立方差及三线性式均在交换 QQ 环中成立，允许任意 nil。新 inverse 只按(3)(9)(16)(23)的原证书使用；若回到加入 inverse 之前的呈示，有限幂差把每个逆误差清回原理想。

若原权或 conic 参数另外恢复，则对每个原 P/N/mean 多项式同步替换权、G、D/d/f、TN 和实际列，用固定逐变量有限差商回返，不只替换某个看起来相同的规范值。全部(7)(11)(13)(15)(21)(28)(30)(35)正是这一步可复用的明确普通标签。

本篇真正的新入口是：真实六边把归一 Gram 固定为(17)，完整原高系数转成(29)，并给(39)的真实四次—六次相容。它保全部未付头和共轭、曲率和最高项零面；未运行、未准备或重开任何 K0 PID、S960、其它冻结尾或新数学目标。
