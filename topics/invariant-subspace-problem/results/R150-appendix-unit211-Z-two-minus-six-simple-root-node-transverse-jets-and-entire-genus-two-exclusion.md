# unit211 的 Z=2、−6：两简单根节点的真实三 jet 横截性与亏格二整支排除

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。
日期：2026-11-29（UTC）。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明；没有数学程序执行。** 本文处理原 $U$ 的两条简单零根 $T,S$ 配对为真实五坐标像 $C_5$ 节点的情形。新的结论是：在这个原节点关联商中，实际三列
$$
q(T),\qquad q'(T),\qquad q'(S)
$$
有普通左逆。因此四坐标像在该点仍为 ordinary node，且与五坐标像的局部环相同。由完整原 $P/N$ 与三重零点处的真实两 jet，进一步排除
$$
\boxed{
Z=2\text{ 或 }-6,\quad p_a(C_4)=2,\quad
C_5\text{ 的节点由 }T,S\text{ 配对}.
}
\tag{1}
$$

这里不把两个简单根改成自由位置，也不把节点的切向向量当成独立 Gram 变量。左逆来自一个只含原固定核的六阶系数矩阵，并在整个 QQ 二次代数中用普通伴随支付。所有活动点的无穷远图和降头均保留。

## 1. 原来源与完整常数域

使用同一已刊原图：

- [原 U-atlas](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)，blob bb166f1adf08d13bf28ce9badaf4ed7d16123a21；
- [全左核与真实五次图](R150-appendix-unit211-global-bidegree-nine-six-and-all-kernel-finite-zero-support.md)，blob ac97bf50bfa4477633098ea31c2e4bbc44620897；
- [原 P/N 完整碰撞返回](R150-appendix-unit211-complete-original-PN-two-collision-and-triple-fiber-exclusion.md)；
- [真实五列局部环与亏格类型](R150-appendix-unit211-original-double-activity-tangency-and-entire-rank-nine-sixteen-position-cover.md)。

固定
$$
K=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix},\qquad v(x)=(1,x,\ldots,x^5)^{\mathsf T},
$$
$$
k_t(x)=v(t)^{\mathsf T}Kv(x),\quad
g(x)=(x-A)^2(x-B)(x-C),\quad
q(x)=V_g^{\mathsf T}Kv(x),\quad U(x)=\gamma_Zk_Z(x).
\tag{2}
$$
$g$ 是齐次四次式，所有核与 jet 按固定齐次容量解释。原活动空间为
$\operatorname{span}\{v(A),v'(A),v(B),v(C)\}$。旧支撑差、$\gamma_Z,m_Z,U(A)$ 和实际基变换尺度为单位；没有引入新的活动点逆。

完整原最高及第二梯度为
$$
\mathscr P=P_a(q)+U^3,\qquad
\mathscr N=N_a(q)+m_ZU^2,
$$
$$
4\mathscr P=\sum_{j=0}^{15}x^j\partial_{V_j}\mathcal Q_3,\qquad
-6\mathscr N=\sum_{j=0}^{10}x^j\partial_{H_j}\mathcal Q_3.
\tag{3}
$$
下文使用的是 (3) 的全部系数，而不是仅支撑节点的数值。

两个原自零式为
$$
k_2=(x-2)^3(-3x^2+17x-6),\qquad
k_{-6}=(x+6)^3(5x^2+65x+66).
\tag{4}
$$
置
$$
\begin{array}{c|c|c}
Z&q_Z(T)&S\\ \hline
2&3T^2-17T+6&17/3-T\\
-6&5T^2+65T+66&-13-T
\end{array}
\tag{5}
$$
并在整个二次数域 $\mathcal K_Z=\mathbb Q[T]/(q_Z)$ 内工作。判别式 $217,2905$ 非平方，且 $T-S,T-Z,S-Z$ 都是单位。原 $U$ 的除子恰为 $3Z+T+S$。

原交叉配对为非零有理常数
$$
K_{TS}=k_T(S)=
\begin{cases}
-361088/243,&Z=2,\\
669312/25,&Z=-6.
\end{cases}
\tag{6}
$$
一个可直接手核的原式是：若 $a=T+S,b=TS$，则
$$
k_T(S)=(a^2-4b)
(-a^3+5a^2+6ab-32b-a^2b+5b^2).
\tag{7}
$$
本文不在模十三中反 (6)；下面固定六列的定义根本不含 $K_{TS}^{-1}$。

## 2. 真实节点极式与两个剩根的活动支撑付款

由 (3)，$C_5\to C_4$ 有限、双有理且逐几何点双射。在实际节点图中，若 $C_5$ 的两个正规化参数是 $T,S$，原中心有同一点单位比例
$$
n=v(T)-\eta v(S),\qquad \eta\in R^\times.
$$
真实五行核给单位尺度 $\theta$，满足完整二元五次身份
$$
\boxed{
k_T-\eta k_S=\theta(x-Z)g.
}
\tag{8}
$$
这两条尺度来自实际五列的核与节点比例，按原节点 chart 两向运输；它们不是另设的自由参数。

在 $T,S$ 代入 (8) 得
$$
-\eta K_{TS}=\theta(T-Z)g(T),\qquad
K_{TS}=\theta(S-Z)g(S).
\tag{9}
$$
因而 $g(T),g(S)$ 都在这个原关联商中为单位。这自动支付 $T,S$ 与全部活动点的差；不先删活动位置的边界。特别两个简单根均不活动，是 (8) 的普通后果。

由于 $k_T(Z)=k_S(Z)=0$，先在整个 $\mathcal K_Z[x]$ 中定义普通首一商
$$
w_T=\frac{k_T}{x-Z},\qquad
w_S=\frac{k_S}{x-Z},\qquad
p_T=k_T^{(1)},\quad p_S=k_S^{(1)}.
\tag{10}
$$
这里上标 $(1)$ 指对原核的第一个参数求导；$p_R(x)=K(v'(R),v(x))$。$w_R$ 为固定四次容量式，$p_R$ 为固定五次容量式。

本文核心固定矩阵是
$$
\boxed{
\mathcal A_Z(T)
=[w_T,\ xw_T,\ w_S,\ xw_S,\ p_T,\ p_S],
}
\tag{11}
$$
六行从次数零到五排列。它仅由原固定 $K$ 与 (5) 定义，没有活动点、节点斜率或待付几何头的分母。

## 3. 固定六列在整个 QQ 二次代数上可逆

先给一个完全普通的常数逆模板。取
$$
A_p=\mathbb Z_{(p)}[T]/(\widehat q_Z),\qquad
p=13\ (Z=2),\quad p=11\ (Z=-6),
$$
其中 $\widehat q_Z$ 为 (5) 的首一式。此环真自由秩二。若
$\delta(T)=\det\mathcal A_Z(T)$ 在模 $p$ 的两个完整因子上都非零，则乘 $\delta$ 的二阶矩阵 $D_\delta$ 的行列式
$\Delta$ 是约模非零的有理常数。其伴随及一次首一余式给
$$
b(T)\delta(T)+c(T)\widehat q_Z(T)=\Delta,\qquad\Delta\in\mathbb Q^\times.
\tag{12}
$$
再用 $\operatorname{adj}\mathcal A_Z$ 即得整个 $\mathcal K_Z$ 上的实际逆。下面只用纸面有限域系数验证这个定义明确的常数非零，不以模空性直接提升原理想。

### 3.1 Z=2，模十三的完整两根

两根为 $T=-1,S=-2$ 及交换。在第一组根，直接由原 $K$
$$
\begin{aligned}
w_T&=5(x+1)^2(x+2),\\
w_S&=(x+1)(x+2)^2(x-1),\\
p_T&=1+9x+3x^2+4x^3+8x^4+12x^5,\\
p_S&=7+5x^2+5x^3+11x^4+12x^5.
\end{aligned}
\tag{13}
$$
令 $P=(x+1)(x+2)$。前四列恰为 $P$ 乘
$$
5(x+1),\quad 5x(x+1),\quad (x+2)(x-1),\quad x(x+2)(x-1).
$$
这四个式在次数至多三的空间中独立：若两个一次乘子给
$l_0\,5(x+1)+l_1(x+2)(x-1)=0$，互素性迫二次式整除次数至多一的 $l_0$，所以两乘子都零。因此前四列是全部 $P\cdot\mathbb F_{13}[x]_{\le3}$ 的基。

在其二维商中，$p_T,p_S$ 的两根评价矩阵为
$$
\begin{pmatrix}
p_T(-1)&p_S(-1)\\
p_T(-2)&p_S(-2)
\end{pmatrix}
=
\begin{pmatrix}0&6\\6&0\end{pmatrix},
\qquad\det=3\ne0\pmod{13}.
\tag{14}
$$
故六列独立。交换 $T,S$ 仅交换两个二列块及最后两列，行列式只变号，所以第二个完整因子同样非零。

这个论证保留了 $w_T$ 的仿射降次及真实齐次容量。它不反模十三已变零的 $K_{TS}$；(13)–(14) 均直接来自原核正系数。

### 3.2 Z=−6，模十一的完整两根

取 $T=0,S=-2$，原式给
$$
w_T=-x^4,\qquad
w_S=4+2x+3x^2+9x^3+x^4,
$$
$$
p_T=x^3+5x^4+10x^5,\qquad
p_S=2+3x+5x^2+9x^3+7x^4+10x^5.
\tag{15}
$$
前两列 $w_T,xw_T$ 支付次数四、五两个坐标。消去其余四列的高次坐标后，低四次系数矩阵为
$$
\begin{pmatrix}
4&0&0&2\\
2&4&0&3\\
3&2&0&5\\
9&3&1&9
\end{pmatrix},
\qquad\det=4\pmod{11}.
\tag{16}
$$
例如沿第三列展开，三阶余式为
$-\det\begin{pmatrix}4&0&2\\2&4&3\\3&2&5\end{pmatrix}=-40\equiv4$。
两个高坐标主元均为 $-1$，所以固定六阶行列式也是 $4$。交换两根后为 $-4$，仍非零。

由 (12) 得
$$
\boxed{\mathcal A_Z(T)\text{ 在整个 }\mathcal K_Z\text{ 上具有普通伴随逆}.}
\tag{17}
$$
没有选取复根、没有数值矩阵运行，全部因子都在同一二次常数代数内处理。

## 4. 由固定六列构造实际三 jet 的普通左逆

只证明某个自由系数核为零还不够；这里直接展示实际左逆的运输。

对任意三个标量 $\alpha,\beta,\gamma$，置
$$
F=\alpha p_T+\beta p_S+\gamma k_T.
\tag{18}
$$
它对原四列活动空间的读数，准确是
$$
\operatorname{ev}_{E_g}(F)
=\alpha q'(T)+\beta q'(S)+\gamma q(T).
\tag{19}
$$
真实四列 Hermite 左逆在每个已付 confluent chart 给普通分解
$$
F=g\,l+r,\qquad l=l_0+l_1x,
\tag{20}
$$
其中 $r$ 的全部六个系数是 (19) 的明确线性组合。核恰为 $g$ 乘齐次一次式；$A$ 或其它活动点为无穷远时，仍用二元一次商及同一四列读数，不要求 $g$ 的仿射四次头为单位。

以 (8) 消去 $g$，由 (10) 得
$$
\theta F-l(w_T-\eta w_S)=\theta r.
\tag{21}
$$
所以在固定矩阵 (11) 下，其系数向量为
$$
\begin{pmatrix}
-\theta\gamma Z-l_0\\
\theta\gamma-l_1\\
\eta l_0\\
\eta l_1\\
\theta\alpha\\
\theta\beta
\end{pmatrix}
=
\mathcal A_Z(T)^{-1}\operatorname{coef}(\theta r).
\tag{22}
$$
右端的逆已由 (12)、(17) 给出，$r$ 又来自原读数。由第 5、6 行恢复 $\alpha,\beta$；第 2 行加第 4 行除以 $\eta$ 恢复 $\theta\gamma$。只反原单位 $\eta,\theta$，便得 $\alpha,\beta,\gamma$ 都是 (19) 四个分量的线性组合。

因此 (22) 不是只在零集上成立的核论证，而是实际 $4\times3$ jet 矩阵
$$
J_{TS}=[q(T),q'(T),q'(S)]
$$
的普通左逆 DAG。Cauchy–Binet 还给它的三个阶子式的单位组合。若某个 Hermite chart 需要选择一个原四列子式，已刊 confluent Vandermonde 的全开覆盖保证所有位置都包括；不对非平坦底挑一个未经支付的唯一子式。

于是
$$
\boxed{\operatorname{rank}J_{TS}=3
\text{，并且在原节点关联商中有普通左逆}.}
\tag{23}
$$
特别，两枝都浸入且其射影切向独立。所有关系保同一个节点比例 $\eta$，没有另选不相容的归一化。

## 5. 同一点的实际局部环保持 ordinary node

真实五坐标一点投影在该中心只有这一个 ordinary node。其无其它节点或 cusp 的来源是长度至多四的原 confluent Vandermonde 独立性：另一割线或切线若通过同一中心，会给至多四个真实值／导数列的非平凡关系；共享参数的情况由三列版本同样排除。原中心不在正规五次本身，所以没有投影基点。

在共同像点取非零的一个原 $q_i$ 作射影分母。由 (23)，两条实际 $q/q_i$ 坐标在 ordinary node 完成环
$$
B=\{(f(t),g(s))\in\overline{\mathbb Q}[[t]]
\oplus\overline{\mathbb Q}[[s]]:f(0)=g(0)\}
\tag{24}
$$
的余切空间上成基。因此原四坐标子环 $A\subseteq B$ 的两个函数生成 $B$ 的极大理想模平方；Nakayama 给
$\mathfrak m_B=\mathfrak m_A B$。

完整 (3) 给 $B$ 对 $A$ 有限，且残域相同。于是
$B/\mathfrak m_A B$ 由 $1$ 生成，有限模 Nakayama 再给 $B=A$。同一有限模的完成忠实性将结论返回实际局部环。故
$$
\boxed{
\widehat{\mathcal O}_{C_4,q(T)}
=\widehat{\mathcal O}_{C_5,[q(T):0]}
=B.
}
\tag{25}
$$
这严格排除 tacnode、一个分支额外分歧以及任何在此点增加的局部长度；不是只说“两条切线看起来不同”。该论证不要求包含 $C_4$ 的 quadric 在节点处光滑，故二次锥顶点也在范围内。

## 6. 三重零点 Z 处的原浸入性

完整原 (3) 在任一非零 $q_i$ 图上给
$$
u=U/q_i,\qquad u^2=-N_a/m_Z,\qquad u^3=-P_a.
\tag{26}
$$
因此 $C_5\to C_4$ 在 $U\ne0$ 处为同构。由 (4) 只有 $Z,T,S$ 可能改变局部环；$T,S$ 的共同节点已由 (25) 支付。

在 $Z=2,-6$，原导数 polar 分别为
$$
k_Z^{(1)}(x)=
\begin{cases}
(x-2)^2(-x^3+21x^2-56x+20),\\
(x+6)^2(-x^3-43x^2-296x-300).
\end{cases}
\tag{27}
$$
若 $q'(Z)-\beta_Zq(Z)=0$，则
$F_Z=k_Z^{(1)}-\beta_Zk_Z$ 消掉原 $E_g$，故 $F_Z=g\,l_Z$。其在 $Z$ 的值及一阶目标导数都为零。由于 $g(Z)$ 是旧单位，先值后导数迫 $l_Z(Z)=l_Z'(Z)=0$，一次齐次式 $l_Z$ 遂全零。

但 $K$ 可逆且
$(1-\beta_ZZ)-Z(-\beta_Z)=1$，所以 $F_Z$ 的系数生成单位理想。矛盾给原普通返回。故 $q$ 在 $Z$ 浸入。

$C_5$ 在 $Z$ 光滑，因为它唯一节点在 $T,S$。原四坐标因此含一个正规化参数，结合 (26) 的有限性，局部环也同构。这里不把三重 $U$ 的消失阶本身误当成四坐标分歧。

## 7. 亏格二整图的下降与尚开边界

由 (25)–(27)，$C_5\to C_4$ 在其全部点都为同构：$U$ 外直接用 $u=u^3/u^2$；节点用真实余切空间与有限模；$Z$ 用原两 jet 与正规化参数。

然而真实 $C_5$ 恰有一个 ordinary node，所以 $p_a(C_5)=1$。若原图属于 $p_a(C_4)=2$，完整有限双有理长度公式给矛盾。这证明 (1) 没有任何代数闭特征零几何点。

下降回原有限型图不需要在每个增厚底上选取节点节。固定一个原射影 chart 和有限个旧单位局部化后，临界环是有限生成 $\mathbb Q$-代数；任何假想几何点的实际节点都给 (5)、(8) 及本篇普通原关系。若该原环非零，极大理想与 Zariski 引理给一个这样的几何点，矛盾。因此整个图为零环，包含全部幂零厚度。

本篇与“节点经过 $Z$”和“$C_5$ 光滑”的各自排除互补，但本篇普通六列证明本身不依赖那两篇的结论。三项合用后仍须保留五坐标像在 $U\ne0$ 处的节点：完整原 $P/N$ 只保证忘记 $U$ 的映射在该点为同构，并不迫节点参数是 $U$ 的零点。此外，五坐标像的 cusp 图、光滑 $(1,4)$ 型及非特殊 $Z$ 也仍保留。不能由本篇把这些图宣布为空。

所有恒等式来自真实原 $K$、完整原 $P/N$、真实四／五列及普通 Hermite 和伴随。没有数学程序执行、试算、重新生成旧 payload 或恢复任何冻结尾。
