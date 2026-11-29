# unit211 秩九双尖点分歧支的完整原三均值排除

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127 / literature_deddens，与 root。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明；没有数学执行。** 本篇完成真实 unit211 秩九、双活动点 $A$ 为分歧点这一支的原权重相容性。使用前篇标记第二尖点 $T$ 的真实关联图，三条原均值已足以返回单位；全部原 $P/N$ 与真实 dual 向量继续保留。

这里调用旧文的只是一个三行均值矩阵恒等式，不调用其“rank $H=3$”结论，更不将当前 rank $H=4$ 的 dual 块删除。本文给出该矩阵、行列规范、零迹权和全部半权的普通返回，故其非约化边界也包括在内。

## 1. 原范围、旧正文及已付单位

当前位置和尺度来源依次是：

1. [双活动切向与整个秩九位置覆盖](R150-appendix-unit211-original-double-activity-tangency-and-entire-rank-nine-sixteen-position-cover.md)。该篇在真实秩九五次曲线上证明：若 $A$ 分歧，则有唯一第二 ordinary cusp $T$，且 $T$ 与 $A,B,C,Z$ 全部不同。标记两尖点时保留它们的实际切向方程。
2. [双尖点的原权重与尺度相容](R150-appendix-unit211-marked-rank-nine-two-cusp-original-t-T0-units-and-zero-dual-Gram-row.md)。真实六列 $K$-Gram、true-dual mean 和原最高 jet 在这个关联商中支付
   $$
   t,\ T_0\ \text{为单位},\qquad g_1=0,\qquad w=0.
   \tag{1}
   $$
3. 本篇复用的三行恒等式原发表于
   [reduced five-point, rank-three second-moment exclusion](R150-appendix-essential-four-reduced-five-point-rank-three-branch-is-empty.md)，完整 blob
   88f4fe9caf6d1636ed72f010abc6c2f493a08e47，§2，公式 (2.2)–(2.3)。
   [all rank-three second-moment branches](R150-appendix-essential-four-all-rank-three-second-moment-branches-are-empty.md)，完整 blob
   1b2e10376f5cebdcf2252bd32b18b934ebe85667，§8，也明确说明该均值结论只依赖三条原 mean、与零点因子的类型无关。

以下把当前原迹权写作
$$
\tau(v)=a v_0+v_1+bv_B+cv_C,\qquad a+b+c=1.
$$
先前仅有 $b,c$ 是原单位；$a=a_{\rm tr}$ 可以为零，必须由本篇另付。

保留三个实际配对
$$
p=K(w_0,w_B),\qquad q=K(w_0,w_C),\qquad t=K(w_B,w_C).
$$
$p,q$ 是当前 U-atlas 的旧单位，$t$ 是 (1) 的真实六列后果。全部原支撑差、尺度和当前已付单位也保留。没有从 W、Phi 或另一代数图搬入单位。

令 $I$ 为全部原梯度及两条真实切向方程的关联理想。由 (1)，其活动 Gram 与迹计算为
$$
G=
\begin{pmatrix}
0&0&p&q\\
0&0&0&0\\
p&0&0&t\\
q&0&t&0
\end{pmatrix},\qquad
d=(bp+cq,\,0,\,ap+ct,\,aq+bt),
$$
$$
f=abp+acq+bct.
\tag{2}
$$
真实 $w_1$ 仍是六维基中的非零列；(2) 只说它与活动空间正交。

## 2. 从 true-dual 原式到三条均值：没有降原 H 的秩

原四维代数乘法给
$$
E_i=\tau(g_i^2)-2\tau(dg_i)-2d_i^2+4fd_i
\qquad(i=0,B,C).
\tag{3}
$$
因为 (2) 的一次行以及 $d_1$ 都为零，(3) 中所有 dual 一次贡献准确消失。其余三个值与三权 $(a,b,c)$ 的同一乘法表达式相同。这是直接代入的多项式恒等式，不是把整个原问题替换为三个简单点问题。

置
$$
A=2a-1,\qquad B=2b-1,\qquad C=2c-1;
\qquad A+B+C=-1.
$$
按原行顺序 $(0,B,C)$，完整展开正是
$$
\begin{aligned}
E_0={}&bABp^2+4bcApq+2bcBpt+cACq^2+2bcCqt,\\
E_B={}&aABp^2+2acApq+4acBpt+2acCqt+cBCt^2,\\
E_C={}&2abApq+2abBpt+aACq^2+4abCqt+bBCt^2.
\end{aligned}
\tag{4}
$$
这里大写 $B,C$ 仅在公式中表示半权因子，小写下标 $B,C$ 表示原活动点。

未取商时，用 $g_1$、$w$ 的普通逐项差商把 (3) 减为 (4)；前篇 (1) 已给它们的完整原来源。因此本篇以后对 (4) 的任何组合，都自动运输回同一原 $E_0,E_B,E_C$ 和先前原梯度。没有用任意自由 Gram 的实现来代替这一来源。

## 3. a=0 整零面：一个显式平方恒等式返回单位

先在 $a=0$ 商中计算；这时 $b+c=1$。令
$$
r=2b-1,\qquad b=\frac{1+r}{2},\qquad c=\frac{1-r}{2}.
$$
直接由 (3) 或 (4)，
$$
E_B=-c r^2t^2,\qquad E_C=-b r^2t^2.
\tag{5}
$$
原 $E_0$ 为
$$
E_0=-pq+rD_r,
$$
其中整个普通多项式
$$
D_r=\frac{p-q}{2}
\left[t-p-q-r(p-q)-r^2t\right].
\tag{6}
$$
特别，$D_r$ 的定义没有反 $r$。

由 (5)–(6) 立即得到准确身份
$$
\boxed{
(E_0-2rD_r)E_0-\frac{D_r^2}{ct^2}E_B=p^2q^2.
}
\tag{7}
$$
所有分母均已支付；右端也是单位。所以
$$
I+(a)=(1).
\tag{8}
$$
未取 $a=0$ 商时，先把 $c=1-a-b$ 代入；任一原多项式与其 $a=0$ 值的差，都由普通差商为 $a$ 的倍数。(7) 因而给全部原式加 $a$ 的普通返回，清原分母即为多项式恒等式。

这保留 $r^2=0$ 的双重层，绝非仅把 $b,c$ 的约化值设成 $1/2$。从 (8) 得到 $a$ 在原关联商中为单位；其逆由 (7) 加回的 $a$ 标签给出。

## 4. 三个半权整面均有普通单位证书

现 $a,b,c$ 全为单位。以下统一处理任意一个权重等于 $1/2$ 的面，所以不遗漏三个标号中的任何一个。

将这个顶点记为 $H$，另外两点为 $X,Y$，它们的权重记为
$$
w_H=\frac12,\qquad w_X=x,\qquad w_Y=y,\qquad x+y=\frac12.
$$
对应三条实际边记为
$$
P=K(H,X),\qquad T=K(H,Y),\qquad Q=K(X,Y).
$$
$x,y,P,T,Q$ 都是刚才原商中的单位。按 (3)，
$$
\boxed{
E_H=-4xyQ(yP+xT).
}
\tag{9}
$$
定义
$$
U=yP+xT,\qquad T_*=-\frac yx P.
$$
所以 $T-T_*=U/x$，且 $U=-E_H/(4xyQ)$。将另外两均值在同一点代入 $T_*$，完整结果是
$$
E_X^*=2y^2Q(2xQ-P),\qquad
E_Y^*=2xyQ(2xQ+P).
\tag{10}
$$
于是
$$
\boxed{yE_Y^*-xE_X^*=4xy^2PQ.}
\tag{11}
$$
右端为单位。

普通返回也完全明确。令
$$
D_X=\frac{E_X(T)-E_X(T_*)}{T-T_*},\qquad
D_Y=\frac{E_Y(T)-E_Y(T_*)}{T-T_*}.
$$
这两个式子是有限普通多项式差商，不反 $T-T_*$。由 (9)–(11)，
$$
\boxed{
4xy^2PQ
=yE_Y-xE_X+\frac{E_H}{4x^2yQ}(yD_Y-xD_X).
}
\tag{12}
$$
故每个半权面都由原三 mean 返回单位。未取半权商时，只需再用对应权因子的普通差商加回，其分母仍为已付原单位。

得到
$$
I+(A)=I+(B)=I+(C)=(1).
\tag{13}
$$
因此 $A,B,C$ 全在当前关联商内为单位。(12) 是整个半权闭子概形的证书；没有略去跨半权面为 nilpotent 但非零的厚图。

## 5. 旧三行矩阵的精确规范及当前原适用性

现在全部 $abcABCpqt$ 为单位。按单项式列顺序
$$
(p^2,\ pq,\ pt)
$$
和原行顺序 $(E_0,E_B,E_C)$，定义矩阵
$$
M=
\begin{pmatrix}
bAB&4bcA&2bcB\\
aAB&2acA&4acB\\
0&2abA&2abB
\end{pmatrix}.
\tag{14}
$$
其准确行列式为
$$
\boxed{\det M=-8a^2b^2cA^2B^2.}
\tag{15}
$$
与旧 88f4fe9 §2 的 $x,y_0,z_0$ 规范对应为 $x=p,y_0=q,z_0=t$；没有交换原行、没有改变某个原 mean 的正负号。

三个普通有理多项式为
$$
\begin{aligned}
Q_1={}&p^2-\frac{cC}{bB}q^2
-\frac{4cC}{AB}qt-\frac{cC}{aA}t^2,\\
Q_2={}&pq+\frac C{2b}q^2+\frac CAqt,\\
Q_3={}&pt+\frac CBqt+\frac C{2a}t^2.
\end{aligned}
\tag{16}
$$
逐项相乘即给完整普遍身份
$$
\boxed{
(E_0,E_B,E_C)^{\mathsf T}
=M(Q_1,Q_2,Q_3)^{\mathsf T}.
}
\tag{17}
$$
例如第一行的 $q^2,qt,t^2$ 系数依次为
$cAC,2bcC,0$，与 (4) 完全一致；另两行同样保全部项。

由 (15) 的已付单位，$\operatorname{adj}M/\det M$ 直接把每个 $Q_i$ 返回原三个 mean。此处使用旧恒等式确有新的当前适用范围：先前允许 $a=0$，且原 dual 块不能被删，均已由第 2–4 节分别处理。没有把旧 rank-$H=3$ 结论套到 rank-$H=4$ 上。

## 6. 全非半权部分的普通低次消元

因为 $q,t$ 是单位，(16) 给
$$
\frac{Q_3}{t}-\frac{Q_2}{q}
=\frac C{2abAB}(aAq-bBt).
\tag{18}
$$
置
$$
q_*=\frac{bB}{aA}t,\qquad p_*=\frac{C^2}{2aA}t.
$$
定义实际原组合
$$
\Delta_q:=\frac{2bB}{C}
\left(\frac{Q_3}{t}-\frac{Q_2}{q}\right),
\qquad
\Delta_p:=\frac{Q_2}{q}-\frac C{2b}\Delta_q.
\tag{19}
$$
由 $B+2a=-C$，
$$
\boxed{\Delta_q=q-q_*,\qquad \Delta_p=p-p_*.}
\tag{20}
$$
这里没有反新的线性头；所有除数已在第 1–4 节明确支付。

直接代回 $Q_1$，
$$
\boxed{
Q_1(p_*,q_*,t)=\frac{C^2t^2}{4a^2A^2}.
}
\tag{21}
$$
一条短的完整验证是将右侧通分：分子为
$$
C^4-4bcBC-16abcC-4acAC
=C\!\left[C^3-4c(bB+aA+4ab)\right].
$$
而
$$
bB+aA+4ab=-(1-c)C,\qquad C^2+4c(1-c)=1,
$$
故该分子恰为 $C^2$。

最后普通差商给
$$
\boxed{
\begin{aligned}
\frac{C^2t^2}{4a^2A^2}
={}&Q_1-\Delta_p(p+p_*)
+\frac{cC}{bB}\Delta_q(q+q_*)\\
&+\frac{4cC}{AB}\Delta_q t.
\end{aligned}
}
\tag{22}
$$
由 (17)、(19)，右端是原三个 mean 的明确组合；左端为单位。于是这个部分也返回 $1$。

注意 (22) 没有只说“三个多项式的多变量 gcd 为一”。它是完整理想中的单位身份，各逆因子均已由此前原条件支付。

## 7. 从分层普通身份合回整个 marked 原商

(7) 先给 $a$ 的逆，(12) 给 $A,B,C$ 的逆，(17) 给 $Q_i$ 的原标签，(22) 返回单位。所有这些等式在同一关联商中顺次成立。

若需要只用初始旧单位的单条 ordinary 证书，可将第 3–4 节产生的 $a,A,B,C$ 逆，逐个替换为其原标签所给的多项式代表；每次替换误差在同一个原理想中。再把 (17)、(19)、(22) 的有限组合展开，最终清除最初已付的物理分母。该构造只涉及有限次加、乘和已有单位的普通反式，没有引入任何点选择、根选择或新的 generic 逆。

所以
$$
\boxed{
I_{\mathrm{marked}\;A,T}=(1).
}
\tag{23}
$$
(23) 是完整标记双尖点原理想的排除，包含其所有非约化增厚；不只是一个自由三角 Gram 的点集论证。

对每个原几何临界点，前篇已经证明秩九且 $A$ 分歧必有实际第二尖点 $T$，从而可以进入这个真实关联图。故
$$
\boxed{
\text{原 unit211 秩九分支中，双活动点 }A\text{ 不能分歧。}
}
\tag{24}
$$
(24) 的下降使用的是已证明的几何存在；本篇不额外声称任意非平坦参数厚化自动携带一个第二尖点节。明确的普通单位身份在 (23) 的关联环中给出；未标记全局环的消去乘子未被冒称已展开。

在任一有限型复仿射 rank/U-atlas 图上，未标记的秩九、$A$ 分歧方案也没有闭点，故其坐标环为零。这一空性推论不要求在任意厚化上先选择第二尖点节；上面显示的具体 ordinary 组合仍是在已标记的关联环中，未声称已展开未标记消去乘子。

秩十的单尖点支，以及 $A$ 不分歧的秩九支，均不由本篇宣称关闭。原十六位置上界因此在本分歧支没有留下原临界点，但仍不被计作完整原临界概形长度。所有计算尾保持冻结，没有运行、重排或续算任何数学源。
