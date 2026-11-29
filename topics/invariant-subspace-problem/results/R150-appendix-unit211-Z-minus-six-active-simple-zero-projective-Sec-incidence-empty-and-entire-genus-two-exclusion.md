# unit211 的 Z=−6：活动简单零根的完整射影 Sec 关联为空，及原亏格二整图排除

日期：2026-11-29（UTC）。AI-assisted GPT-6 Astra Pro。  
作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。

**状态：完整纯证明；没有数学程序执行。** 本篇在原固定六维核上证明：

> 当 $Z=-6$，真实四坐标在一个活动的简单 $U$ 零根 $T$ 分歧时，真实五坐标的投影中心不在有理正规五次的割线—切线簇中。因此五坐标像光滑。结合完整原 $P/N$ 和此前的简单零根覆盖，整个 $Z=-6,\ p_a(C_4)=2$ 原图为空。

本篇保一般双点迹 $a_{\rm tr}$，不使用旧 $a=h=0$ 的尺度消元。关键新输入是完整齐次的原分歧比例和真实固定 $K$ 的中心，包含全部无穷远及碰撞边界。通过逐个射影坐标对的 primitive 整代表，可以从指定 QQ 二次域的一个十一处严格下降；不需要平坦假设，也不以一个未紧化的仿射模空性替代 QQ 证明。

## 1. 原来源与要排除的精确关联图

沿用真实支撑 $2A+B+C+Z$、U-atlas、原五列及全部物理梯度。规范来源包括：

- [原 U 值坐标层](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)，blob bb166f1adf08d13bf28ce9badaf4ed7d16123a21；
- [全局左核与真实五次图](R150-appendix-unit211-global-bidegree-nine-six-and-all-kernel-finite-zero-support.md)，blob ac97bf50bfa4477633098ea31c2e4bbc44620897；
- [完整 P/N 碰撞来源](R150-appendix-unit211-complete-original-PN-two-collision-and-triple-fiber-exclusion.md)；
- [两个简单根不能同时分歧及光滑五坐标亏格二排除](R150-appendix-unit211-Z-two-minus-six-both-simple-zero-roots-cannot-ramify-and-smooth-five-coordinate-genus-two-exclusion.md)，blob 65f4f85462793176b192430edde6be95d50b44c9；
- [外部简单零根的实际中心直线](R150-appendix-unit211-Z-two-minus-six-external-simple-root-cusp-center-line-avoids-secant-variety.md)，blob 3406ba1bf40c331841a13e4cfbc7e94cec928ffb；
- [经过三阶零点的原节点整图排除](R150-appendix-unit211-triple-isolated-zero-Z-two-minus-six-node-through-Z-entire-genus-two-exclusion.md)，blob 269d03c6441bdb5cd57b79a20e3c233368faabc0；
- [两简单零根节点的真实三 jet 左逆](R150-appendix-unit211-Z-two-minus-six-simple-root-node-transverse-jets-and-entire-genus-two-exclusion.md)，修正边界后的 blob d24465e56eb4aa48fe4c0ad66ae66c6447a64dc0；
- [活动简单零根的另一活动 U 值单位](R150-appendix-unit211-Z-two-minus-six-active-simple-zero-other-activity-nonzero-U-value.md)，blob f279cce91c0d1037a619eec58e9e8b901adc9b36。

最后一条的新单位不是本篇所需假设：本篇的射影关联甚至保留 $C=S$ 及其它碰撞，证明一个更大的闭关联已经为空。

固定
$$
K=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix},
\qquad v(x)=(1,x,\ldots,x^5)^{\mathsf T},
$$
$$
k_t(x)=v(t)^{\mathsf T}Kv(x)=(x-t)^2h_t(x),
$$
$$
h_t(x)=-(1+t)x^3+(5+3t+3t^2)x^2
+(-22t+3t^2-t^3)x+5t^2-t^3.
\tag{2}
$$
二元齐次容量分别为五次及三次；$v(\infty)=(0,0,0,0,0,1)^{\mathsf T}$。

本篇固定
$$
Z=-6,\qquad
\mathcal K=\mathbb Q[T]/(5T^2+65T+66),\qquad S=-13-T.
\tag{3}
$$
判别式 $2905$ 非平方，故 $\mathcal K$ 是整个 QQ 二次域。原极式为
$$
k_{-6}(x)=5(x+6)^3(x-T)(x-S).
\tag{4}
$$
一个活动点记为 $B=T$。不先选择 $T$ 的特征零嵌入。

设 $a_A,a_C$ 为 $A,C$ 的齐次一次因子。真实四列的核为 $g,xg$，其中
$$
g=a_A^2(x-T)a_C.
$$
真实五列的唯一中心为
$$
\boxed{
n=K^{-1}\operatorname{coef}[(x-Z)g]
=K^{-1}\operatorname{coef}[(x+6)(x-T)a_A^2a_C].
}
\tag{5}
$$
这里的 coefficient 按 $1,x,\ldots,x^5$ 取齐次五次系数。它不是一个新自由 Gram 参数或任意拟合的中心。

## 2. 原分歧给齐次闭比例条件

在真实四坐标上有同一点分歧
$$
q'(T)-\beta q(T)=0.
$$
定义
$$
\mathcal B_T=(x-T)h_T,\qquad
\mathcal H_T=-2h_T+(x-T)\dot h_T.
$$
原完整极式是
$$
k_T^{(1)}-\beta k_T=(x-T)(\mathcal H_T-\beta\mathcal B_T).
$$
由真实核 $g,xg$，必须有一个完整一次因子 $l$ 使
$$
\boxed{\mathcal H_T-\beta\mathcal B_T=l\,a_A^2a_C.}
\tag{6}
$$
$l$ 的首项、根和可能的无穷远全保。它不能被省略。

为了在约模时不遗失任何越过支撑或无穷远的分量，现把 (6) 放入一个明确的射影闭关联。在
$$
\mathbf P^1_A\times\mathbf P^1_C\times
\mathbf P^1_l\times\mathbf P^1_{[a:b]}
\tag{7}
$$
上定义二元四次
$$
F_{a,b}=b(\mathcal H_T+\mathcal B_T)-a\mathcal B_T.
\tag{8}
$$
原有限斜率图对应 $[a:b]=[\beta+1:1]$。要求
$$
[F_{a,b}]=[a_A^2a_C l]\in\mathbf P^4.
\tag{9}
$$
(9) 是两个五项系数向量全部 $2\times2$ 交叉子式为零的闭条件；不在方程中反比例系数。再加入
$$
\operatorname{rank}
\begin{pmatrix}
n_0&n_1&n_2&n_3\\
n_1&n_2&n_3&n_4\\
n_2&n_3&n_4&n_5
\end{pmatrix}\le2.
\tag{10}
$$
该秩条件由四个普通三阶子式定义。

(10) 是五坐标有节点或 cusp 的必要原条件：若中心在两点割线上，Hankel 矩阵为两个秩一矩阵之和；若在一条切线上，它是两个秩一项的导数表示之和。无穷远和闭包同由这些齐次子式覆盖。中心若不满足 (10)，点投影分离所有长度二子概形，故有理正规五次映成一条光滑五次。

下面证明这个扩大后的闭射影关联没有特征零几何点。真实原图自动包含于它，无需将旧支撑单位在模十一中强行保为非零。

## 3. 指定十一处及所有系数向量的非零性

在 (3) 中选十一处
$$
T\equiv-2\pmod {11}.
\tag{11}
$$
因为 $5T^2+65T+66$ 在 $T=-2$ 处模十一为零，且其导数为 $45\equiv1$，这是一个有定义的未分歧局部处。其分式域仍是整个 $\mathcal K$；这里没有把特征零模型换成一个有理根。

在该剩余映射下，$Z=5$，并且 (2) 给
$$
B(x):=\overline{\mathcal B_T}
=x^4+2x^3+9x^2+2x+1,
$$
$$
\overline{\mathcal H_T}=-B+L,\qquad L(x)=3x+2.
\tag{12}
$$
因此完整齐次四次铅笔为
$$
\overline F_{a,b}=b\,Y^3(3X+2Y)-a\,B^{\rm hom}(X,Y).
\tag{13}
$$
对任何 $[a:b]\in\mathbf P^1$，(13) 都不是零多项式：$x^4$ 系数为 $-a$；若 $a=0$，则 $b\ne0$ 且 $x$ 系数为 $3b$。

更具体，取 $\mathcal B_T,\mathcal H_T+\mathcal B_T$ 的 $x^4,x$ 两个系数，其二阶子式在十一处为 $3$，是局部单位。因此在该整数局部环上，铅笔的系数生成与 $(a,b)$ 相同的单位理想；primitive 的 $[a:b]$ 不会变成零四次。

另一方面，任意四个非零二元一次式的乘积
$a_A^2a_C l$ 始终非零，包括任意碰撞和无穷远。这是剩余域的多项式整域性质；也保证 primitive 整系数的乘积仍 primitive。

中心 (5) 的五个一次因子乘积也始终非零。$K$ 在十一处可逆（其逆只含 $5,32$ 的分母），所以 (5) 的六系数向量仍 primitive，约模后不可能成为零中心。由此 (9)、(10) 在所有特化上均有实际定义，不依赖一个遗漏补面的有理式。

## 4. 模十一中所有分歧位置的完整分类

以下只作有限个显示多项式的手工代数。变量 $\alpha$ 表示有限 $A$，不与迹 $a_{\rm tr}$ 或铅笔坐标 $a$ 混同。

先计算普遍 Wronskian：
$$
\boxed{
3B-(3x+2)B'
=2(x^2+4)(x^2+x+4).
}
\tag{14}
$$

### 4.1 铅笔的 b=0 边界

若 $b=0$，则 (13) 与 $B$ 成比例。它在无穷远的最高系数为 $1$，没有二重无穷远根。

若有限 $\alpha$ 是 $B$ 的重根，(14) 迫
$\alpha^2+4=0$ 或 $\alpha^2+\alpha+4=0$。但在这两个完整二次代数中分别有
$$
B(\alpha)=3+5\alpha,\qquad B(\alpha)=7+5\alpha.
$$
它们的二次范数分别是 $10,4$，均为模十一单位。所以 $B$ 无重根，整个 $b=0$ 边界为空。这里没有遗漏 $\beta=\infty$。

### 4.2 b≠0，有限 A

正规化 $b=1$，记 $t=a/b$。若 $t=0$，则 $F=L$ 不可能有有限二重根。若有限 $\alpha$ 是 $F=L-tB$ 的重根，则 $B(\alpha)\ne0$：否则 $L(\alpha)=0$ 迫 $\alpha=3$，但 $B(3)=3$。因而
$$
t=\frac{L(\alpha)}{B(\alpha)}
$$
且 (14) 给两个完整可能。

**第一型：$\alpha^2+4=0$，即 $\alpha^2=7$。** 直接乘回得到
$$
t=\alpha,
$$
$$
\boxed{
L-\alpha B
=-\alpha(x-\alpha)^2
(x-(2+6\alpha))(x-(7+3\alpha)).
}
\tag{15}
$$
所以 $C$ 的全部可能恰为
$$
C=2+6\alpha\quad\text{或}\quad C=7+3\alpha.
\tag{16}
$$
没有选 $\alpha$ 的一个根；它们都在整个二次代数中保留。

**第二型：$\alpha^2+\alpha+4=0$。** 此时
$$
t=5,\qquad
\boxed{L-5B=6(x^2+x+4)^2.}
\tag{17}
$$
除去实际 $(x-\alpha)^2$ 后，剩余因子是
$(x+1+\alpha)^2$，所以
$$
C=-1-\alpha.
\tag{18}
$$
$C$ 的重复因子全保；本节只是分类几何点，用于后文的射影下降，不把非约化商替换成约化商。

(15)、(17) 的最高系数分别为 $-\alpha,6$，均非零，故这些有限 $A$ 情形没有额外的 $C=\infty$ 根。

### 4.3 A=∞，所有 C 边界

在 (13) 中，$A=\infty$ 二重要求最高两个系数为零；第一条已经迫 $a=0$。因此 $b\ne0$，并可取
$$
F=Y^3(3X+2Y).
$$
除去 $a_A^2=Y^2$ 后，$C$ 是二次 $Y(3X+2Y)$ 的任一根：
$$
\boxed{C=\infty\quad\text{或}\quad C=3.}
\tag{19}
$$
本篇特意保留 $A=C=\infty$ 的碰撞；它不属于实际分离支撑，但属于闭紧化，必须检查。

第 4 节已经覆盖 (9) 的全部模十一几何点：$b=0$、有限或无穷远 $A$、有限或无穷远 $C$、以及未付的一次因子 $l$ 的所有根分配均在其中。

## 5. 每一可能中心的真实 Hankel 子式均非零

对二元五次的系数 $f=(f_0,\ldots,f_5)$，模十一的实际 $K^{-1}$ 可逐行写为
$$
\begin{aligned}
n_3&=f_1-f_0,&n_2&=9f_4+f_5,\\
n_1&=f_3+4n_2+8n_3,&n_0&=-f_5-n_1,\\
n_4&=9(f_2+n_2+4n_3),&n_5&=5n_4-f_0.
\end{aligned}
\tag{20}
$$
这是原 (2) 的逆，不是另一组 Hankel 坐标。

把第 4 节的每一个 $(A,C)$ 代入真实五次
$$
f(X,Y)=(X-5Y)(X+2Y)a_A(X,Y)^2a_C(X,Y)
\tag{21}
$$
并使用 (20)，得到如下完整六坐标。令
$$
D_0(n)=\det
\begin{pmatrix}
n_0&n_1&n_2\\
n_1&n_2&n_3\\
n_2&n_3&n_4
\end{pmatrix}.
$$

在 $\alpha^2=7$ 中：

| $C$ | 实际 $n=(n_0,\ldots,n_5)$ | $D_0(n)$ |
|---|---|---|
| $2+6\alpha$ | $(1+6\alpha,\ 9+5\alpha,\ 5\alpha,\ 4+7\alpha,\ 7+3\alpha,\ 5+2\alpha)$ | $2+4\alpha$ |
| $7+3\alpha$ | $(7+5\alpha,\ 3+6\alpha,\ 10+10\alpha,\ 3+10\alpha,\ 10+3\alpha,\ 3\alpha)$ | $8+5\alpha$ |

两末式的完整二次范数为
$$
(2+4\alpha)(2-4\alpha)=2,\qquad
(8+5\alpha)(8-5\alpha)=10.
\tag{22}
$$
所以两种 $C$ 和两个 $\alpha$ 根上，该同一个三阶子式始终非零。

在 $\alpha^2+\alpha+4=0,\ C=-1-\alpha$ 中，
$$
n=(2\alpha,\ 10+9\alpha,\ 5+2\alpha,\ 4+4\alpha,\
2+\alpha,\ 10+9\alpha),
$$
$$
D_0(n)=1+\alpha,\qquad
(1+\alpha)(1+(-1-\alpha))=4.
\tag{23}
$$
因此 (18) 的两个共轭位置同样全部排除。

最后两个无穷远情形是
$$
\begin{array}{c|c|c}
(A,C)&n&D_0(n)\\ \hline
(\infty,3)&(5,6,0,2,7,5)&3\\
(\infty,\infty)&(10,1,0,7,8,6)&8.
\end{array}
\tag{24}
$$
例如它们的原五次有限表达分别是
$x^3+5x^2+10x+8$ 与 $x^2+8x+1$，始终按齐次五次容量取 coefficient；没有把 $\infty$ 送到 $0$ 或漏掉前置零系数。

(22)–(24) 完全否定 (10)。故
$$
\boxed{\text{(7)–(10) 的完整模十一射影关联无几何点}.}
\tag{25}
$$
这不是只检查几个所选特征零根：第 4 节首先穷尽整个剩余闭关联，第 5 节又在两个完整二次代数及所有无穷远边界上给单位。

## 6. 由 primitive 射影代表下降到整个 QQ 二次域

给出本篇需要的下降论证，以明确为何 (25) 合法推出特征零空性。

假设 (7)–(10) 在 $\overline{\mathcal K}$ 有一个点。其有限多个坐标属于某个有限扩张 $L/\mathcal K$。把 (11) 指定的十一处延伸到 $L$ 的一个离散赋值环；剩余域是十一的一个有限扩张。

对 $A,C,l,[a:b]$ 的每一个射影坐标对分别乘一个非零标量，使两项都整且至少一项为单位。因此它们约模后仍是四个真实的 $\mathbf P^1$ 点。这一步不要求旧支撑差在剩余域非零；发生碰撞、无穷远或斜率无穷远时，仍在第 4 节的闭关联中。

所有 (9) 的齐次系数交叉子式都是该整数局部环上的多项式，故仍为零。第 3 节保证两个四次系数向量约模后都非零，所以它们仍实际成比例，不能因两边同时零而制造伪点。

同样，(21) 的五个 primitive 一次因子的乘积约模非零，$K^{-1}$ 在此处整且可逆，所以中心 $n$ 约模后仍非零。于是全部 Hankel 子式 (10) 的零值约模后给一个真实 Sec 点，而不是零向量。

这就在一个十一的剩余扩张域上得到 (25) 所禁止的几何点，矛盾。因而
$$
\boxed{
\text{完整 QQ 二次域上的关联 (7)–(10) 为空}.
}
\tag{26}
$$

这个证明等价于显式射影闭关联的 properness，但上面的 primitive 代表论证已经把所需步骤写出。它不要求关联平坦或约化，不要求分歧位置的六次头在十一处保度，也不需要在非平坦增厚上选择节点节。第 4.3 节正处理了六次位置关系降头后移到无穷远的分量。

若某个有限型 QQ 原关联商非零，取极大理想并用 Zariski 引理，再嵌入代数闭域，就会给上述几何点。因此 (26) 同时给原关联环为零环，全部幂零厚度随之消失。这里没有声称已经通过程序打印一个普通 Bézout 乘子；证明本身完整地给出了整图空性。

## 7. 返回真实五坐标与完整原物理图

原活动 $T$ 分歧通过 (6) 映入 (9)；其五坐标中心正是 (5)。若五坐标像有节点或 cusp，中心必满足 (10)。所以 (26) 严格给
$$
\boxed{
Z=-6,\ T\text{ 活动且 }q\text{ 在 }T\text{ 分歧}
\ \Longrightarrow\ C_5\text{ 光滑}.
}
\tag{27}
$$
本篇并未把活动权、dual 迹或尺度强制换成某个旧坐标模型。真实原 $P/N$ 来源仍是
$$
\mathscr P=P_a(q)+U^3,\qquad
\mathscr N=N_a(q)+m_ZU^2,
$$
$$
4\mathscr P=\sum_{j=0}^{15}x^j\partial_{V_j}\mathcal Q_3,\qquad
-6\mathscr N=\sum_{j=0}^{10}x^j\partial_{H_j}\mathcal Q_3.
\tag{28}
$$

现在假设完整原图 $Z=-6$ 且 $p_a(C_4)=2$。由 (28)，在实际非零 $q_i$ 图上 $u=U/q_i$ 满足
$$
u^2=-N_a/m_Z,\qquad u^3=-P_a.
\tag{29}
$$
所以 $C_5\to C_4$ 有限、双有理、逐点单射，并在 $U\ne0$ 同构。

真实一点投影 $C_5$ 的算术亏格只可能为 $0$ 或 $1$；亏格一时是由原 confluent 列独立性控制的唯一 ordinary node 或 cusp，没有隐藏第二奇点。

先处理五坐标节点位于 $U=0$ 的边界。它的两个正规化参数必须来自 $Z,T,S$。经过 $Z$ 的两种配对已由所引 269d03 的完整原证明排除；配对 $(T,S)$ 已由 d24465 的真实三 jet 左逆及普通节点长度证明排除。它们的结论均准确为本篇所需的 $p_a(C_4)=2$ 整图排除。因此余下可假设五坐标所有奇点在 $U\ne0$，或 $C_5$ 整体光滑；不能单凭每条分支浸入就省略这两个原节点来源。

原 $q$ 在三阶零点 $Z$ 浸入：若 $k_Z^{(1)}-\beta k_Z$ 等于 $g$ 乘一次式，因 $g(Z)$ 为旧单位，原两 jet 迫该一次式全零，与极式系数单位理想矛盾。$C_5$ 的 cusp 也不能在 $Z$，因为那将迫 $q$ 分歧。故在上述余图上，$C_5$ 于 $Z$ 光滑且两局部环相同，$Z$ 不贡献额外长度。

在简单根 $T,S$ 处，$U'$ 为单位；$C_5$ 在这些点光滑，且 (29) 将四坐标完成局部环夹在
$\overline{\mathbb Q}[[u^2,u^3]]$ 与
$\overline{\mathbb Q}[[u]]$ 之间。每处至多增加一；增加一时确为真实四坐标分歧。

若 $C_5$ 光滑，则 $p_a(C_4)=2$ 迫 $T,S$ 都分歧，已被所引 65f4 的完整原证明排除。

若 $C_5$ 奇异，则 $p_a(C_5)=1$，长度公式迫至少一条简单根真实分歧；交换共轭根后记为 $T$。若 $T$ 不活动，所引 3406 的实际中心直线证明迫 $C_5$ 光滑，矛盾。若 $T$ 活动，$U(A)$ 的旧单位排除 $T=A$，故它是 $B$ 或 $C$；交换两个简单活动后，正落入 (27)，同样矛盾。

因此每一个假想代数闭特征零原几何点都被准确覆盖。再次用有限型 QQ 图的极大理想论证，得到
$$
\boxed{
\text{完整原 }Z=-6,\ p_a(C_4)=2\text{ 图为零环}.
}
\tag{30}
$$
这一下降只用于整个图空性，不宣称任意部分零面的某个未展开乘子已经被显式打印；也不需要在任意厚化上选择一个分歧点或节点节。

## 8. 尚开边界

(30) 排除的是指定 $Z=-6$ 的原亏格二整图。$Z=2$ 的非零 U 节点与活动简单根余图、光滑 $(1,4)$ 类型、非特殊 $Z$ 及主 ISP 全局结论仍按既有开放登记保留。

本篇的新输入始终是实际固定 $K$、原四坐标分歧的完整一次因子、五列唯一中心及其真实 Sec 必要式。所有模十一读数都在显式闭紧化中覆盖了全部几何位置；没有进行数学程序执行，也没有重启任何旧模、投影或冻结尾。
