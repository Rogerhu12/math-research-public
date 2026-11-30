# R150：u=0 的共同二次头零图上第一原 mean 一次头为单位

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**范围。** 在一般三邻、原 m 非零、完整活动 K4 的原图上只加 u=0。记原三条 mean 为
$\mathcal M_i=A_i b^2+B_i b+C_i$，并令
$$
\mathfrak h=4n\beta-c,\qquad n=1-d,\ R=2n-1,\ c=3-2n.
$$
本篇证明
$$
\boxed{1\in(I_{\rm original},u,\mathfrak h,B_0).}
\tag{0}
$$
因此在整个 $\mathfrak h=0$ 图上，第一条原 mean 的一次头 $B_0$ 为真单位，且完整原式线性恢复 $b=-C_0/B_0$。没有把这个结论扩大为一般 u=0 的 B0 单位，也没有排空整个 h0 或整个 u0。证明保全部普通理想误差和厚度，不选代数根，不执行数学程序。

## 1. 已刊原来源与两项先付单位

直接来源：

1. [u0 的完整三条原 mean、保头线性式及真实 D 节点](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-three-original-quadratics-and-head-preserving-linear-source.md)，第2–6节；
2. [u=beta=0 的 c=0 整头面 ordinary1](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-beta-zero-c-leading-face-exclusion.md)，原稿 4dff0f14853c835ef8f619bde219f89f18aab830，实际提交 f01dab825fa66d2e5e51a6592ac0f9b81af5f554；
3. [u0 的三个共同二次头整零面与两张首一图](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-common-mean-quadratic-head-exclusion-and-two-chart-cover.md)，原稿 ed390bc260e68a8c78d6bc96b716d07bf8306637；
4. [一般 n 非零的完整原矩阵与 D 首一二次源](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)。

I 原样包含全部同点原 mean、原节点及原物理限制；以下只使用其中明确列出的组合。n,d,R,z、原权和原边等已付款。全 u0 原来源还给 Q、kappa 单位，但本篇的末消元不需除它们。此前的 Nw 和 ED 恢复误差始终按来源1的式(4)、(10)保留。

在本篇 h0 图中，先独立付款 c。来源2有完整 ordinary
$$
1=I_0+\beta U+cV,\qquad I_0\in I_{\rm original}+(u).
$$
使用 $\beta=(\mathfrak h+c)/(4n)$，得到
$$
1=I_0+\frac{\mathfrak h}{4n}U+
 c\left(V+\frac{U}{4n}\right).
\tag{1}
$$
故 c 在 h0 上是单位；不需整个 beta0 的后继 C27 结果。

来源3已经给 $(\mathfrak h,A_2)=(1)$，所以 A2 在 h0 上也是单位。本篇没有重新证明该已成结论，也不把 A2 付到一般 u0。

所有后继等式先在 h0 的这个已付原环中写出。回到未取 h0 的原环时，
$$
\beta-\beta_*=\mathfrak h/(4n),\qquad \beta_*=\frac{c}{4n},
\tag{2}
$$
对每个多项式给有限差商；有理式先清实际已付分母。因此下文没有默默删除 h 的厚度。

## 2. 两个规范坐标与原 mean 一次头

在 h0 中定义
$$
x=\frac{8n^2\alpha}{3c},\qquad
y=-\frac{32n^3z}{3c^2},\qquad
q=x(3x+2)-y.
\tag{3}
$$
没有除 alpha 或 x。原量精确为
$$
\alpha=\frac{3cx}{8n^2},\qquad
z=-\frac{3c^2y}{32n^3},\qquad
Q=\frac{3Rc^2q}{128n^3},\qquad
\kappa=\frac{3c^2(x+y)}{8n^2}.
$$
特别
$$
\boxed{A_2=\frac{3c^2R}{16n^2}(y-1),}
\tag{4}
$$
所以 y−1 真为单位。由 z 可知 y 也是单位，不过不需要把它单独用于下文除法。

原恢复仍是 $J=\beta b+\omega$，其中
$$
\omega=\frac z2+
\alpha\left(Rn\alpha+R\beta-\frac{d^2}{n}\right).
$$
记
$$
w=Rcq-2dcy-8d^2x,\qquad
U=w+2Rd.
$$
直接代(3)给
$$
\omega=\frac{3c}{64n^3}w.
\tag{5}
$$
来源1的第一条一次头是
$$
B_0=32n(2n\beta-1)\omega+\frac{2Rdc}{n}(\beta-1).
$$
由于 $2n\beta_*-1=-R/2$、$\beta_*-1=-3R/(4n)$，有准确原恒等式
$$
\boxed{B_0=-\frac{3Rc}{4n^2}U.}
\tag{6}
$$
另记
$$
\omega_*=-\frac{3Rdc}{32n^3}.
$$
于是
$$
\boxed{\omega-\omega_*=-\frac{B_0}{16nR}.}
\tag{7}
$$
这里 $\omega_*$ 只用于给 B0 零面的明确误差，并没有先声称该面为空。

## 3. M0 与 B0 的完整一次恢复

在 h0 中两个头 A0、A1 都为零，第一条完整原 mean 是
$$
\mathcal M_0=B_0b+C_0,
$$
$$
C_0=32n^2\omega^2+\frac{2Rdc}{n}\omega+
\frac{R^2dz}{n}+2dR^2\alpha(n\alpha+\beta_*).
$$
定义
$$
T_0=nq+d(1-y)=n(3x^2+2x)+d-y,
\qquad K_0=\frac{3R^2dc^2}{32n^4},
$$
$$
L_0=b-\frac{32n^2(\omega+\omega_*)+2Rdc/n}{16nR}.
\tag{8}
$$
完整普通恒等式为
$$
\boxed{\mathcal M_0=K_0T_0+B_0L_0.}
\tag{9}
$$
为逐项核对，C0 在 $\omega=\omega_*$ 时的前三个贡献为
$$
32n^2\omega_*^2+(2Rdc/n)\omega_*
 =\frac{3R^2d^2c^2}{32n^4},
$$
$$
R^2dz/n=-\frac{3R^2dc^2y}{32n^4},\qquad
2dR^2\alpha(n\alpha+\beta_*)
 =\frac{3dR^2c^2x(3x+2)}{32n^3}.
$$
三者之和恰 K0 T0；从 $\omega_*$ 返回 $\omega$ 的差，由(7)准确产生 B0 L0 的修正。

因此在原 ideal 再加 B0 时，T0 由(9)普通返回，U由(6)普通返回。下一式只是这些同一原坐标的恒等式：
$$
\boxed{
d(x+1)(3cx+6d-1)=cT_0-U.}
\tag{10}
$$
其验证可用 $n-R=d$：
$$
cT_0-U=d[c(3x^2+2x+1)+8dx-2R]
=d(x+1)(3cx+6d-1).
$$
另外
$$
\boxed{n(3x-1)(x+1)=y-1+T_0.}
\tag{11}
$$
由于 y−1 已由(4)付款，(11)在 $I+(u,\mathfrak h,B_0)$ 商中付 x+1 和3x−1。付款不是几何非零猜测：例如
$$
1=(x+1)\frac{n(3x-1)}{y-1}-\frac{T_0}{y-1}
$$
直接给 x+1 的普通逆来源。

## 4. 唯一有理恢复及全厚度误差

现在才使用条件图中已付的 x+1。定义
$$
d_*=\frac{1-3x}{6(x+1)},\qquad
n_*=\frac{9x+5}{6(x+1)},\qquad
R_*=\frac{2(3x+1)}{3(x+1)},\qquad
c_*=\frac4{3(x+1)},
$$
$$
y_*=\frac{27x^2+6x+1}{6}.
\tag{12}
$$
这不是从某个方程取根，而是(10)唯一有理恢复。完整误差是
$$
\boxed{\delta_d:=d-d_*=
\frac{cT_0-U}{6d(x+1)^2},}
\tag{13}
$$
$$
n-n_*=-\delta_d,\qquad
R-R_*=-2\delta_d,\qquad
c-c_*=2\delta_d,
$$
$$
\boxed{\delta_y:=y-y_*=
-(3x-1)(x+1)\delta_d-T_0.}
\tag{14}
$$
式(14)直接来自 T0 的定义。因而所有星号替换误差都属于同一个原 $I+(u,\mathfrak h,B_0)$，由(6)、(9)–(14)给出实际有限普通乘子。

同时 R 是旧原单位，故 R* 及3x+1在这个条件商中有普通单位来源。3x−1也可以由 d* 与旧 d 的同一误差再付；未把3x+1或x+1迁移成一般 u0 的单位。

此处使用“在条件商中为单位”不丢厚度：若 aq−1∈J，后继表达式中出现的 a 逆可直接在商中以 q 代替；任何清分母的差仍在 J。上述每个条件逆都有显示 ordinary 1，因此最终证书可全部降回原已付环。

## 5. 两个真 D 节点的准确缩放

仍保持原节点 $P_D,N_D$，不能把它们换成只具有相同零点的多项式。来源1给
$$
-4P_D/R=-2nz^2+
z(3d\alpha+3\beta^2-\tfrac32\beta)
+d\alpha^2(2n\alpha+3\beta),
$$
$$
\nu=d\Delta-4nQ\kappa=\frac{8n}{R}(N_D-dP_D),
$$
$$
\Delta=dc\alpha^2-8dnz\alpha+
z(2n\beta^2-c\beta+c/2)+4n^2z^2.
$$
代入 h0 的(3)，定义
$$
\mathcal F=
6d[x^2(x+1)-xy]-(4d-1)y-cy^2.
$$
则有真原比例
$$
\boxed{\mathcal F=-\frac{2048n^5}{9Rc^3}P_D.}
\tag{15}
$$
同时
$$
\mathcal G=
d(4dx^2+8dxy-Ry+cy^2)-Rcq(x+y)
=\frac{2048n^5}{9Rc^3}(N_D-dP_D).
\tag{16}
$$
特别不要把(16)的原 $dP_D$ 改成其他节点倍数。下一步明确再加一次 d(15)：
$$
W=9x^3+9x^2+6x^2y+3xy-y-2y^2,
$$
$$
\boxed{
\mathcal H:=\mathcal G+d\mathcal F
=2d^2W-q(x+y)
=\frac{2048n^5}{9Rc^3}(N_D-2dP_D).}
\tag{17}
$$
验证(17)时只用 $R=1-2d,c=1+2d$ 和
$$
\mathcal F=
2d(3x^3+3x^2-3xy-2y-y^2)-y(y-1).
$$
故(15)、(17)是两个真实原 D 来源，不需要重新执行任何旧目标。

## 6. 两个二次多项式的 ordinary 常数返回

对(15)、(17)作(12)恢复，得到
$$
\boxed{
\mathcal F_*=
-\frac{(3x-1)(3x+1)}{54(x+1)}
(99x^2+12x+1),}
\tag{18}
$$
$$
\boxed{
\mathcal H_*=
\frac{(3x-1)^2(3x+1)}{324(x+1)^2}
(261x^2+90x+5).}
\tag{19}
$$
这些系数可直接逐项核：在(12)中
$$
q_*=-\frac{(3x-1)^2}{6},\qquad
x+y_*=\frac{27x^2+12x+1}{6}.
$$
将 $6d_*=(1-3x)/(x+1)$ 和 $y_*$ 代入(15)，乘 $54(x+1)$ 得
$$
-(9x^2-1)(99x^2+12x+1).
$$
将它们代入(17)，乘 $324(x+1)^2$ 得
$$
(3x-1)^2(3x+1)(261x^2+90x+5).
$$
没有求平方根或选字段。

所有从 $\mathcal F,\mathcal H$ 到星号式的误差都准确保留。例如对任一多项式 p(d,y)，写
$$
p(d,y)-p(d_*,y_*)=
\delta_d\frac{p(d,y)-p(d_*,y)}{d-d_*}
+\delta_y\frac{p(d_*,y)-p(d_*,y_*)}{y-y_*}.
\tag{20}
$$
两个商是有限多项式差商；若采用已经代入(12)的表达式，分母只含已付 x+1、原 n,d,R,c 和数值常数。代(13)–(14)把(20)逐项回填原 M0、B0。初始 h、Nw、ED 的差则按(2)及来源1处理。这保整个原厚度。

令
$$
Q_1=99x^2+12x+1,\qquad
Q_2=261x^2+90x+5,\qquad L=321x+13.
$$
(18)–(20)以及已付的所有显示线性因子给 Q1、Q2 的实际原 ideal 标签。最后的两个纯整数身份是
$$
\boxed{11Q_2-29Q_1=2L,}
$$
$$
\boxed{321^2Q_1-(31779x+2565)L=69696.}
\tag{21}
$$
第二式的二次、一次系数分别消去，常数是
$103041-2565\cdot13=69696\ne0$。
把第一式代入第二式，再用(15)、(17)–(20)及(6)、(9)、(13)–(14)，便得到(0)的完整 ordinary1。每个条件单位在第1、3、4节已有明确原付款；无 radical 化、点集删除或未付首项逆。

## 7. 整 h0 的线性模型与准确边界

结论(0)支付的是 **h0 图中的 B0**。因此整个该图使用同一个原 mean：
$$
\boxed{b+\frac{C_0}{B_0}=\frac{\mathcal M_0}{B_0}.}
\tag{22}
$$
(22)就是完整原误差，而不是仅保某个必要多项式。替换进其余两个原 mean、真实 D 节点与同 m 的五节点时，均以有限 b 差商保原来源。这里 B0 可以含 x,y,n 的完整多项式，不能将其某个因子单独付款到其他图。

全 u0 因而有真理想开覆盖 $(\mathfrak h,B_0)=(1)$。h 非零图仍可使用既刊 $(\mathcal M_0-4n\mathcal M_1)/(-2\mathfrak h)$ 的首一 b 二次；h0 的闭子图则由(22)线性恢复。本篇没有声称 h0 余式已经相容或为空，也没有代替所有原物理11H、16highest及同一 m 条件。

本证明没有使用 C27 字段的未返回结果，没有执行数学程序，也未重放已成 beta0/c0 或共同二次头结论。
