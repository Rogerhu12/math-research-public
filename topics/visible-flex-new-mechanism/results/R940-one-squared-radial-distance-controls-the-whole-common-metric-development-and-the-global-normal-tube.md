# R940：一个完整径向标量的 Darboux 方程、真实曲面开发与全局厚度判据

**类别：已证明的一般等价与后验定理；不是本课题所需标量族的存在性证明。2026-12-06。**

本结论把当前 strongcut 初闭面的整个共同度量延拓写成一个标量问题，并明确硬片二阶匹配、极点、空间旋架和实际曲率的全部义务。它适用于完整曲面，不把单个回接带或虚二次型的低残差当作闭面。

## 1. 约定及唯一未知标量

设 $X_0:M\to\mathbb R^3$ 是给定定向 $C^2$ 浸入，$g=X_0^*\langle\, ,\,\rangle$，$N_0$ 为连续单位法向，第二基本形式采用

$$
b^0_{ij}=N_0\cdot\partial_{ij}X_0,\qquad
\partial_iN_0=-dX_0((b^0_i)^\sharp).
$$

因此外法向球面半径 $a$ 的二次型为 $-g/a$。先在光滑坐标片证明；第6节处理有限个匹配到二阶的接缝。记 $K=K_g$。

给定实标量 $f$，定义

$$
r=\sqrt{2f},\qquad
w=\sqrt{2f-|df|_g^2}>0,\qquad
A=\operatorname{Hess}_g f-g,\qquad b=A/w.
\tag{1}
$$

唯一二阶标量方程为

$$
\mathcal D(f):=\det_g A-K(2f-|df|_g^2)=0.
\tag{2}
$$

这里 $\det_g A=\det(g^{-1}A)$，不是坐标矩阵的裸行列式。

**定理1。** 在单连通 $M$ 上，满足(1)、(2)的光滑 $f$ 确定一个诱导度量恰为 $g$ 的浸入 $F$，满足

$$
|F|^2=2f,\qquad F\cdot N=w,\qquad \operatorname{II}_F=b.
\tag{3}
$$

选择一点的定向空间姿态后该 $F$ 唯一。反之，任一具有正径向法向支撑 $F\cdot N>0$ 的同度量浸入，取 $f=|F|^2/2$ 就满足(1)、(2)。这里径向原点固定；没有未记录的平移常数。

### 1.1 由实际曲面得到方程

若 $f=F\cdot F/2$，则 $df(v)=F\cdot dF(v)$，故 $F$ 的切向分量为 $dF(\nabla f)$，其法向分量为 $wN$。两次微分并减去内蕴联络给

$$
\operatorname{Hess}_g f=g+(F\cdot N)\operatorname{II}_F.
$$

这证明(1)、(3)的必要性，Gauss 方程再给(2)。

### 1.2 同一个标量自动控制全部 Codazzi 缺陷

对任意满足(1)的 $f$，即使尚不满足(2)，直接微分 $w^2=2f-|df|^2$ 得

$$
dw=-b(\nabla f,\,\cdot\,).
\tag{4}
$$

在正向正交标架 $e_1,e_2$ 中令
$C_k=(\nabla_1b)_{2k}-(\nabla_2b)_{1k}$。Hessian 的曲率交换式和(4)给

$$
(C_1,C_2)=\frac{K-\det_g b}{w}(f_2,-f_1).
\tag{5}
$$

具体地，Hessian 交换贡献 $K(f_2,-f_1)$；分母微分中的
$b_{2k}w_1-b_{1k}w_2$ 恰为
$\det_g b\,(f_2,-f_1)_k$，二者都再除以 $w$。**式(5)中的 $1/w$ 不可省略。**

在任意坐标 $(s,y)$ 中，同一式写为

$$
C_k=\frac{K-\det_g b}{w}
       (g_{sk}f_y-g_{yk}f_s).
\tag{6}
$$

因此(2)同时令 Gauss 与全部 Codazzi 缺陷消失；不需要另外拟合两个彼此不一致的虚 Codazzi 方程。

## 2. 真实 SO(3) 旋架与无需位移积分的空间位置

所有下列向量都在原参考面所在的固定 $\mathbb R^3$ 中。设

$$
V=dX_0(\nabla f)+wN_0,\qquad
t_i=dX_0((b_i-b^0_i)^\sharp),\qquad
\omega_i=t_i\times N_0,\qquad
\Omega_i z=\omega_i\times z.
\tag{7}
$$

由(4)和 Gauss–Weingarten 式逐项算得

$$
\boxed{\quad \partial_iV+\Omega_iV=\partial_iX_0.\quad}
\tag{8}
$$

证明如下：$\partial_iV$ 的切向部分为
$\partial_iX_0+w t_i$，法向部分为
$-(b_i-b^0_i)(\nabla f)N_0$；
$\Omega_iV$ 的这两个部分正好为
$-w t_i$ 和 $(b_i-b^0_i)(\nabla f)N_0$。

记 $J=\sqrt{\det g}$，$e=\det_g b-K$。旋架曲率

$$
\Xi=\partial_s\Omega_y-\partial_y\Omega_s+
                 [\Omega_s,\Omega_y]=[\xi]_\times
$$

满足一个**恒等式**：

$$
\boxed{\quad
|\xi|^2=J^2e^2+|C|_{g^{-1}}^2
       =J^2 e^2\frac{2f}{w^2},\qquad
|\xi|=J\frac r w\,|e|
     =J\frac r{w^3}|\mathcal D(f)|.
\quad}
\tag{9}
$$

第一等号可在一点的正交测地标架展开：法向分量是 Gauss 缺陷，两个切向分量是 Codazzi 缺陷的九十度旋转；参考 $b^0$ 的 Gauss–Codazzi 项抵消。第二等号是(5)。这是对同一个连续 $f,g$ 及其真实导数的恒等式；不同离散算子的三个小数组不自动满足它。

若(2)成立，则 $\Xi=0$。从固定点沿路径解

$$
\partial_iR=R\Omega_i,\qquad R\in SO(3)
\tag{10}
$$

得到的 $R$ 与路径无关：小坐标矩形的两种输运由零曲率相合，再用单连通性把任意两条路径通过矩形变形相连。令

$$
\boxed{\quad F=RV.\quad}
\tag{11}
$$

由(8)得 $\partial_iF=R\partial_iX_0$，从而 $F^*\langle,\rangle=g$；
$N=RN_0$，再微分一次即得 $\operatorname{II}_F=b$。
此外 $|V|^2=2f$、$V\cdot N_0=w$，所以(3)成立。
这也证明定理1及所述唯一性，不需要额外的空间位移积分常数。

### 2.1 球面度量的等价写法

令 $\lambda=1-|dr|_g^2=w^2/r^2>0$，$h=g-dr^2$，
$\gamma=h/r^2$。则

$$
K_\gamma-1
=\frac{K w^2-\det_g(\operatorname{Hess}f-g)}{\lambda^2}
=-\frac{\mathcal D(f)}{\lambda^2}.
\tag{12}
$$

可直接验证：$h$ 的联络差给
$\operatorname{Hess}_h r=\operatorname{Hess}_g r/\lambda$，
其曲率为
$K_h=(K-\det_g\operatorname{Hess}_g r/\lambda)/\lambda$；
再用 $K_\gamma=r^2(K_h+\Delta_h\log r)$ 展开即为(12)。
因此精确时 $\gamma$ 是单位球面的内蕴度量；
(11)也可看作 $F=r\omega$ 的球面开发。实际求解使用哪个表述，都不能省掉完整极点和重叠图。

## 3. 硬片完整二阶匹配、姿态和拓扑

设保留硬片 $H$ 已知为同一 $g$ 的真实浸入，且 $H\cdot N_H>0$。

**定理2。** 若 $f$ 在硬开片上等于 $|H|^2/2$，并在其中一点取
$R\,dX_0=dH,\ RN_0=N_H$，则(11)在整个相连硬开片上逐点等于 $H$。若只在接合边界施加条件，$f$ 的完整二阶 jet 与 $|H|^2/2$ 的二阶 jet 相同，也足以保证该边界上 $F$ 与 $H$ 的位置、两个一阶及三个二阶导数全相同。

证明：硬片上由(1)得 $b=b_H$；$H$ 的真实相对旋架也解(10)，故沿边界或开片由常微分方程唯一性相同。式(7)给 $RV=H$，而
$\partial_iF=R\partial_iX_0$ 给两个一阶导数。最后
$\partial_{ij}F=\Gamma_{ij}^k\partial_kF+b_{ij}N$ 给所有二阶导数。这里用的是同一个完整 $g$ 的 $\Gamma$，不是只匹配边长。

边界写为 $y=W$ 时，独立的标量迹为 $f,f_y,f_{yy}$；其余切向和混合导数由前两者沿 $s$ 求导得到。若 $b_{ss}\ne0$，(2)对 $f_{yy}$ 的系数非零，故真实硬片的第三迹已由前两迹与方程兼容决定；它不是任意再加的一条独立 Cauchy 数据。数值上仍应检查完整第三迹以落实 $C^2$ 拼接。

在完整 $S^2$ 上，平坦连接的全局 holonomy 自动平凡。在仅有环带时，平坦还需检查绕圈 monodromy；不能把局部存在提升成整个闭面。对于非零数值残差，沿每条经线开发虽然会保持角周期，却不自动令所有经线在极点得到同一点和同一旋架。真实 Cartesian 极图及与环图的空间二阶重叠是独立且必须实现的条件。

## 4. 一个完整正支撑标量给出嵌入与 reach 的充分判据

**定理3。** 设 $Y:M\to\mathbb R^3$ 是紧致、连通、无边界的定向 $C^2$ 浸入，实际连续单位法向为 $\nu$。若存在 $\rho>0$ 使

$$
Y\cdot\nu\ge\rho,\qquad
\max(|\kappa_1|,|\kappa_2|)\le1/\rho
\quad\hbox{在全部 }M\hbox{ 上成立},
\tag{13}
$$

则 $M$ 为球面，$Y$ 是嵌入，且 $\operatorname{reach}(Y(M))\ge\rho$。

证明分三步。

1. 径向投影 $Y/|Y|:M\to S^2$ 的微分可逆，因为
$Y\cdot\nu>0$。其像既开又闭，紧致性使之为覆盖；$S^2$ 单连通而 $M$ 连通，故此覆盖为一张。于是 $Y$ 是整个径向图，已经嵌入。

2. 对每个 $|t|<\rho$，平行曲面 $Y_t=Y+t\nu$ 满足
$dY_t=dY(I-tS)$，其中 $S$ 采用 $d\nu=-dY S$。
由(13)，$I-tS$ 正定，$Y_t$ 仍是浸入，其同向法向仍为 $\nu$，并且
$Y_t\cdot\nu=Y\cdot\nu+t>0$。第一步再次说明每个 $Y_t$ 是完整径向图。

3. 固定球方向 $u$，写 $Y_t=R_t(u)u$。求导并与 $\nu$ 点乘，消去切向重参数速度，得
$\partial_tR_t(u)=1/(u\cdot\nu)>0$。
所以不同 $t$ 的平行曲面严格按径向嵌套，整个法映射
$(p,t)\mapsto Y(p)+t\nu(p)$ 在 $|t|<\rho$ 上单射。
任一距曲面小于 $\rho$ 的点都有最近点，最近连线垂直于切面，因而唯一；这正是 reach 下界。

特别地，对于定理1得到的**完整精确** $F$，只需

$$
w\ge\rho,\qquad
\left\|(\operatorname{Hess}_g f-g)/w\right\|_{\operatorname{op},g}
\le1/\rho
\tag{14}
$$

即可同时获得整个嵌入性和全部双侧法管，不需将有限点对扫描提升为证明。本课题当前 strongcut 路线可取 $\rho=.955$；已证初径上界为9.4634604，所以这个值足以支付 $.1D$。**尚未找到满足(2)、完整硬迹及(14)的全参数标量族；(14)不是现成存在性结论。**

## 5. 非零标量残差怎样控制实际度量和实际厚度

本节不假定(2)。在一张 $(s,y)$ 图上使用同一个连续 $f,g$ 定义(1)、(7)，并从边界解真实径向 ODE

$$
R_y=R\Omega_y,\qquad
B=R_s-R\Omega_s,\qquad Y=RV.
$$

直接微分得

$$
B_y=B\Omega_y+R\Xi,\qquad
Y_y=R Q,\qquad Y_s=R P+E,\qquad E=BV,
\tag{15}
$$

其中 $P=(X_0)_s,\ Q=(X_0)_y$。因为 $\Omega_y$ 反对称，齐次右输运保持算子范数，故

$$
\|B(s,y)\|_{\rm op}\le \|B(s,W)\|_{\rm op}
+\int_W^y J\,\frac r{w^3}|\mathcal D(f)|\,dt.
\tag{16}
$$

真实硬二阶迹与真实边界旋架使 $B(s,W)=0$。定义

$$
\zeta=\sqrt{g^{ss}}\,|E|
\le \sqrt{g^{ss}}\,r(s,y)
\left(\|B(s,W)\|+\int_W^yJ\,\frac r{w^3}|\mathcal D(f)|\,dt\right).
\tag{17}
$$

对任意 $g$ 单位向量，实际切映射与 $R\,dX_0$ 的差不超过 $\zeta$，因此

$$
\boxed{\quad
\|g^{-1/2}(Y^*\langle,\rangle-g)g^{-1/2}\|_{\rm op}
\le2\zeta+\zeta^2.
\quad}
\tag{18}
$$

所以 $\zeta\le\sqrt{1+10^{-6}}-1$ 是真1ppm的充分条件。若数值 $R$ 另有
$\|R^TR-I\|\le\varepsilon_R$，相应右端应改为
$\varepsilon_R+2\sqrt{1+\varepsilon_R}\,\zeta+\zeta^2$，还须加入实际 ODE 和参考 jet 不一致带来的项；不能把浮点数组直接当作精确(15)。

### 5.1 真实法向支撑有同样直接的界

假设 $\zeta<1$，取与 $RN_0$ 同向的实际法向 $\widehat N$。在 $g$ 正交单位切标架中，
$D_Y=R D_{X_0}+E a^T$、$|a|=\sqrt{g^{ss}}$。
由 $D_Y^T\widehat N=0$，$R^T\widehat N$ 的切向分量范数不超过 $\zeta$，故

$$
\sin\angle(\widehat N,RN_0)\le\zeta,\qquad
Y\cdot\widehat N
\ge w\sqrt{1-\zeta^2}-|df|_g\zeta.
\tag{19}
$$

这是实际空间支撑，而非虚二次型的宣称。

### 5.2 小 Gauss 残差本身还不控制实际主曲率

令

$$
\begin{aligned}
T_{yy}&=-\Gamma_{yy}^sE,\\
T_{sy}&=BQ-\Gamma_{sy}^sE,\\
T_{ss}&=BP+\partial_sE-\Gamma_{ss}^sE.
\end{aligned}
\tag{20}
$$

由(15)逐项微分，

$$
\widehat{\operatorname{II}}_{ij}
=b_{ij}\langle\widehat N,RN_0\rangle
+\langle\widehat N,T_{ij}\rangle.
\tag{21}
$$

因此设 $T_*$ 是向量值二次型 $T$ 在两个 $g$ 单位向量上的最大范数，就有

$$
\max|\widehat\kappa|
\le\frac{\|b\|_{\operatorname{op},g}+T_*}{(1-\zeta)^2}.
\tag{22}
$$

式(20)含 $\partial_sE$，所以标量残差的小 $C^0$ 范数并不自动给实际厚度；可以控制其导数，也可以从同一个最终 $Y$ 的独立真实六个导数直接检查。若最终图已经构成完整 $C^2$ 闭面，(19)、(22)满足(13)，定理3即给这个**实际近似曲面**的全局 reach。无需它已经精确等距，但需要所有图真正闭合。

## 6. 参数连续性、接缝和实际求解的线性化

若 $f_\tau$ 在 $C^2$ 中连续，$w_\tau$ 有共同正下界，各光滑片上满足(2)，跨固定有限接缝完整二阶匹配，则 $b_\tau,\Omega_\tau$ 连续。片内零曲率且连接本身跨缝连续，分割小矩形的边输运相消，仍给全局平坦连接；没有藏在接缝上的跳跃曲率。于是连续选择锚定姿态使 $R_\tau$ 在 $C^1$ 中连续，(8)使 $F_\tau$ 在 $C^2$ 中连续。取
$f_0=|X_0|^2/2,R_0=I$ 即严格回到指定初面及其已证直径。

对实际优化，(2)的精确线性化为

$$
D\mathcal D(f)[h]
=\operatorname{cof}_g(A):\operatorname{Hess}_g h
-2K\bigl(h-\langle df,dh\rangle_g\bigr).
\tag{23}
$$

这里余子矩阵的收缩也必须用同一 $g$。正负 $K$ 区域的二阶主部型别不同；(23)没有凭变量替换消除混合型困难。硬片姿态仍由实际相对旋架锚定，不把(23)中的刚体方向误作新增形变。

对固定 $g$、固定参数区间、固定硬输入，一组标量场的细化必须同时支付：

- 连续或独立足够强的(9)、(16)界和最终真实全部 Gram；
- 全部真硬六迹、极点及二维图重叠；
- (20)所示实际曲率差，或最终真实空间二阶导数；
- 全闭面实际支撑与(13)，以及所有参数的连续性。

这些是公式本身留下的数学条件，不是另设验收流程。若上列量随同一问题的网格/频率细化收敛，才可以连接到题目第5条。

## 7. 与当前材料及剩余任务的关系

当前 strongcut 初闭面、初径与连续几何管分别已在
R940-the-stronger-stadium-reference-has-an-entire-initial-diameter-between-9.4634552-and-9.4634604、
R940-a-one-sided-cut-breaks-the-intrinsic-stadium-cap-half-turn-without-sacrificing-the-whole-normal-tube、
R940-weighted-angular-derivatives-continue-the-whole-stadium-cauchy-belt-until-an-explicit-amplitude-bound
中登记。真实连接误差的通用原型见
R940-the-actual-rotation-connection-controls-the-metric-error-of-developed-whole-return-shapes；
本结论的新增点是以单个真实 $f$ 同时控制 Gauss、Codazzi、位置、全闭面支撑与法管。

完整新输入求解脚本
scripts/r940_solve_the_single_squared_radial_distance_equation_and_develop_the_true_return_and_both_upper_cap_charts.py，
源码commit b5f6c09fbf05b3cd67d60e20c7db853bb4394a97、blob dfa4405b97782476fce340cc33dfc51b200d7281；
唯一触发9d54b388a0ffdb7f79ab4d495e0b249c1756a453。
该实际求解独立记录为数值证据；其成功运行不等于(2)已全局求解。
宏观硬输入直接使用原run47689169043已保存的全部2048角真六迹，不重算旧PDE。

**仍待完成的精确命题：** 构造覆盖所需宏观区间的完整 $f_\tau$，保持同一 strongcut $g$，匹配真实移动硬片，满足(1)、(2)、(14)并有上节连续性。若成立，已有硬片宏标/有限等距轨道结论再支付 $\delta_{\rm mat}$ 与 $\delta_{\rm E}$。本定理把这一未知命题写成一个充分且可直接计算的全球标量形式，没有宣称它已经成立。
