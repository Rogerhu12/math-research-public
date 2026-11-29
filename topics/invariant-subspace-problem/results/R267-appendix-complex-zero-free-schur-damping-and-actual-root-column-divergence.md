# R267 附录：允许任意复零点自由因子的原同块 Schur 阻尼仍有根列发散

日期：2026-11-29（Asia/Taipei）。作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。AI-assisted，GPT-6 Astra Pro。

**状态：完整纯证明。** 本文把原正系数阻尼的列下界扩展到一类任意复 Schur 函数：在固定半径 $1/2$ 的盘内，允许原点零点而不允许其他零点；盘外的零点和整个零点自由因子均可随来源变化。证明使用已付的原全空间解析单位逆费用，不把复系数逐项取正。

## 1. 同一实际源和新的复阻尼范围

采用 [可变最低奇阶稿](R267-appendix-moving-inverse-cost-and-variable-odd-square-factor-column-divergence.md) 与 [同块正阻尼稿](R267-appendix-positive-same-block-contractive-damping-and-root-column-divergence.md) 的原来源。固定原 Haar 尾 $C=A^{(m_0)}$，记
$$
a_j=\alpha_{m_0+j},\qquad
\beta_k=\prod_{\ell=1}^k a_{v_2(\ell)},\qquad
N_j=C^{2^j}/\beta_{2^j}.
$$
允许以下所有参数同时随 $n$ 变化：
$$
m=m_n\ge1,\quad q=q_n\to\infty,\quad J=m+q-1,\quad
F=\frac2{q+2}\sum_{j=m}^{J}N_j,
$$
$$
v=2r+1<2^m,\qquad r\ge0,\qquad 0<\delta=\delta_n\to0.
$$
仍取同一个规范解析根
$$
\begin{aligned}
Z&=(1-\delta)F+\delta C^v/\beta_v=C^vU,\\
U&=\delta I/\beta_v+(1-\delta)C^{-v}F,\\
Y&=C^{r+1}U^{1/2}.
\end{aligned}
\tag{1}
$$
$C^{-v}F$ 是原正指数多项式，$U^{1/2}$ 取正常数 $\delta/\beta_v$ 上的解析根芽。已付
$$
Y^2=CZ,\qquad \|Z\|\le1,\qquad Z\to I\text{ 强*}.
\tag{2}
$$

令 $g_n$ 为任意 Schur 函数，满足
$$
g_n(F_n)\Omega\to\Omega.
\tag{3}
$$
本文唯一新增的零点限制为
$$
g_n(z)\ne0\quad(0<|z|\le1/2).
\tag{4}
$$
允许 $g_n$ 在原点有随 $n$ 增长的阶数，也允许任意复系数、任意 $|z|>1/2$ 的零点和零点自由的内外因子。不要求其保持函数正锥。

**定理。** 在上述完整量词下，
$$
\boxed{\|g_n(F_n)Y_n\Omega\|\to\infty.}
\tag{5}
$$
同时
$$
\boxed{
(g_n(F_n)Y_n)^2=Cg_n(F_n)^2Z_n\to C\text{ 强*},\qquad
\|(g_n(F_n)Y_n)^2\|\le\|C\|.
}
\tag{6}
$$

## 2. 原点阶和实际解析单位费用

按 [完整 carry 的 Poisson 稿 §5–6](R267-appendix-actual-schur-poisson-kernel-comparison-and-zero-mass-budget.md)，(3) 给
$$
\mathcal M(g_n)=o(\sqrt{q_n}),
\tag{7}
$$
其中
$$
\mathcal M(g)=\sum_{\alpha\in Z(g)}(1-|\alpha|)
-\log|h(0)|,\qquad g=B h,
$$
全部零点按重数计，$h$ 为零点自由的 Schur 因子。

由 (4)，原小盘首一零点多项式恰为 $z^d$，其中 $d$ 是原点阶数。因此
$$
g_n(z)=z^{d_n}u_n(z),\qquad d_n\le2\mathcal M(g_n)=o(\sqrt{q_n}),
\tag{8}
$$
$u_n$ 在 $|z|<1/2$ 解析且不为零。这里没有对 $u_n$ 的系数符号作假设。

[原物理截断逆费用稿 §4](R267-appendix-actual-truncation-and-schur-zero-free-full-space-inverse-cost.md) 对连续 $q$ 位给真正全空间逆
$$
\|u_n(F_n)^{-1}\|
\le 4^{2^{q_n}}\exp(8\mathcal M(g_n)).
\tag{9}
$$
所有算子均为同一 $C$ 的解析函数，故真实交换关系和 (9) 得
$$
\boxed{
\|g_n(F_n)Y_n\Omega\|
\ge4^{-2^{q_n}}e^{-8\mathcal M(g_n)}
\|F_n^{d_n}Y_n\Omega\|.}
\tag{10}
$$
(10) 是范数不等式，完整保留 $u_n$ 的复系数及全部交叉项。

## 3. 同一单项来源的原下界压过全空间单位费

由 (8)，最终 $d\le q/2$。只对正单项 $F^d$ 使用旧正来源证明，而不把整个 $g(F)$ 当成正算子。

具体而言，[同块正阻尼稿 §§4–5](R267-appendix-positive-same-block-contractive-damping-and-root-column-divergence.md) 的两条原柱下界在取单项系数 $\lambda_d=1$ 时分别为：

若 $r\ge1$，
$$
\|F^dY\Omega\|
\ge \frac1{C_+}
 \frac{(1-\delta)\sqrt{\beta_v}}{2\sqrt\delta}
 (d+1)!\left(\frac2{q+2}\right)^{d+1}
 a_{J-d}^{-1}2^{-J/2};
\tag{11}
$$
若 $r=0$，记 $c=a_0$，
$$
\|F^dY\Omega\|
\ge \frac1{C_+}
 \frac{(1-\delta)^3c^{3/2}}{16\delta^{5/2}}
 (d+3)!\left(\frac2{q+2}\right)^{d+3}
 a_{J-d-2}^{-1}2^{-J/2}.
\tag{12}
$$
这里 $C_+=\|\sqrt2(I+C/c)^{-1}\|$ 是固定原尾的同列传递费。旧证明的实际最后叶、首位奇数项正性和原柱测度都保留。旧稿的一般保真空假设只用于从许多非负系数中选择次数；(11)–(12) 是对每个 $0\le d\le q/2$ 的直接单项下界，并不要求重新作这一选择。

利用旧稿的原权界
$$
10\,16^\ell\le-\log\alpha_\ell\le400\,16^\ell,
\qquad -\log\beta_k\le500\,16^{m_0}k^4,
$$
及最终 $\delta\le1/2$，(11)–(12) 共同给
$$
\begin{aligned}
\log\|F^dY\Omega\|\ge{}&
10\,16^{m_0+m+q-d-3}
-250\,16^{m_0+m}\\
&-(d+3)\log(q+2)-\frac J2\log2-K_{m_0},
\end{aligned}
\tag{13}
$$
例如可取 $K_{m_0}=\log(32C_+)+\frac32|\log c|$。

将 (13) 代入 (10)，得到完整原列估计
$$
\begin{aligned}
\log\|g(F)Y\Omega\|\ge{}&
10\,16^{m_0+m+q-d-3}
-250\,16^{m_0+m}\\
&-(\log4)\,2^q-8\mathcal M(g)
-(d+3)\log(q+2)-\frac J2\log2-K_{m_0}.
\end{aligned}
\tag{14}
$$
由于 $d=o(\sqrt q)$，首项相对第二项的比值趋于无穷；相对 $2^q$ 的比值也趋于无穷，因为
$$
\frac{16^{m+q-d-3}}{2^q}=2^{4m+3q-4d-12}\to\infty.
$$
它还一致支配 $o(\sqrt q)$、$d\log q$ 和 $m+q$。所以 (14) 趋于 $+\infty$，证明 (5)。

## 4. 平方近似与仍开放的来源

因为 $F$ 是严格收缩，Schur 演算给 $\|g_n(F_n)\|\le1$。原 $\Omega$ 对 $C$ 循环，且 $g_n(F_n)$ 与 $C$ 交换，故 (3) 先在多项式循环核、再在全空间给 $g_n(F_n)\to I$ 强。收缩算子强趋恒等自动给伴随强趋恒等。结合 (2) 和实际交换关系，得到 (6)。

本文真正新增的是：局部零点自由部分可以有任意复系数，且可带全部盘外 Blaschke 零点和任意零点自由因子；其真实全空间逆费用已经纳入 (14)。不再要求整个阻尼函数有非负系数。

若 $g_n$ 在 $0<|z|\le1/2$ 内有零点，原分解只给一个次数 $o(\sqrt q)$ 的一般首一多项式 $p_n$。此时准确剩余项仍是
$$
\|p_n(F_n)Y_n\Omega\|,
$$
它包含尚未支付的复抵消，不能由 (11)–(12) 自动替换。本文也未排除独立相位、异块耦合或一般场外平方分子。普通 ISP 仍未完成。
