# unit211 的光滑 (1,4) 型：原单位锥顶的 quadric 零面、三条半权 ruling 及外部残余根覆盖

日期：2026-11-29（UTC）。AI-assisted GPT-6 Astra Pro。
会话：Astra-ISP-8542378f-20261127。纯证明由 literature_deddens 整理，root 负责统一核对与发表。

**状态：完整纯证明；没有数学程序执行。** 本篇处理一个尚未被已刊 $A=0,\infty$ 排除覆盖的原几何面。令 $Q$ 为真实四坐标五次的唯一光滑 quadric，令
$$
\mathbf e=(1,0,1,1),\qquad E=[\mathbf e]
$$
为原 Frobenius 单位点。保留一般双点迹 $a_{\rm tr}=1-b-c$。

在准确的 $(1,4)$ 型中，本篇证明：

> 在每个特征零几何点上，若 $Q(E)=0$ 而 $E$ 不在真实曲线 $C_4$ 上，则经过 $E$ 的四截 ruling 必为下列三条原物理直线之一：
> $$
> \langle E,e_B\rangle\quad(b=\tfrac12),\qquad
> \langle E,e_C\rangle\quad(c=\tfrac12),\qquad
> \langle E,e_B+e_C\rangle\quad(b+c=\tfrac12).
> $$
> 原完整 $P,N$ 在该直线上恒零，进而分别给
> $$
> d_B=2f,\qquad d_C=2f,\qquad
> t=0,\ \ bd_B+cd_C=f.
> $$
> 因此在三个半权因子均为单位的图上，$Q(E)=0$ 迫 $E\in C_4$。其唯一正规化原像不能是 $A,B,C,Z$，只能是一个外部残余 $U$ 零根。

这是一个完整原条件的分支覆盖，不是整个 $(1,4)$ 型排空。$Q(E)\ne0$、三条半权零面以及这个新的外部单位值根图仍保留。尤其不把节点 mean 升为关于全部参数的 mean 多项式恒等式。

## 1. 原代数、原多项式与真正五坐标

使用当前原 U-atlas：
$$
\mathcal A=\mathbb Q[\epsilon]/(\epsilon^2)\oplus\mathbb Q\oplus\mathbb Q,
\qquad
\tau(x)=a_{\rm tr}x_0+x_1+bx_B+cx_C,
\quad a_{\rm tr}=1-b-c,
$$
$$
\mathbf e=(1,0,1,1),\qquad bc\ne0.
\tag{1}
$$
原 $D=D_K$ 关于 $\tau$ 自伴，$d=D\mathbf e,\ f=\tau(d)/2$。完整两式为
$$
P(x)=\frac12\tau\bigl((x-\tau(x)\mathbf e)^3\bigr),
$$
$$
N(x)=\frac12\tau((d-f\mathbf e)x^2)
-\tau(x)\tau(dx)+f\tau(x)^2+\frac14\tau(xDx).
\tag{2}
$$
直接由 (2) 得
$$
P(x+s\mathbf e)=P(x),\qquad N(\mathbf e)=0,
$$
$$
\boxed{
N(\mathbf e,x):=N(\mathbf e+x)-N(\mathbf e)-N(x)
=\frac12\tau((d-2f\mathbf e)x).
}
\tag{3}
$$
所以 $P$ 是以 $E$ 为顶点的三次锥；这不是对任意 cubic 的额外假设。

同一真实五次线性系是四坐标 $q$ 加上 $U=\gamma_Zk_Z$。完整原最高及第二梯度给
$$
\mathscr P=P(q)+U^3=0,\qquad
\mathscr N=N(q)+m_ZU^2=0,
\tag{4}
$$
$$
4\mathscr P=\sum_{j=0}^{15}s^j\partial_{V_j}\mathcal Q_3,\qquad
-6\mathscr N=\sum_{j=0}^{10}s^j\partial_{H_j}\mathcal Q_3.
\tag{5}
$$
$m_Z,\gamma_Z$ 是当前原图的旧单位。所有 (4) 的使用都来自 (5) 的完整系数，不是只用若干节点值。

规范来源：

- [原 U-atlas](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)，blob bb166f1adf08d13bf28ce9badaf4ed7d16123a21；
- [真实无基点五次与全部左核](R150-appendix-unit211-global-bidegree-nine-six-and-all-kernel-finite-zero-support.md)，blob ac97bf50bfa4477633098ea31c2e4bbc44620897；
- [$(1,4)$ 型的原 Segre 四截面及 $A=0,\infty$ 排除](R150-appendix-unit211-smooth-one-four-type-excludes-zero-infinity-double-activity.md)；
完整原第二梯度的系数来源另见上述全部左核稿的 (4)；最高梯度按同一原 $P$ 定义运输。

本篇没有将真实一阶 germ 列换成一个没有原尺度及 value 加项的裸 $v'(A)$。全部几何坐标改变同时运输 $P,N,\mathbf e,q$；第 6 节回到原 Frobenius 坐标。

## 2. (1,4) 的准确四次截面与长度四直线障碍

当前类型有
$$
Q\simeq\mathbf P^1\times\mathbf P^1,\qquad
C_4\text{ 的类型为 }(1,4).
$$
因此 $C_4$ 光滑，正规化上的次数一 ruling 是一个同构。选其两个齐次参数 $X,Y$，可以把真实四维线性系准确写成
$$
q=(XF,\ YF,\ XG,\ YG),
\qquad F,G\in H^0(\mathbf P^1,\mathcal O(4)),
\qquad \gcd(F,G)=1.
\tag{6}
$$
式 (6) 只是原四坐标的一次可逆线性变换及原参数的一次可逆射影变换；不增加自由 Gram 条件。

原真实五坐标空间
$$
W_5=\langle q_0,q_1,q_B,q_C,U\rangle
\subset H^0(\mathbf P^1,\mathcal O(5))
$$
维数为五。对任意长度四子概形 $\Delta\subset\mathbf P^1$，整个六维五次空间的限制秩为四：若 $\Delta$ 的二元四次为 $G_\Delta$，其核准确为
$G_\Delta H^0(\mathcal O(1))$，维数二。

$W_5$ 仅是全空间的余维一子空间，所以
$$
\boxed{
\operatorname{rank}\bigl(W_5\to H^0(\Delta,\mathcal O_\Delta(5))\bigr)
\ge3.
}
\tag{7}
$$
因此真实五坐标不可能把任何长度四除子送进一条直线。这里包括重根、切向长度和无穷远；不只是排除四个不同点共线。

(7) 仅用真实五列独立及二元首一／齐次除法，与 $a_{\rm tr}$ 是否零无关。

## 3. 单位点在 quadric 上而不在曲线上的完整 ruling

现在假设
$$
Q(E)=0,\qquad E\notin C_4.
\tag{8}
$$
在 (6) 中作两因子的可逆坐标改变，令
$$
E=(1,0,0,0),\qquad
L=\{q_2=q_3=0\}
$$
为过 $E$ 的次数四 ruling。于是
$$
\Delta=C_4\cap L=\{G(X,Y)=0\},\qquad
G(1,0)\ne0.
\tag{9}
$$
$\Delta$ 是完整长度四除子，且 $F,Y$ 在 $\Delta$ 上都是单位；第一项由 $\gcd(F,G)=1$，第二项正是 $E\notin C_4$。

将 (3) 同时运输到该坐标中。$P$ 不含第一坐标，且 $N(E)=0$，故在 $L$ 上有准确表达
$$
P|_L=\pi q_1^3,\qquad
N|_L=q_1(aq_0+b_0q_1).
\tag{10}
$$
这里的 $a,b_0,\pi$ 只是本节的实际限制系数，绝不是原权重或一个预先付清的头。

在 $\Delta$ 的四维代数中置
$$
z=X/Y,\qquad u=U/(FY).
$$
完整 (4) 给
$$
m_Zu^2=-(az+b_0),\qquad u^3=-\pi.
\tag{11}
$$
所以普通消去给
$$
(az+b_0)^3+m_Z^3\pi^2=0
\quad\text{于 } \mathcal O_\Delta.
\tag{12}
$$
因为 $G(1,0)\ne0$，$\Delta$ 在 $Y=1$ 图由一个四次多项式定义。次数至多三的 (12) 只能是零多项式。因此在几何点的系数域上
$$
a=0,\qquad b_0^3+m_Z^3\pi^2=0.
\tag{13}
$$

若 $\pi\ne0$，则 $b_0\ne0$，且从 (11)
$$
u=\frac{u^3}{u^2}=\frac{m_Z\pi}{b_0}.
$$
这在完整长度四代数中是相等，不是只选四个值。于是 $\Delta$ 上
$$
q_2=q_3=0,\qquad U=(m_Z\pi/b_0)q_1.
$$
真实五坐标限制仅由 $q_0,q_1$ 张成，与 (7) 矛盾。

故 (8) 上每个原几何点都满足
$$
\boxed{P|_L=0,\qquad N|_L=0.}
\tag{14}
$$
本步骤明确保住了 $\pi=0$：在这个面上不能从 $U^2=0$ 擅自推出 $U=0$ 于非约化四点代数。下一节处理的是这个真正未付的面。

未取约化时，(12) 的普通系数首先给
$a^3=3a^2b_0=3ab_0^2=0$、
$b_0^3+m_Z^3\pi^2=0$；它们保完整原来源。本篇不会把这些关系误写成任意底上的 $a=b_0=\pi=0$。

## 4. 原完整立方式迫 ruling 方向是 plane cubic 的奇点

在 (14) 下，$P$ 不含 $q_0$，且 $q_1^3$ 项为零。将 (6) 代回，得到准确普通分解
$$
P(q)
=G\left[
F^2Y^2(\eta_0X+\eta_1Y)
+FGY\,R_2(X,Y)+G^2R_3(X,Y)
\right],
\tag{15}
$$
其中 $R_i$ 是实际次数 $i$ 的二元式。$N|_L=0$ 同样给
$$
N(q)=G\,[F\,S_2(X,Y)+G\,T_2(X,Y)].
\tag{16}
$$
这些是对真实 $P,N$ 的系数分组，所有误差都直接回到 (4) 与 (10) 的普通限制系数。

假设 $(\eta_0,\eta_1)\ne(0,0)$。设 $R$ 是 $G$ 的任一根，重数为 $e>0$，设 $s=\operatorname{ord}_R U$。由 (16) 和原平方式，
$$
2s=\operatorname{ord}_R N(q)\ge e.
\tag{17}
$$
若 $\eta_0X+\eta_1Y$ 在 $R$ 非零，则 (15)、$F(R)Y(R)\ne0$ 给
$$
3s=\operatorname{ord}_R P(q)=e,
$$
与 (17) 矛盾。故 $G$ 的全部根都必须是同一个线性式
$\eta_0X+\eta_1Y$ 的根。

这个根不能是 $E$ 对应的 $Y=0$，因为 (9) 排除了该根。于是
$$
G=c(\eta_0X+\eta_1Y)^4
$$
且 $c\ne0$。在其唯一根处，(15) 方括号第一项恰为一阶，后两项至少四阶与八阶。因此
$$
\operatorname{ord}_R P(q)=4+1=5,
$$
不能等于 $3\operatorname{ord}_R U$。矛盾。

所以必须
$$
\boxed{\eta_0=\eta_1=0.}
\tag{18}
$$
这恰表示锥三次 $P$ 在 ruling 方向
$[q_1:q_2:q_3]=[1:0:0]$ 上具有一个 plane cubic 奇点：函数值是 $\pi=0$，三个一阶偏导中的两个是 $\eta_0,\eta_1$，第三个因齐性已为零。

因此有准确的几何结论：
$$
\boxed{
Q(E)=0,\quad E\notin C_4
\ \Longrightarrow\
L/E\text{ 是原中心化 }P\text{ 的奇点方向}.
}
\tag{19}
$$
这一步同时处理了四次截面的全部重数，不使用支集点数代替长度。也没有把五坐标节点或任意切向模型额外设为自由。

## 5. 原 Frobenius plane cubic 的全部奇点是三条半权方向

回到 (1)。在中心化三维子空间 $\tau(x)=0$ 中消去
$$
x_1=-a_{\rm tr}x_0-bx_B-cx_C.
$$
原式准确为
$$
2P=-2a_{\rm tr}x_0^3
-3b x_0^2x_B-3c x_0^2x_C
+b x_B^3+c x_C^3.
\tag{20}
$$
因 $bc$ 为旧单位，奇点满足
$$
x_B^2=x_0^2,\qquad x_C^2=x_0^2,\qquad
x_0(a_{\rm tr}x_0+bx_B+cx_C)=0.
\tag{21}
$$
若 $x_0=0$，其余两坐标也为零，不是射影点。因此可规范 $x_0=1$，令 $x_B=\varepsilon,x_C=\eta$，其中
$\varepsilon,\eta\in\{1,-1\}$。最后一式是
$$
1-b-c+b\varepsilon+c\eta=0.
$$
$(\varepsilon,\eta)=(1,1)$ 给 $1=0$；其余三种准确为：

| 条件 | 中心化奇点代表 | 经过原单位点的直线 |
|---|---|---|
| $b=1/2$ | $(1,0,-1,1)$ | $\langle E,e_B\rangle$ |
| $c=1/2$ | $(1,0,1,-1)$ | $\langle E,e_C\rangle$ |
| $b+c=1/2$ | $(1,0,-1,-1)$ | $\langle E,e_B+e_C\rangle$ |

这里 $e_B=(0,0,1,0)$、$e_C=(0,0,0,1)$。半权交面允许多个奇点方向；没有选其中一个而遗漏其它。

这项奇点分类本身可保普通厚度：规范 $x_0=1$ 后，
$\varepsilon^2=\eta^2=1$ 的四个 idempotent
$(1+\varepsilon_0\varepsilon)(1+\eta_0\eta)/4$
给精确 CRT，最后一条线性式在四块中依次为
$1,1-2b,1-2c,1-2b-2c$。没有依赖选根的隐式逆。

结合 (19)，完整得到开图排除
$$
\boxed{
Q(E)=0,\ E\notin C_4,\ 
(2b-1)(2c-1)(2b+2c-1)\ne0
\quad\text{不可能}.
}
\tag{22}
$$

## 6. 三条例外 ruling 上的原 N 给更具体的必要式

第 3 节的 $N|_L=0$ 在三条显示直线上有可直接展开的普通来源。

记原 $d$ 的简单分量为 $d_B,d_C$，原简单点配对为 $t$。自配对 $K_{BB}=K_{CC}=0$。由 (2)–(3)：
$$
N(e_B)=b(\tfrac12-b)(d_B-f),\qquad
N(\mathbf e,e_B)=\frac b2(d_B-2f).
\tag{23}
$$
所以在 $b=1/2,\ L=\langle E,e_B\rangle$ 上，
$$
N|_L=0\quad\Longleftrightarrow\quad d_B=2f.
\tag{24}
$$
交换 $B,C$ 得
$$
c=\tfrac12,\ L=\langle E,e_C\rangle
\quad\Longrightarrow\quad d_C=2f.
\tag{25}
$$

令 $e_{BC}=e_B+e_C,\ \ell=b+c,\ S=bd_B+cd_C$。完整两式是
$$
N(e_{BC})=(\tfrac12-\ell)(S-f\ell)+\frac{bc\,t}{2},
$$
$$
N(\mathbf e,e_{BC})=\frac12(S-2f\ell).
\tag{26}
$$
所以在 $\ell=1/2$ 的第三条 ruling，
$$
\boxed{t=0,\qquad bd_B+cd_C=f.}
\tag{27}
$$
这些只是当前新 $(1,4)$、单位顶点图上的准确条件。没有把别处的 $t$ 单位或旧 $h=k$、$a_{\rm tr}=0$ 图的结论搬来删除 (27)。

实际四次 ruling 的拉回还分别给真实两截面的大公因子：
$$
(q_1,\ q_0-q_C),\qquad
(q_1,\ q_0-q_B),\qquad
(q_1,\ q_B-q_C)
$$
分别在相应图具有至少四次共同因子。这里 $q_1$ 是完整原 germ polar，允许其 value 加项和真实尺度；不能擅自替换成裸 $k'_A$ 后作常数位置推断。

## 7. 单位点若落在曲线上，其原像只能是外部残余根

若 $E\in C_4$，$(1,4)$ 曲线光滑且原参数是正规化同构，所以存在唯一几何参数 $R$ 与非零尺度 $\kappa$，使
$$
q(R)=\kappa\mathbf e.
\tag{28}
$$
由 $P(\mathbf e)=N(\mathbf e)=0$ 与完整 (4)，几何上 $U(R)=0$。

它不能是活动点：在 $A$，原 value 自配对给 $q_0(A)=0$；在 $B,C$，相应简单自配对给 $q_B(B)=q_C(C)=0$。这分别与 (28) 的对应单位分量及 $\kappa\ne0$ 冲突。论证用真实同点自配对，包含参数无穷远。

它也不能是 $Z$。原核对称性在同一真实 germ 尺度下给
$$
(U_0,U_1,U_B,U_C)=\gamma_Z q(Z).
\tag{29}
$$
若 (28) 发生于 $Z$，则原 Frobenius 元素 $U$ 等于
$\gamma_Z\kappa\mathbf e$。原三矩中的前两条
$$
\tau(U)=m_Z,\qquad \tau(U^2)=2m_Z^2
$$
于是迫 $m_Z^2=2m_Z^2$，与旧 $m_Z$ 单位矛盾。这是同一原三矩的普通常数返回，不借全参数 mean。

因此
$$
\boxed{
R\notin\{A,B,C,Z\},\qquad h(Z,R)=0
\quad\text{在几何点上}.
}
\tag{30}
$$
这里没有证明 $R$ 是简单根，更没有证明 $q$ 在 $R$ 分歧；事实上当前 $(1,4)$ 的 $q$ 是浸入。故不得将已刊“一般简单根分歧加奇异五坐标”的有限位置定理直接用于 (30)。

在原关联环而非约化几何点上，保留准确厚度：
$$
q(R)=\kappa\mathbf e,\quad
m_Z\gamma_Z^2 a_Z(R)^4\,h(Z,R)^2=0.
\tag{31}
$$
由 $R\ne Z$ 的支撑图及旧单位，只能先得到 $h(Z,R)^2=0$；$P$ 另给相应立方。后继若使用首一 residual cubic，必须保这个平方厚度或其原 $N$ 来源，不能将 (31) 未经证明地降为 $h=0$。

## 8. 概形范围、普通来源及尚开部分

(22) 是一个真正整开图的空性结论。可在明确的 $(1,4)$ 参数 atlas 上表述：引入实际四次 $F,G$、真实可逆四坐标变换及其系数等式，反 $\operatorname{Res}(F,G)$、该变换行列式和原已付单位；再在 $Q(E)=0$ 图中，用有限个 Segre 坐标 chart 表达 $E\notin C_4$。所有数据构成有限型 QQ 代数。

如果这个原开图非零，极大理想和 Zariski 引理给一个代数闭特征零几何点，以上第 3–5 节排除它。因此该开图的环为零环，全部幂零厚度随整空性消失。不需要在任意非平坦族上事先选择全局 ruling 节，也没有将仅几何类型强行延拓到其它 quadric 类型。

第 3 节明确保留 (12) 的普通系数和 nil 关系；第 6 节的公式在相应“真实 line restriction 为零”的原关联中是完整普通身份。本文的几何覆盖不声称未经展开就已得到某个指定指数的半权乘积原乘子，也不把 $a=b_0=\pi=0$ 强加给任意非约化原底。

整图的准确后继是：

- $Q(E)\ne0$ 仍开放；
- $Q(E)=0$ 时，三个半权 ruling 及 (24)–(27) 全部保留；
- 三半权因子均为单位时，必须进入 (28)–(31) 的唯一外部单位值根图，保原平方厚度及全部权重、尺度、mean 和 $P/N$；
- 原 $E(q(R))=-1$ 不是一个矛盾，因为已刊 mean 仅有活动支撑的真实节点及 confluent 来源，未给关于任意 $R$ 的 mean 全系数恒等式。

本篇不假设 $a_{\rm tr}=0$，不重做已刊 $A=0,\infty$，没有执行数学程序，也没有续任何 Hcal、二十列或常数域冻结尾。
