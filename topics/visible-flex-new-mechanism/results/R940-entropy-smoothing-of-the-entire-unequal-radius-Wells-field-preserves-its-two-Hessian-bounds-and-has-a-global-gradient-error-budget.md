# R940：有限不等径 Wells 场的解析熵平滑保留完整 Hessian 夹界，并给可算的梯度、直径和 reach 预算

**可信度：已证明的条件性构造与完整公式。** 本文构成一个解析隐式参考面工具；不声称任何实际全时共同度量族已经得到。有限 sites 的熵平滑一般会移动原硬接触点，不能据此声称保留 donor 的二阶迹。

## 1. 有限场与记号

令 $A=\{a_1,\ldots,a_n\}\subset\mathbb R^3$，$R,U>0$，
$$
c=\frac R{R+U},\qquad b=1-c=\frac U{R+U}.
$$
对概率向量 $\mu\in\Delta_{n-1}$，记
$$
m_\mu=\sum_i\mu_i a_i,\quad
V_\mu=\sum_i\mu_i|a_i|^2-|m_\mu|^2,\quad
E(\mu)=\sum_i\mu_i\log\mu_i
$$
且 $0\log0=0$。原不等径场为
$$
F(x)=\frac1{2R}\min_\mu
\bigl\{|x-m_\mu|^2+cV_\mu-R^2\bigr\}.
\tag{1}
$$
给定 $\varepsilon>0$，定义
$$
F_\varepsilon(x)=\frac1{2R}\min_\mu
\bigl\{|x-m_\mu|^2+cV_\mu-R^2+\varepsilon E(\mu)\bigr\}.
\tag{2}
$$
这里 $\varepsilon$ 的量纲是长度平方；所有对数为自然对数。原场 (1) 可等价写成
$$
2RF(x)=|x|^2-R^2+
\min_\mu\left\{c\sum_i\mu_i|a_i|^2-2x\cdot m_\mu+b|m_\mu|^2\right\}.
$$

## 2. 全空间解析公式和曲率谱界

**命题 1。** $F_\varepsilon$ 在整个 $\mathbb R^3$ 上实解析。其最优概率唯一且每项严格为正。写最优均值为 $m=m(x)$、协方差为
$$
C=\sum_i\mu_i(a_i-m)(a_i-m)^T,
$$
则
$$
\mu_i=
\frac{\exp\{[2(x-bm)\cdot a_i-c|a_i|^2]/\varepsilon\}}
{\sum_j\exp\{[2(x-bm)\cdot a_j-c|a_j|^2]/\varepsilon\}},
\qquad m=\sum_i\mu_i a_i,
\tag{3}
$$
以及
$$
\nabla F_\varepsilon=\frac{x-m}{R},\qquad
Dm=\frac{2C}{\varepsilon}
\left(I+\frac{2bC}{\varepsilon}\right)^{-1},
\qquad
D^2F_\varepsilon=\frac{I-Dm}{R}.
\tag{4}
$$
特别地，全空间都有
$$
-\frac1U I\preceq D^2F_\varepsilon\preceq\frac1R I.
\tag{5}
$$

**证明。** 展开 (2) 后，除常数外的目标为
$c\sum\mu_i|a_i|^2-2x\cdot m_\mu+b|m_\mu|^2+\varepsilon E(\mu)$。
熵在单纯形内部严格凸，其趋近零权的导数为负无穷；从任意零权向正权转移微小质量便排除边界最优点。因此存在唯一的内部最优概率，Lagrange 方程给出 (3)。

可计算的三维对偶更直接。令
$$
Q_x(v)=b|v|^2+
\varepsilon\log\sum_i
\exp\{[2(x-bv)\cdot a_i-c|a_i|^2]/\varepsilon\}.
\tag{6}
$$
利用 $b|m|^2=\sup_v(2bv\cdot m-b|v|^2)$ 和有限维凸对偶，或直接代回 (3)，有
$$
2RF_\varepsilon(x)=|x|^2-R^2-\min_{v\in\mathbb R^3}Q_x(v).
\tag{7}
$$
$Q_x$ 为强制且严格凸的解析函数：
$$
\nabla_vQ_x=2b(v-m_v),\qquad
D_v^2Q_x=2bI+\frac{4b^2}{\varepsilon}C_v\succeq2bI.
$$
故唯一极小点是 $v=m$；解析隐函数定理在每一点适用，给出全空间局部一致的解析 $m(x)$。有限概率表达式保证这些局部支是同一支。

对 (3) 微分，
$$
dm=\frac{2C}{\varepsilon}(dx-b\,dm).
$$
$C$ 对称半正定，故式 (4) 成立。包络微分给第一条梯度式。若 $\lambda\ge0$ 是 $C$ 的特征值，Hessian 对应特征值为
$$
\frac{\varepsilon-2c\lambda}{R(\varepsilon+2b\lambda)}
\in\left[-\frac c{Rb},\frac1R\right]
=\left[-\frac1U,\frac1R\right].
$$
这证明 (5)。不需要 active simplex 固定，也没有把胞界的跳跃 Hessian 当成经典二阶导。$\square$

## 3. 原场的夹界以及统一误差的梯度提升

为使下面的常数不隐藏正则性，先补原场的全局事实。设
$$
J(y)=\min_{\mu:\ m_\mu=y}\sum_i\mu_i|a_i|^2
$$
并在 $\operatorname{conv}A$ 外取 $+\infty$。$J$ 为闭凸函数，因为可行混合保持均值和目标的线性组合。$W(y)=b|y|^2+cJ(y)$ 是 $2b$ 强凸函数。于是
$$
2RF(x)=|x|^2-R^2-W^*(2x).
$$
强凸性直接给唯一均值及其 $1/b$ Lipschitz 上界（由两点最优性相加即得）；其导数在几乎处处介于 $0$ 与 $I/b$。因此 $F\in C^{1,1}$，以几乎处处或分布意义满足与 (5) 相同的谱夹界。这里不要求 sites 一般位置。

**命题 2。** 令
$$
\delta=\frac{\varepsilon\log n}{2R},\qquad K=\frac1R+\frac1U.
$$
则对所有 $x$，
$$
F(x)-\delta\le F_\varepsilon(x)\le F(x),
\tag{8}
$$
$$
|\nabla F(x)-\nabla F_\varepsilon(x)|
\le\sqrt{K\delta}.
\tag{9}
$$
更精细地，$h=F-F_\varepsilon$ 满足
$$
|\nabla h|^2\le2K\min\{h,\delta-h\}.
\tag{10}
$$

**证明。** $-\log n\le E(\mu)\le0$，对两个最小值比较即得 (8)。两场各自的 Hessian 夹界相减，给 $\operatorname{Lip}(\nabla h)\le K$；这是差的谱界，不是把两个较大绝对值界粗加。

在任意 $x$ 记 $g=\nabla h(x)$。$K$-Taylor 上下界分别沿 $-g/K$ 和 $+g/K$ 给
$$
0\le h(x-g/K)\le h(x)-\frac{|g|^2}{2K},
$$
$$
\delta\ge h(x+g/K)\ge h(x)+\frac{|g|^2}{2K}.
$$
因此 (10) 成立，再用 $\min(h,\delta-h)\le\delta/2$ 即得 (9)。$n=1$ 时两场相同，结论直接成立。$\square$

## 4. 有条件但可直接认证的整闭面结论

以下条件明确针对一个完整窄层，不能仅从原零面上的采样梯度读出。

**命题 3。** 假设原 $F^{-1}(0)$ 非空、紧且连通，并已证明
$$
|\nabla F(x)|\ge a>0
\quad\text{对全部 }x\text{ 满足 }0\le F(x)\le\delta.
\tag{11}
$$
令 $\gamma=a-\sqrt{K\delta}>0$。则 $S_\varepsilon=F_\varepsilon^{-1}(0)$ 是紧连通实解析嵌入曲面，与原零面同拓扑；并有
$$
\operatorname{reach}(S_\varepsilon)\ge\min(R,U)\,\gamma,
\tag{12}
$$
$$
\operatorname{diam}(S_\varepsilon)
\le\operatorname{diam}(A)+2\sqrt{R^2+\varepsilon\log n}.
\tag{13}
$$
原零面至新零面有环境同伦，其沿轨道位移不超过 $\delta/\gamma$。

**证明。** 令 $F_t=F-t(F-F_\varepsilon)$，$0\le t\le1$。在 $F_t=0$ 上，
$$
F=t(F-F_\varepsilon)\in[0,\delta],\qquad
|\nabla F_t|\ge a-\sqrt{K\delta}=\gamma.
$$
因此所有中间零面都规则。各场在远处强制趋于正无穷：式 (2) 给
$$
2RF_\varepsilon(x)\ge
\operatorname{dist}(x,\operatorname{conv}A)^2-R^2-\varepsilon\log n.
$$
中间零面全在一个共同紧集。沿零面的向量场
$$
\dot x=
\frac{(F-F_\varepsilon)(x)\,\nabla F_t(x)}
{|\nabla F_t(x)|^2}
$$
使 $dF_t(x(t))/dt=0$；其速度至多 $\delta/\gamma$。在窄层邻域用截断延拓后为局部 Lipschitz 向量场，有限时流给环境同伦及零面之间的双向一一对应，故保持连通性和拓扑。末面由解析隐函数定理为实解析嵌入。这里不把原 $C^{1,1}$ 场的流称为 $C^\infty$ 同伦。

对末面上任意 $p,q$，全空间 (5) 的 Taylor 不等式给
$$
-\frac{|q-p|^2}{2R|\nabla F_\varepsilon(p)|}
\le N(p)\cdot(q-p)
\le
\frac{|q-p|^2}{2U|\nabla F_\varepsilon(p)|},
$$
其中 $N=\nabla F_\varepsilon/|\nabla F_\varepsilon|$。于是令 $r=\min(R,U)\gamma$，有
$$
|N(p)\cdot(q-p)|\le\frac{|q-p|^2}{2r}.
\tag{14}
$$
这直接保证 reach≥r：若距曲面 $d<r$ 的点同时有两个不同最近点 $p,q$，最近性给 $x-p=d\,(\pm N(p))$ 且
$|q-p|^2=2(x-p)\cdot(q-p)$，与 (14) 矛盾。紧性保证最近点存在。

若 $F_\varepsilon(x)=0$，其最优概率满足
$$
|x-m|^2=R^2-cV-\varepsilon E(\mu)
\le R^2+\varepsilon\log n.
$$
故 $S_\varepsilon\subset\operatorname{conv}A+
B_{\sqrt{R^2+\varepsilon\log n}}$。凸包的直径等于有限集直径（两个凸组合之差用两重凸组合估计），给 (13)。$\square$

**使用限制。** (11) 是完整窄层命题，必须由实际有向证或其他完整论证支付。不能把“旧零面 reach≥.84”不加论证地换成这个窄层梯度下界。即使 (12) 已得，也没有证明真实 donor 或指定材料路径保留；硬开领需单独的相对光顺或插值构造。

## 5. 稳定求值的三维形式

式 (6) 只需解三维强凸问题，不需把 $n$ 个概率当自由优化变量。每步
$$
\left(I+\frac{2bC}{\varepsilon}\right)\Delta v=v-m_v
$$
并对 $Q_x(v-\alpha\Delta v)$ 作实际下降检查即可。

设 $y=(x-bv)/c$。概率与
$$
\exp\{-c|a_i-y|^2/\varepsilon\}
$$
成比例。因此可用有限 centers 的最近点树寻找有效项。若保留集合最小平方距为 $d_0^2$，所有省略项距至少 $d_*^2$，则省略的未归一化总权相对一个最大保留项至多
$$
(n-k)\exp\{-c(d_*^2-d_0^2)/\varepsilon\}.
\tag{15}
$$
这给可记录的截断上界。三维均值、协方差及场值误差须由这个界传播；不能把一次截断均值宣称为公式 (3) 的精确解。为避免消去大指数，用 log-sum-exp 求 (6)，并记录最终 $|v-m_v|$。

## 6. 整曲面上的环境位移表示

这个工具允许绕开一个病态的全盘材料坐标。取已规则的解析闭参考面 $S$，在任意 $p\in S$ 选定正交切基 $T_1,T_2$。以该点的测地坐标表示参考嵌入 $X$，则
$$
X_i=T_i,\qquad
X_{ij}=-\frac{T_i^TD^2\Phi(p)T_j}{|\nabla\Phi(p)|}\,N(p)
$$
（$\Phi=0$ 定义参考面）。对一个全空间光滑映射 $B_t:\mathbb R^3\to\mathbb R^3$，令
$$
F_t=B_t\circ X.
$$
其真实完整六迹为
$$
(F_t)_i=DB_t\,T_i,\qquad
(F_t)_{ij}=D^2B_t[T_i,T_j]+DB_t\,X_{ij}.
\tag{16}
$$
因此同一个参考切基上直接比较全部时刻的 $(F_t)_i\cdot(F_t)_j$，就是比较同一个材料度量，不需要不同时间重新配准图。

若 $B_t(x)=x+\sum_k c_k(t)\psi_k(x)$，光滑的环境标量基 $\psi_k$ 可用局部紧支撑函数和全仿射项；式 (16) 对系数严格线性，现有当前均值共同度量的矩形 JVP/VJP 可以在这些真实六迹后组合。全仿射项表示整体平移和线性运动。初时系数也可自由，但一旦选定终候选须固定同一 $g$ 再做所需精化。

这种写法保证参考材料面闭合和映射的光滑性；它**不自动保证**浸入、嵌入、reach、共同度量或 $\delta_{\rm E}>0$。这些仍是完整全时方程和几何检查。局部基的有限分辨率也不能直接称为精确可解性。原硬片若作为软目标引导整场，也必须明确标成软目标；不能引用其未被保留的原严格宏证。
