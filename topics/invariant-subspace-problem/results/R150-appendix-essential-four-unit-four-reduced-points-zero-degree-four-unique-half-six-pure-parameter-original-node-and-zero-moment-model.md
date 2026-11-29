# R150：唯一单点半权四邻图的完整同三根节点消值与六个纯参数原条件

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**状态：纯原普通恒等式；数学程序执行次数为 0。** 本文接续唯一单点半权图的完整 mean、加权节点两参数恢复。把同一原四行的全部 $P_i,N_i$ 写进一个真实首一三次代数，随后准确消去四个非零零点邻值和其公共尺度。得到六个仅依赖 $(n,z)$ 的有定义普通原条件：一个三次余式的三个系数、一个 $D$ 节点式、一个一矩式和一个原 $N(w)$ 式。

这些条件与本文指定的四 mean、四 $C_i$、四 $H_i$、$E_w,P_w,N(w)$ 在既定单位图上双向对应。仍保留全部物理列、完整多项式和其它原约束；不称六式已经互素、有限或排空，不启动计算。

## 1. 原范围与准确两参数环

引用以下已成原来源：

- [唯一半权完整 mean 压缩](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-original-nilpotent-compression-and-three-parameter-mean-model.md)；
- [原加权六次条件、全局三根与两参数恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-weighted-node-sextic-and-two-parameter-original-model.md)；
- [三个外围零边整排](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-entire-peripheral-zero-edge-exclusion-and-quadratic-coefficient-unit.md)。

原四权为 $(\sigma_1/2,\sigma_2/2,\sigma_3/2,1/2)$，
$\sum\sigma_i=1$，零点恰邻全部四活动点。
$U_i,U_D,m=\tau U$、原权及此前所列物理支持均为单位。
特别 $G_{iD}$ 仍未被反演。

取此前的两个基参数 $(n,z)$，定义

$$
k=\frac{z(n+2-z)}3,\qquad
q=\frac{k+n^2-1}{4},\qquad
c=\frac{nk-z}{8},\qquad
f_3(X)=X^3-nX^2+qX-c .
\tag{1}
$$

这里 $c,z$ 已付，$n,q,k$ 不假设非零。三个 $w_i$ 是同一个
$f_3$ 的全部有序根，原 Vandermonde 及全部 $w_i,2w_i-n$ 为
单位。其权为

$$
\sigma_i=\frac{w_jw_k}{(w_i-w_j)(w_i-w_k)}.
\tag{2}
$$

需要时可以先保 $n,z,k,q,c$，仅施加
$4q=k+n^2-1$、$8c=nk-z$，另记

$$
j=z^2-(n+2)z+3k.
\tag{3}
$$

$j$ 的 ordinary 原乘子来自前篇加权 $J_6$；式 (1) 只是对
$j$ 的单位常数首项作精确消元，不添加新条件或挑根。

令 $R_0$ 为这些参数及下文明确列出的已付单位局部化环。定义真正
自由的三元代数

$$
\mathcal T=R_0[X]/(f_3),\qquad
\langle a_0+a_1X+a_2X^2\rangle=a_0.
\tag{4}
$$

由于 $f_3$ 首一，每个余式、商均在 $R_0[X]$ 中唯一存在。
在整个有序根代数上，$\langle f\rangle=\sum_i\sigma_i f(w_i)$。
这由普通 Lagrange 恒等式得到；没有先选一个根。配对矩阵为

$$
\bigl(\langle X^{i+j}\rangle\bigr)_{0\le i,j\le2}
=\begin{pmatrix}1&0&0\\0&0&c\\0&c&nc\end{pmatrix},
\qquad \det=-c^2\in R_0^\times .
\tag{5}
$$

故本节的迹功能是原 $\sigma$ 的完整三点运输，不是代数的通常
矩阵迹，也不是只对某个嵌入求值。

## 2. 完整原 Gram 的一个对称多项式核

保原非零尺度 $\varphi$，记已付单位

$$
s_G=\frac{2\varphi}{c},\qquad
\epsilon=\frac{k}{z}-1.
\tag{6}
$$

由外围零边定理，$\epsilon$ 也是当前原条件单位；下列公式本身
不需要除以它。

令

$$
\begin{aligned}
A(X)&=4c-2qX+(n-1)X^2,\\
B(X)&=-2q+2(n+1)X-2X^2,\\
C(X)&=n-1-2X,
\end{aligned}
$$

$$
g(X,Y)=A(X)+B(X)Y+C(X)Y^2.
\tag{7}
$$

它有两个字面普通恒等式：

$$
g(X,Y)=g(Y,X),\qquad g(X,X)=-4f_3(X),
\tag{8}
$$

$$
g(X,Y)=(X-Y)^2(2X+2Y-n-1)-2f_3(X)-2f_3(Y).
\tag{9}
$$

所以在同三根上，这个核同时给出原对角零和全部三个外围边，
不用额外的对角指示函数或根选择。

定义同一二次多项式

$$
R(X)=r_0+r_1X+r_2X^2,
$$

$$
r_2=\epsilon,\qquad
r_1=\frac{n-1-n\epsilon}{2},\qquad
r_0=-\frac{(n-1)^2}{4}
 +\left[q-\frac{n(n-1)}4\right]\epsilon
 =\frac{-(n-1)^2+(k+n-1)\epsilon}{4}.
\tag{10}
$$

前篇完整 mean 恢复准确成为

$$
(G_B)_{ij}=s_G g(w_i,w_j),\qquad
G_{iD}=s_G R(w_i),\qquad G_{DD}=0 .
\tag{11}
$$

未知 $R(w_i)$ 的全部零面保留；没有倒 $\operatorname{Norm}R$。
式 (9) 明确保留恢复中每个 $f_3$ 普通余商。

在 $\mathcal T\oplus R_0$ 上，四权 trace 和无量纲原算子为

$$
\bar\tau(x,z_0)=\frac{\langle x\rangle+z_0}{2},
$$

$$
(\mathcal Bx)(X)=\frac12\langle g(X,Y)x(Y)\rangle_Y,
$$

$$
\bar{\mathcal D}(x,z_0)
=\left(\mathcal Bx+\frac12Rz_0,\ \frac12\langle Rx\rangle\right).
\tag{12}
$$

$\mathcal B$ 由 (8) 对真实 $\langle xy\rangle$ 自伴。特别

$$
h=\mathcal B1=A/2,\qquad
\bar d=\bar{\mathcal D}(1,1)
 =\left(h+R/2,\ r_0/2\right),\qquad
\bar F=\frac c2+\frac{r_0}{4}.
\tag{13}
$$

实际原 $D,d,F$ 分别是 $s_G\bar{\mathcal D}$、
$s_G\bar d$、$s_G\bar F$。这只按一个真实已付 Gram 尺度
齐次化，没有改变原权、原 $\varphi$ 或 $w$ 的物理位置。

## 3. 全部真 $P,N$ 的显式同点来源

对任意 $(x,z_0)\in\mathcal T\oplus R_0$，置 $a_x=\langle x\rangle$。
完整原三次的无量纲式是

$$
\boxed{\ 
\bar P(x,z_0)=
\frac{2\langle x^3\rangle-3a_x\langle x^2\rangle+a_x^3
 -3z_0[\langle x^2\rangle-a_x^2]}8 .
\ }
\tag{14}
$$

完整原二次型系数对 Gram 一次，其无量纲式是

$$
\begin{aligned}
\bar N(x,z_0)={}&\frac18\{
 2\langle hx^2\rangle+\langle Rx^2\rangle
 -2\bar F\langle x^2\rangle
 -2a_x\langle hx\rangle-a_x\langle Rx\rangle\\
&\hspace{24mm}+2\bar F a_x^2+
 \langle x\,\mathcal Bx\rangle\}\\
&+\frac{z_0}{4}\{c\,a_x-\langle hx\rangle\}.
\end{aligned}
\tag{15}
$$

式 (15) 保原 $\tau(XDX)/4$ 的所有项。其来源可直接逐项写为

$$
\bar N(X)=
\frac12\bar\tau((\bar d-\bar F)X^2)
-(\bar\tau X)\bar\tau(\bar d X)
+\bar F(\bar\tau X)^2+\frac14\bar\tau(X\bar{\mathcal D}X).
\tag{16}
$$

将 (12)(13) 代入，$z_0^2$ 三项为
$(r_0/2-\bar F)/4-r_0/8+\bar F/4=0$；
一次项恰是 (15) 第二行。没有把 $P/N$ 的某个真原项省掉，
也没有用节点值来重新定义 $N$。

现在定义两个次数小于三的普通余式

$$
\begin{aligned}
\mathsf P(X)&=\operatorname{rem}_{f_3(X)}
 \bar P\bigl(g(X,Y),R(X)\bigr),\\
\mathsf N(X)&=\operatorname{rem}_{f_3(X)}
 \bar N\bigl(g(X,Y),R(X)\bigr),
\end{aligned}
\tag{17}
$$

以及

$$
P_D^\circ=\bar P(R,0),\qquad
N_D^\circ=\bar N(R,0).
\tag{18}
$$

式 (14)–(18) 是有限、确定的系数定义；所有乘方、$\langle\cdot\rangle$
和首一短除都在同一个三次代数中。它们没有隐藏任何泛域 gcd、
秩判断、首项除法或新数学程序。

在原有序根环，四个真实节点值准确为

$$
P_i=s_G^3\mathsf P(w_i),\quad
N_i=s_G^3\mathsf N(w_i),\quad
P_D=s_G^3P_D^\circ,\quad N_D=s_G^3N_D^\circ.
\tag{19}
$$

每次首一短除都有 ordinary 商：
$\text{raw}-\text{remainder}=f_3\cdot\text{quotient}$。
式 (9)、前篇 mean 恢复及 $j$ 原来源将这些商一并送回原图。

## 4. 节点单位与唯一公共三次尺度

记

$$
t_N=\frac{\langle\mathsf N\rangle+N_D^\circ}{2},\qquad
S_N=\frac{\langle\mathsf P\rangle+P_D^\circ}{2}-2t_N.
\tag{20}
$$

前篇完整 weighted trace 和 (19) 给 $S_N=0$。
若尚未取 $j=0$、仍用 (10) 的 $\epsilon=k/z-1$，
原 mean 商中更准确地有

$$
S_N=\frac{c^2}{4z}\,j .
\tag{21}
$$

它的未取商 mean 误差正是前篇完整 (23)；没有把一个必要式
重新命名为额外独立输入。

由原 $C_i=P_i+U_i^3$、$H_i=N_i+mU_i^2$，
所有 $P_i,N_i$ 都是原条件单位。因此下列纯参数像是真单位：

$$
P_D^\circ,\ N_D^\circ,\quad
\Delta_P=\det M_{\mathsf P},\quad
\Delta_N=\det M_{\mathsf N},
\tag{22}
$$

其中 $M_F$ 是 $\mathcal T$ 中乘 $F$ 的真实 $3\times3$ 矩阵。
在全部有序根环，
$\Delta_N=\prod_i\mathsf N(w_i)$，
$\Delta_P=\prod_i\mathsf P(w_i)$；各因子均已有原节点单位来源。
本次没有对一个未知支持范数作反演。

另有完整 ordinary 原身份

$$
s_G^3t_N+2m^3=\tau H-mE_w,\qquad m=\tau U.
\tag{23}
$$

所以 $t_N$ 亦为单位。若把 $m$ 暂当独立变量，必须另保
$m-\tau U$ 的定义误差；下文不会漏掉这个误差。

设

$$
\lambda_G=m/s_G.
$$

在原商中

$$
\lambda_G^3=-t_N/2.
\tag{24}
$$

$t_N$ 单位使这成为真正的无分歧三次尺度恢复；它不代表新矩阵
轨道个数，也不用于支付任何未知 Gram 边。

## 5. 六个纯参数条件的固定定义

用普遍伴随定义
$I_N(X)$：其三系数为 $\operatorname{adj}(M_{\mathsf N})e_0$。
则有完整普通身份

$$
\mathsf N I_N=\Delta_N+f_3Q_N .
\tag{25}
$$

因此在已付的 $\Delta_N$ 局部化上定义

$$
\eta(X)=\operatorname{rem}_{f_3}
 \frac{\mathsf P I_N}{\Delta_N},\qquad
\eta_D=\frac{P_D^\circ}{N_D^\circ}.
\tag{26}
$$

真实原像是 $\eta_i=P_i/N_i=U_i/m$，而非任意挑选的新邻值。

以下为六个确定的纯 $(n,z)$ 条件：

$$
A(X)=\operatorname{rem}_{f_3}
 \left(2\mathsf N^3-t_N\mathsf P^2\right)
 =A_0+A_1X+A_2X^2,
$$

$$
A_D=2(N_D^\circ)^3-t_N(P_D^\circ)^2,
$$

$$
B_1=\frac{\langle\eta\rangle+\eta_D}{2}-1,\qquad
B_N=\bar N(\eta,\eta_D).
\tag{27}
$$

固定顺序可取 $(A_0,A_1,A_2,A_D,B_1,B_N)$。
这不是新的执行安排：本文只给公式与精确原理想关系，尚无源码、
资源预算或任何数学运行。

所有这些系数均只用 (1)、(6)、(7)、(10)、(12)–(18)、(20)、
(25)(26) 的有限普通运算定义。除 $\Delta_N,N_D^\circ$ 外，
出现的参数分母仅为此前已付 $c,z$ 和非零有理常数；尺度
$s_G$ 已从六式中完全齐次消掉。首一三次全根、所有 $G_{iD}=0$
及其它未付头零面都保留。

## 6. 六式从完整原条件的 ordinary 返回

为清楚显示原来源，在任一实际节点 $\alpha\in\{1,2,3,D\}$
记

$$
p_\alpha=P_\alpha/s_G^3,\quad
n_\alpha=N_\alpha/s_G^3,\quad
u_\alpha=U_\alpha/s_G,\quad \lambda_G=m/s_G,
$$

$$
c_\alpha=C_\alpha/s_G^3=p_\alpha+u_\alpha^3,\qquad
h_\alpha=H_\alpha/s_G^3=n_\alpha+\lambda_Gu_\alpha^2,
$$

$$
e_\lambda=t_N+2\lambda_G^3.
$$

则四个同点值有字面普通身份

$$
\begin{aligned}
2n_\alpha^3-t_Np_\alpha^2
={}&2h_\alpha
 (n_\alpha^2-\lambda_Gu_\alpha^2n_\alpha
                  +\lambda_G^2u_\alpha^4)\\
&+2\lambda_G^3c_\alpha(p_\alpha-u_\alpha^3)
-e_\lambda p_\alpha^2 .
\end{aligned}
\tag{28}
$$

其中 $s_G^3e_\lambda=\tau H-mE_w$ 来自 (23)。
对外围三值，用真实 Vandermonde 的 Lagrange 恒等式恢复
$A_0,A_1,A_2$；这一步只反演已付根差，不把某一根的结论外推
到另两根。

又有

$$
\frac{p_\alpha}{n_\alpha}-\frac{u_\alpha}{\lambda_G}
=\frac{\lambda_Gc_\alpha-u_\alpha h_\alpha}
       {\lambda_G n_\alpha}.
\tag{29}
$$

对四真实权取和，$m=\tau U$ 使右式给 $B_1$ 的完整原来源。
若 $m$ 独立，须另加 $(\tau U-m)/m$；本式没有将该项默认为零。

令 $\bar N_{\rm bil}$ 为 (16) 的对称极化，
$\bar N(X)=\bar N_{\rm bil}(X,X)$。则

$$
\bar N(\eta)-\bar N(U/m)
=\bar N_{\rm bil}(\eta+U/m,\eta-U/m).
\tag{30}
$$

由 (29) 和

$$
\bar N(U/m)=N(U)/(s_Gm^2),
\tag{31}
$$

得到 $B_N$ 从原 $N(w)=N(U)$、$C_\alpha,H_\alpha$ 的普通来源。
所有分母在 (22)(23) 和原四邻单位中已有来源。每一个
$f_3$ 余商按 (25) 一并保留。

## 7. 反向恢复全部指定原节点与零点三矩

反过来，在上述参数环施加六个 (27)，保其原单位像，添
(24) 的同一 $\lambda_G$，取

$$
m=s_G\lambda_G,\qquad U_\alpha=m\eta_\alpha .
\tag{32}
$$

原 $P_\alpha,N_\alpha$ 按 (19) 恢复。为显式保全部定义误差，
暂不令 $B_1$ 为零，记

$$
e_2=\tau(\eta^2)-2,\qquad e_3=\tau(\eta^3)-4 .
$$

设 $A_\alpha=2n_\alpha^3-t_Np_\alpha^2$，外围三值是
$A_0+A_1w_\alpha+A_2w_\alpha^2$。完整普通恒等式为

$$
e_2=-\frac1{t_N}\tau\left(\frac{A_\alpha}{n_\alpha^2}\right),
$$

$$
e_3=\frac{2S_N}{t_N}
-\frac1{t_N}\tau\left(\frac{p_\alpha A_\alpha}{n_\alpha^3}\right).
\tag{33}
$$

因此 $A_\alpha=0,S_N=0$ 给两个高矩；没有另外反演它们的
首项或另选邻值。

更重要的是，原定义 $m_{\rm orig}=\tau U$ 准确满足

$$
m_{\rm orig}=m(1+B_1).
\tag{34}
$$

所以 literal 原 $E_w=\tau U^2-2(\tau U)^2$，而不是自由 $m$
的代理式，有完整返回

$$
E_w=m^2[e_2-4B_1-2B_1^2].
\tag{35}
$$

原 $P_w=P(U)$ 的完整返回为

$$
P_w=m^3\left[
 \frac{e_3}{2}-\frac32(1+B_1)e_2+3B_1^2+B_1^3
 \right].
\tag{36}
$$

四个原活动值也准确为

$$
C_\alpha
=s_G^3\frac{p_\alpha A_\alpha}{2n_\alpha^3},
$$

$$
H_\alpha
=s_G^3\left[
 \frac{A_\alpha}{2n_\alpha^2}
-\frac{t_N}{2}B_1\eta_\alpha^2
\right],
\tag{37}
$$

其中 $H_\alpha=N_\alpha+m_{\rm orig}U_\alpha^2$ 使用真正的
$\tau U$。最后

$$
N(w)=N(U)=s_Gm^2 B_N.
\tag{38}
$$

式 (33)–(38) 全是 ordinary 有理恒等式；其分母只含已付
$t_N,n_\alpha$ 和尺度。它们保留 $B_1^2,B_1^3$，因此并非
只在几何点上恢复 $\tau U=m$。乘实际旧分母即回原多项式环的
旧单位正倍数目标。

## 8. 已成的精确范围与后继边界

前篇 mean 加 $J_6$ 的双向恢复、本文 (28)–(31) 的正向原来源，
与 (33)–(38) 的反向原来源，给本文指定完整原子系统的精确
呈示：保原单位像和尺度 (24) 后，四 mean、四 $C_i$、四 $H_i$、
$E_w,P_w,N(w)$ 等价于六个 (27)。普通 $f_3$ 商始终保留，
三个根均在同一算术中，不只取约化纤维。

$\Delta_N,\Delta_P,t_N,P_D^\circ,N_D^\circ$ 的局部化有原
节点付款；这与把一个未经证明的权支持范数当单位不同。
反向还须保前篇全部 $\sigma_i,1-\sigma_i,w_i,w_i-w_j$、
物理尺度及其它实际原单位像。没有添加
$\operatorname{Norm}R$ 或其它未知首项。

六式仅依赖两个基参数，不自动意味着商零维或为空。剩余原物理
五列、完整十一 $H$、最高多项式和 rank 条件仍按原模型保留，
不能由抽象同三根节点模型替代。本文不提供新的计算结果，
没有生成或重放任何已冻结的投影、gcd、因子域或程序尾部。
