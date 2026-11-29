# R267 附录：原算子上的多项式近收缩性、次二分之三次数窗口与标量 Schur 归一化

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**已证明。** 对同一个原 Haar 行 $F_{m,q}$，若多项式的次数 $D=o(q^{2/3})$，则其单位圆盘最大模至多为原算子范数的 $1+o(1)$ 倍。估计对多项式全部复系数和移动头起点 $m$ 一致。由此，原算子上近收缩且保持原循环列的这类多项式，可以除以趋于 1 的标量而成为 Schur 函数；已刊的同源根列定理因此适用。

这是全空间算子范数到标量圆盘的比较。证明使用已付的完整原 carry 误差、真实有限头顶向量、纯尾对称占据链，以及有限 Toeplitz 窗口。没有将纯尾结论直接移到原算子，也不需要预先控制多项式系数或圆盘最大模。本文不处理不受次数约束的一般有界阻尼或任意闭根。

## 1. 同一个原行与已付混合截断

固定 $C=A^{(m_0)}$，$m_0\ge0$，原归一权为 $\beta_j$。令
$$
m\ge1,\qquad q\ge4,\qquad J=m+q-1,\qquad
\alpha=\frac2{q+2},\qquad
F=\alpha\sum_{j=m}^J\frac{C^{2^j}}{\beta_{2^j}}.
$$
使用[混合原头尾截断](R267-appendix-hybrid-head-tail-truncation-and-linear-log-inverse-cost.md)的同一真实算子：
$$
\ell=\lceil\log_{16}(q+2)\rceil,\qquad j_h=m+\ell-1.
$$
头部保留全部内部 carry，只切断 $j_h$ 之后的边；其余位取纯创建矩阵。得到 $\widetilde F$，并有
$$
\|F\|<1,\qquad \|\widetilde F\|<1,
$$
$$
\boxed{
\|F-\widetilde F\|\le\varepsilon
:=\frac8{q+2}\exp[-770\,16^{m_0+m+\ell-1}]
\le\frac8{q+2}e^{-770(q+2)}.
} \tag{1}
$$
最后一个界使用 $m\ge1,m_0\ge0$ 和 $16^\ell\ge q+2$。因此它与移动的 $m$ 无关。

该截断的头部归一幂恰为
$$
\widetilde N_j=C_{j_h+1}^{\,2^j}/\beta_{2^j}
\quad(m\le j\le j_h).
$$
原有限 nilpotent 头的最后一个标准基向量 $\xi_{\rm top}$ 被所有这些正幂杀掉。因此在
$$
\xi_{\rm top}\otimes H_{\rm tail}
$$
这个真实不变子空间上，$\widetilde F$ 的限制准确是
$$
P=\alpha\sum_{j=j_h+1}^J E_j. \tag{2}
$$
没有对原 $F$ 假设这个子空间不变；(1) 将单独支付从 $\widetilde F$ 返回 $F$ 的费用。

## 2. 纯尾的真实对称链

记
$$
n=q-\ell.
$$
在 (2) 的 $n$ 个独立二进位上，令 $u_r$ 为所有恰有 $r$ 个占据位的标准基向量之和的归一化，$0\le r\le n$。它们两两正交且范数为一。

每个 $r+1$ 位子集有 $r+1$ 个前驱，每个 $r$ 位子集有 $n-r$ 个后继。因此直接计数给
$$
\boxed{
P u_r=\alpha\sqrt{(r+1)(n-r)}\,u_{r+1}
\quad(0\le r<n),\qquad P u_n=0.
} \tag{3}
$$
这是真实原纯尾的有限加权链，不是另给的边界模型。

取整数
$$
1\le L\le n/2,\qquad a_0=\lfloor(n-L)/2\rfloor,
$$
并压缩到
$$
\mathcal K_L=\operatorname{span}\{u_{a_0},\ldots,u_{a_0+L-1}\}.
$$
(3) 只向更高占据层移动；离开这段窗口后不能返回。故对任意多项式 g，
$$
P_{\mathcal K_L}g(P)|_{\mathcal K_L}=g(S_w), \tag{4}
$$
其中 $S_w$ 是这段 $L$ 维 nilpotent 加权移位。

写其权为 $w_i$，$0\le i<L-1$。由于
$$
4(r+1)(n-r)=(n+1)^2-(2r+1-n)^2,
$$
而窗口内 $|2r+1-n|\le L+1$，有
$$
0<\gamma\le w_i\le\frac{n+1}{q+2}<1,
$$
$$
\boxed{\gamma=
\frac{\sqrt{(n+1)^2-(L+1)^2}}{q+2},\qquad
\kappa=\gamma^{-(L-1)}.} \tag{5}
$$

令 $S_L$ 为所有权均为 1 的 $L$ 维 nilpotent 移位。
取正对角矩阵 $D_0$，其对角元依次为
$1,w_0,w_0w_1,\ldots,w_0\cdots w_{L-2}$，则
$$
S_w=D_0S_LD_0^{-1},\qquad
\|D_0\|=1,\qquad \|D_0^{-1}\|\le\kappa.
$$
结合 (2)、(4)，
$$
\boxed{\|g(S_L)\|\le\kappa\|g(\widetilde F)\|.} \tag{6}
$$
对角相似的条件数已经显式计入，不当作酉变换。

## 3. 系数费用由同一算子自动控制

令
$$
g(z)=\sum_{j=0}^{D}c_jz^j,\qquad 0\le D<L,\qquad
A_g=\|g(\widetilde F)\|.
$$
$g(S_L)$ 的第一列是 $(c_0,\ldots,c_D,0,\ldots,0)$。
因此 (6) 给
$$
|c_j|\le\kappa A_g\quad(0\le j\le D),
$$
以及
$$
\boxed{
\sum_{j=1}^D j|c_j|
\le B_D\kappa A_g,\qquad
B_D=\frac{D(D+1)}2.
} \tag{7}
$$
这一步没有事先假设任何系数上界；即使系数随全部参数移动，(7) 仍成立。

由 (1) 中的两个收缩及幂差 telescoping，
$$
\|F^j-\widetilde F^{\,j}\|\le j\varepsilon.
$$
于是
$$
\|g(F)-g(\widetilde F)\|
\le\varepsilon B_D\kappa A_g.
$$
若
$$
\boxed{\eta:=\varepsilon B_D\kappa<1,} \tag{8}
$$
则
$$
\boxed{
A_g\le\frac{\|g(F)\|}{1-\eta}.
} \tag{9}
$$
所以原 carry 费用是从同一个未知 $A_g$ 中吸收的，未借未证明的标量 Schur 界来控制误差。

## 4. 一个有限 Toeplitz 窗口支付整个单位圆

对 $|z|=1$，在 $\mathbb C^L$ 取单位向量
$$
x_z=L^{-1/2}(1,z^{-1},\ldots,z^{-(L-1)}).
$$
对每个 $D\le i<L$，
$$
[g(S_L)x_z]_i=L^{-1/2}z^{-i}g(z).
$$
因而
$$
\|g(S_L)\|\ge
\sqrt{\frac{L-D}{L}}\,|g(z)|.
$$
取单位圆最大值，再用多项式最大模原理、(6)、(9)，得到完整有限结论：
$$
\boxed{
\max_{|z|\le1}|g(z)|
\le
\frac{\kappa}
{(1-\varepsilon B_D\kappa)\sqrt{1-D/L}}
\,\|g(F)\|.
} \tag{10}
$$
条件只有 (1)、(5)、$D<L$ 和 (8)。这是原 $F$ 的全空间算子范数控制标量最大模；窗口只是证明该控制的工具，没有替换最终算子。

## 5. 为什么次数范围是 o(q 的二分之三次方)

令 $q\to\infty$，允许 $m\ge1$ 任意移动。设多项式次数上界满足
$$
D_q=o(q^{2/3}).
$$
对充分大的 q 取
$$
L_q=\left\lceil\sqrt{(D_q+1)q^{2/3}}\right\rceil.
\tag{11}
$$
则
$$
D_q/L_q\to0,\qquad L_q=o(q^{2/3}),\qquad
1\le L_q\le(q-\ell)/2
$$
最终成立。

由 (5)，
$$
-\log\gamma
=\log\frac{q+2}{n+1}
-\frac12\log\left(1-\frac{(L+1)^2}{(n+1)^2}\right).
$$
因此在上述范围内，
$$
\boxed{
\log\kappa
=O\left(\frac{L(\ell+1)}q+\frac{L(L+1)^2}{q^2}\right)
=o(1).
} \tag{12}
$$
这里 $\ell=O(\log q)$，所以第一项也趋零。
(1) 的真实误差指数小，而 $B_D=O(q^{4/3})$；
故 $\varepsilon B_D\kappa\to0$。
将这些界代入 (10)，得到
$$
\boxed{
\max_{|z|\le1}|g_q(z)|
\le(1+o(1))\|g_q(F_{m_q,q})\|.
} \tag{13}
$$
趋零项只由 q 和给定的次数上界 $D_q$ 决定，
与全部复系数及 $m_q\ge1$ 的选择无关。
事实上 (1) 还使它对 $m_0\ge0$ 一致；后继根列应用仍按各原定理固定原尾。

二分之三指数来自真实中间占据链的三次累计费用
$L^3/q^2$，不是从固定次数极限猜出的阈值。
本文不声称该指数最优。

## 6. 原算子上近收缩的多项式可以归一化成同列 Schur 函数

取任意复多项式序列 $g_q$，假设
$$
\deg g_q=o(q^{2/3}),\qquad
\limsup_{q\to\infty}\|g_q(F_{m_q,q})\|\le1,
$$
$$
g_q(F_{m_q,q})\Omega\longrightarrow\Omega.
\tag{14}
$$
这里没有预设 $\|g_q\|_{H^\infty(\mathbb D)}\le1$。

定义真实标量
$$
c_q=\max\left(1,\max_{|z|\le1}|g_q(z)|\right),\qquad
h_q=g_q/c_q.
$$
(13) 与 (14) 给 $1\le c_q\le1+o(1)$。
因此 $h_q$ 是 Schur 多项式，且
$$
h_q(F_{m_q,q})\Omega\longrightarrow\Omega,\qquad c_q\to1.
\tag{15}
$$
这没有改变多项式的零点和全部重数。由既有原 Poisson 定理，
其模不超过 $1/2$ 的零点数 d 与原质量仍满足
$$
d=o(\sqrt q),\qquad\mathcal M(h_q)=o(\sqrt q).
$$
注意 D 是总次数，d 是低零点数；二者不能混同。

## 7. 同一原平方根来源的直接推论

采用已刊的原来源
$$
0<\delta\le1/2,\quad v=2r+1<2^m,\quad
Y=C^{r+1}
\left(\frac{\delta}{\beta_v}
 +(1-\delta)C^{-v}F\right)^{1/2}.
$$
对满足 (14) 的多项式，
$$
g_q(F_q)Y_q\Omega=c_q\,h_q(F_q)Y_q\Omega.
$$
所以任何已完整证明适用于所有同列 Schur 函数的原列发散范围，
原封不动适用于这些原算子上近收缩的多项式。
截至本稿，具体包括：

- [预选统一极小常数族](R267-appendix-prior-universal-small-constant-selection-against-all-schur-dampings.md)：任意 m，预先固定 $\log(1/\delta)=2^m16^{m_0+m}q^4$；
- [真实高叶全拆分范围](R267-appendix-actual-scalar-high-leaf-transport-and-all-rate-complex-schur-root-columns.md)：固定 $\epsilon>0$，$m\le(3-\epsilon)q$，全部 $\delta$ 速率；
- [模次数精确系数范围](R267-appendix-exact-second-root-order-coefficient-and-unrestricted-head-schur-range.md)：$2^m-v\ge2^{d+4}$，m 无上界，全部 $\delta$ 速率；
- [最低叶双圆长截断范围](R267-appendix-lowest-leaf-two-circle-long-truncation-and-near-odd-root-column-cost.md)：$2^m/(2^m-v)\ge4\cdot8^q$，全部 $\delta$ 速率。

在每个相应范围内，
$$
\boxed{\|g_q(F_q)Y_q\Omega\|\longrightarrow\infty.} \tag{16}
$$
若同时 $\delta_q\to0$，原平方逼近和 (15) 给
$$
(g_q(F_q)Y_q)^2
=c_q^2\,C\,h_q(F_q)^2Z_q\longrightarrow C
\quad\text{强星},
$$
且其范数至多为 $c_q^2\|C\|$，所以仍是同一个原平方来源。

本稿扩大了允许的阻尼输入；没有把有限次数窗口当作一般交换子的表示，
没有处理任意高次数或任意有界非 Schur 阻尼，也未完成普通 ISP。
