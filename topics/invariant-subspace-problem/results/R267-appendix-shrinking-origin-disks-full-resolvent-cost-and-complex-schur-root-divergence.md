# R267 附录：极小离零盘内的完整原预解式与任意复 Schur 根列发散

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。作者 GPT-6 Astra Pro（AI-assisted）。

**状态：完整纯证明。** 本文把已有固定半径无非零零点的结果扩展到一个随来源急剧缩小的离零盘。零点可以是任意复数，原点阶数也可变化。所有逆费用都在原全空间、同一平方根列上支付；未使用独立叶参数或丢弃 carry。量化条件之外、比所给半径更快趋近原点的非零零点仍然开放。

## 1. 同一实际来源、零点分解与精确量词

固定原 Haar 尾 $C=A^{(m_0)}$，在 $L^2(\mathbb Z_2)$ 上采用原权
$$
(Cf)(y)=a_{v_2(y)}f(y-1),\qquad
a_j=\alpha_{m_0+j},\qquad
\eta_j=a_{j+1}/a_j\le e^{-770\,16^{m_0+j}}.
$$
记 $\beta_h=\|C^h\|$、$N_j=C^{2^j}/\beta_{2^j}$。所有幂、规范和张量位均是 [R13](R13-all-normalized-powers-and-binary-cluster-set.md) 的原对象。

取随序列指标变化的
$$
m\ge1,\quad q\to\infty,\quad J=m+q-1,\quad
F=\frac2{q+2}\sum_{j=m}^{J}N_j,
$$
$$
v=2r+1<2^m,\qquad 0<\delta\to0.
$$
定义同一个实际解析根
$$
U=\frac{\delta}{\beta_v}I+(1-\delta)C^{-v}F,\qquad
Y=C^{r+1}U^{1/2}.                                      \tag{1}
$$
这里 $C^{-v}F$ 是明确的正指数多项式，平方根取正常数处的解析芽。[原奇阶根来源](R267-appendix-moving-inverse-cost-and-variable-odd-square-factor-column-divergence.md) 已付
$$
Y^2=CZ,\qquad Z=(1-\delta)F+\delta C^v/\beta_v,\qquad
\|Z\|\le1,\qquad Z\to I\ {\rm 强*}.                       \tag{2}
$$

令 $g$ 为非零 Schur 函数，并沿同一序列满足
$$
g(F)\Omega\longrightarrow\Omega.                         \tag{3}
$$
按[原 Poisson 费用](R267-appendix-actual-schur-poisson-kernel-comparison-and-zero-mass-budget.md)，其全部零点质量 $\mathcal M=\mathcal M(g)$ 满足
$$
\mathcal M=o(\sqrt q).
$$
将半径 $1/2$ 内的零点按重数分开：
$$
g(z)=z^{d_0}p_1(z)u(z),\qquad
p_1(z)=\prod_{\nu=1}^{d_1}(z-\alpha_\nu),\qquad
0<|\alpha_\nu|\le1/2.                                   \tag{4}
$$
允许 $d_0=0$ 或 $d_1=0$。这里
$$
d_0+d_1\le2\mathcal M=o(\sqrt q),\qquad
e^{-8\mathcal M}\le|u(z)|\le e^{\mathcal M}
\quad(|z|\le1/4).                                       \tag{5}
$$
$u$ 在 $|z|<1/2$ 解析且不为零；所有盘外零点与零点自由因子完整留在 $u$ 中。

置
$$
H=2^q,\qquad
\mathcal A=16^{m_0+m+q-d_0-3},\qquad
T_*=\frac{\mathcal A}{q(H+d_1)},\qquad
\rho_*=\frac14e^{-T_*}.                                 \tag{6}
$$
这些都是同一来源的明确正数，$\rho_*\le1/4$。

**定理。** 若最终每个非零小盘零点都满足
$$
\boxed{\quad|\alpha_\nu|\ge2\rho_*=\frac12e^{-T_*},
\quad 1\le\nu\le d_1,\quad}                              \tag{7}
$$
则
$$
\boxed{\|g(F)Y\Omega\|\longrightarrow\infty.}              \tag{8}
$$
当 $d_1=0$ 时，(7) 为空条件。相位、重数、$m,v,\delta$ 与所有零点均可随来源变化；不要求 $g(F)$ 保持函数正锥。

更简单但较弱的充分条件是
$$
\boxed{|\alpha_\nu|\ge\frac12e^{-4^q}
\quad\hbox{对所有非零 }|\alpha_\nu|\le1/2.}               \tag{9}
$$
因此本定理严格超出固定半径小盘无非零零点的范围。它并不允许删除 (7) 或 (9)。

## 2. 任意小圆的原全空间预解式

使用[原完整截断逆费用稿 §§1–2](R267-appendix-actual-truncation-and-schur-zero-free-full-space-inverse-cost.md) 的物理截断，取 $L=J+1$，把原长度 $2^L$ 列的最后回绕置零，保留全部内部权，得到 $C_L$。令
$$
F_L=\frac2{q+2}\sum_{j=m}^{J}
       \frac{C_L^{2^j}}{\beta_{2^j}}.
$$
该稿已由真实最后 carry 证明
$$
F_L^H=0,\qquad \|F_L\|\le\|F\|<1,\qquad
\|F-F_L\|<2\eta_J.                                     \tag{10}
$$
特别，(10) 中的 $F-F_L$ 是原全空间上的实际差，不是纯 Boolean 模型误差。

对任意 $0<\rho\le1/2$、$|z|=\rho$，有限幂和给
$$
R_L(z)=(zI-F_L)^{-1}
=\sum_{k=0}^{H-1}z^{-k-1}F_L^k,
$$
$$
\|R_L(z)\|\le
\frac{1-\rho^H}{1-\rho}\rho^{-H}
\le2\rho^{-H}.                                         \tag{11}
$$
若
$$
\boxed{\log8+H\log(1/\rho)\le770\,16^{m_0+J},}             \tag{12}
$$
则 (10)–(11) 给
$$
\|(F-F_L)R_L(z)\|<4\eta_J\rho^{-H}\le1/2.
$$
因此真正原算子的 Neumann 逆存在，并有
$$
\boxed{\sup_{|z|=\rho}\|(zI-F)^{-1}\|
       \le4\rho^{-H}.}                                  \tag{13}
$$
没有把截断逆直接当作原逆；最后回绕费在 (12) 中明确支付。

由 $\sigma(F)=\{0\}$，对在 $|z|\le\rho$ 的邻域解析的任意 $h$，Cauchy 演算给
$$
\boxed{\|h(F)\|
\le4\rho^{1-H}\sup_{|z|=\rho}|h(z)|.}                    \tag{14}
$$
因而对于任意移动向量 $x$，若 $h$ 为某实际解析单位的倒数，(14) 可以直接作用于该同一个 $x$；不需另换来源向量或控制其范数。

## 3. 非零复小根的联合实际逆

假设所有 $\alpha_\nu$ 满足 $|\alpha_\nu|\ge2\rho$，其中 $0<\rho\le1/4$ 且 (12) 成立。整个闭圆盘上，
$$
|z-\alpha_\nu|\ge|\alpha_\nu|-\rho\ge\rho.
$$
由 (5)，联合倒数
$$
h(z)=\frac1{p_1(z)u(z)}
$$
在该闭盘及某邻域全纯，并满足
$$
\sup_{|z|=\rho}|h(z)|
\le e^{8\mathcal M}\rho^{-d_1}.
$$
所以 (14) 支付同一个完整实际单位
$$
\boxed{
\|(p_1(F)u(F))^{-1}\|
\le4\,e^{8\mathcal M}\rho^{\,1-H-d_1}.}                  \tag{15}
$$
全部因子都是同一 $F(C)$ 的函数，演算保乘法。因此
$$
F^{d_0}Y\Omega=(p_1(F)u(F))^{-1}g(F)Y\Omega,
$$
从而
$$
\boxed{
\|g(F)Y\Omega\|
\ge\frac14e^{-8\mathcal M}\rho^{\,H+d_1-1}
      \|F^{d_0}Y\Omega\|.}                              \tag{16}
$$
此式没有逐一把复多项式项变正，也没有估计 $Y\Omega$ 与某个截断根的差。所有复抵消都由真正全空间的联合逆承担。

## 4. 自适应半径确实支付最后 carry

对 (6) 的 $\rho_*$，
$$
H\log(1/\rho_*)=H\log4+
\frac{H\mathcal A}{q(H+d_1)}
\le H\log4+\mathcal A/q.                                \tag{17}
$$
因为 $J=m+q-1$、$d_0\ge0$，
$$
\mathcal A=16^{m_0+J-d_0-2}
\le16^{m_0+J}/256.
$$
又 $H=2^q\le2^{J+1}$。对 $J\ge0$，
$$
2^{J+1}\log4\le3\,16^J,\qquad
\log8\le3\,16^J.
$$
故对 $q\ge4$，(17) 给
$$
\log8+H\log(1/\rho_*)
\le\left(6+\frac1{256q}\right)16^{m_0+J}
<770\,16^{m_0+J}.                                      \tag{18}
$$
这直接核实 (12)，包括 $m$ 与零点阶数同时变化的情形。没有把一个固定小圆的预解式界延称为所有半径成立。

在 (16) 中代入 $\rho_*$，其全部新增逆费用的对数至多
$$
\begin{aligned}
\log4+8\mathcal M+(H+d_1-1)\log(1/\rho_*)
&\le\log4+8\mathcal M\\
&\quad +(H+d_1)\log4+\mathcal A/q.
\end{aligned}                                         \tag{19}
$$
极小离零盘的费用因此只占即将使用的原根指数的一小部分。

## 5. 同一正单项的原柱下界与发散

[原复零点自由根列稿 §3](R267-appendix-complex-zero-free-schur-damping-and-actual-root-column-divergence.md) 已从首位奇数项及实际原柱证明：对最终 $0\le d\le q/2$、$0<\delta\le1/2$，
$$
\begin{aligned}
\log\|F^dY\Omega\|\ge{}&
10\,16^{m_0+m+q-d-3}-250\,16^{m_0+m}\\
&-(d+3)\log(q+2)-\frac J2\log2-K_{m_0},
\end{aligned}                                         \tag{20}
$$
$K_{m_0}$ 仅依赖固定原尾。该式对 $r=0$ 与 $r\ge1$ 都成立，包含全部原借位与 carry，并对 $\delta\downarrow0$ 一致。

由 (5)，可以取 $d=d_0$。结合 (16)、(19)、(20)，得到完整定量结论
$$
\begin{aligned}
\log\|g(F)Y\Omega\|\ge{}&
(10-1/q)\mathcal A-250\,16^{m_0+m}\\
&-(H+d_1)\log4-8\mathcal M\\
&-(d_0+3)\log(q+2)-\frac J2\log2
-K_{m_0}-\log4. 
\end{aligned}                                         \tag{21}
$$

最后逐项比较。由 $d_0=o(\sqrt q)$，
$$
\frac{\mathcal A}{16^{m_0+m}}
=16^{q-d_0-3}\to\infty,
$$
$$
\frac{\mathcal A}{H}
=16^{m_0+m-3}\,2^{\,3q-4d_0}\to\infty.
$$
又 $d_1,\mathcal M=o(\sqrt q)$，而 $m\ge1$ 的任意增长都被 $\mathcal A$ 中的 $16^m$ 支配。因此 (21) 的右端趋于正无穷，证明 (8)。

为证明简单条件 (9) 蕴含 (7)，注意
$$
\frac{T_*}{4^q}
=\frac{16^{m_0+m-3}\,2^{\,q-4d_0}}
       {q(1+d_1/2^q)}
\longrightarrow\infty.                                \tag{22}
$$
所以最终 $T_*\ge4^q$，(9) 确实比 (7) 更强。

## 6. 平方仍收敛，尚未处理的范围

由原严格收缩及 Schur 演算，$\|g(F)\|\le1$。原 $\Omega$ 循环，(3) 与交换性给 $g(F)\to I$ 强；收缩强趋恒等又给伴随强趋恒等。由 (1)–(2) 的实际交换关系，
$$
(g(F)Y)^2=Cg(F)^2Z\to C\ {\rm 强*},\qquad
\|(g(F)Y)^2\|\le\|C\|.                                  \tag{23}
$$
所以 (8) 确实是同一真实平方近似的根列费用，未另换分子或根来源。

新增范围是：半径 $1/2$ 内现在允许非零复零点，只须它们没有进入 (7) 给出的极小圆盘；其相位和全部重数不受额外约束。原点本身仍允许 $d_0=o(\sqrt q)$ 阶零点。所有局部外部零点与零点自由因子均由 (15) 同时支付。

若某个非零零点小于 (7) 的阈值，本文不判定该来源，尤其不把它直接并入原点重数。这种超快贴近原点的根可能与同一解析平方根的极大列发生抵消，粗三角估计不能免费排除。[Catalan 有限恢复](R267-appendix-catalan-finite-window-same-polynomial-recovery-and-actual-high-leaf-sources.md) 给的是另一条同源系数路线，其到实际单列的运输仍需继续支付。普通 Hilbert ISP、一般复根及未知闭稳定根均未因此完成。
