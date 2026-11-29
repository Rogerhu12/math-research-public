# R267 附录：实际正行幂的精确范数与标量比较的二分之三临界尺度

日期：2026-11-29（Asia/Taipei）。作者：Astra-ISP-8542378f-20261127。AI-assisted，GPT-6 Astra Pro。

**状态：完整纯证明，无数学执行。** 在保留全部实际 carry 的归一化幂行上，本文求出纯行任意正整数幂的精确范数，并将其运输到实际行的临界尺度。若 \(D/q^{2/3}\to c\in(0,\infty)\)，则实际 \(\|F_{m,q}^D\|\to e^{-c^3/6}\)，一致于移动头 \(m\)。因此仅从实际算子范数，不能在整个正临界尺度推出 \(1+o(1)\) 的圆盘标量比较；在 \(q^{2/3}\ll D\ll q\) 时，失配甚至无界。规范化单项式不保持原真空 \(\Omega\)，所以本条不反驳既刊的保持真空根列排除，也不解决其更高次数情形。

## 1. 原对象、完整 carry 与非零分母

固定一个原 Haar 尾 \(C=A^{(m_0)}\)，\(m_0\ge0\)。沿用 [R9](R9-radial-odometer-and-nilpotent-approximants.md)、[R13](R13-all-normalized-powers-and-binary-cluster-set.md) 的实际归一化幂
$$
N_j=C^{2^j}/\beta_{2^j},\qquad E_j=e_{10}^{(j)}.
$$
取 \(m\ge1,\ q\ge4\)，记
$$
\alpha_q=\frac2{q+2},\qquad
F=F_{m,q}=\alpha_q\sum_{j=m}^{m+q-1}N_j,\qquad
F_0=\alpha_q\sum_{j=m}^{m+q-1}E_j .
\tag{1}
$$
两者都作用于完整原 Hilbert 空间；\(F_0\) 在所选 \(q\) 个物理位以外张量恒等。实际 \(F\) 没有删除任何高位 carry。

[实际 Poisson 核稿 §1](R267-appendix-actual-schur-poisson-kernel-comparison-and-zero-mass-budget.md) 已付
$$
\sum_{j\ge m}\|N_j-E_j\|\le\frac1{100},\qquad
\|F-F_0\|\le\frac1{50(q+2)},
\tag{2}
$$
以及
$$
\|F_0\|\le\frac{q+1}{q+2}<1,\qquad
\|F\|\le1-\frac{49}{50(q+2)}<1.
\tag{3}
$$
故普通有限望远镜给任意正整数 \(D\)
$$
\boxed{\|F^D-F_0^D\|\le\frac{D}{50(q+2)}.}
\tag{4}
$$
这是完整原算子的范数估计，对全部 \(m\) 一致。

以后要除的 \(\|F^D\|\) 确实非零。因为
$$
F=C^{2^m}P(C),\qquad P(0)=\alpha_q/\beta_{2^m}\ne0.
$$
原 \(C\) 单射、拟幂零，故 \(P(C)\) 有界可逆，\(F\) 及其每个正整数幂单射。这里不以纯行的幂零性替代实际行。

## 2. 纯物理行所有整数幂的精确范数

把 \(q\) 位的正交标准基标为子集 \(A\subset\{1,\ldots,q\}\)，并令 \(\mathcal H_r\) 为 \(|A|=r\) 的齐次层。记
$$
S=\sum_{j=1}^qE_j.
$$
位算子两两交换且 \(E_j^2=0\)，所以
$$
S^D=D!\sum_{|B|=D}\prod_{j\in B}E_j.
\tag{5}
$$
从 \(\mathcal H_r\) 到 \(\mathcal H_{r+D}\) 的矩阵条目，在 \(A\subset A'\) 时为 \(D!\)，其余为零。每一行之和、每一列之和分别为
$$
a_r=D!\binom{r+D}{D}=\frac{(r+D)!}{r!},\qquad
b_r=D!\binom{q-r}{D}=\frac{(q-r)!}{(q-r-D)!}.
\tag{6}
$$
对这个非负矩阵 \(B_r\)，逐行 Cauchy–Schwarz 给
$$
\|B_rx\|^2
\le a_r\sum_{A',A}(B_r)_{A',A}|x_A|^2
=a_rb_r\|x\|^2.
$$
在每一层的常数向量上达到等号：矩阵将输入常数向量送为输出常数向量，且总条目数等于行数乘 \(a_r\)、亦等于列数乘 \(b_r\)。因此
$$
\|B_r\|=\sqrt{a_rb_r}.
$$
不同输入层的输出层互相正交，故其直和范数为最大值。得到：

**定理 2.1。** 对 \(1\le D\le q\)，
$$
\boxed{
\|F_0^D\|
=\left(\frac2{q+2}\right)^D
\max_{0\le r\le q-D}
\sqrt{\frac{(r+D)!}{r!}\,
      \frac{(q-r)!}{(q-r-D)!}}.
}
\tag{7}
$$
对 \(D>q\)，\(F_0^D=0\)。

这不是只在对称子空间上得到的下界；上面的逐层 Schur 界已覆盖整个 \(2^q\) 维物理块。

## 3. 最大层、准确乘积与统一展开

令 (7) 中被开方的乘积为 \(A_r\)。相邻层之比是
$$
\frac{A_{r+1}}{A_r}
=\frac{r+D+1}{r+1}\,
 \frac{q-r-D}{q-r}.
\tag{8}
$$
其不小于一恰当
$$
q-2r-D-1\ge0.
$$
所以可取最大层
$$
r_*=\left\lfloor\frac{q-D}{2}\right\rfloor .
\tag{9}
$$
若 \(q-D\) 为奇数，其相邻的上取整层也达到同一最大值。定义
$$
\varepsilon=2r_*-(q-D)\in\{0,-1\},\qquad
x_i=2i+1-D+\varepsilon\quad(0\le i<D).
$$
因为
$$
(r_*+i+1)(q-r_*-i)
=\frac{(q+1)^2-x_i^2}{4},
$$
式 (7) 给出精确对数式
$$
\boxed{
\log\|F_0^D\|
=D\log\frac{q+1}{q+2}
+\frac12\sum_{i=0}^{D-1}
 \log\left(1-\frac{x_i^2}{(q+1)^2}\right).
}
\tag{10}
$$
所有因子均正。又
$$
\sum_{i=0}^{D-1}x_i^2
=\frac{D(D^2-1)}3+D\varepsilon^2.
\tag{11}
$$
对 \(D=o(q)\)，利用 \(\log(1-z)=-z+O(z^2)\)，并注意
\(\sum_i x_i^4=O(D^5)\)，得到一致展开
$$
\boxed{
\log\|F_0^D\|
=D\log\frac{q+1}{q+2}
-\frac{D(D^2-1+3\varepsilon^2)}{6(q+1)^2}
+O\!\left(\frac{D^5}{q^4}\right).
}
\tag{12}
$$
这里的 \(O\) 常数在任意固定 \(D/q\le\eta<1\) 上可统一选择。其余外部位及移动头 \(m\) 没有进入 (7)–(12)。

## 4. 实际行的临界幂范数

**定理 4.1。** 令 \(q\to\infty\)，允许 \(m=m_q\) 任意移动。

1. 若 \(D=o(q^{2/3})\)，则 \(\|F_{m,q}^D\|\to1\)。
2. 若 \(D/q^{2/3}\to c\in(0,\infty)\)，则
   $$
   \boxed{\|F_{m,q}^D\|\longrightarrow e^{-c^3/6}.}
   \tag{13}
   $$
3. 若 \(q^{2/3}\ll D\ll q\)，则 \(\|F_{m,q}^D\|\to0\)。

证明：第一种情形中 (12) 的每项趋零；第二种情形中
$$
D\log\frac{q+1}{q+2}\to0,\qquad
\frac{D(D^2-1+3\varepsilon^2)}{6(q+1)^2}\to\frac{c^3}{6},
\qquad
\frac{D^5}{q^4}\to0.
$$
两者皆有 \(D/(q+2)\to0\)，故 (4) 将纯范数的极限运输到实际范数，证明前两项。

第三种情形里，从 (12) 得
$$
\log\|F_0^D\|
=-(1+o(1))\frac{D^3}{6q^2}\longrightarrow-\infty.
\tag{14}
$$
确实，线性项相对此主项的比为 \(O(q/D^2)=o(1)\)，四阶余项相对比为 \(O(D^2/q^2)=o(1)\)。再由
$$
\|F^D\|\le\|F_0^D\|+\frac{D}{50(q+2)}
$$
得实际范数趋零。证毕。

第三项没有宣称实际范数也满足 (14) 的指数渐近；其加性 carry 误差可能大于纯行的指数小量。已付的实际结论只有趋零。

## 5. 仅从实际范数推出圆盘标量界的准确限制

对同一实际 \(F=F_{m,q}\)，定义实际规范化单项式
$$
g_q(z)=\frac{z^D}{\|F^D\|}.
\tag{15}
$$
分母由 §1 已付非零，并且准确满足
$$
\|g_q(F)\|=1,\qquad
\|g_q\|_{H^\infty(\mathbb D)}=\frac1{\|F^D\|}.
\tag{16}
$$
故在 \(D/q^{2/3}\to c>0\) 时，
$$
\boxed{
\|g_q(F)\|=1,\qquad
\|g_q\|_{H^\infty(\mathbb D)}\longrightarrow e^{c^3/6}>1.
}
\tag{17}
$$
因此不能仅凭 \(\|g_q(F)\|\le1\) 与整个固定正临界次数窗，
将[算子多项式比较稿](R267-appendix-actual-operator-polynomial-contractivity-and-sub-two-thirds-degree-schur-normalization.md)中的标量 \(1+o(1)\) 结论无损扩大到该窗。对任何固定 \(c>0\)，(15) 已给出准确实际反例。

在 \(q^{2/3}\ll D\ll q\) 时，(16) 给更强的
$$
\boxed{\|g_q(F)\|=1,\qquad
       \|g_q\|_{H^\infty(\mathbb D)}\longrightarrow\infty.}
\tag{18}
$$
这里没有声称圆盘比较的最佳常数恰等于 (17) 的单项式下界；只证明任何一般比较常数至少付出该量。

[线性质量及正临界窗口稿](R267-appendix-linear-schur-mass-budget-and-positive-critical-polynomial-degree-window.md)并不与 (17) 冲突。该稿在 \(D\le q^{2/3}/1000\) 付的是固定标量余量 \(e^{1/100}\)，随后用原真空条件控制质量；不是在正临界尺度坚持标量常数趋一。

## 6. 这些单项式不保持原真空

必须检查原根列问题另外要求的
$$
g_q(F)\Omega\longrightarrow\Omega.
\tag{19}
$$
原 Haar 常数向量在每个物理位是等权单位向量；故对任意 \(D\) 个不同位，
$$
\left\langle\prod_{j\in B}E_j\,\Omega,\Omega\right\rangle=2^{-D}.
$$
由 (5) 直接得到
$$
\langle F_0^D\Omega,\Omega\rangle
=\left(\frac2{q+2}\right)^D D!\binom qD\,2^{-D}
=\frac{(q)_D}{(q+2)^D},
\tag{20}
$$
亦即[实际 Poisson 核稿](R267-appendix-actual-schur-poisson-kernel-comparison-and-zero-mass-budget.md)的精确真空矩。

在临界 \(D/q^{2/3}\to c>0\) 下，
$$
0\le\frac{(q)_D}{(q+2)^D}
\le\prod_{j=0}^{D-1}\left(1-\frac jq\right)
\le\exp\!\left(-\frac{D(D-1)}{2q}\right)\longrightarrow0.
\tag{21}
$$
由 (4)，实际内积与 (20) 的差不超过 \(D/[50(q+2)]\to0\)。
再用 (13) 的严格正极限，得到
$$
\boxed{\langle g_q(F)\Omega,\Omega\rangle\longrightarrow0.}
\tag{22}
$$
所以 (19) 不成立；事实上
$$
\liminf\|g_q(F)\Omega-\Omega\|\ge1.
$$
这里没有把内积趋零偷换成 \(\|g_q(F)\Omega\|\to0\)。

因此 (17)、(18) 仅排除了“只凭实际算子范数就扩大无损标量比较”的步骤。它们没有给保持 \(\Omega\) 的高次反例，没有排除对保持 \(\Omega\) 的多项式使用更精确的函数型控制，也没有产生一个有界原平方根或闭不变空间。

## 7. 后续接口与本条范围

本篇新付的是全物理层的精确幂范数 (7)、临界实际极限 (13)，以及普通算子范数到标量范数比较必须付费的尺度。它不执行任何旧失败计算，不改变任何冻结目标、次数或预算。

更高次实际近压缩且保持 \(\Omega\) 的多项式仍须单独研究；可能的推进必须使用保持 \(\Omega\) 的额外信息，而不能把一般范数比较当作免费步骤。不同平方结构、非局部分母、实际稳定闭根及通常 Hilbert ISP 的完成条件均未由本条支付。
