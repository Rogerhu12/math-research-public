# unit211 光滑 (1,4) 型的外部单位值点：三种 ruling 接触型、完整 P/N 返回及四重面的位置核心

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；没有数学程序执行。** 本篇接已刊的原单位顶点覆盖及三条半权 ruling 排除，研究其真正剩余的
$$
Q(\mathbf e)=0,\qquad E=[\mathbf e]\in C_4,\qquad
\mathbf e=(1,0,1,1)
$$
图。保留一般双点迹、全部原尺度和真实一阶 germ。mean 仍只在原活动支撑使用；以下新条件全部来自完整最高及第二梯度。

在真实四截 ruling 与曲线的交除子中，令 $e$ 为单位值点原像 $R$ 的接触重数。逐几何点只余三型：

| 接触型 | 完整原条件给出的新限制 |
|---|---|
| $e=1$ | 两个实际限制头均为单位；余三点的整代数精确为 $u^3+\pi=0$，因而三余根互异 |
| $e=2$ | $\pi$ 为单位；$R$ 是真 $U$ 简单零点，其斜率与余二点常值相差一个 primitive cube root |
| $e=4$ | 三个 line restriction 系数精确为零；$R$ 是真 $U$ 二重零点；固定原位置满足 $h(Z,R)=\partial_Rh(Z,R)=0$ |

$e=3$ 整面为空。表中的“精确”是在下文明确的接触系数图内，包括其幂零厚度；不会把不同接触层的非平坦增厚拆成一个直和。四重面的固定位置代数有一个保全部根及重数的长度至多 $16$ 呈示，这不是原权重、尺度或全部临界概形的长度。

## 1. 原来源、真实外部点与尺度

采用当前原 U-atlas：
$$
\mathcal A=\mathbb Q[\epsilon]/(\epsilon^2)\oplus\mathbb Q\oplus\mathbb Q,
\qquad
\tau(x)=a_{\rm tr}x_0+x_1+bx_B+cx_C,\quad
a_{\rm tr}=1-b-c.
$$
原多项式为
$$
P(x)=\frac12\tau((x-\tau(x)\mathbf e)^3),
$$
$$
N(x)=\frac12\tau((d-f\mathbf e)x^2)
-\tau(x)\tau(dx)+f\tau(x)^2+\frac14\tau(xDx),
\quad d=D\mathbf e,\quad 2f=\tau(d).
\tag{1}
$$
它们满足
$$
P(x+t\mathbf e)=P(x),\qquad N(\mathbf e)=0.
\tag{2}
$$
记真正第五截面为 $\mathcal U(s)=\gamma_Zk_Z(s)$，避免与原代数元素
$\mathbf U=\gamma_Zq(Z)$ 混名。原完整两组系数是
$$
\mathscr P(s)=P(q(s))+\mathcal U(s)^3,\qquad
\mathscr N(s)=N(q(s))+m_Z\mathcal U(s)^2,
\tag{3}
$$
$$
4\mathscr P(s)=\sum_{j=0}^{15}s^j\partial_{V_j}\mathcal Q_3,
\qquad
-6\mathscr N(s)=\sum_{j=0}^{10}s^j\partial_{H_j}\mathcal Q_3.
\tag{4}
$$
因此每次普通短除、有限 jet、系数比较及下文的余式，都是同一完整原梯度的组合。$m_Z,\gamma_Z$ 为原单位，不增加自由 Gram 条件。

规范来源：

- [原 U-atlas](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)，blob bb166f1adf08d13bf28ce9badaf4ed7d16123a21；
- [真实五次与全部左核](R150-appendix-unit211-global-bidegree-nine-six-and-all-kernel-finite-zero-support.md)，blob ac97bf50bfa4477633098ea31c2e4bbc44620897；
- [单位顶点与三条半权 ruling 覆盖](R150-appendix-unit211-one-four-unit-vertex-quadric-face-and-original-half-weight-ruling-cover.md)，blob 3081ef4497bce923bb46f377d91c0f630926a6d1；
- [三条半权 ruling 的原 mean 排除](R150-appendix-unit211-one-four-three-half-weight-rulings-original-mean-exclusion.md)，blob 1ffbc7eaf52c3b4fc355ebe7af8d3b693c2c44a1。

后两篇已付：若 $Q(E)=0$，则 $E\in C_4$；其唯一原像 $R$ 满足
$$
q(R)=\kappa\mathbf e,\qquad
R\notin\{A,B,C,Z\},\qquad \kappa\ne0.
\tag{5}
$$
在未作本篇任何新提升前，准确保留
$$
m_Z\gamma_Z^2a_Z(R)^4h(Z,R)^2=0.
\tag{6}
$$
本篇没有先把 (6) 改成一个约化根条件。

原尺度也可直接恢复。若真实活动向量写成
$$
w_0=\frac{v(A)}{L_A},\quad
w_1=\frac1{r_A}(v/L)'_A,\quad
w_B=\frac{v(B)}{L_B},\quad w_C=\frac{v(C)}{L_C},
$$
则 (5) 的四分量给
$$
L_A=\frac{k_R(A)}{\kappa},\quad
L_B=\frac{k_R(B)}{\kappa},\quad
L_C=\frac{k_R(C)}{\kappa},\quad
\frac{L'_A}{L_A}=\frac{k'_R(A)}{k_R(A)}.
$$
所以
$$
w_0=\frac{\kappa v(A)}{k_R(A)},\quad
w_1=\kappa\theta(v/k_R)'_A,\quad
w_B=\frac{\kappa v(B)}{k_R(B)},\quad
w_C=\frac{\kappa v(C)}{k_R(C)},\qquad \theta=r_A^{-1}.
\tag{7}
$$
所有分母由原 value 尺度及 $\kappa$ 支付，$\theta$ 为原 germ 单位。第二式保留真实 value 加项，绝不是裸 $k'_A$。若另外规范 $\kappa=1$，必须同时把所有 $w$ 及 $\gamma_Z$ 除以 $\kappa$；相应原 Gram、$\mathbf U,m_Z$ 乘 $\kappa^{-2}$。本篇不需要这个额外规范。

## 2. 真 Segre 坐标、完整 normal expansion 与长度四障碍

在准确的光滑 $(1,4)$ atlas 中，同时运输原 $q,P,N,\mathbf e$，取
$$
q=(XF,YF,XG,YG),\qquad \gcd(F,G)=1,\qquad \deg F=\deg G=4,
$$
$$
E=(1,0,0,0),\quad R=[1:0],\quad F(R)\ne0,\quad G(R)=0.
\tag{8}
$$
过 $E$ 的四截 ruling 是 $L=\{q_2=q_3=0\}$。原 $P$ 不含 $q_0$，原 $N(E)=0$，故有准确普通系数分组
$$
P|_L=\pi q_1^3,\qquad N|_L=q_1(\alpha q_0+\beta q_1),
\tag{9}
$$
$$
\begin{aligned}
P(q)={}&\pi F^3Y^3\\
&+G\left[F^2Y^2\eta(X,Y)+FGY R_2(X,Y)+G^2R_3(X,Y)\right],\\
N(q)={}&F^2Y(\alpha X+\beta Y)+G\left[F S_2(X,Y)+G T_2(X,Y)\right].
\end{aligned}
\tag{10}
$$
$\eta$ 是一次式，$R_i,S_2,T_2$ 为标示次数的实际二元式；$\alpha,\beta,\pi$ 是真实限制系数，不是原权重，不预先取逆。

真实五截面空间 $W_5=\langle q_0,q_1,q_2,q_3,\mathcal U\rangle$ 维数五。在整个六维五次空间中，任一长度四除子的限制核维数二，因此
$$
\operatorname{rank}(W_5|_\Delta)\ge3
\quad(\operatorname{length}\Delta=4).
\tag{11}
$$
特别地，若某个常数 $u_*$ 满足
$$
G\mid(\mathcal U-u_*q_1),
\tag{12}
$$
则在完整 $\Delta=\{G=0\}$ 上五截面仅由 $q_0,q_1$ 张成，违反 (11)。这里完整保重根、切向长度和无穷远。

接触系数图是
$$
G=Y^eH_{4-e},\qquad H_{4-e}(R)\text{ 为单位},\quad 1\le e\le4.
\tag{13}
$$
式 (13) 对应前 $e$ 个系数精确为零、下一系数为单位的普通图。它们覆盖几何点，但不宣称任意跨层幂零变形都自动分解到某一固定层。

在余除子 $\{H_{4-e}=0\}$ 上，$F,Y$ 均可逆。置
$$
z=X/Y,\qquad u=\mathcal U/(FY),\qquad m=m_Z.
$$
(3)、(9) 给整余代数中的普通关系
$$
mu^2=-(\alpha z+\beta),\qquad u^3=-\pi,
$$
$$
\boxed{(\alpha z+\beta)^3+m^3\pi^2=0.}
\tag{14}
$$
它们从未丢掉余除子的重数。

## 3. 横截层 e=1：两个限制头的完整付款

先在特征零几何点证明 $\alpha\pi\ne0$，再按有限型下降付整层单位。

若 $\alpha=0,\pi\ne0$，(14) 给 $\beta^3+m^3\pi^2=0$，故 $\beta$ 为单位，且
$$
u=u_*:=m\pi/\beta
$$
于整个长度三余代数。$\mathcal U(R)=q_1(R)=0$，而 $R$ 与余除子不交，故 (12) 成立，矛盾。

若 $\alpha=\pi=0$，(14) 先给 $\beta=0$。此时 (10) 的两个限制部分都为零。设 $S$ 是余三次 $H_3$ 的一个根，重数 $r>0$，$s=\operatorname{ord}_S\mathcal U$。在 $S$，$F,Y$ 非零，故
$$
2s=\operatorname{ord}_SN(q)\ge r.
$$
若 $\eta(S)\ne0$，则 $3s=\operatorname{ord}_SP(q)=r$，矛盾。因此所有余根都在 $\eta=0$ 上。

若 $\eta\ne0$，则 $H_3$ 是该唯一根的三次幂。它与 $R$ 不同，在该根处 (10) 的首项阶数恰为 $3+1=4$，其余项至少六阶，不能为立方。若 $\eta=0$，ruling 方向是原中心化 plane cubic 的奇点；已刊完整原分类只给三条半权 ruling，而这些 ruling 已由原 mean 与真 germ 全闭。故 $\alpha=0$ 整面不可能。

现在若 $\pi=0,\alpha\ne0$，(14) 的三次式迫
$$
H_3\ \text{与}\ (\alpha X+\beta Y)^3
$$
成非零比例。在其唯一余根处，$N(q)$ 的限制项有恰一阶零点，normal 项至少三阶，故 $N(q)$ 恰一阶，不能等于 $-m\mathcal U^2$。矛盾。

因此横截层的 $\alpha=0$ 与 $\pi=0$ 两个闭面都没有几何点。所有 ring、接触图及原单位局部化均为有限型 QQ 代数，故
$$
\boxed{\alpha,\pi\text{ 是整个 e=1 原关联环中的单位。}}
\tag{15}
$$
这里的单位是由完整原空面付款；没有将一个未付 restriction 头直接反演。

## 4. 横截余三次的精确 étale 呈示

令 $H_3(X,Y)$ 的 $X^3$ 系数为 $h_0=H_3(R)$，它是 (13) 的单位。在整原层上，(14) 是两个同次三次的普通除法，故
$$
\boxed{
\frac{H_3(X,Y)}{h_0}
=\frac{(\alpha X+\beta Y)^3+m^3\pi^2Y^3}{\alpha^3}.
}
\tag{16}
$$
相应三维余代数与
$$
\boxed{\mathcal B=\mathcal R[u]/(u^3+\pi)}
\tag{17}
$$
精确同构：
$$
z=-\frac{mu^2+\beta}{\alpha},\qquad
u=-\frac{(\alpha z+\beta)^2}{m^2\pi}.
\tag{18}
$$
两个方向逐项回到 (14)；只使用已付的 $m,\alpha,\pi$。

(16) 的首一三次判别式为
$$
-\frac{27m^6\pi^4}{\alpha^6},
$$
所以余三次 étale，全部三余根互异。没有挑选其中一个根，也没有将整个原商误称为自由三维；自由三维的是这个明确的余除子环境。

一个可选的普通不变量记法是：将二元四次写成
$aX^4+bX^3Y+cX^2Y^2+dXY^3+eY^4$，置
$I=12ae-3bd+c^2$。由
$$
G=YH_3\ \propto\ Y[(\alpha X+\beta Y)^3+m^3\pi^2Y^3]
$$
直接得 $I(G)=0$。这只是同一三次式的系数后果。本文没有假设整个 quartic pencil 的 $I$ 不恒零，因而不据此额外宣称一个全局十四次位置界。

横截层仍保持 (6) 的原平方厚度；本节没有擅自令 $\mathcal U(R)=0$ 在任意非约化底上成立。

## 5. 切向且 pi 非零：只有二重接触，真 primitive-cube 斜率

设 $e\ge2,\pi\ne0$。以下先给有限 jet 的精确来源。在 $X=1$ 图置 $y=Y/X$、$F_0=F(R)$，并作有限普通除法
$$
\widehat U=\mathcal U/F=u_0+u_1y+u_2y^2+\cdots .
$$
只反 $F_0$，所需每个系数都是原截面系数的有限 DAG。

因为 (10) 的 $P/F^3$ 在三阶的唯一限制项是 $\pi y^3$，原 $\mathscr P/F^3$ 给
$$
u_0^3=0,\qquad
3u_0(u_1^2+u_0u_2)=0,\qquad
\pi+u_1^3+6u_0u_1u_2+3u_0^2u_3=0.
\tag{19}
$$
第三式使 $u_1^3$ 为单位加幂零项，故 $u_1$ 为单位；第二式再付 $u_0=0$，全部有有限几何级数的普通 inverse。由 $\mathscr N/F^2$ 的一次系数遂得
$$
\boxed{\mathcal U(R)=0,\qquad \alpha=0.}
\tag{20}
$$

若 $e\ge3$，二阶 $N$ 及三阶 $P$ 直接给
$$
\beta=-mu_1^2,\qquad \pi=-u_1^3,
\qquad u_*:=m\pi/\beta=u_1.
$$
在 $R$，
$$
(\mathcal U-u_*q_1)
(\mathcal U^2+u_*\mathcal Uq_1+u_*^2q_1^2)
$$
等于 (10) 中负的 normal 部分，阶数至少 $e+2$。第二因子除以 $y^2$ 后在 $R$ 的值为 $3u_1^2F_0^2$，是单位。因此普通 jet 递推给
$y^e\mid(\mathcal U-u_*q_1)$。在余除子上，(14) 同样给
$\mathcal U=u_*q_1$。两个因子互素，故得到 (12)，与真实长度四障碍矛盾。

所以
$$
\boxed{e\ge3,\ \pi\ne0\quad\text{整面为空。}}
\tag{21}
$$

在 $e=2$，余除子长度二。由 (14)、$\alpha=0$，其自由二元环境给常数关系
$\beta^3+m^3\pi^2=0$，故 $\beta$ 为单位，余二点上
$\mathcal U=u_*q_1,\ u_*=m\pi/\beta$。令
$$
\zeta=u_1/u_*.
$$
则 $\zeta^3=1$。若 $\zeta=1$，差 $\mathcal U-u_*q_1$ 在 $R$ 至少二阶、在整个余二次上为零，又得到 (12)。故 $\zeta-1$ 为原层单位，并有精确关系
$$
\boxed{\zeta^2+\zeta+1=0.}
\tag{22}
$$
这不是只选择一支复根。

若 $g_2$ 是 $G$ 在 $R$ 的二阶系数，$\mathscr N/F^2$ 的二阶系数还给
$$
\boxed{g_2S_2(R)=F_0\beta(\zeta^2-1).}
\tag{23}
$$
所以真实 normal 二次头 $S_2(R)$ 也为单位。原 $u_1$ 是单位，故此层 $R$ 是 $\mathcal U$ 的简单根；(20) 与原 $\mathcal U=\gamma_Za_Z^2h$ 进一步精确给
$$
h(Z,R)=0,\qquad \partial_Rh(Z,R)\text{ 为单位}.
\tag{24}
$$
此处 $q$ 仍是光滑 $(1,4)$ 的浸入，不能把 (24) 送进旧“简单零根分歧／奇异五坐标”的位置定理。

## 6. pi 为零的切向层：排 e=2、3，保真正四重面

现在先在几何点取 $\pi=0,e\ge2$。一次 $N$ 给 $\alpha=0$。

若 $e=2$ 或 $3$，余除子非空，(14) 给 $\beta=0$。若 $\eta$ 在某个余根非零，和 §3 相同的平方／立方阶数矛盾立即出现。因此，若 $\eta\ne0$，所有余根都在其唯一零点 $S\ne R$，所以 $\eta(R)\ne0$。在 $R$，(10) 的第一项阶数准确为 $e+2$，其余项至少 $2e+1$，故分别为四阶或五阶，均不能为立方。若 $\eta=0$，又是已经闭合的三半权 ruling。

故
$$
\boxed{e=2,\pi=0\text{ 整面为空；}\qquad e=3\text{ 整面为空。}}
\tag{25}
$$
结合 §5，整个 $e=2$ 层的 $\pi$ 已付单位。

当 $e=4$，(21) 首先迫几何点上 $\pi=0$。此时 $P(q)$ 至少六阶，所以 $\mathcal U$ 至少二阶，继而 $N$ 的二阶限制项迫 $\beta=0$。若 $\eta\ne0$ 但 $\eta(R)=0$，则 $P(q)$ 恰为七阶，不能为立方；若 $\eta=0$，三半权排除适用。因此
$$
\boxed{
e=4:\quad \eta(R)\ne0,\quad
\operatorname{ord}_R\mathcal U=2
}
\tag{26}
$$
在每个几何点成立。下一节把这一步的低阶幂零项完整提升，不把几何重数直接当原厚度。

## 7. 四重层的普通 nil 提升与原 double-root 返回

在精确四重图 $G=g_4Y^4$ 中，令
$\widehat U=\mathcal U/F=\sum_{i\ge0}u_i y^i$。因为 $P/F^3$ 的 normal 部分从六阶开始，原系数给
$$
[y^4]\widehat U^3=[y^5]\widehat U^3=0,
\qquad
\pi+[y^3]\widehat U^3=0.
\tag{27}
$$
§6 已证明 $u_0,u_1$ 在每个几何点为零、$u_2$ 在每个几何点非零。有限型原环中
$$
I=(u_0,u_1)\text{ 为幂零理想},\qquad u_2\text{ 为单位}.
\tag{28}
$$
这是先保留全部幂零项，而非把它们删掉。

记 $v=(u_0,u_1)^{\mathsf T}$。直接列出 (27) 的两个普通系数：
$$
\frac13
\binom{[y^4]\widehat U^3}{[y^5]\widehat U^3}
=(B+Q)v,
$$
$$
B=\begin{pmatrix}u_2^2&0\\2u_2u_3&u_2^2\end{pmatrix},
\qquad
Q=\begin{pmatrix}
2u_1u_3+u_0u_4&u_1u_2\\
u_0u_5+2u_1u_4&u_1u_3
\end{pmatrix}.
\tag{29}
$$
$\det B=u_2^4$ 为单位，$B^{-1}Q$ 的每项属于 $I$。取任意满足 $I^n=0$ 的有限 $n$，则
$$
(B+Q)^{-1}
=\left[\sum_{j=0}^{n-1}(-B^{-1}Q)^j\right]B^{-1}.
\tag{30}
$$
这是完整有限普通返回，分母只含已付的 $3,u_2$。于是 (27) 精确给
$$
u_0=u_1=0,\qquad \pi=0.
$$
再取 $\mathscr N/F^2$ 的一、二阶系数，精确得到
$$
\boxed{\alpha=\beta=\pi=0,\qquad
\mathcal U(R)=\mathcal U'(R)=0.}
\tag{31}
$$
(28) 的幂零性由整个有限型图的几何证明给出；(29)–(30) 是从幂零信息升到实际理想相等的必要步骤。没有仅凭 radical 把 (31) 强加原环，也没有宣称这里已经列出一个未经计算的数值幂零指数。

同一原六阶 $P$、四阶 $N$ 还给
$$
u_2^3=-g_4\eta(R)/F_0,\qquad
mu_2^2=-g_4S_2(R)/F_0.
$$
因此 $\eta(R),S_2(R)$ 均为单位，且有普通头关系
$$
\boxed{g_4S_2(R)^3+m^3F_0\eta(R)^2=0.}
\tag{32}
$$

$R\ne Z$ 与旧 $\gamma_Z$ 使 $\gamma_Za_Z(R)^2$ 为单位。由 (31) 对
$\mathcal U=\gamma_Za_Z^2h$ 作两次普通 Leibniz 展开，得到
$$
\boxed{h(Z,R)=\partial_Rh(Z,R)=0}
\tag{33}
$$
于这个精确四重原图。它是完整 $P/N$ 的新后果，比仅原 (6) 更强；没有把这一加强外推到横截层或跨接触层厚化。

## 8. 固定原核的八次判别式与长度至多 16 的位置核心

固定核的残余三次为
$$
h(z,t)=A t^3+B t^2+C t+D,
$$
$$
A=-(z+1),\quad B=3z^2+3z+5,\quad
C=-zL,\quad L=z^2-3z+22,\quad D=-z^2(z-5).
\tag{34}
$$
由三次判别式的普通普遍公式
$B^2C^2-4AC^3-4B^3D-27A^2D^2+18ABCD$，准确得
$$
\operatorname{disc}_t h=z^2\Xi(z),
$$
$$
\begin{aligned}
\Xi={}&B^2L^2-4z(z+1)L^3+4B^3(z-5)\\
&-27z^2(z+1)^2(z-5)^2
-18z(z+1)BL(z-5).
\end{aligned}
\tag{35}
$$
这是一个具体八次式；其最高系数为 $5$，且
$$
\Xi(0)=9600,\qquad \Xi(-1)=13900.
\tag{36}
$$
齐次判别式的另外二次因子在 $Z=\infty$。不把这些特殊自碰撞因子当外部重根。

确切地，$Z=0$ 时 $h(0,t)=t^2(5-t)$。外部条件 $R\ne Z$ 付 $t$ 单位，而
$$
3h-t\,\partial_t h=5t^2
$$
直接排除双根。$Z=\infty$ 时残余二元式为
$-Y^2(X+Y)$；外部根在 $Y\ne0$ 图，导数为 $-1$，同样不可能。$z=-1$ 时
$$
h=5t^2+26t+6,\qquad
(\partial_t h)^2-20h=556,
$$
也给完整普通单位。另若 $R=\infty$、$Z$ 有限，则原齐次式在 $R$ 的值及局部一阶系数分别为 $A=-(z+1)$ 与 $B$；恒等 $B-3z(z+1)=5$ 直接排除该双根。因此本节确已覆盖两位置的全部无穷远。

这些先行排除只用 (33)，没有计算新 gcd。

在余下有限图 $z(z+1)\ne0$，固定 $3+2$ Sylvester 伴随恒等式把
$$
\operatorname{Res}_t(h,\partial_t h)
=-A\,\operatorname{disc}_t h
=(z+1)z^2\Xi
$$
普通返到 $(h,\partial_t h)$。除的仅是刚由完整原双根面支付的 $z,z+1$，故
$$
\boxed{\Xi(Z)=0}
\tag{37}
$$
是本四重层的实际必要式。

于是可取完整位置环境
$$
\mathcal R_Z=\mathbb Q[z]/(\Xi),\qquad
q_R=t^2+\frac{2B}{3A}t+\frac{C}{3A},
$$
$$
\mathcal R_{\rm pos}
=\mathcal R_Z[t]/(q_R,h).
\tag{38}
$$
(36) 给 $z,z+1$ 在 $\mathcal R_Z$ 中的显式普通 inverse：分别用
$(\Xi-\Xi(0))/z$ 及 $(\Xi-\Xi(-1))/(z+1)$。因此 $q_R$ 确首一二次，且
$$
\boxed{\dim_{\mathbb Q}\mathcal R_{\rm pos}\le8\cdot2=16.}
\tag{39}
$$
(38) 不因式分解 $\Xi$，不选择一个 $t$ 根，所有原重数均保。还要继续保 $R\ne A,B,C,Z$、原尺度、权重、完整 mean、(3) 和真实 Segre 条件；(39) 只界定 $(Z,R)$ 位置核心，绝不声称全部临界环长度至多十六或整面已空。

所有无穷远结论都由 (34) 的齐次残余式给出，不用把仿射最高次降低误当缺点。固定原 $K$ 及 $\gamma_Z$ 没有改变。

## 9. 概形范围及真正剩余任务

本篇提供的新完整原限制为：

1. 横截四截面的三个余根精确构成整个 $u^3+\pi$ 的 étale 三次代数，给 (16)–(18) 及 quartic 的 $I=0$；
2. 二重接触的 primitive-cube 斜率、真实 $U$ 简单根和 normal $N$ 头单位，给 (20)、(22)–(24)；
3. 三重接触原图整空；
4. 精确四重层的低 jet nil 提升、真实 residual double root 及完整八次乘首一二次位置核心，给 (29)–(39)。

所有空面先用原系数和完整长度论证排几何点，再用有限型 QQ 代数的极大理想／Zariski 引理下降整个空环。非空层上的 exact 关系则另给了普通除法、有限 inverse 或 (29) 的 nil 提升，未把支集等式直接当厚度等式。

跨接触层的非平坦厚化仍由原 $G$ 全系数、(3)、(6) 控制；没有将该环替换成表中三个 ring 的不经证明的直和。$Q(E)\ne0$ 仍开放，表中三个剩余物理层也未排空。尤其不使用 $E(q(R))$：现有 mean 仅在活动支撑有原来源。

本篇没有执行程序、投影、gcd、因式分解或有限域试算；不续任何 Hcal、旧二十列或已冻结常数域尾。后继应使用这些真实新限制与同点原 $P/N$/尺度相容，而非重排旧执行对象。

