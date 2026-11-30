# R150：u0 两个真 D 节点的全基自由七元、十四元原值呈示与原 z 单位后的长度界

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**新增结论。** 在同一三邻、原 $m\ne0$、完整活动 $K_4$、$u=0$ 图中，两个真 D 节点给出的 $(q_z,\nu_1)$ 商，尚未反演 $z$ 时就在两参数系数环上**自由秩七**。证明使用两个实际原式的最高权齐次部分及全部初始 syzygy，而不是先作泛域计算再把维数外推到参数零面。

加入已经付款的完整 mean 头 $\mathfrak h$ 及真首一 $b^2$ 后，得到自由十四元环境。剩余两个 mean 与五个同一 $m$ 节点给完整七个余源及十四行、九十八列的准确呈示。

此外，未局部化 D 商有一个明确的 $\alpha^2$ 双重商；含 $b$ 后为自由四元商，且均被 $z$ 杀掉。原 $z$ 单位因此使每个固定参数纤维的 D 核心长度至多5，含 $b$ 后至多10。这里不称局部化后的代数自由五元／十元，也不声称存在一个全基环直积的二重分量。

全文纯证明，数学程序执行0次。全部原头零、参数厚度、三点同点性及完整物理限制保留。

## 1. 原来源和两个实际多项式

引用：

- [一般 n 非零完整原矩阵与真 PD 二次来源](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)；
- [全 D-star 普通原恒等式](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-general-nonneighbor-star-delta-original-identities.md)；
- [u0 三条完整 mean](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-three-original-quadratics-and-head-preserving-linear-source.md)；
- [整个均值公共头零面 ordinary 排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-entire-common-mean-head-zero-ordinary-exclusion.md)；
- [双首一四元原值模型及三十二列](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-two-monic-original-four-environment-and-thirty-two-columns.md)，最终排版 blob 6feccec65fbd7916442aaf7e11c7452c045aba2b；
- [真 D 首一 alpha 五次与全二十元必要环境](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-original-D-monic-alpha-five-and-twenty-environment.md)，原稿 blob 117238fc768767d1d02d762a6375dd28cf98fd72。

仍记
$$
d=1-n,\quad R=2n-1,\quad c=3-2n,\quad
\mathfrak h=4n\beta-c.
\tag{1}
$$
原 $n,d,R,z$ 均已付款；本篇前半首先只用
$$
\mathcal A=\mathbf Q[n,\beta,(ndR)^{-1}].
\tag{2}
$$
它是原多项式环的局部化，因而仍是整的唯一分解环。后面先在这个普遍系数环证明自由性，再对任意允许的参数环作基变换；不会在非约化参数环中擅自使用唯一分解。

令
$$
\ell=\frac{3d\alpha+3\beta^2-3\beta/2}{2n},
\qquad r_\alpha=\frac{d(2n\alpha+3\beta)}{2n},
$$
$$
q_z=z^2-\ell z-\alpha^2r_\alpha.
\tag{3}
$$
完整原来源是
$$
q_z=\frac{2P_D}{nR}.
\tag{4}
$$
第二个原式是
$$
\nu_1=Lz+\alpha^2K,
\tag{5}
$$
其中
$$
\begin{aligned}
L={}&8n^2R\alpha(n\alpha+\beta)
+n(-10d^2+6d-1)\alpha\\
&+2n(2n+1)\beta^2-(5n^2-5n+3)\beta+dc/2,
\end{aligned}
$$
$$
K=cd^2+2n(d^2+3d-1)\beta+
2n^2(2d^2+2d-1)\alpha.
\tag{6}
$$
用原 D 不变量 $Q,\kappa,\Delta$，其完整未取商返回为
$$
\boxed{
\nu_1=
\frac{8n}{R}(N_D-P_D)
+\frac{2n\kappa}{R}E_D-\frac{4\Delta}{zR}N_w^0.}
\tag{7}
$$
这里 $N_w^0=N((v,0))$ 是原零点二次来源的旧单位缩放。恢复后的商中 $N_w^0=E_D=0$；所有恢复误差在所引完整原稿中都有普通标签。

记
$$
A=8n^3R,\qquad
\widehat\nu=\nu_1/A.
\tag{8}
$$
$A$ 是旧单位。这里 $A$ 只是一个显示的系数，不是新的活动点或活动权。

## 2. 真实最高权形和全初始 syzygy

只给多项式变量赋权
$$
\operatorname{wt}(\alpha)=2,\qquad \operatorname{wt}(z)=3;
$$
$n,\beta$ 及系数环的所有元素权为0。在相同总权下，用 $z>\alpha$ 的字典序打破平局。

从(3)、(5)–(8)直接读出
$$
\boxed{
\operatorname{in}_{\rm wt}(q_z)=q_6:=z^2-d\alpha^3,\qquad
\operatorname{in}_{\rm wt}(\widehat\nu)=h_7:=\alpha^2z.}
\tag{9}
$$
这些是真原多项式的最高权部分，不是任意指定的变形。

在 $\mathcal A[\alpha,z]$ 中，$q_6$ 与 $\alpha^2z$ 互素：$q_6$ 不被 $\alpha$ 或 $z$ 整除，且 $d$ 是单位。因此所有二元 syzygy 都准确形如
$$
\boxed{
Uq_6+Vh_7=0
\ \Longrightarrow\
U=-Wh_7,\quad V=Wq_6}
\tag{10}
$$
其中 $W\in\mathcal A[\alpha,z]$。理由是唯一分解给 $q_6\mid V$，再代回；不用任何新的参数分母。

由(10)可在整个系数环证明
$$
\boxed{
\operatorname{in}_{\rm wt}(q_z,\widehat\nu)
=(q_6,h_7).}
\tag{11}
$$
下面把通常省略的消去论证写全。

取 $F=Uq_z+V\widehat\nu$ 的一个表示，使
$$
M=\max\{\operatorname{wt}U+6,\operatorname{wt}V+7\}
$$
在所有表示中最小。若两个最高权项不相消，则 $F$ 的最高权部分直接在 $(q_6,h_7)$。若最高权相消，(10)给
$U_{\rm top}=-Wh_7,\ V_{\rm top}=Wq_6$。
替换
$$
U\longmapsto U+W\widehat\nu,\qquad
V\longmapsto V-Wq_z
$$
不改变 $F$，且两个最高权都降低，与 $M$ 的最小性矛盾。若其中一个乘子为零，直接采用另一个即可。

这证明了(11)的非平凡包含；反向由(9)立即成立。因此不是只在分式域中得到相同 Hilbert 数。

## 3. 第三个首一规则的完整原乘子

齐次理想 $(q_6,h_7)$ 的首项理想为
$$
(z^2,\alpha^2z,\alpha^5).
\tag{12}
$$
可直接核全部三个齐次规则：
$$
q_6=z^2-d\alpha^3,\qquad h_7=\alpha^2z,\qquad \alpha^5.
$$
第一个交叠给
$zh_7-\alpha^2q_6=d\alpha^5$；
$q_6$ 与 $\alpha^5$ 的交叠是 $-d\alpha^8$；
$h_7$ 与 $\alpha^5$ 的交叠为零。因为 $d$ 为单位，三者的全部交叠都返回上述规则，故(12)完整成立。

现在为实际非齐次原式构造第三规则，而不只援引初始理想。令
$$
T_5=\frac{z\nu_1-Lq_z}{dA}
=\frac{\alpha^2r_\alpha L+(\alpha^2K+\ell L)z}{dA}.
\tag{13}
$$
其唯一最高权项为 $\alpha^5$；其系数来自
$\alpha^2(d\alpha)(A\alpha^2)/(dA)=\alpha^5$。

置
$$
V(\alpha)=\frac{\alpha^2K+\ell L}{dA}.
$$
因为 $L/A$ 是一个首一的 $\alpha$ 二次式，普通短除唯一给
$$
V(\alpha)=S(\alpha)\frac{L}{A}+V_1(\alpha),
\qquad \deg_\alpha S\le1,\quad \deg_\alpha V_1<2.
\tag{14}
$$
这里只除已付 $A$；不反演 $L$ 或其值。

定义
$$
\boxed{q_5=T_5-S\widehat\nu.}
\tag{15}
$$
于是
$$
q_5=\alpha^5+a_4\alpha^4+\cdots+a_0+
(b_1\alpha+b_0)z
\tag{16}
$$
且各系数都在 $\mathcal A$ 中。扣去的
$S\alpha^2K/A$ 次数至多4，所以 $\alpha^5$ 头仍为1。

其完整原两源乘子是
$$
\boxed{
q_5=-\frac{L}{dA}q_z+
\left(\frac{z}{dA}-\frac S A\right)\nu_1.}
\tag{17}
$$
此处连 $z^{-1}$ 都没用。$q_5$ 是带 $z$ 一次项的实际二元规则，须与前稿纯 $\alpha$ 五次 $q_\alpha$ 区分。

由(11)–(12)，实际三个首一规则
$$
q_z,\quad \widehat\nu,\quad q_5
\tag{18}
$$
的首项正为 $z^2,\alpha^2z,\alpha^5$，并且生成原来的
$(q_z,\nu_1)$。对任何该理想中的非零多项式，其首项必须属于(12)；因此(18)是一套完整首一 Gröbner 规则。这里已用(10)检查所有初始 syzygy，不是假定任意三条规则相容。

## 4. 整个系数环上的自由七元及任意参数厚度

由(18)，唯一标准项是
$$
\boxed{
\mathcal E_7=(1,\alpha,\alpha^2,\alpha^3,\alpha^4,z,\alpha z).
}
\tag{19}
$$
首一除法说明它们生成
$$
\mathcal D_7=\mathcal A[\alpha,z]/(q_z,\nu_1).
$$
若它们的非零 $\mathcal A$ 线性组合属于原理想，该组合的首项本身仍是(19)中的标准项，与(12)矛盾。因此它们线性无关：
$$
\boxed{\mathcal D_7\simeq\mathcal A^7.}
\tag{20}
$$

这是一个在普遍系数环上的明确同构。对任意 $\mathcal A$ 代数 $C$，包括非约化环，张量后仍给
$$
C[\alpha,z]/(q_z,\nu_1)\simeq C^7.
\tag{21}
$$
这里的多项式均取同一系数像。没有要求 $\beta$、某个一次头、判别式或新常数非零；也没有通过“泛域长度7”来推断(21)。

普通正规形可依(18)的固定次序反复约去首项，并保留两个原商：用到 $q_5$ 时，再按(17)换回 $q_z,\nu_1$。每步严格降低上述正权项序，所以有限终止，全部原乘子仍在同一个系数环中。

## 5. 显式双重商，不冒称直积分量

因为
$$
q_z,\nu_1\in(z,\alpha^2),
$$
有一个真实满射
$$
\boxed{
\pi:\mathcal D_7\twoheadrightarrow
\mathcal Q_2:=\mathcal A[\epsilon]/(\epsilon^2),
\qquad \alpha\mapsto\epsilon,\quad z\mapsto0.}
\tag{22}
$$
原 $(z,\alpha^2)$ 厚度在这里完整保留，没有改成 $(z,\alpha)$。

在(19)基下，$\pi$ 把 $1,\alpha$ 映成 $\mathcal Q_2$ 的两基，其余五项映成零。因此
$$
\boxed{
0\longrightarrow\mathcal K_5
\longrightarrow\mathcal D_7
\overset{\pi}{\longrightarrow}\mathcal Q_2
\longrightarrow0,
\qquad
\mathcal K_5=
\mathcal A\{\alpha^2,\alpha^3,\alpha^4,z,\alpha z\}.}
\tag{23}
$$
这是系数模的分裂精确列，所以任意参数基变换仍精确；$\mathcal K_5$ 同时是环映射的核，因而是一个理想。

(23)不声称 $\mathcal Q_2$ 是原环的一个直积因子，也不声称存在几何上独立、长度恰2的分量。额外根可能与该双重商发生碰撞；这些碰撞和全部参数厚度都由(23)保留。

前稿的纯五次也给这种厚度一条可见的普通核验。若
$$
C_5=\alpha^2K^2+\ell LK-r_\alpha L^2,
$$
则有两条未局部化身份
$$
\boxed{zC_5=(Kz-r_\alpha L)\nu_1-LKq_z,}
$$
$$
\boxed{\alpha^2C_5=L^2q_z+
(\alpha^2K+\ell L-Lz)\nu_1.}
\tag{24}
$$
所以 $C_5$ 的像被 $(z,\alpha^2)$ 杀掉。不能由此取消 $\alpha^2$、选一个简单根或把整个 $z$ 零纤维默认成(22)；原 $z$ 逆的正确使用在下一节。

## 6. 原 z 单位后的完整长度界

$\mathcal Q_2$ 被 $z$ 杀掉，所以把(23)局部化于原 $z$ 得
$$
\boxed{
\mathcal D_7[z^{-1}]=\mathcal K_5[z^{-1}]
}
\tag{25}
$$
作为模的自然同构。这里不是说局部化后的模在 $\mathcal A$ 上自由秩5。

给出保幂零的长度论证。令 $C$ 为任意有限长度的允许参数环，$\ell(C)=L_C$；例如可取一个含完整不可约因子厚度的 Artin 参数商。由(21)、(23)，
$$
\ell_C(\mathcal D_7\otimes C)=7L_C,\qquad
\ell_C(\mathcal K_5\otimes C)=5L_C.
$$
把“乘 $z$”记作线性算子 $Z$。有限长度使它的核链与像链稳定。取充分大的同一整数 $N$，有 Fitting 分解
$$
\mathcal D_7\otimes C=\ker Z^N\oplus\operatorname{im}Z^N.
\tag{26}
$$
直接证明是：链稳定给
$\ker Z^{2N}=\ker Z^N$ 和
$\operatorname{im}Z^{2N}=\operatorname{im}Z^N$；
若 $x=Z^Ny$ 又有 $Z^Nx=0$，则 $y\in\ker Z^N$，故 $x=0$。再由长度相加得全和。

在核上 $z$ 幂零，在稳定像上 $z$ 可逆，故
$$
(\mathcal D_7\otimes C)[z^{-1}]
\simeq\operatorname{im}Z^N.
$$
因 $z\mathcal Q_2=0$，该稳定像包含在
$\mathcal K_5\otimes C$ 中。因此
$$
\boxed{
\ell_C((\mathcal D_7\otimes C)[z^{-1}])
\le5L_C.}
\tag{27}
$$
特别一个固定几何 $(n,\beta)$ 纤维的 D 核心长度至多5。它可能更小；本篇不把“至多5”写成自由五元、固定长度5或全基环有限。

这个论证使用完整核／像与原双重商，不把任何方程平方自由化。

## 7. 真均值二次给自由十四元

现在加入已经整图支付的 $\mathfrak h$，即把系数环改为
$$
\mathcal A_h=\mathcal A[\mathfrak h^{-1}].
$$
此前原均值首一式是
$$
q_b=b^2+(p_0+p_1z)b+q_0+q_1z,
\tag{28}
$$
$$
\omega_0=\alpha(Rn\alpha+R\beta-d^2/n),
$$
$$
p_0=\frac{4n\omega_0-cd^2(1-\beta)/n-2ndc\alpha}{\mathfrak h},
\quad p_1=\frac{2nc}{\mathfrak h},
$$
$$
q_0=\frac{d^2\alpha[n^2Rc\alpha+nR(3-n)\beta-cd^2]}
{n^2\mathfrak h},
\quad q_1=\frac{d(2-Rc-4n^2\beta)}{2n\mathfrak h}.
\tag{29}
$$
它准确满足
$q_b=(M_0-4nM_1)/(-2\mathfrak h)$，保原 $N_w^0,E_D$ 恢复误差。

定义
$$
\boxed{
\mathcal B_{14}
=\mathcal A_h[\alpha,z,b]/(q_z,\nu_1,q_b).
}
\tag{30}
$$
由真自由七元及 $q_b$ 的首一性，
$$
\boxed{
\mathcal B_{14}\simeq\mathcal A_h^{14},
\qquad \text{基为 }\mathcal E_7\cup b\mathcal E_7.}
\tag{31}
$$
这一步不使用纯五次 $q_\alpha$，也不再添一个独立的 $z^2$ 副本。$z$ 与 $\alpha$ 已由同一个原 D 商耦合。

若用 $P,Q$ 表示 $\mathcal D_7$ 中 $p_0+p_1z$、$q_0+q_1z$ 的真实乘法矩阵，乘 $b$ 的十四维矩阵为
$$
M_b=\begin{pmatrix}0&-Q\\I_7&-P\end{pmatrix}.
$$
$\alpha,z$ 分别是相应七维乘法矩阵的两个对角副本。交换性来自(30)的实际商，不是从任意余式规则假设。

## 8. 七个余源、全部九十八列与原双向来源

完整 mean 生成理想的精确替换为
$$
(M_0,M_1,M_2)=(q_b,L_1,L_2),\qquad
L_i=M_i-A_iq_b\quad(i=1,2).
\tag{32}
$$
完整同点原 $N/P$ 行给五项
$$
\begin{aligned}
W_0&=N_0,&W_1&=N_v-N_e,\\
W_2&=P_0-2zN_v,&W_3&=P_v-2(1-2zn)N_v,\\
W_4&=P_e-2N_v,
\end{aligned}
\tag{33}
$$
和同一个原尺度关系 $4m^3+N_v=0$。这些定义及全部真实行、四点迹、D 点交叉均沿用所引完整原稿，不另造一个自由 Gram。

固定七个多项式
$$
\boxed{
F_0=L_1,\quad F_1=L_2,\quad
F_{2+j}=z^3W_j\quad(0\le j\le4).}
\tag{34}
$$
$z^3$ 清五个值的实际分母；原 $z$ 已付，所以它们在原图中不改变节点理想。最终原乘子的实际分母仍须逐项保留，不能只用这个值分母代替。

先对 $b$ 用(28)短除，再对系数用(18)的完整规则，得到十四坐标 $f_i$ 及普通余商。使用(17)把每个 $q_5$ 商换回 $q_z,\nu_1$。于是每条值及每个基倍都具有完整
$q_b,q_z,\nu_1$ 和真原值的 ordinary 标签。

全部列族为
$$
\boxed{\{\,e f_i:e\in\mathcal E_7\cup b\mathcal E_7,\ 0\le i<7\,\}.}
\tag{35}
$$
它有十四行、九十八列，且其 cokernel 精确呈示
$$
\boxed{\mathcal B_{14}/(f_0,\ldots,f_6)}
\tag{36}
$$
作为 $\mathcal A_h$ 模。原因是(31)给每个乘数的全部十四基展开；没有缺少稳定闭包。

在已按原 $N_w^0,E_D$ 恢复的商中，反向使用(4)、(7)、(28)、(32)、(33)，并仅在原 $z$ 单位范围工作，得到
$$
\boxed{
(q_z,\nu_1,q_b,F_0,\ldots,F_6)
=(P_D,N_D,M_0,M_1,M_2,W_0,\ldots,W_4).
}
\tag{37}
$$
恢复前的两个原值 $N_w^0,E_D$ 依准确有限差商回填；所以这是原节点／均值子理想的双向呈示。原同一个 $m$ 关系与完整物理 H、最高式仍另保，不由这些节点值代替。

## 9. 十四元环境中的完整四元厚度商

(22)沿(28)扩张，得到
$$
\pi_b:\mathcal B_{14}\twoheadrightarrow
\mathcal Q_4
=\mathcal A_h[\epsilon,b]/(\epsilon^2,\overline q_b),
\tag{38}
$$
其中 $\overline q_b$ 就是令 $\alpha=\epsilon,z=0$ 的真实(28)。它仍对 $b$ 首一二次，故 $\mathcal Q_4$ 在 $\mathcal A_h$ 上自由秩4，且 $z\mathcal Q_4=0$。

若要显示全部系数，
$$
\overline q_b=b^2+(p_{00}+p_{01}\epsilon)b+q_{01}\epsilon,
$$
$$
p_{00}=-\frac{cd^2(1-\beta)}{n\mathfrak h},
\qquad
p_{01}=\frac{4nR\beta-4d^2-2ndc}{\mathfrak h},
$$
$$
q_{01}=
\frac{d^2[nR(3-n)\beta-cd^2]}{n^2\mathfrak h}.
\tag{39}
$$
不反演这些常数或二次判别式。

核由
$$
\{\alpha^2,\alpha^3,\alpha^4,z,\alpha z\}\{1,b\}
$$
作为系数模自由生成，秩10。精确列和任意参数基变换均保留，因为商(38)自由。沿第6节同一核／像论证，
$$
\boxed{
\ell_C((\mathcal B_{14}\otimes C)[z^{-1}])
\le10\,\ell(C)
}
\tag{40}
$$
对每个有限长度允许参数环 $C$ 成立。

所以固定 $(n,\beta)$ 纤维的 $(\alpha,z,b)$ 原值核心长度至多10；施加(34)及其余原条件后只会下降。若再只加入同一个原 $m$ 的首一三次，核心尺度长度至多再乘3，仍不计物理位置或标号邻根覆盖。

局部化后“至多10”不是“自由10”。本篇也未证明该局部化在整个参数环上有限，更未把(38)称作一个可全局拆开的几何分量。

## 10. 与纯五次及尚未闭合原图的准确关系

前稿纯首一 $\alpha^5$ 的普通来源、全二十元必要环境仍然正确。本篇进一步利用两个原 D 值的完整最高权结构，给一个更小、并且已经把真 $N_D-P_D$ 放入定义理想的十四元原值环境。

新的结论是完整原呈示和全部参数厚度下的长度界；不是任何实际秩计算或原图排除。未倒 $L,K,r_\alpha$、二次头、判别式或消元范数。特别 $r_\alpha=0$、$b-d\alpha=0$ 和所有其它未付头零仍须保留。

没有执行、复算或续接任何数学源。后继若用(35)作普通返回，仍须在同一点保全部七值、原单位实际像、同尺度关系与完整物理条件。
