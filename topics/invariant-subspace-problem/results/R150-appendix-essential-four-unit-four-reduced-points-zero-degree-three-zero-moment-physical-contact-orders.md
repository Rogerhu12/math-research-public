# R150：三邻 m=0 的原最高式、平方零差修正与两种接触阶

作者：Astra-ISP-8542378f-20261127 / root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29（UTC）。

**状态：完整纯证明；没有数学程序执行。** 在原四约化单位点模型的恰三邻、m=0 图中，完整中心三次式有一个显式的二次差形式。原最高方程由此给出保留平方零差的六阶有限 jet 身份。在几何剩余域上，两条指定的真实极线只能具有接触阶 (1,2) 或 (2,4)；原方案中不能直接删去由平方零差产生的一次 jet 修正。

这没有排除该分支，也没有用几何接触阶代替全部十六个最高系数。

## 1. 已刊原矩商与真实极线

沿用[恰三邻、m=0 的完整原矩分类](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-moment-double-difference-classification.md)。零矩节点 w 的邻点为 A,B,C，唯一非邻活动点为 D。在同一已付单位图内，
$$
(a_A,a_B,a_C,a_D)=(a,b,c,1),\qquad a+b+c=0,\qquad abcg\ne0,
$$
$$
U=(g+x,\ g-\tfrac abx,\ g,\ 0),\qquad x^2=0.
\tag{1}
$$
这些不是先取约化点后的替代关系：已刊原理想等式
(m,E_w,\mathcal C_w)=(S,L,x^2) 给出了它们的完整双向普通来源。

令
$$
q_i(s)=K(u_i,v(s)),\qquad R(s)=K(w,v(s))
$$
为同一原四个活动极线和第五极线。它们是二元五次式；实际物理列、原 K 和原梯度均不变。定义三个实际线性组合
$$
\mathcal D=q_A-q_B,\qquad
\mathcal Z=a(q_A-q_C)+b(q_B-q_C)
=aq_A+bq_B+cq_C,
$$
$$
\mathcal Y=q_C-q_D.
\tag{2}
$$
这里 \mathcal Z 是一个极线，不是另加入的物理支撑点。

在 w 的局部参数中，可将真曲线列乘以已有支撑尺度，使其在 w 处等于实际向量 w。这只乘已有单位，不取尺度的任何根。于是由 (1)，
$$
\mathcal D(w)=-\frac cbx,\qquad
\mathcal Z(w)=0,\qquad
\mathcal Y(w)=g.
\tag{3}
$$
特别，\mathcal D(w) 可以为非零平方零元；不能预先令它为零。

## 2. 完整中心三次式的普通二次差形式

原中心三次式仍是
$$
P(X)=\frac12\tau((X-\tau X)^3),\qquad
\tau X=aX_A+bX_B+cX_C+X_D.
\tag{4}
$$
它对四个 X_i 同时平移不变。先减 X_D，再置
$$
Y=X_C-X_D,\quad D=X_A-X_B,\quad
Z=a(X_A-X_C)+b(X_B-X_C).
$$
若 V_A=X_A-X_C、V_B=X_B-X_C，则
$$
Z=aV_A+bV_B,\qquad D=V_A-V_B.
$$
由于 a+b=-c 是旧单位，完整二阶、三阶邻点和为
$$
s_2=aV_A^2+bV_B^2=-\frac{Z^2+abD^2}{c},
$$
$$
s_3=aV_A^3+bV_B^3
=\frac{Z^3+3abZD^2+ab(b-a)D^3}{c^2}.
\tag{5}
$$
这些只是两个变量的普通展开，没有新的未知分母。

原邻点权和为零、D 点权为一，因此
$$
P=\frac12[3Y^2Z+3Ys_2+s_3-3Z(2YZ+s_2)+2Z^3].
\tag{6}
$$
代入 (5) 并收集，得到全部三次项的精确身份
$$
\boxed{P=ZH+D^2B,}
\tag{7}
$$
其中
$$
\begin{aligned}
H={}&\frac32Y^2-\frac{3(2c+1)}{2c}YZ
+\frac{(2c+1)(c+1)}{2c^2}Z^2
+\frac{3ab(c+1)}{2c^2}D^2,\\
B={}&\frac{ab}{2c^2}[(b-a)D-3cY].
\end{aligned}
\tag{8}
$$
所有系数仅除旧 c 和非零有理常数。c+1、2c+1、b-a 均可为零，没有删除这些面。

把实际 q(s) 代入，记所得二次式和一次式为 \mathcal H(s)、\mathcal B(s)。原完整最高条件精确成为
$$
\boxed{
\mathcal Z(s)\mathcal H(s)+\mathcal D(s)^2\mathcal B(s)+R(s)^3=0.
}
\tag{9}
$$
三项都是二元十五次式。式 (9) 保留原全部十六个最高系数，且 (7)–(8) 给出其普通运输，不是只检查 w 点。

## 3. 两个局部常数项都从原矩商支付

利用 (1)、(3)，直接得到
$$
\boxed{\mathcal H(w)=\frac32g^2}
\tag{10}
$$
以及
$$
\boxed{
\mathcal B(w)=
-\frac{3abg}{2c}
\left[1+\frac{b-a}{3bg}x\right].
}
\tag{11}
$$
因此它们都在完整原矩商内为单位，包括平方零厚度。式 (11) 的逆明确为
$$
\mathcal B(w)^{-1}
=-\frac{2c}{3abg}
\left[1-\frac{b-a}{3bg}x\right].
\tag{12}
$$
这里用的仅是 x^2=0 与旧 abcg 单位，不对 b-a 求逆。

这两个常数项的付款是后面有限 jet 运算的来源。没有把一个非零多项式整体当作全局单位。

## 4. 保留厚度的六阶有限 jet 身份

取 w 的一个真局部参数 t，令 t(w)=0。原 K 的曲线自配对及一次自配对普遍为零，所以
$$
R(t)=t^2R_3(t).
\tag{13}
$$
这保留完整 R_3；不反演其任何系数或在 w 的值，因而特殊的更高自接触仍包括在内。

在有限环 \mathcal R[t]/(t^6) 中，写 H_0=\mathcal H(0)，并定义明确有限逆
$$
S_5(t)=H_0^{-1}
\sum_{j=0}^5
\left[-H_0^{-1}\bigl(\mathcal H(t)-H_0\bigr)\right]^j.
$$
因为 \mathcal H(t)-H_0 属于 (t)，
$$
\mathcal H(t)S_5(t)\equiv1\pmod{t^6}.
$$
由完整 (9) 和 (13)，得到
$$
\boxed{
\mathcal Z(t)\equiv
-\mathcal D(t)^2\mathcal B(t)S_5(t)
\pmod{t^6}.
}
\tag{14}
$$
其每个系数都是原最高系数和已刊原矩理想的有限普通组合，分母仅含 (10) 的旧单位。这里没有执行幂级数、gcd 或截断试算；(14) 是显示的有限几何级数身份。它也没有把原全部 (9) 替换为六个 jet。

特别，记 \mathcal D_1、\mathcal Z_1 为局部 t 的一次系数。由 (9) 的一次项，
$$
H_0\mathcal Z_1
+2\mathcal D(0)\mathcal D_1\mathcal B(0)=0.
$$
而 (3)、(11) 给
\mathcal D(0)\mathcal B(0)=3agx/2。故
$$
\boxed{
\mathcal Z_1=-\frac{2a}{g}x\mathcal D_1,\qquad
\mathcal Z_1^2=0.
}
\tag{15}
$$
(15) 是完整原商的准确修正。它不允许直接写 \mathcal Z_1=0，也不允许先把 \mathcal Z 作为 t^2 的倍数约去；只有在取几何剩余域、x=0 后，二阶接触才直接成立。

## 5. 几何剩余域上只有两种接触阶

现在明确转到一个特征零几何点；此处 x=0。由 (3)，\mathcal D、\mathcal Z 都在 w 为零，且
$$
\mathcal H(w)=3g^2/2\ne0,\qquad
\mathcal B(w)=-3abg/(2c)\ne0.
\tag{16}
$$

两条极线都不是零五次式。确实：
\mathcal D 的实际系数向量是 K(u_A-u_B)，不同原曲线列的独立性使 u_A-u_B\ne0；
\mathcal Z 的实际系数向量是 K(au_A+bu_B+cu_C)，三个原曲线列独立且 abc 为单位，故该向量也非零。原 K 可逆，所以两条二元五次式均非零。

令
$$
e=\operatorname{ord}_w\mathcal D,\qquad
f=\operatorname{ord}_w\mathcal Z.
$$
于是 1\le e,f\le5，包括 w=\infty 的齐次读法。式 (9) 中前两项的阶分别为 f、2e，第三项由 (13) 至少为六。若 f\ne2e 且较小者小于六，该项具有非零首系数而无另一同阶项可抵消，矛盾。又 f\le5，不能三项都至少六。因此
$$
f=2e<6.
$$
得到完整必要分类
$$
\boxed{
(e,f)=(1,2)\quad\text{或}\quad(2,4).
}
\tag{17}
$$
尤其没有第三种更高接触型，也没有仅因 R_3(w)=0 而漏掉一个特殊位置。

若 \mathcal D_e、\mathcal Z_{2e} 表示这些最低非零局部系数，同一原最高式还给
$$
\boxed{
\mathcal Z_{2e}=\frac{ab}{cg}\,\mathcal D_e^2
\qquad(e=1\ \text{或}\ 2).
}
\tag{18}
$$
这是在对应几何接触型上的首系数身份；未把它虚构为整个非约化原商中已选出的一个可逆 jet 头。

## 6. 当前继续保留的原输入

原三邻、m=0 图的完整内容现在包括：已刊的 x^2 差厚度、原 N(w) 的 gx 一次修正、本文全十五次身份 (9)、有限 jet 关系 (14)–(15)，以及几何点的两种接触阶 (17)。

其它四活动节点的十二个普通偏导、全部六 mean、十一 H 系数、原物理位置与秩条件继续同时施加。没有证明任一接触型实际存在，也没有把两个接触型当作两个有限原临界点或长度界。三邻的 m≠0 图和其它度数的剩余图仍开放。

本篇仅为纯普通代数及真实极线阶数的证明；没有运行或续算任何数学源，亦没有重做已登记的原矩分类。
