# 实际有限步的球心二次余量、整条缩步和双侧法球八次多项式

**已证明。** 本文约束同一实际空间场的有限变化。有限材料工作集仍然只是有限工作集；非线性硬算子的一阶导数也不能冒充实际变化。没有共同度量或现有父场全局reach已完成的结论。

## 1. 真实法向的二阶余量

取当前曲面的一个真实正交切架 $E=(e_1,e_2)$ 与法向 $n$。在此材料正交标架，实际位移场 $V$ 的一阶导数分解为
$$
d(F+V)=E(I+A)+n b^T.
$$
沿用[实际焦点余量](R940-a-convex-quadratic-remainder-enforces-both-finite-step-focal-inequalities-for-an-actual-surface-displacement.md)的坐标约定；$A,b$ 对真实 $V$ 线性。假设
$$
\|A\|_{\rm op}\le\|A\|_F\le a_0<1,\qquad c=1-a_0.
$$
置 $v=(I+A)^{-T}b$、$\ell=\sqrt{1+|v|^2}$、$\phi=1-\ell^{-1}$。真实新法向和其线性变化分别为
$$
n'=(n-Ev)/\ell,\qquad \dot n=-Eb.
$$
由 $b-v=A^Tv$，
$$
n'-n-\dot n=EA^Tv+\phi(Ev-n).
$$
所以
$$
|n'-n-\dot n|
\le\|A\|_F|v|+\ell-1
\le \frac{\|A\|_F|b|}{c}+\frac{|b|^2}{2c^2},\qquad
|n'-n|\le |v|\le |b|/c. \tag{1}
$$
最后一个不等式来自 $|n'-n|^2=2(1-\ell^{-1})\le |v|^2$。所有式子只用真实一阶空间喷流，不用未实现的内禀张量。

## 2. 两号球心共用一个凸二次余量

旧半径为 $r>0$，新半径 $r'=r+\delta r>0$。记
$$
C^\sigma=F+\sigma rn,\quad
L^\sigma=V+\sigma(r\dot n+\delta r\,n),\qquad \sigma\in\{-1,1\}.
$$
精确恒等式为
$$
C'^\sigma-C^\sigma-L^\sigma
=\sigma\{r(n'-n-\dot n)+\delta r(n'-n)\}.
$$
对任意固定 $\gamma,\nu>0$，Young不等式与(1)给出
$$
|C'^\sigma-C^\sigma-L^\sigma|\le\eta_c,
$$
$$
\eta_c=
\frac{r\gamma}{2c}\|A\|_F^2+
\left(\frac r{2c\gamma}+\frac r{2c^2}+\frac1{2c\nu}\right)|b|^2+
\frac{\nu}{2c}(\delta r)^2. \tag{2}
$$
这个余量是对 $A,b,\delta r$ 的齐次凸二次型，可以用一个七维线性坐标向量的平方范数表示，因而 $\eta\ge\eta_c$ 是旋转二阶锥。两号用相同余量。

在一个固定方向上，未截断最优权重分别为 $\gamma=|b|/\|A\|_F$ 与 $\nu=|b|/|\delta r|$；对固定正盒作截断即可。零分母而分子正取上端，分子零而分母正取下端，两者都零任取。这只收紧该方向的余量，不宣称重选权重后的整个可行锥包含旧锥。

## 3. 可直接使用的有限端点约束

若目标是让整个半径 $r'$ 的内切球位于以 $o$ 为心、半径 $D'/2$ 的球内，则充分条件是
$$
\big|C^-+L^- -o\big|+\eta_c+r'\le D'/2. \tag{3}
$$
这是二阶锥与凸二次epigraph的交。它比只线性化球心范数付了完整真实法向变化的二阶量。当前程序另有支持、焦点、完整材料双足和网格门；(3)不取代这些门。

再取两个指定端量，每端可以是点 $F_i$（余量0）或一号球心 $C_i^\sigma$（余量 $\eta_i$）。其旧差是 $Z_0$，线性变化为 $L$。对一个事先固定的单位方向 $e$ 和正的仿射距离门槛 $\rho'$，
$$
e\cdot(Z_0+L)-\eta_i-\eta_j\ge\rho' \tag{4}
$$
蕴含真实两端距离至少 $\rho'$。普通法球取球心对点、$\rho'=r'$；异号球心取 $\rho'=2r'$。这是充分条件，不是距离条件的必要条件。

**不能无差别地把(4)施加到自足或近对角接触。** 例如同一材料点的真实球心与其本身距离恒为 $r'$；一阶固定分离平面却可能随法向转动失去余量。由此造成的锥停滞不说明物理不可行。可以仅把(4)用于已经选定且有余量的远双足，保留近足的原始真实检查，或者使用第5节的精确代数条件。

## 4. 同一真实仿射缩步的全区间性质

这里的路径必须确为 $F_\theta=F+\theta V$、$r_\theta=r+\theta\delta r$，$0\le\theta\le1$；一个非线性硬形 $H(k+\theta dk)$ 一般不是它。权重固定时，(2)对每个 $\theta$ 的余量是 $\theta^2\eta_c$。

若旧球心满足旧的包含门，且(3)在 $\theta=1$ 成立，范数凸性给
$$
|C^-+\theta L^- -o|+\theta^2\eta_c+r_\theta
\le (1-\theta)\frac D2+\theta\frac{D'}2
-\theta(1-\theta)\eta_c,
$$
所以整条缩步满足随 $\theta$ 仿射变化的直径门。类似地，(4)的左边减去仿射门槛是仿射函数减去非负的 $\theta^2(\eta_i+\eta_j)$，为凹函数；其两端非负即全区间非负。切向范数门和正半径门也在缩步下保持。

这是几何有限步的区间证，不能把路径的共同度量、硬算子方程或未检查材料对一并带入。

## 5. 真双侧普通法球是至多八次时间多项式

在同一仿射路径和一个固定材料对 $p,q$，置
$$
d_\theta=F_\theta(q)-F_\theta(p),\quad
N_\theta=\partial_1F_\theta(p)\times\partial_2F_\theta(p).
$$
$d_\theta$ 为一次多项式、$N_\theta$ 为二次多项式。假设该路径的真实微分不退化，且 $r_\theta>0$。两号普通法球条件恰为
$$
|d_\theta\pm r_\theta n_\theta|^2\ge r_\theta^2
\quad\Longleftrightarrow\quad
2r_\theta|d_\theta\cdot N_\theta|
\le |N_\theta|\,|d_\theta|^2.
$$
两侧均非负，因此再平方是等价变换：
$$
P_{p,q}(\theta)
= (N_\theta\cdot N_\theta)(d_\theta\cdot d_\theta)^2
-4r_\theta^2(d_\theta\cdot N_\theta)^2\ge0. \tag{5}
$$
$P$ 的次数至多8。自足 $p=q$ 时 $P\equiv0$，完全保留几何的精确抵消。这个式子没有归一法向的除法和根式，没有固定分离面的自足退化。

若用正确有向系数把 $P$ 转为某时间区间上的Bernstein形式，全部Bernstein系数非负便证明整个时间区间；不满足这个充分检验时可细分区间，不能直接称不等式失败。浮点采样喷流本身仍须有其误差包围，才可把系数判号用于原始连续场。

若(5)确实覆盖一个 $C^2$ 闭嵌入的**所有**材料对，则其reach至少 $r_\theta$。直接证明如下：对任意 $|s|<r_\theta$ 和 $q\ne p$，
$$
|F_\theta(q)-[F_\theta(p)+s n_\theta(p)]|^2
\ge s^2+(1-|s|/r_\theta)|F_\theta(q)-F_\theta(p)|^2>s^2.
$$
所以该法线段上的每点以 $p$ 为唯一最近点。任意距离曲面小于 $r_\theta$ 的点在闭曲面上取得最近点，并由一阶极值条件位于该点法线上，故最近点唯一。这正给reach下界。有限材料对只给相应有限条件，不能冒用这个全称结论。

## 6. 对当前工作的具体作用

第17母体005整步的焦点内界已通过，真实内球径仍超界约4.13e−4；它的首个新半步才被接受为第18场。另一真实C²双盘支路曾有焦点成功而普通/异号球微穿。本引理把这些尚未由一阶行支付的法向球心变化明确写出。

实现文件为 \`scripts/r940_bound_actual_normal_ball_centers_by_convex_quadratic_remainders.py\`。它在当前真实正交框架中组成七维二次坐标，并用独立实际叉积法向核对两号球心误差；不会重跑原127个焦点合成案例。后继实际双盘继续保全部原几何阈值和真实完整两足检查，再选择使用(3)及有余量的(4)。

