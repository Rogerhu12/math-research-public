# unit211 的 Z=2：活动简单零根的整射影 Sec 关联排除与原亏格二整图

日期：2026-11-29（UTC）。AI-assisted GPT-6 Astra Pro。  
作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。

**状态：完整纯证明；没有数学程序执行。** 本篇证明 $Z=2$ 的真实活动简单零根分歧不可能与五坐标节点或 cusp 同时出现；再由完整原 $P/N$ 和已付的零值节点边界，排除整个
$$
\boxed{Z=2,\qquad p_a(C_4)=2}
\tag{1}
$$
原图。全部双点迹和物理尺度保持一般。

方法是明确的闭射影原关联：保住分歧极式的一次因子，把所有无穷远和碰撞一起紧化；在指定 QQ 二次域的十三处，把全部有限位置保存在两个首一二次代数中，检查真实 $K^{-1}$ 中心的 Hankel 子式。最后逐 $\mathbf P^1$ primitive 代表下降，故不需要平坦假设，不会因模十三降头丢失特征零分量。

## 1. 同一原图、固定核和完整齐次比例

原来源与范围如下：

- [原 U 值坐标层](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)，blob bb166f1adf08d13bf28ce9badaf4ed7d16123a21；
- [全局左核与真实五次图](R150-appendix-unit211-global-bidegree-nine-six-and-all-kernel-finite-zero-support.md)，blob ac97bf50bfa4477633098ea31c2e4bbc44620897；
- [完整 P/N 碰撞来源](R150-appendix-unit211-complete-original-PN-two-collision-and-triple-fiber-exclusion.md)；
- [两个简单根不能同时分歧及光滑五坐标亏格二排除](R150-appendix-unit211-Z-two-minus-six-both-simple-zero-roots-cannot-ramify-and-smooth-five-coordinate-genus-two-exclusion.md)，blob 65f4f85462793176b192430edde6be95d50b44c9；
- [外部简单零根的实际中心直线](R150-appendix-unit211-Z-two-minus-six-external-simple-root-cusp-center-line-avoids-secant-variety.md)，blob 3406ba1bf40c331841a13e4cfbc7e94cec928ffb；
- [经过三阶零点的原节点整图排除](R150-appendix-unit211-triple-isolated-zero-Z-two-minus-six-node-through-Z-entire-genus-two-exclusion.md)，blob 269d03c6441bdb5cd57b79a20e3c233368faabc0；
- [两简单零根节点的真实三 jet 左逆](R150-appendix-unit211-Z-two-minus-six-simple-root-node-transverse-jets-and-entire-genus-two-exclusion.md)，修正边界后的 blob d24465e56eb4aa48fe4c0ad66ae66c6447a64dc0；
- [Z=−6 的完整闭紧化与 primitive 下降](R150-appendix-unit211-Z-minus-six-active-simple-zero-projective-Sec-incidence-empty-and-entire-genus-two-exclusion.md)，blob 710435886724555a0d5658b0b772cef54f6447f3。

本篇不使用 $Z=-6$ 的排空结论支付 $Z=2$；最后一条只给相同的原齐次构造，下面把本篇的所有系数和下降重新列清。

固定真实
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
k_t(x)=(x-t)^2h_t(x),
$$
$$
h_t=-(1+t)x^3+(5+3t+3t^2)x^2
+(-22t+3t^2-t^3)x+5t^2-t^3.
\tag{2}
$$
原 $Z=2$ 极式为
$$
k_2(x)=(x-2)^3(-3x^2+17x-6).
$$
完整常数域为
$$
\mathcal K=\mathbb Q[T]/(3T^2-17T+6),\qquad
S=17/3-T.
\tag{3}
$$
其判别式 $217$ 非平方。$T,S$ 两个共轭根全保，不挑特征零嵌入。

在实际支撑 $2A+B+C+Z$ 上令活动点 $B=T$。若真实四坐标在 $T$ 分歧，完整极式给
$$
k_T^{(1)}-\beta k_T
=(x-T)(\mathcal H_T-\beta\mathcal B_T),
$$
$$
\mathcal B_T=(x-T)h_T,\qquad
\mathcal H_T=-2h_T+(x-T)\dot h_T,
$$
$$
\boxed{\mathcal H_T-\beta\mathcal B_T=l\,a_A^2a_C.}
\tag{4}
$$
$a_A,a_C,l$ 是齐次一次式，$l$ 的头和根均不反演。真实五坐标唯一中心为
$$
\boxed{
n=K^{-1}\operatorname{coef}[(x-2)(x-T)a_A^2a_C].
}
\tag{5}
$$

在
$$
\mathbf P^1_A\times\mathbf P^1_C\times
\mathbf P^1_l\times\mathbf P^1_{[a:b]}
$$
上定义四次
$$
F_{a,b}=b(\mathcal H_T+\mathcal B_T)-a\mathcal B_T.
$$
原斜率图是 $[a:b]=[\beta+1:1]$。要求
$$
[F_{a,b}]=[a_A^2a_C l]\in\mathbf P^4
\tag{6}
$$
以及
$$
\operatorname{rank}
\begin{pmatrix}
n_0&n_1&n_2&n_3\\
n_1&n_2&n_3&n_4\\
n_2&n_3&n_4&n_5
\end{pmatrix}\le2.
\tag{7}
$$
(6) 由两个五系数向量的全部二阶交叉子式定义；(7) 由四个三阶子式定义。它是闭关联，没有删除任何支撑碰撞、$A=\infty$、$C=\infty$ 或斜率无穷远。

任何实际五坐标节点或 cusp 都使其真实中心满足 (7)：割线中心的 Hankel 矩阵为两秩一项之和，切线中心为这类表达的一阶导数。若中心不在该秩至多二簇中，点投影分离所有长度二子概形，因而五坐标像光滑。

## 2. 指定十三处与全部非零系数保证

在 (3) 中取十三处
$$
T\equiv-2\pmod {13}.
\tag{8}
$$
原二次在 $-2$ 的值为 $52$，导数为 $-29\equiv10$，所以此剩余映射有定义且未分歧。该局部处的分式域仍为整个 $\mathcal K$。

普通代入 (2) 得
$$
B(x):=\overline{\mathcal B_T}=x^4+8x^2+4,
$$
$$
\overline{\mathcal H_T}=-B+L,\qquad L(x)=8x+1.
\tag{9}
$$
故完整齐次铅笔为
$$
\overline F_{a,b}=b\,Y^3(8X+Y)-a\,B^{\rm hom}.
\tag{10}
$$
任何 $[a:b]$ 下，它都非零：$x^4$ 系数是 $-a$；若 $a=0$，$x$ 系数是 $8b$。相应两行系数子式是 $8$，是整数局部单位。

同样，$a_A^2a_C l$ 的四个 primitive 一次因子乘积，及 (5) 的五个一次因子乘积，在任何剩余域中均非零。$K^{-1}$ 只含 $5,32$ 分母，两者均为十三单位。因此中心六系数向量在任意上述特化上仍非零。这些事实使 (6)、(7) 是一个真正可约模的闭射影关联，而不是一个忽略坏分母的有理参数式。

## 3. 模十三的所有位置：两层完整二次关系

### 3.1 b=0 的完整排除

若 $b=0$，则 $F$ 与 $B$ 成比例。它的四次头为 $1$，没有二重无穷远根。其导数是
$$
B'=4x(x^2+4).
$$
而
$$
B(0)=4,\qquad B\equiv1\pmod{x^2+4}.
\tag{11}
$$
所以 $B$ 无重根，整个斜率无穷远边界为空。

### 3.2 有限 A 的完整原 Wronskian

现取 $b=1$，记 $t=a/b$，则 $F=L-tB$。若有限 $\alpha=A$ 为二重根，$t=0$ 不可能；且 $B(\alpha)\ne0$，因为 $L$ 的唯一根是 $8$，但 $B(8)=10$。所以
$$
t=L(\alpha)/B(\alpha).
$$
原 Wronskian 精确为
$$
8B-(8x+1)B'
=2R_4(x),
$$
$$
R_4=x^4+11x^3+7x^2+5x+3.
\tag{12}
$$
因此 $\alpha$ 满足完整 $R_4=0$，其常数 $3$ 先付 $\alpha$ 非零。

令
$$
u=\alpha+4/\alpha.
$$
则准确有
$$
R_4(\alpha)=\alpha^2(u^2-2u-1).
$$
所以全部有限位置可放在两个首一二次关系中：
$$
\boxed{
u^2=2u+1,\qquad \alpha^2=u\alpha-4.
}
\tag{13}
$$
这里只是模十三剩余闭关联的完整表示；$u$ 不是迹参数。两层关系不取平方自由部分，也不选择根。第一层的常数 $-1$ 又支付 $u$ 非零。

### 3.3 余下 C 的全部两种分配

把 $F$ 除去其非零四次头，使用真实二重根 $\alpha$，得到
$$
\frac{F(x)}{-t}
=(x-\alpha)^2\{x^2+2\alpha x+8+3\alpha^2\}.
\tag{14}
$$
其二次余式的判别式为
$$
-32-8\alpha^2=5u\alpha,
$$
在 (13) 中非零。令
$$
v=3+8u.
$$
普通乘法给
$$
v^2=8+7u,\qquad
v^2(\alpha+2)^2=11u\alpha.
$$
因此整个二次余式的两个根已经在完整两层代数中写出：
$$
\boxed{
\begin{aligned}
C_+&=-\alpha+v(\alpha+2)
=(6+3u)+(2+8u)\alpha,\\
C_-&=-\alpha-v(\alpha+2)
=(7+10u)+(9+5u)\alpha.
\end{aligned}
}
\tag{15}
$$
它们的和为 $-2\alpha$，积为 $8+3\alpha^2$，直接乘回就是 (14)。判别式非零保证没有第三种根分配；所有两个 $u$ 根、每个 $u$ 上的两个 $\alpha$ 根以及两个 $C$ 根均保留。

有限 $\alpha$ 时 $t\ne0$，所以四次头非零，$C=\infty$ 不在这一有限情形里。

### 3.4 A=∞ 的完整边界

二重无穷远根迫 (10) 的最高系数 $a=0$。故 $b\ne0$，并可取
$$
F=Y^3(8X+Y).
$$
除去 $a_A^2=Y^2$ 后，
$$
\boxed{C=8\quad\text{或}\quad C=\infty.}
\tag{16}
$$
第二项包括 $A=C=\infty$ 的碰撞；它虽然不属于原分离支撑，却属于闭紧化，必须保留。

第 3 节已经穷尽 (6) 的全部模十三几何点，包括全部无穷远和降头。下面不靠数量计数，而对每种情况的实际中心给出非零子式。

## 4. 真实 K 逆和两个有限中心的完整子式

对齐次五次的系数向量 $f=(f_0,\ldots,f_5)$，模十三的实际逆是
$$
\begin{aligned}
n_3&=11(f_0-f_1),&n_2&=8f_4+f_5,\\
n_1&=2(f_3+4n_2+8n_3),&n_0&=-f_5-n_1,\\
n_4&=8(f_2-2n_2+4n_3),&n_5&=5n_4-f_0.
\end{aligned}
\tag{17}
$$
始终代入同一个原五次
$$
f=(X-2Y)(X+2Y)a_A^2a_C.
\tag{18}
$$

以下表内用 $p+q\alpha$ 简记整代数 (13) 的元素；所有数字均在 $\mathbb F_{13}$。

| 坐标 | $C=C_+$ 时的实际 $n_i$ | $C=C_-$ 时的实际 $n_i$ |
|---|---|---|
| $n_0$ | $(3+5u)+(1+6u)\alpha$ | $(2+5u)+(11+10u)\alpha$ |
| $n_1$ | $(9+8u)+(12+7u)\alpha$ | $(10+8u)+(2+3u)\alpha$ |
| $n_2$ | $(5+2u)+(7+u)\alpha$ | $(10+11u)+(3+12u)\alpha$ |
| $n_3$ | $(10+u)+(10+10u)\alpha$ | $4+(7+12u)\alpha$ |
| $n_4$ | $(9+u)+(11+4u)\alpha$ | $(4+6u)+(12+4u)\alpha$ |
| $n_5$ | $(9+3u)+(3+2u)\alpha$ | $4+(10+2u)\alpha$ |

为使下面的三阶子式完全可逐项回核，定义
$$
M=n_2n_4-n_3^2,\quad
N=n_1n_4-n_2n_3,\quad
O=n_1n_3-n_2^2.
$$
在同两层关系下，普通乘法给
$$
\begin{array}{c|c|c}
&C_+&C_-\\ \hline
M&6+(9+5u)\alpha&6-u+\alpha\\
N&3+4u+4\alpha&5+9u+(1+8u)\alpha\\
O&3+4u+(4+4u)\alpha&10+9u+(10+10u)\alpha
\end{array}
\tag{19}
$$
故实际首三阶 Hankel 子式
$$
D_0=n_0M-n_1N+n_2O
$$
分别为
$$
\boxed{
D_+=(7+9u)+(12+6u)\alpha,\qquad
D_-=(12+6u)+(4-u)\alpha.
}
\tag{20}
$$

这些不是某个选根处的数值。$\alpha$ 的共轭为 $u-\alpha$；对任意 $p+q\alpha$，完整二次范数是
$$
p^2+upq+4q^2.
$$
应用到 (20)，得到普通身份
$$
\boxed{
D_+(\alpha)D_+(u-\alpha)=3-u,\qquad
D_-(\alpha)D_-(u-\alpha)=1.
}
\tag{21}
$$
第一层 $u$ 的共轭为 $2-u$，并且
$$
(3-u)\{3-(2-u)\}=2.
\tag{22}
$$
所以 $D_+$、$D_-$ 都是整个四维代数 (13) 的单位。该论证甚至不需要把任一二次商预先称为域，也不需要删去重复的 primary 分量。

由此，所有有限位置的真实中心都违背 (7)。

## 5. 两个无穷远中心仍有非零子式

当 $A=\infty,C=8$ 时，原五次按齐次容量的有限表达是
$$
(x^2-4)(x-8)=x^3+5x^2+9x+6.
$$
(17) 给
$$
n=(6,7,0,6,11,10),\qquad D_0(n)=12.
\tag{23}
$$
当 $A=C=\infty$，原五次的有限表达是 $x^2-4$，得到
$$
n=(2,11,0,8,4,11),\qquad D_0(n)=12.
\tag{24}
$$
两者都非零。仍按 $1,x,\ldots,x^5$ 的完整系数列使用，不把低于五的有限表达误读成去掉无穷远因子。

第 3–5 节因此完整证明
$$
\boxed{\text{闭关联 (6)–(7) 的模十三几何点集合为空}.}
\tag{25}
$$
每一步仅为所显示的低次代数乘法、普通因式和固定 $K$ 逆；没有执行 gcd、矩阵、因式分解或其它数学程序。

## 6. 完整射影下降，不要求平坦或保头

假设闭关联在 $\overline{\mathcal K}$ 非空。有限多个坐标属于某个有限扩张 $L/\mathcal K$。把指定的十三处 (8) 延伸到 $L$ 的离散赋值环。

对 $A,C,l,[a:b]$ 四个射影坐标对各自缩放，使两项整且至少一项为单位。其约模仍是四个非零射影点，可能产生碰撞或无穷远，但那些已全部保留在 (25) 中。

全部齐次比例条件 (6) 都是整数局部系数的普通二阶子式，故约模仍成立。第 2 节系数子式 $8$ 保证铅笔的五系数向量不变为零；primitive 一次因子的乘积也不变为零。因此它们约模后仍实际成比例，不会因零向量而出现一个未被分类的伪点。

同理，(18) 在剩余域非零；$K^{-1}$ 在该处整且可逆，所以 $n$ 约模后仍非零。四个三阶 Hankel 子式为零的条件也完整约模。由此产生 (25) 禁止的实际剩余射影点，矛盾。

所以整个 QQ 二次域上的闭关联为空。这里无需关联平坦，也无需六次位置关系的最高项在十三处保度。移向无穷远的所有分量已由 (16)、(23)、(24) 保留，正是不能只检查一个有限仿射图的原因。

原关联及原物理图都是有限生成 QQ 代数加有限个旧单位局部化。若相应原商非零，极大理想和 Zariski 引理给一个代数闭特征零几何点，再落入上述闭关联，矛盾。因此其原关联商为零环，全部 nilpotent 厚度也一并消失。

该下降是整图空性证明；没有声称程序已经输出一个普通 Bézout 系数表，也没有将模十三单位冒称某个未付纯权多项式在其它原图中的逆。

于是原图中严格得到
$$
\boxed{
Z=2,\quad T\text{ 活动且 }q\text{ 在 }T\text{ 分歧}
\ \Longrightarrow\ C_5\text{ 光滑}.
}
\tag{26}
$$

## 7. 从完整原 P/N 覆盖整个亏格二图

完整原物理来源保持为
$$
\mathscr P=P_a(q)+U^3,\qquad
\mathscr N=N_a(q)+m_ZU^2,
$$
$$
4\mathscr P=\sum_{j=0}^{15}x^j\partial_{V_j}\mathcal Q_3,\qquad
-6\mathscr N=\sum_{j=0}^{10}x^j\partial_{H_j}\mathcal Q_3.
\tag{27}
$$
在实际 $q_i\ne0$ 图上，$u=U/q_i$ 满足
$$
u^2=-N_a/m_Z,\qquad u^3=-P_a.
\tag{28}
$$
因此 $C_5\to C_4$ 有限、双有理、逐点单射，并在 $U\ne0$ 局部同构。原真实一点投影 $C_5$ 的算术亏格为 $0$ 或 $1$；亏格一只有一个 ordinary node 或 cusp，原 confluent 列独立性排除了隐藏第二支或第二奇点。

现在假设原图有 $Z=2,p_a(C_4)=2$。若 $C_5$ 的节点位于 $U=0$，其两个正规化参数必为 $Z,T,S$ 中的一对。经过 $Z$ 的节点已由所引 269d03 的完整原证明排除，配对 $(T,S)$ 已由所引 d24465 的三 jet 左逆和普通节点长度排除。这里不能只凭各分支浸入而省略这些节点证书。

余下情形中，$C_5$ 在全部 $U$ 零点光滑。原 $q$ 在 $Z$ 浸入，由原两 jet 与 $g(Z)$ 的旧单位支付，因此该点的局部环没有增亏。$C_5$ cusp 也不能位于 $Z$，否则 $q$ 会分歧。

在简单根 $T,S$，原 $U'$ 单位，(28) 给
$$
\overline{\mathbb Q}[[u^2,u^3]]
\subseteq\widehat{\mathcal O}_{C_4}
\subseteq\overline{\mathbb Q}[[u]].
$$
各处额外局部长度最多一，非零时就是实际四坐标分歧。

若 $C_5$ 光滑，亏格差二迫 $T,S$ 都分歧，矛盾于所引 65f4 的完整原排除。

若 $C_5$ 奇异，亏格差一迫至少一个简单根分歧，交换共轭根后记为 $T$。如果 $T$ 不活动，所引 3406 的实际外部中心直线迫 $C_5$ 光滑；如果 $T$ 活动，$U(A)$ 的旧单位排除 $T=A$，交换两个简单活动后应用 (26)，同样迫 $C_5$ 光滑。两种情况均矛盾。

故每个假想代数闭特征零物理点都已由准确原来源覆盖。再次用有限型 QQ 图的极大理想下降，得到 (1) 的原商为零环，全部厚度消失。不要求在任意非平坦临界底上选一个节点节或分歧节。

## 8. 新结论与范围

本篇排除 $Z=2$ 的完整亏格二原图。与独立的 $Z=-6$ 证明合并，三阶自极零点的两个特殊位置均已完成这一类型；它们没有调用旧 $a=h=0$ 模型，也没有借冻结计算尾付款。

光滑 $(1,4)$ 类型、非特殊 $Z$ 和主 ISP 全局结论仍按现有开放登记处理。本文不把位置次数当成临界长度，不把当前两张整图单位外推到其它类型。整个证明只用了原固定 $K$、完整齐次分歧关系、真实中心、全原 $P/N$ 和显示代数；数学程序执行次数为零。
