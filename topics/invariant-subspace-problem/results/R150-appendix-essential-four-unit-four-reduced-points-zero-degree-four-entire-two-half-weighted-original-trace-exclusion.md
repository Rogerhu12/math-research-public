# R150：四邻非零矩两半权族的新增加权节点恒等式与完整原排除

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**状态：已证明，纯纸面原恒等式；无数学程序执行。** 在原 rank-H4、孤立零单点、单位补空间 $1+1+1+1$ 中，假设零点恰邻全部四个活动点、$m\ne0$，且权为 $(a,-a,1/2,1/2)$ 及其活动标签置换。本文证明这个完整权族为空。

新增来源是全部活动节点的加权组合，连同真实零点 $E_w,P_w$，先在原理想中直接给出 $3v-1$。随后只用该精确原商中的 A/B 同一 $m^3$ 条件和零点第一矩，得到两个四次整系数多项式；完整手写模 $5$ 除法支付其固定八阶 Sylvester 常数非零。原四 mean、全部代入误差和真实单位像在下文逐项保留。没有续算此前失败的七纯参数输入或其任何尾部。

## 1. 完整原范围与真实节点

四个活动列为 $u_A,u_B,u_C,u_D$，孤立零列为 $w$；它们来自五个不同真实物理点，五个原列独立。允许任一物理参数位于无穷远。设

$$
(a_A,a_B,a_C,a_D)=(a,-a,\tfrac12,\tfrac12),\qquad
U_i=K(u_i,w),\qquad m=\tau U,
$$

$$
\tau V=\sum_i a_iV_i .
\tag{1}
$$

这里 $a,U_i,m$ 都是当前命名原图的单位。令 $G$ 为活动 Gram 矩阵，原定义为

$$
D=G\operatorname{diag}(a_i),\qquad d=D\mathbf1,\qquad
F=\tfrac12\tau d,
$$

$$
E_i=\sum_j a_jG_{ij}^2-2(Dd)_i-2d_i^2+4Fd_i,
\tag{2}
$$

$$
N(V)=\tfrac12\tau((d-F)V^2)-(\tau V)\tau(dV)
       +F(\tau V)^2+\tfrac14\tau(V D V),
$$

$$
P(V)=\tfrac12\tau V^3-\tfrac32(\tau V)\tau V^2+(\tau V)^3 .
\tag{3}
$$

使用同一点的全部节点条件

$$
P_i=P(G_i),\qquad N_i=N(G_i),\qquad
C_i=P_i+U_i^3,\qquad H_i=N_i+mU_i^2,
\tag{4}
$$

以及真实零点条件

$$
E_w=\tau U^2-2(\tau U)^2,\qquad P_w=P(U).
\tag{5}
$$

它们来自[原五点字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)。下文没有对任意自由 Gram 坐标求新偏导，也没有省略 $H_i$ 中的 $mU_i^2$。

[完整三半权面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-triple-half-weight-and-three-line-central-cubic-exclusion.md)已经处理 $a=\pm1/2$，故在其余原图上

$$
g=1-2a,\qquad h=1+2a,\qquad\Delta=gh=1-4a^2
\tag{6}
$$

为单位。边 $x=G_{AB}$ 也是真单位：原 $P(G_A)$ 含因子 $x$，而 $C_A=0$ 与 $U_A$ 单位付其值为单位。其完整来源见[四 mean 正规形](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-half-weights-four-mean-normal-form-and-half-pair-edge-unit.md)。

从现在起将 $G,U,m$ 同次除以 $x$，保持 $G_{AB}=1$。真实 mean 的尺度是 $x^2$，$P_i,N_i,C_i,H_i,P_w$ 的尺度是 $x^3$，$m=\tau U$ 的尺度是 $x$；恢复只乘已付 $x$。全部 $P_i,N_i$ 在原节点商中都是单位。本文不借未知纯参数范数来支付它们。

## 2. 全四 mean 的普通来源与保重数参数环境

为明确所有误差，先在未归一边上记

$$
x=G_{AB},\quad y=G_{CD},\quad p=G_{AC},\quad q=G_{AD},
\quad r=G_{BC},\quad s=G_{BD}.
$$

取

$$
\mathsf P=(p+q)/2,\quad\mathsf R=(r+s)/2,\quad
\mathsf U=(p-q)/2,\quad\mathsf V=(r-s)/2,
$$

$$
L=\mathsf P-\mathsf R,\quad Z=\mathsf U-\mathsf V,\quad
B=g\mathsf P+h\mathsf R,\quad M=g\mathsf U+h\mathsf V,
$$

$$
T=2B-\Delta x,\qquad\eta=L-2ax,\qquad
Y=y+\frac{\Delta\eta}{4a},\qquad
Q=Z^2-\eta^2-\frac{\Delta x^2}{4}.
\tag{7}
$$

$M,T,Y,Q$ 是本节必要式；均不被反演。令

$$
\mathcal S=-\frac{B^2}{2}-\frac{\Delta L^2}{2}
+\frac{\Delta Z^2}{2}-4a^2xB+2a\Delta xL,\qquad
\mathcal C=a[(2ax-L)B-2axy].
$$

完整四原 mean 给以下普通身份：

$$
\begin{aligned}
E_A&=\mathcal S/2+axT+\mathcal C/(2a)+M^2/4+MZ/2,\\
E_B&=\mathcal S/2-axT-\mathcal C/(2a)+M^2/4-MZ/2,\\
E_C&=\mathcal C+M(aZ+2a^2x),\\
E_D&=\mathcal C+M(aZ-2a^2x).
\end{aligned}
\tag{8}
$$

反向依次为

$$
\begin{aligned}
M&=(E_C-E_D)/(4a^2x),\\
\mathcal C&=E_C-M(aZ+2a^2x),\\
\mathcal S&=E_A+E_B-M^2/2,\\
T&=(E_A-E_B-\mathcal C/a-MZ)/(2ax),\\
Y&=-\mathcal C/(2a^2x)+(T/2)(1-L/(2ax)),\\
Q&=\frac2\Delta\left[\mathcal S+
 T\left(\frac{B+\Delta x/2}{4}+2a^2x\right)\right].
\end{aligned}
\tag{9}
$$

因此四 mean 理想精确等于 $\langle M,T,Y,Q\rangle$，包括非约化厚度。只使用旧单位 $a,x,\Delta$ 和有理常数。

定义

$$
\omega=a^2,\qquad v=1+\frac{\eta}{ax},\qquad \zeta=\frac Zx,\qquad
q_\zeta=\zeta^2-\omega v(v-2)-\frac14.
\tag{10}
$$

式 (9) 给 $q_\zeta=Q/x^2$ 的完整原来源。归一后的六边为

$$
\begin{aligned}
G_{AB}&=1,&G_{CD}&=-\Delta(v-1)/4,\\
G_{AC}&=h[a(v-1)+\zeta]/2+h^2/4,&
G_{AD}&=h[a(v-1)-\zeta]/2+h^2/4,\\
G_{BC}&=-g[a(v-1)+\zeta]/2+g^2/4,&
G_{BD}&=-g[a(v-1)-\zeta]/2+g^2/4 .
\end{aligned}
\tag{11}
$$

始终保整个首一环境

$$
\mathbb Q[\omega,v,a,\zeta]/(a^2-\omega,q_\zeta).
\tag{12}
$$

没有选择 $a$ 或 $\zeta$ 的单根；$\zeta=0$、二次重根及全部未知 cross 边保持完整。

下文引用的原节点表是[完整节点表](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-half-weights-complete-node-table-and-opposite-neighbor-sum-unit.md)的纯证明，而非失败源码的未返回结果。其普通误差有固定明确恢复：先依次置 $M,T,Y$ 为零，每步用多项式差商保留相应因子；再按首一 $q_\zeta$ 短除。余式恒等来自原 (3) 的完整展开。因此每一表项与原 $P_i,N_i$ 的差都是四原 mean 的组合。以下在该精确商工作，末端再用 (9) 返回，不把模 mean 的身份误称自由环字面身份。

## 3. 新增加权节点恒等式直接给 $3v-1$

记

$$
c=a\Delta,\quad H=6\omega v-1,\quad Y_*=3av,\quad
D_0=6\omega v-(v+1)/2,
$$

$$
X_*=a[(3+4\omega)v-1],\qquad k_\pm=a(v+1)\pm\zeta .
$$

完整表为

$$
\begin{array}{c|c|c}
i&P_i&N_i\\ \hline
A&c(H+Y_*)/8&c(D_0+X_*)/16\\
B&-c(H-Y_*)/8&-c(D_0-X_*)/16\\
C&c k_+(4k_+^2+3\Delta v)/32&
c[8avk_+^2+\Delta(3v+1)k_+-2a\Delta v]/64\\
D&c k_-(4k_-^2+3\Delta v)/32&
c[8avk_-^2+\Delta(3v+1)k_--2a\Delta v]/64 .
\end{array}
\tag{13}
$$

将表右侧先视为自由 $\zeta$ 多项式并用帽号表示。A/B 加权和准确为

$$
a(\widehat P_A-\widehat P_B)
 -2a(\widehat N_A-\widehat N_B)
=\frac{\omega\Delta(v-1)}8.
\tag{14}
$$

C/D 加权和为

$$
\begin{aligned}
&\frac{\widehat P_C+\widehat P_D}{2}
 -(\widehat N_C+\widehat N_D)\\
&\quad=
\frac{\omega\Delta}{16}
 [4\omega(1-3v)+v+1]
+\frac{\omega\Delta(v+3)}8q_\zeta .
\end{aligned}
\tag{15}
$$

例如令 $s_0=a(v+1)$，式 (15) 左侧先精确化为

$$
\frac{\omega\Delta}{32}
[4\omega(v+1)^2(1-v)+4(v+3)\zeta^2+\Delta(v-1)].
$$

把 $\zeta^2=q_\zeta+\omega v(v-2)+1/4$ 代回即得 (15)，所以没有漏掉首一关系误差。

令 $\mathcal E_{\rm mean}=\tau(P_i-\widehat P_i-2N_i+2\widehat N_i)$，它按 §2 是完整原 mean 组合。由 (14)(15)

$$
\tau(P_i)-2\tau(N_i)
=\frac{\omega\Delta^2}{16}(3v-1)
 +\frac{\omega\Delta(v+3)}8q_\zeta
 +\mathcal E_{\rm mean}.
\tag{16}
$$

另一方面，仅由原定义 $m=\tau U$，有**未使用任何节点商**的普通身份

$$
\tau(P_i)-2\tau(N_i)
=\sum_i a_iC_i-2\sum_i a_iH_i-2P_w-mE_w.
\tag{17}
$$

因为 $2P_w+mE_w=\tau U^3-2m\tau U^2$。若暂将 $m$ 独立于 $\tau U$，且 $H_i=N_i+(\tau U)U_i^2$，则 (17) 右边须另加 $(m-\tau U)E_w$；本文始终沿原定义工作。

由旧 $\omega=a^2$、$\Delta$ 单位，(16)(17) 给 $3v-1$ 本身的完整普通原来源：

$$
\begin{aligned}
3v-1={}&\frac{16}{\omega\Delta^2}
\left[\sum_i a_iC_i-2\sum_i a_iH_i-2P_w-mE_w
-\mathcal E_{\rm mean}\right]\\
&-\frac{2(v+3)}{\Delta}q_\zeta .
\end{aligned}
\tag{18}
$$

这是新的全图条件。此处没有先假设 $v,v-1,D_0$ 非零，也没有使用失败输入的七标量联合尾。

## 4. 精确 $v=1/3$ 原商及全部代入误差

由 (18) 可直接在原理想中置 $v=1/3$；不是仅选择一个约化剩余点。完整二次环境成为

$$
a^2=\omega,\qquad
\zeta^2=\frac{9-20\omega}{36}.
\tag{19}
$$

若 $F(v)$ 是任一已出现多项式，定义

$$
\partial_{1/3}F=
\frac{F(v)-F(1/3)}{v-1/3}.
\tag{20}
$$

分子可整除，故 (20) 是普通多项式；其误差由 (18) 的原倍返回。原 $q_\zeta$ 与 (19) 之差也含 $v-1/3$。对于后续已付分母的有理式 $A/B$，使用

$$
\frac{A(v)}{B(v)}-\frac{A(1/3)}{B(1/3)}
=
\frac{A(v)B(1/3)-A(1/3)B(v)}{B(v)B(1/3)}
\tag{21}
$$

并对分子取 (20)。$B(1/3)$ 的单位资格只从同一原节点单位的像取得；不先宣布裸参数式是单位。

以下所有身份都可以由 (9)(18)(20)(21) 完整返回四 mean、八节点及 $E_w,P_w$。$\zeta$ 的两个根和所有厚度仍保留。

## 5. A/B 的同一 $m^3$ 原条件给四次 $f_4$

在 (19) 上定义

$$
p_\pm=2\omega-1\pm a,\qquad
n_\pm=3\omega-1\pm2a\omega .
$$

完整 A/B 表变为

$$
P_A=\frac c8p_+,\quad P_B=-\frac c8p_-,
\qquad
N_A=\frac c{24}n_+,\quad N_B=-\frac c{24}n_- .
\tag{22}
$$

直接乘回

$$
p_+p_-=-\Delta(\omega-1),\qquad
n_+n_-=\Delta(\omega-1)^2,
$$

$$
P_AP_B=\frac{c^2\Delta(\omega-1)}{64},\qquad
N_AN_B=-\frac{c^2\Delta(\omega-1)^2}{576}.
\tag{23}
$$

左侧是真正原节点单位，所以 $\omega-1$ 在当前原商中为单位。未以未知范数代替原单位来源。

保全部原标签，令

$$
Z_i=U_iH_i-mC_i=N_iU_i-mP_i,
$$

$$
F_i=N_i^2H_i-m(U_iN_i+mP_i)Z_i
=N_i^3+m^3P_i^2 .
\tag{24}
$$

这些是普通原身份。于是同一 $m$ 的差为

$$
\frac{N_A^3}{P_A^2}-\frac{N_B^3}{P_B^2}
=\frac{F_A}{P_A^2}-\frac{F_B}{P_B^2}.
\tag{25}
$$

定义

$$
f_4(\omega)=7\omega^4-12\omega^3+2\omega^2+4\omega-1 .
\tag{26}
$$

由 (22) 完整展开得到

$$
\frac{N_A^3}{P_A^2}-\frac{N_B^3}{P_B^2}
=\frac{c\,f_4(\omega)}{108(\omega-1)^2}.
\tag{27}
$$

为核定所有系数，(27) 的偶分子除以2为

$$
\begin{aligned}
E_6={}&112\omega^6-248\omega^5+135\omega^4
 +36\omega^3-46\omega^2+12\omega-1\\
={}&\Delta^2 f_4 .
\end{aligned}
\tag{28}
$$

它可由
$(3\omega-1)^3[(2\omega-1)^2+\omega]
-12\omega^2(3\omega-1)^2(2\omega-1)
+12\omega^3(3\omega-1)[(2\omega-1)^2+\omega]
-16\omega^5(2\omega-1)$
逐项得到。因而

$$
f_4=\frac{108(\omega-1)^2}{c}
\left(\frac{F_A}{P_A^2}-\frac{F_B}{P_B^2}\right)
\tag{29}
$$

连同 §4 误差，是完整原理想中的必要式。

## 6. C/D 全二次商与零点第一矩给四次 $g_4$

仍保同一个 (19)，令 $k_\pm=4a/3\pm\zeta$。二者满足

$$
k^2-\frac{8a}{3}k+\frac{28\omega-3}{12}=0.
\tag{30}
$$

这是整二次代数的恒等式，不挑单根。将完整表 (13) 在 $v=1/3$ 后按 (30) 普通短除，得到

$$
P(k)=\frac c{144}
 [(68\omega+9)k-4a(28\omega-3)],
$$

$$
N(k)=\frac c{288}
 [(9-4\omega)k-16a\omega].
\tag{31}
$$

定义

$$
D_3=1856\omega^3-2224\omega^2+828\omega-81,\qquad
B_3=1216\omega^3-1520\omega^2+756\omega-81.
\tag{32}
$$

由 (30)(31) 的普通乘法，

$$
N_CN_D=\frac{c^2D_3}{576^2}.
\tag{33}
$$

因此 $D_3$ 是实际原 $N_CN_D$ 的单位像，全部 $\zeta=0$ 和其它二次碰撞仍保留。这里无需反演 $k_\pm$、$(28\omega-3)$、$(9-4\omega)$ 或二次判别式。

记 $r_i=P_i/N_i$。A/B 的直接差和 C/D 的完整和分别为

$$
a(r_A-r_B)=\frac{6\omega}{\omega-1},\qquad
\frac{r_C+r_D}{2}=\frac{2B_3}{D_3}.
\tag{34}
$$

第二式可直接以 (31) 两个分母相乘核对：实际分母括号乘积是 $D_3/4$，两个交叉分子之和是 $B_3/2$。

定义第二个四次式

$$
g_4(\omega)=3904\omega^4-4912\omega^3
 +2156\omega^2-417\omega+27 .
\tag{35}
$$

由 (34)

$$
\tau r-1=\frac{3g_4}{(\omega-1)D_3};
\tag{36}
$$

其分子恒等式为

$$
(5\omega+1)D_3+2(\omega-1)B_3=3g_4 .
$$

原定义 $m=\tau U$ 与 (24) 则给

$$
\tau r-1=-\sum_i\frac{a_i Z_i}{mN_i}.
\tag{37}
$$

所以

$$
g_4=-\frac{(\omega-1)D_3}{3m}
 \sum_i\frac{a_iZ_i}{N_i}
\tag{38}
$$

连同 §4 的全部普通误差，属于完整原理想。没有把四个节点的不同立方根拼接为同一点。

## 7. 手写模 $5$ 完整短除与固定 QQ 普通证书

$f_4,g_4$ 的真实次数均为4，最高系数 $7,3904$ 都是 $5$-整单位。它们模 $5$ 不降次，分别为

$$
f=2\omega^4+3\omega^3+2\omega^2+4\omega+4,
$$

$$
g=4\omega^4+3\omega^3+\omega^2+3\omega+2.
$$

置 $h=\omega^3+\omega^2+2$、$q=\omega^2+2$，完整普通除法链为

$$
\begin{aligned}
g&=2f+2h,\\
f&=(2\omega+1)h+q,\\
h&=(\omega+1)q+3\omega,\\
q&=2\omega(3\omega)+2 .
\end{aligned}
\tag{39}
$$

每行逐系数乘回，末余 $2$ 是单位。因此两个固定整系数四次式的八阶 Sylvester 行列式模 $5$ 非零，故在 $\mathbb Q$ 非零。

具体普通证书可不展开地严格定义：取基 $1,\omega,\ldots,\omega^7$，令矩阵的八列依次为

$$
f_4,\ \omega f_4,\ \omega^2 f_4,\ \omega^3 f_4,\
g_4,\ \omega g_4,\ \omega^2 g_4,\ \omega^3 g_4.
$$

设该矩阵为 $\mathscr S$，$e_0=(1,0,\ldots,0)^t$。由 (39) 已知 $\det\mathscr S\ne0$，将
$\operatorname{adj}(\mathscr S)e_0/\det\mathscr S$
的前四项、后四项分别作为两个三次以下多项式的系数，便得到

$$
A(\omega)f_4(\omega)+B(\omega)g_4(\omega)=1,
\qquad A,B\in\mathbb Q[\omega].
\tag{40}
$$

这是完整普通多项式身份的定义，不要求运行或展开伴随矩阵。模 $5$ 在此仅证明两个固定整数一元式的 QQ 常数证书非零；没有把某个模剩余点空性直接提升为任意特征零参数图。

## 8. 普通全局回返、全部厚度与整个族闭合

把 (29)(38) 代入 (40)，再把 (24)、(37)、(18) 和 (9) 逐次代回，即给当前原局部化环中的 $1$。所有出现的逆只有

$$
a,\ \Delta,\ x,\ m,\ U_i,\ P_i,\ N_i,\
\omega-1,\ D_3
$$

及非零有理常数。其中前五类来自命名原图与既刊三半权面，$P_i,N_i$ 来自原 (4)，最后两类由 (23)(33) 的真实原单位像付款。若回到未局部化普通多项式环，乘这些实际分母的有限积即可得到一个旧原单位正倍数的完整原标签恒等式。

$v-1/3$ 由 (18) 本身属于原理想，而非仅在约化点集消失；因此 §4 的差商没有删掉 $v$ 的厚度。(19)(30) 全程保两个根与重根，未反演 $\zeta$。各条件单位的专门化像由“原单位加原理想项”付款，不遗漏分母零面。所有未知活动边、五个真实物理点的无穷远情形也没有被删除。

由此

$$
I_{\mathrm{phys},\,1^4,\ \deg(w)=4,\ m\ne0,\ 
(a,-a,1/2,1/2)}=(1)
\tag{41}
$$

在上述原局部化范围成立；$a=\pm1/2$ 的三半权边界已由 §1 引用的整面定理覆盖。因此整个两半权权族、包括全部活动标签置换，均被完整排除。

本结论只涉及此权族。它不自动排除四邻的一般权或中心三次不可约的其它权族，也不宣称整个 R150 或不变子空间问题完成。

## 9. 与已失败首次输入的准确关系

此前两半权七纯参数 FIRST 的实际失败停在四元系数代数取 $\mathbb Q(\omega,v)$ 基分量的断言，任何联合 gcd、纯参数覆盖、因式或整域末端均未返回，原目标保持冻结。本篇没有修复、重跑或继续它。

静态原因是其规范 $n_i=64N_i^3/(a\Delta P_i^2)$ 在 $a\mapsto-a$ 下带整体负号：$n_A\mapsto-n_B$，所以 $n_A-n_B$ 已为偶部，额外除以 $a$ 后不能当作纯基域元素。本文从完整原加权节点 (17) 出发，直接支付 $3v-1$ 后使用原值 (25)(37)，并且始终在完整二次环境中运输，未借用上述错误下降。

本文所有结果均为纸面恒等式及固定常数伴随定义，没有数学程序运行，也没有新的执行回执。
