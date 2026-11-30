# R150：全单位3+1+1单基边零图中曲率零面的完整普通排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**完整纯证明；零数学程序、零导入、零试算。** 本篇在原外均值 essential-four、rank H5、准确全单位支撑 $3A+B+C$ 中，证明
$$
\boxed{1\in (I_{311},u,p)\,\mathscr R[v^{-1}].}
\tag{1}
$$
因此在准确的 $u=0,\ v$ 可逆原图内，$p$ 是普通意义的单位。交换两个真实 simple 点，还给
$$
1\in (I_{311},v,p)\,\mathscr R[u^{-1}].
\tag{2}
$$
本篇没有排空这两个开图，没有把 $p$ 付到一般图，也没有使用 $u=v=0$ 的任何条件单位或该面待处理的 $\eta$ 纤维。

新的原来源是 $P_0$ 的两个完整权分量，以及这两个分量中不同的原 $P/N$/mean 组合。真实曲率的 $0,\infty$ 双厚度、所有局部尺度和各次专门化误差均保留。

## 1. 原模型与仅用 $v$ 的单位缩放

沿用：

- [本3+1+1原十五源与首一六维环境](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**；
- [真实三基边普通覆盖与曲率双厚度](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-base-edge-ideal-and-curvature-thickness-cover.md)，blob **1303ea2658629d83f2a7c34c532038f690034524**；
- [固定原核与长度三 curve-jet](R150-appendix-classification-of-isotropic-length-three-curve-jets.md)，blob **303ee02c675847995792a0c174d2312b88bd181c**。

同一个原代数、trace 和实际 Gram 为
$$
\mathcal A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad \tau=(a,0,\kappa;b;c),\quad a+b+c=1,
$$
$$
G=
\begin{pmatrix}
0&0&p&u&v\\
0&-2p&q&w&r\\
p&q&s&h&j\\
u&w&h&0&\ell\\
v&r&j&\ell&0
\end{pmatrix},
\qquad \kappa,b,c\in\mathscr R^\times.
\tag{3}
$$
$p,q,s$ 都是三重点的真实 Gram jet；$a$ 可以为零。

只在本篇指定的 $D(v)$ 上，把整个已有 $G$ 乘旧单位
$\sigma=v_{\rm old}^{-1}$。这把 $v$ 变成1，不改变 trace。
它是同一个物理 $K$ 的单位倍数，**没有**取 $\sqrt v$，没有选择另一条曲线。相应
$$
D_{\rm new}=\sigma D_{\rm old},\quad
d_{\rm new}=\sigma d_{\rm old},\quad
F_{\rm new}=\sigma F_{\rm old},\quad
T_{i,\rm new}=\sigma T_{i,\rm old}.
$$
由完整形式直接得
$$
P_{i,\rm new}=\sigma^3P_{i,\rm old},\qquad
N_{i,\rm new}=\sigma^3N_{i,\rm old},\qquad
E_{i,\rm new}=\sigma^2E_{i,\rm old}.
\tag{4}
$$
以下所有字母指这组规范坐标；每个来源仍是同一个旧来源的已付单位倍数。

先在准确 $p=u=0,\ v=1$ 商工作。此时
$$
\begin{aligned}
T_0&=e_C=(0;0;1),&
T_1&=(q\epsilon^2;w;r),\\
T_2&=(q\epsilon+s\epsilon^2;h;j),&
T_B&=(w\epsilon+h\epsilon^2;0;\ell),\\
T_C&=(1+r\epsilon+j\epsilon^2;\ell;0).
\end{aligned}
\tag{5}
$$
仍保完整
$$
d=(c+\nu\epsilon+d_2\epsilon^2;B_0;C_0),
$$
$$
\begin{aligned}
\nu&=\kappa q+bw+cr,&d_2&=\kappa s+bh+cj,\\
B_0&=\kappa h+c\ell,&C_0&=a+\kappa j+b\ell,\\
2F&=ac+\kappa d_2+bB_0+cC_0.
\end{aligned}
\tag{6}
$$
完整原 $P,N,E$ 沿用首引文的(8)–(13)，特别 $N_1=B_N(T_0,T_1)$，
$P_2=DP(T_0)[T_2]+\tfrac12D^2P(T_0)[T_1,T_1]$。
本篇不把 $F,\nu,r,\ell$ 预先当单位。

## 2. 真实参数变化的全部低 jet 误差

为给后面的几何付款保留原尺度，先写一次未取 $p,u$ 商的真实换元。
在有限 $A$ 图，令
$$
V(z)=(1,z,\ldots,z^5)^{\mathsf T},\qquad
z=\alpha+\lambda\epsilon+\mu\epsilon^2+O(\epsilon^3),
$$
$$
X_A(\epsilon)=(\gamma+\gamma_1\epsilon+\gamma_2\epsilon^2+\cdots)V(z),
\qquad X_B=\gamma_BV(\xi).
$$
$\gamma,\gamma_B,\lambda$ 都是原 $L$ 或合法参数提供的旧单位。
固定
$$
k(\alpha,\xi)=K(V(\alpha),V(\xi))
=-(\alpha-\xi)^2Q(\alpha,\xi),
$$
$$
Q(\alpha,\xi)
=(\xi+1)\alpha^3-(3\xi^2+3\xi+5)\alpha^2
+(\xi^3-3\xi^2+22\xi)\alpha+\xi^3-5\xi^2.
\tag{7}
$$
三个裸曲线量为
$$
f(\alpha)=\alpha^2(\alpha-2)(\alpha+6),\quad
q_{\rm b}(\alpha)=-\frac12f'(\alpha),\quad
s_{\rm b}(\alpha)=54-24\alpha-12\alpha^2.
$$
置
$$
\alpha_1=\gamma_1/\gamma,\quad \alpha_2=\gamma_2/\gamma,\quad
\theta=\mu/\lambda,\quad \beta_A=\theta+\alpha_1,
$$
$$
\theta_q=2\theta+\alpha_1,\quad
\theta_s=2(\alpha_2+\theta\beta_A),\quad
\theta_h=\alpha_2-\alpha_1\beta_A.
$$
直接由两次 divided jet 得到字面身份
$$
\begin{aligned}
p&=\sigma\gamma^2\lambda^2f,\\
q&=\sigma\gamma^2\lambda^3q_{\rm b}-\theta_qp,\\
s&=\sigma\gamma^2\lambda^4s_{\rm b}+2\beta_Aq+\theta_sp,\\
w&=\sigma\gamma\gamma_B\lambda k_\alpha+\alpha_1u,\\
h&=\sigma\gamma\gamma_B\lambda^2 k_{\alpha\alpha}/2
+\beta_Aw+\theta_hu.
\end{aligned}
\tag{8}
$$
因此
$$
\begin{aligned}
sw-2qh={}&
\sigma^2\gamma^3\gamma_B\lambda^5
(s_{\rm b}k_\alpha-q_{\rm b}k_{\alpha\alpha})\\
&+p\{\theta_sw+\sigma\gamma\gamma_B\lambda^2
\theta_q k_{\alpha\alpha}\}\\
&+u\{\sigma\gamma^2\lambda^4\alpha_1s_{\rm b}-2q\theta_h\}.
\end{aligned}
\tag{9}
$$
(8)–(9) 中所有逆都是旧尺度逆。它们同时给出后面使用裸曲率时的全部 $p,u$ 误差，不把比值不变量当成无误差代换。

在无穷远图使用
$V_\infty(\omega)=(\omega^5,\ldots,1)^{\mathsf T}$；
同样的 divided-jet 展开给(8)–(9)，只将裸曲线函数换成该图的真实函数。

## 3. 在整个 $p=u=0$ 几何商中，$w$ 为单位

本节只用真实曲线、不同支撑和旧尺度，不用任何权分量。

曲率 section 是
$$
X^2Y^2(X-2Y)(X+6Y).
\tag{10}
$$
有限图的 $f$ 和无穷远图的
$$
f_\infty(\omega)=\omega^2(1-2\omega)(1+6\omega)
$$
均由(8)的已付单位缩放给出。先逐个准确位置面返回
$1\in(p,u,w,\text{位置因子})$，再合并厚度。

在有限位置 $\alpha=0,2,-6$，若 $B=\infty$，原核为
$k(\alpha,\infty)=-(1+\alpha)$，分别是 $-1,-3,5$；
故该闭面由 $u$ 普通排空。有限 $B=\xi$ 时，$\alpha-\xi$ 是旧不同支撑单位。

### 3.1 $\alpha=0$

原 $u$ 给
$Q(0,\xi)=\xi^2(\xi-5)$；$\xi$ 旧付，故 $\xi-5$ 有原来源。
并且
$$
Q_\alpha(0,\xi)-160=(\xi-5)(\xi^2+2\xi+32).
$$
在 $Q=0$ 上 $k_\alpha=-\xi^2Q_\alpha$，故在该整面上
$k_\alpha$ 为单位，准确常数值为 $-4000$。
(8) 把它返回原 $w$。

### 3.2 $\alpha=2$

由
$$
Q(2,\xi)=(\xi-2)H_2(\xi),\qquad
H_2=3\xi^2-17\xi+6,
$$
原 $u$ 返回完整 $H_2$，没有选二次根。字面长除法为
$$
Q_\alpha(2,\xi)=\left(\frac{\xi}{3}-\frac{28}{9}\right)H_2
-\frac89(37\xi-12).
$$
令 $L_2=37\xi-12$，有完整整数身份
$$
37^2H_2-(3L_2-557)L_2=1098.
\tag{11}
$$
因此 $Q_\alpha$、进而 $k_\alpha,w$ 在整个 $H_2$ 商中为单位。

### 3.3 $\alpha=-6$

这次
$$
Q(-6,\xi)=-(\xi+6)H_{-6}(\xi),\qquad
H_{-6}=5\xi^2+65\xi+66,
$$
$$
Q_\alpha(-6,\xi)=\left(\frac{\xi}{5}+4\right)H_{-6}
-\frac85(67\xi+60).
$$
令 $L_{-6}=67\xi+60$，则
$$
67^2H_{-6}-(5L_{-6}+3755)L_{-6}=52974.
\tag{12}
$$
同样支付整个原二次商上的 $w$。

### 3.4 $\alpha=\infty$

两个支撑不同使 $B$ 可用有限坐标。固定原矩阵的末两行给
$$
K(e_5,V(\xi))=-(1+\xi),\qquad
K(e_4,V(\xi))=5(1+\xi+\xi^2).
$$
原 $u$ 返回 $\xi+1$，第一 jet 配对返回常数5，故 $w$ 为单位。

### 3.5 两个双厚度和全部射影图

设 $J=(p,u,w)$。若在 $\alpha=0$ 面有
$1=A+\alpha B$、$A\in J$，则
$$
1=A(1+\alpha B)+\alpha^2B^2.
\tag{13}
$$
这保留该曲率的平方厚度。无穷远 $\omega=0$ 同理。
把(13)与 $\alpha=2,-6$ 两个返回相乘，唯一非 $J$ 项含
$\alpha^2(\alpha-2)(\alpha+6)$，由(8)进入 $J$。
无穷远图用 $\omega^2(1-2\omega)(1+6\omega)$ 完全同样。

涉及有限坐标逆时，先清真实有限分母；其零面已有上述 ordinary 返回。
若 $f^N\in J$ 且 $1=A+fB$、$A\in J$，使用
$$
1=A\sum_{i=0}^{N-1}(fB)^i+(fB)^N
\tag{14}
$$
即可拼回。标准射影图的有限覆盖亦按原三边稿§4的有限幂展开拼合。
因此本节得到完整、含全部幂零厚度的几何身份
$$
\boxed{1\in(p,u,w).}
\tag{15}
$$
即 $w$ 在整个准确 $p=u=0$ 原几何商中付款。这里只付这个条件范围。

## 4. 两个进一步的真实几何单位理想

### 4.1 整个实际三 jet 不会同时消去

有限 $A$ 图有一个完整整数身份
$$
\boxed{
864=16s_{\rm b}
+(\alpha+2)(16-14\alpha-3\alpha^2)q_{\rm b}
-2(\alpha+2)(3\alpha+11)f.}
\tag{16}
$$
例如先用
$192\alpha=(16-14\alpha-3\alpha^2)q_{\rm b}-2(3\alpha+11)f$，
再用 $54=s_{\rm b}+12\alpha(\alpha+2)$，便得(16)。
由(8)的三角单位变换，(16)返回
$$
(p,q,s)=(1)
\tag{17}
$$
于该有限图。

在 $\omega=0$ 上，裸 $p,q$ 均为0，裸第二 jet 的自配对为
$K(e_3,e_3)=-8$。因此 $(p,q,s,\omega)=(1)$。
在 $D(\omega)$ 上有限图(16)给返回，清分母并用(14)拼合，
得到完整射影原图的(17)。

### 4.2 再给 $q$ 付款后，$sw-2qh$ 是原几何单位

现在仅加 $q$ 可逆。在 $p=0$ 上(8)给
$q_{\rm b}$ 可逆；有限图中
$q_{\rm b}=-2\alpha(\alpha^2+3\alpha-6)$，故 $\alpha$ 可逆。
无穷远图有
$q_{{\rm b},\infty}=-\omega(1+6\omega-24\omega^2)$，
故 $\omega$ 也在该图付款。因此可回到有限 $A$ 图，且完整曲率关系为
$$
(\alpha-2)(\alpha+6)=0.
\tag{18}
$$
两因子相差旧有理单位8，保留整个两个分量。没有删未知 nil 或选择某个 simple 二次根。

若 $B=\infty$，原 $u$ 与
$$
(\alpha-2)(\alpha+6)=(\alpha+1)(\alpha+3)-15
$$
给 ordinary 矛盾。于是可用有限 $\xi$；其零面拼回仍由(14)。

令 $d_\alpha=\alpha-\xi$。从完整核微分，未经取 $Q$ 商有
$$
\begin{aligned}
s_{\rm b}k_\alpha-q_{\rm b}k_{\alpha\alpha}
={}&2(q_{\rm b}-d_\alpha s_{\rm b})Q\\
&+d_\alpha\{(4q_{\rm b}-d_\alpha s_{\rm b})Q_\alpha
+d_\alpha q_{\rm b}Q_{\alpha\alpha}\}.
\end{aligned}
\tag{19}
$$
所以第一行明确是原 $u$ 的已付倍数。

在 $\alpha=2$，$q_{\rm b}=-16,s_{\rm b}=-42$。记(19)花括号为 $T_2$，
完整除法给
$$
T_2=\frac{-126\xi^2+948\xi+2816}{9}H_2
+\frac{16}{9}(2983\xi-1182).
\tag{20}
$$
设 $M_2=2983\xi-1182$，有
$$
2983^2H_2-(3M_2-43619)M_2=-2359296.
\tag{21}
$$
因此 $T_2$ 在整个 $H_2$ 商中是单位。

在 $\alpha=-6$，$q_{\rm b}=144,s_{\rm b}=-234$，相应花括号满足
$$
T_{-6}=
\frac{-1170\xi^2-23220\xi+42624}{25}H_{-6}
-\frac{144}{25}(31835\xi+36786).
\tag{22}
$$
置 $M_{-6}=31835\xi+36786$，则
$$
31835^2H_{-6}-(5M_{-6}+1701415)M_{-6}=C_-,
$$
$$
C_-=5\cdot36786^2-65\cdot31835\cdot36786+66\cdot31835^2
\equiv3\pmod7.
\tag{23}
$$
这个非零有理常数有普通逆，故整个 $H_{-6}$ 商的 $T_{-6}$ 也为单位。

$d_\alpha$ 是旧不同支撑单位。结合(9)、(18)–(23)的完整普通返回，得到
$$
\boxed{sw-2qh\text{ 在 }p=u=0,\ q\text{ 可逆的原几何商中为单位。}}
\tag{24}
$$
这不是自由 Gram 的性质。两相邻 jet 的原参数修正、$L$ 修正都由(9)支付。

## 5. 原 $P_0$ 的两个完整权分量

在(5)的准确商中，直接有
$$
\boxed{
P_0=c(c-1)(c-\tfrac12),\quad
E_0=c(1-2c-2C_0+4F),\quad
N_0=c(c-\tfrac12)(F-C_0).}
\tag{25}
$$
$c$ 是原 simple 权单位。因而原 $P_0$ 给
$(c-1)(c-\tfrac12)=0$，并且两因子差为旧有理单位。
以下分别在两个整系数商中返回1；§8再给未取权商的乘法合并。
这里没有用 radical 或只列两个数值解。

## 6. 整个 $c=\tfrac12$ 面

此时 $a=\tfrac12-b$。由完整(6)与原 $N_1$，有准确身份
$$
E_0=2F-C_0=\kappa^2s+2\kappa bh,
$$
$$
\boxed{N_1=\frac{2\nu-r}{4}E_0-\frac{\kappa bwh}{2}.}
\tag{26}
$$
后式保留全部 $E_0$ 项。由(15)和旧 $\kappa,b$，得到实际普通返回
$$
h=\frac{(2\nu-r)E_0/2-2N_1}{\kappa bw},
\qquad
s=\frac{E_0-2\kappa bh}{\kappa^2}.
\tag{27}
$$

完整两个 simple mean 为
$$
E_B=\kappa w(w-2\nu)
+\kappa h(4F-1-2\ell)-2\kappa^2h^2+\ell E_0,
$$
$$
E_C=\kappa r(r-2\nu)-2\kappa^2s
-2\kappa bh(1+\ell)+2C_0E_0.
\tag{28}
$$
没有删掉内部 $D$ 项或 $w\nu,r\nu$ 交项。令
$$
e_\nu=\nu-\frac w2
=\frac{\kappa h(4F-1-2\ell)-2\kappa^2h^2+\ell E_0-E_B}
{2\kappa w}.
\tag{29}
$$
这是原源的普通组合，不把 $\nu$ 设成新单位。

完整第二最高系数是
$$
P_2=\frac32\left\{(\nu-r/2)^2-\frac b2w^2\right\}.
$$
因此若 $\delta=r-w$，则
$$
M:=\delta^2-2bw^2
=\frac83P_2-4e_\nu(w-r+e_\nu),
\tag{30}
$$
$$
r\delta=
\frac{E_C+2\kappa r e_\nu+2\kappa^2s
+2\kappa bh(1+\ell)-2C_0E_0}{\kappa}.
\tag{31}
$$
两右边均已有原普通来源。无需倒 $\delta$，直接用
$$
\boxed{
r=\frac{\delta(r\delta)-rM}{2bw^2}.}
\tag{32}
$$
随后
$$
1-2b=\frac{M-r^2+2rw}{w^2},
\qquad
q=\frac{e_\nu+(\tfrac12-b)w-r/2}{\kappa}
\tag{33}
$$
也分别有原普通来源。连同(27)，准确得到 $q=s=0$，而 $p=0$ 是当前面。
完整原几何单位理想(17)遂返回1。

本支只使用 $N_1,E_0,E_B,E_C,P_2$ 及实际几何付款；
$F,\ell,r,\delta$ 都没有作为先验单位被倒掉。

## 7. 整个 $c=1$ 面

此时 $a=-b$。由完整 $P_1$ 和(6)、(25)直接得到
$$
\boxed{
\kappa q+bw=\frac23P_1,\qquad
\kappa^2s+2\kappa bh=2(F-C_0)=4N_0.}
\tag{34}
$$
第一式与旧 $b,\kappa,w$ 支付 $q$ 在此整面上的逆，保原误差。例如
$$
q\left(-\frac{\kappa}{bw}\right)
=1-\frac{2P_1}{3bw}.
\tag{35}
$$
第二式和第一式有更短的完整组合：
$$
\boxed{
\kappa^2(sw-2qh)
=4wN_0-\frac{4\kappa h}{3}P_1.}
\tag{36}
$$
因此原 $sw-2qh$ 有 ordinary 零来源；这与(24)的整个物理单位身份矛盾。
本支得到1，没有再使用新的高 jet，没有倒 $\ell,F,h$，
也没有用 $u=v=0$ 的任何单位。

## 8. 全部权厚度、原低源误差与回到未规范原图

令
$$
J=(I_{311},u,p)\mathscr R[v^{-1}].
$$
第6节和第7节给出的全部式子都是在准确权商中的普通返回。
把它们分别按同一原参数展开，可写
$$
1=A_{1/2}+(c-\tfrac12)B_{1/2},\qquad
1=A_1+(c-1)B_1,\qquad A_{1/2},A_1\in J.
$$
两式相乘；唯一不显含 $J$ 的项为
$(c-\tfrac12)(c-1)B_{1/2}B_1$，由(25)和旧 $c$ 逆进入 $J$。
这就给(1)，没有删除任何权幂零厚度。

为明确上述专门化保留原误差：对任何原有限表达式 $R$，
按顺序令 $p=0,u=0$，再令 $c=c_*$、$a=1-b-c_*$。
每一步都使用有限差商
$$
X^n-Y^n=(X-Y)\sum_{j=0}^{n-1}X^{n-1-j}Y^j.
\tag{37}
$$
故实际 $R$ 与本稿所用的专门化值之差，逐项属于
$(p,u,c-c_*)$，乘子由(37)给出。
这里同时替换完整 $T_i,D,d,F$，没有只替换 $T_0$ 而漏掉算子或梯度的低项。

若某个表达式含旧单位分母，则使用准确规则
$$
\frac A d-\frac{A_*}{d_*}
=\frac{d_*(A-A_*)-A_*(d-d_*)}{dd_*}.
\tag{38}
$$
本稿各专门化分母仍是已付旧单位；新条件单位 $w,q$ 的逆
由(11)–(15)、(35)的普通逆误差提供。
(8)–(9)另外明确保留了实际原尺度、局部参数和 $L$ 所致的全部
$p,u$ 误差。射影图分母与两个曲率平方厚度则已在(13)–(14)回填。

最后把(4)的单位尺度乘回。所得仍是同一个未约化原图的普通身份，
只在原来声明的 $D(v)$ 中使用 $v$ 的逆。若写回不局部化的环，
清掉实际有限 $v$ 分母便得到某个有限 $N$ 的
$v^N\in(I_{311},u,p)$；本篇没有把这个指数或其零面删除。

交换 $B,C$ 的真实标号，同时交换 $(b,c),(u,v),(w,r),(h,j)$，
全部来源、实际不同支撑和尺度都按原定义运输，给(2)。

## 9. 已付范围与仍开的来源

本篇新增的是两个明确开图上的 $p$ 付款：
$$
u=0,\ v\in\mathscr R^\times\ \Longrightarrow\ p\in\mathscr R^\times,
\qquad
v=0,\ u\in\mathscr R^\times\ \Longrightarrow\ p\in\mathscr R^\times
$$
（均在相应原条件商中理解）。

它没有处理这些图中 $p\ne0$ 的剩余原方程，没有处理一般
$u,v$ 同时非零图，也没有改变 $u=v=0$ 的必要 $\eta$ 覆盖和未知纤维。
原所有十六最高、十一二阶、完整 mean、真实固定 $K$ 和位置相容继续保留。
没有启动任何数学程序，也没有重跑旧冻结尾或已经完成的首次目标。
