# R150：整个曲率零311的三重trace半权面普通排除与二次恢复的moment范数单位

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01 UTC。  
性质：纯手证明；数学程序、import、AST、pilot、因式程序及新FIRST次数均为0。

## 1. 准确范围和新增结论

$I$ 为原 essential-four、rank $H_5$、同一 $L$ 为单位、
实际支撑 $3A+B+C$ 的完整普通理想。
全部原 $P_{0,\ldots,15}$、$N_{0,\ldots,10}$、五mean、
实际固定 $K$、三重germ、两个有序simple点与所有尺度继续保留。

本篇仅在原曲率零图
$$
J_p=I+(p)
$$
内工作。$a$ 是三重局部代数的真实trace常数项；
它不是某个位置参数，也不是simple权 $b$ 或 $c$。

新增结论为
$$
\boxed{1\in I+(p,2a-1).}
\tag{1}
$$
因此 $1-2a$ 在整个原 $p=0$ 图有普通逆。
本篇不声称整个 $p=0$ 空，不迁一般311或整个 $\mathcal D=0$ 的单位。

前置只使用已经发表的4247完整原恢复：
blob **9413797175cdfbafde1db3a5acb1710a89ddfb60**，
[R150曲率零五Gram与完整法向桥](R150-appendix-essential-four-unit-three-plus-one-plus-one-entire-curvature-zero-five-Gram-unit-two-position-head-pairs-and-full-normal-quadratic-bridge.md)，
特别其§2--4及§9。
该篇的4183、4185、4188、4191、4195来源均按各自原范围保留。

本篇终端只用三个完整mean的普通组合。
不是对旧4215全七、4233两端全20/S81或其它冻结计算续跑。
下文的模7短除只证明一个固定整数矩阵的行列式非零，
没有对研究多项式执行任何程序。

## 2. 原P0把半权面恢复到T=M−1

沿4247先用已经付款的原 $u$ 作整体Gram缩放，
令 $u=1,v=T$，并记
$$
M=b+cT,\quad e_M=M-1,\quad h_M=2M-1,\quad
A_T=T+1-3M,\quad H=2a-1.
$$
$H$ 是本篇新增闭面生成元。
为避免混淆，下文不再用 $m$ 表示归一后的常数1。

4247的字面原式为
$$
2P_0=M e_M h_M+cT(T-1)A_T.
$$
又因 $a+b+c=1$，
$c(T-1)=M+a-1$。故未取 $H$ 商的准确身份是
$$
\boxed{
4P_0=h_M(T-2M)(T-M+1)+H\,T A_T.}
\tag{2}
$$
$h_M,T-2M$ 已由4247(24)付款。于是
$$
r_T:=T-M+1
=\frac{4P_0-H\,T A_T}{h_M(T-2M)}
\in I+(p,H).
\tag{3}
$$
这没有选择二次式的一根；另一个因子 $T-2M$ 已有原普通逆。

令
$$
T_*=M-1,\quad
a_*=\frac12,\quad
c_*=\frac{2M-1}{2(M-2)},\quad
b_*=-\frac{M+1}{2(M-2)}.
\tag{4}
$$
完整参数差为
$$
a-a_*=\frac H2,
$$
$$
c-c_*=\frac{H}{2(T-1)}
-\frac{h_Mr_T}{2(T-1)(M-2)},\qquad
b-b_*=-\frac H2-(c-c_*).
\tag{5}
$$
这里 $M-2$ 的普通逆不是新增假设：
$$
(M-2)(T-1)^{-1}=1-\frac{r_T}{T-1}.
\tag{6}
$$
因此(4)(5)中每个 $(M-2)^{-1}$ 都由(6)的实际父见证支付；
最后按§10有限分母次数下降。所有 $H$、$r_T$ 厚度保留。

## 3. 同一D/trace的M尺度与两个真实基值

再将所有Gram条目和查询行整体除以旧单位 $M$。
记带横线为这一步的实际值：
$$
\bar G=M^{-1}G,\quad
\bar D=M^{-1}D,\quad
\bar d=M^{-1}d,\quad
\bar F=M^{-1}F.
\tag{7}
$$
Frobenius trace $\tau=(a,0,\kappa;b;c)$ 不变。
实际定义 $\bar D=\bar G H_\tau$、
$\bar d=\bar D1$、$2\bar F=\tau\bar d$ 同时保留。

对原P/N三次齐次权以及mean二次权，
$$
\bar P_j=M^{-3}P_j,\quad
\bar N_j=M^{-3}N_j,\quad
\bar E_i=M^{-2}E_i.
\tag{8}
$$
这里N随同一个 $D,d,F$ 运输；不把它视作固定系数二次式。
不引入 $\sqrt M$，不更换物理曲线或原查询尺度。

在(4)模型中，两个实际基值为
$$
\xi=\frac1M,\qquad \eta=\frac{M-1}{M},
\qquad
Z=\frac{1-M}{2M^2}.
\tag{9}
$$
于是字面
$$
\xi+\eta=1,\quad \xi\eta=-2Z,\quad
\xi^2=\xi+2Z,\quad\eta^2=\eta+2Z,
$$
$$
\Delta=(\xi-\eta)^2=1+8Z=\frac{(M-2)^2}{M^2}.
\tag{10}
$$
$Z$ 只是 $M$ 的有理表达式；不把它当成可任意选择的新根。

以后省去 $b_*,c_*$ 的星号，但只有模型式采用这一约定。
它们满足
$$
b+c=\frac12,\quad b\xi+c\eta=1,\quad
s_2=b\xi^2+c\eta^2=1+Z,\quad
s_3=b\xi^3+c\eta^3=1+3Z,
$$
$$
bc=\frac{Z-1}{2\Delta},\qquad
\upsilon:=1-\frac{s_2}{2}=\frac{1-Z}{2}.
\tag{11}
$$
$\upsilon$ 是原moment $V/M^2$，绝不是位置多项式。

## 4. 所用支持全部来自旧原付款

以下简记
$$
d_Z=Z-2,\quad h_Z=Z-1,\quad A_Z=Z+1,
$$
$$
\mathsf P=4Z^2-Z+1,\quad
\mathsf Q=Z^2-Z+1,\quad
\mathsf B=4Z^2+Z+3,\quad
\mathsf R=3Z^2-Z+2,\quad
\mathsf D=4Z^2-Z-5.
\tag{12}
$$
本篇有理式所用的非数值分母只含
$$
M,\ M-1,\ M-2,\ \kappa,\ \vartheta,\ 
Z,\ h_Z,\ d_Z,\ \Delta
$$
及4247已有原支持。

逐项来源如下：

- $M,M-1,h_M,T-1,T-2M,\delta,\kappa$ 已由4247付款。
- $M-2$ 用(6)，$Z=-(M-1)/(2M^2)$，
  $\Delta=(M-2)^2/M^2$。
- $h_Z=-2\upsilon$，而 $\upsilon=V/M^2$。
- 4247的 $J_N$ 在当前模型恰为
  $M^2d_Z/[2(M-1)(M-2)^2]$，
  所以 $d_Z$ 有普通逆。
- 令 $\delta=r-Tw$ 为 $u=1$ 时的原交差，
  $\vartheta=-\delta/[M(T-1)]$。它是旧单位。

上述每个星值支持的父费用都按(3)(5)和§10保留。
例如 $J_N$ 的星值差由4247(14)逐节点有限代入得到，
不是只在一个约化点非零。

还可核对4247的
$$
Y=1-\frac{MF}{V}
=\frac{Z(Z+1)}{d_Z(1-Z)}
\pmod {I+(p,H)}.
\tag{13}
$$
故 $A_Z$ 也由旧 $Y$ 付款，但本篇终端不需要反 $A_Z$。
没有反 $\bar F$、$\mathsf P$ 或任一新的mean最高系数。

## 5. 完整低恢复后的同一实际Gram

把4247的原六低差、完整N2恢复及(3)(5)依次代入，
定义
$$
f=-\frac{\mathsf Q}{d_Z},\quad
\mathfrak e=-\frac{A_Z}{2d_Z},\quad
\mathfrak b=-\frac{\mathsf B}{2d_Z}.
\tag{14}
$$
原simple节点及交边的模型值为
$$
\bar B_*=\mathfrak b-\mathfrak e\,\xi,\quad
\bar C_*=\mathfrak b-\mathfrak e\,\eta,\quad
\bar\ell_*=-\frac{\Delta A_Z}{d_Z}.
\tag{15}
$$
这些是同一 $D$ 的 $B,C,\ell$，
不是另添三条自由的节点方程。

为便于逐项检查，置
$$
M_B=b\bar B_*+c\bar C_*=-\frac{\mathsf P}{4d_Z},\quad
X_B=b\xi\bar B_*+c\eta\bar C_*=-\frac{\mathsf R}{2d_Z},
$$
$$
bc\bar\ell_*=-\frac{h_ZA_Z}{2d_Z}.
\tag{16}
$$
还有
$$
\kappa\bar h_*=\frac{5Z-1}{2d_Z}
-\frac{3Z}{2d_Z}\xi,\qquad
\kappa\bar j_*=\frac{5Z-1}{2d_Z}
-\frac{3Z}{2d_Z}\eta,
$$
$$
D_2:=\kappa\bar d_{2,*}=2f-\frac12-M_B,\qquad
S_A:=\kappa^2\bar s_*=2(f-M_B+bc\bar\ell_*).
\tag{17}
$$

原 $F$ 的恢复不是独立假设。4247(15)(52)给
$$
r_F=F-\frac{J_0}{J_N}
=-\frac{\kappa N_2-\mathcal E_N}{\mathcal D J_N}
\in J_p.
\tag{18}
$$
其完整 $\mathcal E_N$ 含 $N(T_1)$ 与 $B_N(T_0,T_2)$，
并按同篇§9实际操作数返回。
将(18)和(3)(5)代入 $J_0/J_N$ 后恰得(14)的 $f$。

第一odd行也完整保留。记
$$
\beta=\frac{A_Z(4Z-5)}{2d_Zh_Z}
=\frac{\mathsf D}{2d_Zh_Z}.
\tag{19}
$$
模型首jet为
$$
\kappa\bar q_*=\frac{\vartheta}{2},\quad
\bar w_*=\vartheta(1+\beta\xi),\quad
\bar r_*=\vartheta(1+\beta\eta),\quad
\bar\nu_*=\vartheta(1+\beta).
\tag{20}
$$
$\bar T_1$ 没有被置零。

可直接从原P1/E1检查(20)的费用。先在半权权重和基值层，
用真实 $\bar w,\bar r$ 定义当前斜率 $\beta_c$：
$$
\bar w=\vartheta(1+\beta_c\xi),\quad
\bar r=\vartheta(1+\beta_c\eta).
$$
这是二行线性恒等，分母只有旧
$\vartheta,\xi-\eta$。置
$r_q=\kappa\bar q-\vartheta/2$。
完整原式给
$$
\frac{\bar P_1}{3}=\upsilon r_q,
\tag{21}
$$
以及在节点恢复后
$$
\frac{\bar E_1}{2}
=\vartheta(D_2-1-\upsilon\beta_c)+(2f-3)r_q.
\tag{22}
$$
而 $(D_2-1)/\upsilon$ 正是(19)。
未先恢复权重、节点的费用由(3)(5)(18)及4247六低差逐项加入。
因此(20)的每个差都有完整原P1/E1来源；
不通过约化点选择 $\vartheta$ 的符号。

## 6. 真P2保留首jet并恢复K=κvartheta²

记
$$
K_o=\kappa\vartheta^2.
$$
这是当前实际odd平方，不把 $\kappa$ 或 $\vartheta$ 设为1。
在(14)--(20)的模型中，真实三行仍为
$$
T_0=(0;\xi;\eta),\quad
T_1=(\bar q_*\epsilon^2;\bar w_*;\bar r_*),\quad
T_2=(\bar q_*\epsilon+\bar s_*\epsilon^2;\bar h_*;\bar j_*).
\tag{23}
$$
完整原二jet系数为
$$
P_2=DP(T_0)T_2+\frac12D^2P(T_0)[T_1,T_1].
$$
其首jet项准确是
$$
\frac12D^2P(T_0)[T_1,T_1]=\frac34\vartheta^2.
\tag{24}
$$
这里 $\beta,\beta^2$ 的系数均按(11)抵消；
没有删除 $T_1$ 或把其物理向量称为零。

偶项乘 $\kappa$ 后为
$$
A_P=3\upsilon D_2+3Z(M_B-\tfrac12-2bc\bar\ell_*)
-\frac32X_B+\frac34(1+Z)+\frac32bc\bar\ell_*.
$$
直接代(14)--(17)，得到
$$
A_P=\frac{3h_Z\mathsf P}{8d_Z}.
$$
所以完整模型身份为
$$
\boxed{\kappa P_2^{\,*}
=\frac34K_o+\frac{3h_Z\mathsf P}{8d_Z}.}
\tag{25}
$$
置
$$
K_*=-\frac{h_Z\mathsf P}{2d_Z},\qquad r_K=K_o-K_*.
\tag{26}
$$
若 $\mathcal T_{P2}=\bar P_2-P_2^{\,*}$ 是§10规定的实际有限差，
则
$$
\boxed{r_K=\frac{4\kappa}{3}
(\bar P_2-\mathcal T_{P2})\in I+(p,H).}
\tag{27}
$$
本篇只在实际偶表达式中用(27)，不改变trace中的 $\kappa$，
也不把 $K_*$ 的分子当成新的物理逆。

## 7. 从完整D重展三个mean

在当前模型，局部基仍按
$(1_A,\epsilon,\epsilon^2,e_B,e_C)$，
实际矩阵为
$$
D_*=
\begin{pmatrix}
0&0&0&b\xi&c\eta\\
\kappa\bar q_*&0&0&b\bar w_*&c\bar r_*\\
\kappa\bar s_*&\kappa\bar q_*&0&b\bar h_*&c\bar j_*\\
\xi/2+\kappa\bar h_*&\kappa\bar w_*&\kappa\xi&0&c\bar\ell_*\\
\eta/2+\kappa\bar j_*&\kappa\bar r_*&\kappa\eta&b\bar\ell_*&0
\end{pmatrix}.
\tag{28}
$$
由(17)逐行可核
$$
d_*=(1,\vartheta(1+\beta),D_2/\kappa,\bar B_*,\bar C_*),
\qquad \tau d_*/2=f.
$$
所以这里的 $F$ 与 $D1$、trace 始终同源。

### 7.1 加权全mean

令
$$
W_2=\frac12+2\beta+(1+Z)\beta^2,\qquad
T_B=b\bar B_*^2+c\bar C_*^2.
$$
从(28)完整交迹得到
$$
\operatorname{Tr}D_*^2
=4X_B-(1+Z)-4bc\bar\ell_*+2K_oW_2+2bc\bar\ell_*^2,
$$
$$
\tau d_*^2=4f-\frac12-2M_B+K_o(1+\beta)^2+T_B.
\tag{29}
$$
其中
$$
T_B=\frac{\mathsf B^2-4\mathsf B A_Z+2A_Z^3}{8d_Z^2}.
$$
完整原mean恒等是
$$
E_\tau^*:=\tau E_*
=\operatorname{Tr}D_*^2-4\tau d_*^2+8f^2.
$$
其 $K_o$ 系数恰为
$$
A_\tau=-3-4\beta+2h_Z\beta^2.
\tag{30}
$$

### 7.2 两个simple mean的共同一次式

完整 $B$ 节点的原式为
$$
\begin{aligned}
E_B^*={}&-\frac{\xi^2}{2}
+2\xi(\bar B_*-D_2)
+\bar B_*(-2-2\bar B_*+4f)\\
&+c\bar\ell_*(\bar\ell_*-2\xi-2\bar C_*+2)
+\kappa(\bar w_*^2-2\bar w_*\bar\nu_*).
\end{aligned}
\tag{31}
$$
$E_C^*$ 是同一式作真实 $B/C$ 交换。

以 $\xi^2=\xi+2Z$ 和
$c\bar\ell_*=2\mathfrak e(2Z+1)-3\mathfrak e\xi$ 收项，
得到
$$
E_B^*=E_{\rm c}^*+\xi E_{\rm l}^*,\qquad
E_C^*=E_{\rm c}^*+\eta E_{\rm l}^*.
\tag{32}
$$
完整两个系数为
$$
E_{\rm l}^*
=-\frac{8Z^3+41Z^2+25Z+1}{2d_Z^2}-K_o\beta^2,
\tag{33}
$$
$$
E_{\rm c}^*
=\frac{16Z^4+46Z^3+23Z^2-28Z-3}{2d_Z^2}
+K_o(-1-2\beta+2Z\beta^2).
\tag{34}
$$
特别令 $A_{\rm c}=-1-2\beta+2Z\beta^2$。
两式都保 $\kappa w^2$ 和 $\kappa w\nu$，
没有将 odd 平方费删掉。

## 8. 三个清分母多项式及完整原源

只对(29)--(34)中的 $K_o$ 使用(26)，可直接逐项展开为
$$
\begin{aligned}
F_6={}&-64Z^6+168Z^5-222Z^4+155Z^3-57Z^2+9Z+27,\\
G_6={}&64Z^6-80Z^5-200Z^4+399Z^3+19Z^2-203Z+17,\\
H_7={}&-64Z^7+120Z^6-34Z^5-37Z^4-129Z^3+257Z^2-105Z-24.
\end{aligned}
\tag{35}
$$
它们分别等于
$$
F_6=4d_Z^3\,E_\tau^*|_{K_o=K_*},\quad
G_6=8d_Z^3h_Z\,E_{\rm l}^*|_{K_o=K_*},\quad
H_7=4d_Z^3h_Z\,E_{\rm c}^*|_{K_o=K_*}.
\tag{36}
$$
这些字母只表示普通一元多项式，不是另增N节点。

为显示实际普通乘子，取原归一mean的三个组合
$$
E_\tau^{\rm act}=a\bar E_0+\kappa\bar E_2+b\bar E_B+c\bar E_C,
$$
$$
E_{\rm l}^{\rm act}=\frac{\bar E_B-\bar E_C}{\xi-\eta},
\qquad
E_{\rm c}^{\rm act}=\bar E_B-\xi E_{\rm l}^{\rm act}.
\tag{37}
$$
分母 $\xi-\eta=(2-M)/M$ 的父费用已在(6)(10)给出。

令 $\sigma$ 是§10的完整低恢复同态，保 $M,\kappa,\vartheta$，
并定义三个实际有限差
$$
\mathcal T_\tau=E_\tau^{\rm act}-E_\tau^*,\quad
\mathcal T_{\rm l}=E_{\rm l}^{\rm act}-E_{\rm l}^*,\quad
\mathcal T_{\rm c}=E_{\rm c}^{\rm act}-E_{\rm c}^*.
$$
星式仍使用当前 $K_o=\kappa\vartheta^2$。
因此未抹去任何误差的准确三条来源为
$$
\boxed{
F_6=4d_Z^3
(E_\tau^{\rm act}-\mathcal T_\tau-A_\tau r_K),}
$$
$$
\boxed{
G_6=8d_Z^3h_Z
(E_{\rm l}^{\rm act}-\mathcal T_{\rm l}+\beta^2r_K),}
$$
$$
\boxed{
H_7=4d_Z^3h_Z
(E_{\rm c}^{\rm act}-\mathcal T_{\rm c}-A_{\rm c}r_K).}
\tag{38}
$$
每项右侧只含原mean、原P2、已经列明的原六低/N2恢复、
$p,H$ 及其实际inverse父费用。三式是普通理想成员，
不是三个仅在约化几何点上的必要值。

一个可逐项核对的未展开表达是
$$
H_7=
2d_Zh_Z(36Z^4+25Z^3+20Z^2-29Z-6)
-Z\mathsf P\mathsf D^2.
\tag{39}
$$
它与(35)的七次式字面相同。

## 9. 固定21列伴随给普通常数

本节全在固定整数多项式中进行，没有研究程序调用。

模7令
$$
f=-F_6=Z^6+5Z^4+6Z^3+Z^2+5Z+1,
$$
$$
g=G_6=Z^6+4Z^5+3Z^4+5Z^2+3.
$$
定义递归短链
$$
r=2(g-f),\quad
s=3[f-(Z+4)r],\quad
t_3=3[r-(Z+5)s],
$$
$$
u_2=2(s-Zt_3),\qquad
v_1=t_3-(Z+6)u_2.
\tag{40}
$$
逐项有限乘法给
$$
\begin{aligned}
r&=Z^5+3Z^4+2Z^3+Z^2+4Z+4,\\
s&=Z^4+5Z^3+4Z+4,\\
t_3&=Z^3+5Z^2+3Z+1,\\
u_2&=Z^2+6Z+1,\qquad v_1=Z+2.
\end{aligned}
\tag{41}
$$
并且 $u_2=(Z+4)v_1$。
第三式模7为
$$
H_7=6Z^7+Z^6+Z^5+5Z^4+4Z^3+5Z^2+4.
$$
令
$$
k_6=6Z^6+3Z^5+2Z^4+Z^3+2Z^2+Z+5.
$$
最后的完整短除是
$$
\boxed{H_7=k_6v_1+1\pmod7.}
\tag{42}
$$

现在将(40)的相同整数系数和操作字面提升回
$\mathbb Z[Z]$，输入是精确 $f_0=-F_6,g_0=G_6$；
所得依次记 $r_0,s_0,t_0,u_0,v_0$。
不要求它们在 $\mathbb Q$ 中降到模7所示次数。
准确上界仅为
$$
\deg r_0\le5,\quad\deg s_0\le6,\quad
\deg t_0\le7,\quad\deg u_0\le8,\quad\deg v_0\le9.
$$
置
$$
J_{15}=H_7-k_6v_0.
\tag{43}
$$
则 $\deg J_{15}\le15$，
$J_{15}\in(F_6,G_6,H_7)$，而 $J_{15}\equiv1\pmod7$。

按升幂 $1,Z,\ldots,Z^{20}$，
取下列固定21列的整数系数矩阵 $\mathcal M$：
$$
J_{15},ZJ_{15},\ldots,Z^5J_{15};
\qquad
f_0,Zf_0,\ldots,Z^{14}f_0.
\tag{44}
$$
模7前六列是 $1,Z,\ldots,Z^5$，
其后第 $j$ 列的最高项是 $Z^{6+j}$、系数1。
所以
$$
\det\mathcal M\equiv1\pmod7.
\tag{45}
$$
这是一个确定的非零整数 $c_{\mathcal M}$，
没有选择未知参数头或根。

令 $v=\operatorname{adj}(\mathcal M)e_0$。
用评价行 $(1,Z,\ldots,Z^{20})$ 乘
$\mathcal Mv=c_{\mathcal M}e_0$，
给出显式有限普通身份
$$
c_{\mathcal M}
=A_5(Z)J_{15}+B_{14}(Z)f_0.
\tag{46}
$$
$A_5,B_{14}$ 的系数就是所列固定伴随列；
这是完整定义，不依赖任何未返计算。
由(40)(43)把 $J_{15}$ 回填，再除固定非零有理常数
$c_{\mathcal M}$，得到
$$
\boxed{1\in(F_6,G_6,H_7)\subset I+(p,H).}
\tag{47}
$$
全过程没有平方自由化、选根、倒 $v_1$，
也不由模7某一点的值直接声称原环为空。

## 10. 未取半权商的全部有限差与逆元下降

本篇的模型同态按以下有限次序定义：

1. 保原 $p$ 坐标差，进入 $p=0$ 的实际4247五Gram表；
2. 保 $M,\vartheta,\kappa$，用(3)(5)替换
   $T,a,b,c$；原 $\delta=-M(T-1)\vartheta$ 同步运输；
3. 用4247(10)--(13)与(18)恢复当前 $F,B,C,\ell$，
   其实际目标就是(14)--(16)；
4. 依(21)(22)恢复 $\kappa\bar q,\bar w,\bar r,\bar\nu$；
5. 用原 $D=GH_\tau,d=D1,2F=\tau d$ 恢复
   $\bar h,\bar j,\bar s,\bar d_2$，所得是(17)(28)；
6. 只对三个偶mean的 $K_o$ 使用(27)，
   不替换trace中的 $\kappa$ 或选择 $\vartheta$ 的平方根。

原六低差可直接取4247(9)(12)(18)(23)及该篇(52)的实际表达式。
每个目标参数差都因此是这些原源与 $p,H$ 的有限普通组合。
$\mathcal T_{P2}$ 和(38)的三项 $\mathcal T$ 指上述确定同态的
实际多项式/有理表达式差，并不是无操作数的存在声明。

对实际表达式 $A$，每步坐标 $x\to x_*$ 的费用固定为
$$
A(\ldots,x,\ldots)-A(\ldots,x_*,\ldots)
=(x-x_*)\,
\frac{A(\ldots,x,\ldots)-A(\ldots,x_*,\ldots)}{x-x_*}.
\tag{48}
$$
右侧是有限差商，不反 $x-x_*$。
乘法和幂用
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),\qquad
x^n-x_*^n=(x-x_*)\sum_{j=0}^{n-1}x^{n-1-j}x_*^j.
\tag{49}
$$
逆元节点同时保两个实际操作数：
$$
d^{-1}-d_*^{-1}=-d^{-1}(d-d_*)d_*^{-1}.
\tag{50}
$$
若父证书只是 $1-de_d=\epsilon_d\in I+(p,H)$，
则任何出现的有限分母幂 $N$ 按
$$
1-(de_d)^N=\epsilon_d\sum_{j=0}^{N-1}(de_d)^j
\tag{51}
$$
下降。这特别包括(6)的 $M-2$、星值 $J_N$ 及
$\xi-\eta$；没有添加这些头为原物理独立单位。

$D$、$d$、trace权和 $F$ 在每一步全部随参数更新。
例如(37)到(38)中的 $\mathcal T_\tau$ 同时保留
$(a-\tfrac12)\bar E_0$、$(b-b_*)\bar E_B$、
$(c-c_*)\bar E_C$ 与所有 $D,d,F$ 差。
不只代入mean的外部查询而冻结其内部系数。

将(38)代入(46)后，有限地展开为
$$
1=\sum_j A_j\,\mathcal F_j+pA_p+(2a-1)A_H,
\tag{52}
$$
$\mathcal F_j$ 是完整原P/N/mean及定义源，
所有coefficients均由(38)(40)(43)(46)(48)--(51)指定。
只需除固定整数 $c_{\mathcal M}$ 和已经付款的旧支持。

撤销(7)与最初 $u=1$ 时，
原P/N分别正乘 $M^3,u^3$，mean分别正乘 $M^2,u^2$，
同一 $D,d,F$ 按Gram尺度返回。
所有物理germ、两个simple位置及原 $\omega,\gamma$ 查询尺度仍为原值；
本篇未以代数模型构造替代它们。

因此(52)确实在原普通环成立，含任意nil底环。
所有 $H$ 的有限费用均已回填；不以某个有限域上的集合空性代替ordinary成员。

## 11. 整个p0内的1−2a逆及二次moment范数

从(52)可直接取
$$
e_{1-2a}=-A_H.
$$
其实际误差是
$$
1-(1-2a)e_{1-2a}
=\sum_j A_j\mathcal F_j+pA_p\in J_p.
\tag{53}
$$
这给整个 $p=0$ 的 $1-2a$ 普通逆，
不只是在本半权面上的一个形式计算。

可接全有序位置恢复的二次基接口；其全部位置/原费用已在
692行完整稿 blob **2ef6d48fbba33cdc1417dabdd179504e6e905bd1**
逐项定义并经根全文核读。本节只新增该接口中moment范数的付款。
若 $a_0$ 为由实际 $Q_{\rm pair},R_\ell$ 恢复的 $a$，
并令
$$
A_0=a_0+M-1,\qquad
B_0=\frac{M(M-1)(2M-1)}{A_0},
$$
$$
Q_T=T^2-(3M-1)T+B_0,\qquad
V_0=\frac{M(2M-1)-A_0T}{2},
$$
则 $a-a_0$ 的全部原费用沿该恢复保留。
定义同一首一二次的共轭表达
$$
V_0^\vee=\frac{M(2M-1)-A_0(3M-1-T)}2.
$$
直接乘法给未取商身份
$$
\boxed{
V_0V_0^\vee
=\frac{M^2(2M-1)(1-2a_0)}4-\frac{A_0^2}{4}Q_T.}
\tag{54}
$$
现在首项的各因子都由旧支持、(53)及 $a-a_0$ 的有限差支付。
所以
$$
e_{V_0}=
\frac{4V_0^\vee}{M^2(2M-1)(1-2a_0)}
$$
有准确误差
$$
1-V_0e_{V_0}
=\frac{A_0^2Q_T}{M^2(2M-1)(1-2a_0)}.
\tag{55}
$$
这补上二次接口中此前明确未付款的moment范数；
不是把其它依赖 $T$ 的支持范数一并宣称已付。

完整27源（或消去依赖行后的25源）、
原高P/N和真实位置约束仍继续取商。
(54)(55)不声称它们全部独立，不声称纯基有限，
更不声称整个 $p=0$ 已闭。

## 12. 去重、审查边界与后续

定向检索覆盖了题名/内容中的：

- curvature-zero a half trace；
- curvature-zero half-weight F-minus-m；
- three-plus-one-plus-one curvature zero trace-half；
- three-plus-one-plus-one a=1/2；
- three-plus-one-plus-one 1-2a。

并回读当前4195全文与4247完整原恢复。
已见的4195半权分量是 $b$ 的条件或 $F=M$ 内的旧排除；
旧等边 $m=1/2$ 也不是本篇一般 $p=0,a=1/2$。
在这些已查/已读范围，没有见到(1)(38)(44)--(55)同范围旧结论；
不把这个定向范围冒成全库不存在性的证明。

本篇没有使用任何冻结尾，没有新增FIRST或研究程序。
新内容是从完整 $D/trace$ 的三个mean到固定21列普通常数，
再把原 $2a-1$ 系数收集成整个 $p=0$ 的实际逆。
其余完整高源与物理相容继续保持开放。
