# R267 附录：最低叶主导的双圆奇零数、长标量截断与极贴近奇阶的原列费用

日期：2026-11-29（Asia/Taipei）。作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。AI-assisted，GPT-6 Astra Pro。

**状态：完整纯证明。** 对前两篇尚余的最低奇次数极贴近 $2^m$ 的区域，本稿保留最低叶的真实常数比率。在一个较大圆上控制全部高叶，在较小圆上取得奇零数，并使用长截断 $2^J-1$ 及其准确原物理权。这样没有沿用短截断的 $\beta_N$ 粗损失。结果给出新的实际有限费用，尤其 $2^m/(2^m-v)\ge4\cdot8^q$ 时，全部 $\delta$ 速率和全部保持真空的复 Schur 阻尼仍不能压住原根列。

## 1. 原参数与有效最低叶比率

使用 [R9](R9-radial-odometer-and-nilpotent-approximants.md)、[R13](R13-all-normalized-powers-and-binary-cluster-set.md) 的同一个原 Haar 尾
$C=A^{(m_0)}$、$a_j=\alpha_{m_0+j}$、$\beta_k=\|C^k\|$。取
$$
M=2^m,\quad m\ge1,\quad q\ge4,\quad J=m+q-1,\quad
\alpha=\frac2{q+2},
$$
$$
v=2r+1<M,\quad e=M-v,\quad
0<\delta\le1/2,\quad t=\log(1/\delta),\quad
b=1-\delta,\quad a=\delta/\beta_v.
$$
仍令
$$
\mathfrak F(z)=\alpha\sum_{j=m}^Jz^{2^j}/\beta_{2^j},
\quad F=\mathfrak F(C),\quad
Y=C^{r+1}(aI+bC^{-v}F)^{1/2}.
$$
$p$ 为同一个首一复多项式，次数 $d$，全部零点模不超过 $1/2$；记
$$
f(z)=p(\mathfrak F(z))\,z^{r+1}
(a+bz^{-v}\mathfrak F(z))^{1/2}.
\tag{1}
$$
$f(C)=p(F)Y$，根芽始终取正常数处的一支。

定义
$$
c=\alpha/\beta_M,\qquad
\lambda=\frac{bc}{a}
=\frac{b\alpha\beta_v}{\delta\beta_M},
\qquad
\omega=\frac{\log\lambda-\log16}{e},
\qquad W_0=16^{m_0},\quad V=W_0\,16^J.
\tag{2}
$$
本稿的有限假设是
$$
\boxed{q\ge d+4,\qquad
\omega\ge800\,W_0\,8^J.}
\tag{3}
$$
它特别保证 $\omega>0$。这是实际最低叶对常数项的比率，不是把 $\delta$ 单独换名后套用旧小常数定理。

沿用 [真实标量运输稿 §2](R267-appendix-actual-scalar-high-leaf-transport-and-all-rate-complex-schur-root-columns.md) 已从原权完整支付的
$$
w_j:=-\log\beta_{2^j}\le100\,W_0\,16^j,\qquad
-\log a_j\ge80\,W_0\,16^j\quad(m_0+j\ge3).
\tag{4}
$$

## 2. 较大圆上支付所有高叶

写
$$
\mathfrak F(z)=cz^M(1+\mathcal H(z)),\qquad
\mathcal H(z)=\sum_{j=m+1}^J
\frac{\beta_M}{\beta_{2^j}}\,z^{2^j-M}.
$$
取较大半径
$$
R=e^{-\omega/2}.
\tag{5}
$$
对 $j>m$，$2^j-M\ge2^{j-1}$。由 (3)–(4)，
$$
\begin{aligned}
\log\!\left(
\frac{\beta_M}{\beta_{2^j}}R^{2^j-M}
\right)
&\le100W_0\,16^j-\frac{\omega}{2}(2^j-M)\\
&\le100W_0\,16^j-200W_0\,2^{3J+j}\\
&\le-100W_0\,2^{3J+j}.
\end{aligned}
$$
因此
$$
\boxed{
\max_{|z|\le R}|\mathcal H(z)|
\le q\,e^{-100W_0\,2^{3J+m+1}}
\le\frac1{16(d+1)}=:\eta.
}
\tag{6}
$$
最后一步由 $J\ge q\ge d+4\ge4$ 直接支付；这个界保留全部实际高叶，没有截去末 carry。

此外 $\log c\le w_m\le100W_0\,16^m$，而
$\omega M/2\ge400W_0\,2^{3J+m}\ge400W_0\,16^m$。所以
$$
\max_{|z|=R}|\mathfrak F(z)|
\le2cR^M<1/4.
\tag{7}
$$

## 3. 较小圆的完整奇零数

令
$$
\rho_0=e^{-\omega},\qquad S=c\rho_0^M.
$$
在实区间 $[S,2S]$ 中选一点，离 $p$ 的全部 $d$ 个零点模至少
$S/[4(d+1)]$。这可行，因为相应坏区间的总长度小于 $S$。取 $\rho$ 满足
$$
c\rho^M\in[S,2S]
$$
且等于所选点。于是
$$
\rho_0\le\rho\le2^{1/M}\rho_0<R,\qquad
\tau_0:=\log(1/\rho)\ge\omega-\frac{\log2}{M}\ge\frac34\omega.
\tag{8}
$$
由 (6)，对 $|z|=\rho$，
$$
|p(\mathfrak F(z))|
\ge\left(\frac{S}{8(d+1)}\right)^d
\ge\left(\frac{c\rho^M}{16(d+1)}\right)^d.
\tag{9}
$$

考虑整个多项式
$$
Q(z)=z\,p(\mathfrak F(z))^2
\left[b\mathfrak F(z)+az^v\right]=f(z)^2
$$
的形式 Taylor 恒等式。$Q$ 在整个平面有定义；本节和下一节不要求根芽 $f$ 能在 $\rho$ 圆周上单值延拓。

由 $\lambda\rho^e\ge\lambda\rho_0^e=16$，
$$
|az^v|\le\frac1{16}bc\rho^M<|b\mathfrak F(z)|
\qquad(|z|=\rho).
$$
$\mathfrak F$ 与 $cz^M$ 在该圆内的零数相同，故
$b\mathfrak F+az^v$ 在圆内恰有 $M$ 个零，按重数计。
$p(\mathfrak F)^2$ 贡献偶数个零，且 (9) 保圆上无零；前面的 $z$ 再贡献一个。因此
$$
\boxed{Q\text{ 在 }|z|<\rho\text{ 内的零数为奇数。}}
\tag{10}
$$

记
$$
N=1+M(2d+1),\qquad
A_0=\frac{c^{2d+1}}
{2^{2d+2}[8(d+1)]^{2d}}.
$$
(9) 及 $b\ge1/2$ 给完整圆周下界
$$
\boxed{|Q(z)|\ge A_0\rho^N\qquad(|z|=\rho).}
\tag{11}
$$

## 4. 用外圆控制多项式尾，而非支付 $Q(1)$ 的高叶费用

在 $|z|=R$ 上，(7) 给 $|p(\mathfrak F(z))|\le1$。又
$$
\frac{aR^v}{bcR^M}
=\frac1{\lambda R^e}
=\frac{e^{-e\omega/2}}{16}\le\frac1{16}.
$$
所以
$$
\boxed{\max_{|z|=R}|Q(z)|\le3cR^{M+1}.}
\tag{12}
$$
这个是同一个完整多项式的 Cauchy 输入，不是将高位系数删除后的多项式。

取长截断
$$
T=2^J-1.
\tag{13}
$$
由 $q\ge d+4$、$M\ge2$，有
$$
T\ge4N.
\tag{14}
$$
例如 $2^{q-1}\ge2^{d+3}\ge8d+8>
8d+4+5/M$，即为 (14)。

由 (8)，$\rho/R<1/2$。因此 (12) 给
$$
\left|\sum_{k>T}Q_kz^k\right|
\le6cR^{M+1}(\rho/R)^{T+1}
\qquad(|z|=\rho).
$$
除以 (11) 后，其指数部分为
$$
-(T+1-N)\tau_0+(T-M)\omega/2
\le-\omega T/16,
$$
这里使用 (8)、(14)。另一方面，$c\ge\alpha$，所以
$$
\log(24c/A_0)\le10(q+2)^2\le16^J\le V.
$$
而 (3)、$J\ge4$ 给
$$
\omega T\ge750V.
\tag{15}
$$
于是
$$
\boxed{
\left|\sum_{k>T}Q_kz^k\right|
\le\frac14 A_0\rho^N
\qquad(|z|=\rho).
}
\tag{16}
$$

令 $f_T(z)=\sum_{k=0}^Tf_kz^k$，并记
$K_T=\max_{0\le k\le T}|f_k|$。因为 $f^2=Q$ 在 $0$ 的实际芽中成立，
$f_T^2-Q$ 的第 $0,\ldots,T$ 次系数全为 $0$。其由 $f_T^2$ 产生的高次尾在 $\rho$ 圆上不超过
$$
2(T+1)K_T^2\rho^{T+1}.
$$
如果
$$
K_T^2<
\frac{A_0}{8(T+1)}\,\rho^{-(T+1-N)},
$$
则这项与 (16) 之和严格小于 (11)。Rouché 定理迫使多项式平方 $f_T^2$ 的零数与 (10) 相同，矛盾。因此
$$
\boxed{
\log K_T\ge
\frac14\omega T+\frac12\log A_0-\frac12\log[8(T+1)].
}
\tag{17}
$$
(17) 不是固定参数 $\delta\to0$ 的断言；它是有限条件 (3) 下的同一原系数下界。

## 5. 原长截断恰在最高 carry 之前

这里不用一般的 $\beta_T\ge e^{-O(T^4)}$。由 (13) 的真实位置，
$$
\beta_T=\beta_{2^J}/a_J,
\qquad
\log\beta_T=-w_J-\log a_J\ge-20V.
\tag{18}
$$
$m_0+J\ge4$ 保 (4) 的下界适用。

又因 $d\le q-4$、$c\ge\alpha$，
$$
\frac12\log[8(T+1)]-\frac12\log A_0
\le10(J+2)^2\le16^J\le V.
$$
由 (17)–(18)，某个 $0\le k_*\le T$ 满足
$$
\begin{aligned}
\log(|f_{k_*}|\beta_{k_*})
&\ge\frac14\omega T-21V\\
&\ge\frac18\omega T+70V.
\end{aligned}
$$
所以
$$
\boxed{|f_{k_*}|\beta_{k_*}
\ge\exp(\omega T/8+70V).}
\tag{19}
$$
最后一步用了 (15)。真实最后一位 $a_J$ 的恢复是 (19) 的关键；短截断旧 $\beta_N$ 预算并没有被免费忽略。

## 6. 回到同一原根列的无穷尾

根芽的合法圆周仍取
$$
\tau=
\max_{m\le j\le J}
\frac{t+\log8+\log(\beta_v/\beta_{2^j})}{2^j-v},
\qquad \sigma=e^{-\tau}.
\tag{20}
$$
由 (6) 的逐项界，$j>m$ 时
$$
w_j-w_m\le\frac\omega2(2^j-M).
$$
结合 (2)，得到
$$
\tau\le\omega+\frac{\log[128/(b\alpha)]}{e}\le2\omega.
\tag{21}
$$
最后不等式由 $b\alpha\ge1/(q+2)$ 及 (3) 支付。这个圆周不同于 §3 的奇零数圆周，不能互换。

在 $\sigma$ 圆上，$\sigma^{-v}\mathfrak F(\sigma)\le a/4$，故同一根芽真实全纯，并有
$$
M_\sigma:=\max_{|z|=\sigma}|f(z)|
\le2\exp\bigl((d+1)(-\log\beta_v)\bigr).
$$
原四次幂费用给
$$
R(\sigma):=\sum_{k\ge0}\beta_k\sigma^{-k}
\le6\exp(2W_0^{-1/3}\tau^{4/3}).
$$

选择最小整数 $L\ge J+1$，使
$$
W_0\,16^L\ge
\log72+(d+1)(-\log\beta_v)
+2\omega+4W_0^{-1/3}(2\omega)^{4/3}+1.
\tag{22}
$$
[原物理柱及完整算子截断](R267-appendix-actual-dyadic-residue-tail-column-recovery-and-analytic-cutoff-cost.md) 因而给
$$
\|f(C)-f(C_L)\|\le
a_LM_\sigma\sigma^{-1}R(\sigma)^2\le e^{-1}.
$$
由于 $k_*\le T<2^L$，(19) 返回真实列为
$$
\boxed{
\|p(F)Y\Omega\|
\ge
\exp\left(\omega T/8+70V-\frac32L\log2\right)-e^{-1}.
}
\tag{23}
$$
全部原 carry 已进入 (22)，并未将有限头当成原列。

例如由 $-\log\beta_v\le100W_0\,16^m$ 可直接取
$$
L\le2J+6+\log_{16}(d+2)
+\frac43\log_{16}(\omega+2).
\tag{24}
$$
因为将 (22) 右端除以 $W_0$ 后，可上界为
$16^4(d+2)16^J(\omega+2)^{4/3}$。因此原尾恢复只付 $\omega$ 的对数费用，不能抵消 (23) 的线性 $\omega T$ 增益。

## 7. 任意同列 Schur 阻尼及一个不含 $\delta$ 的充分域

设 $g=pu$ 是原 Schur 分解，$p$ 收集全部模不超过 $1/2$ 的零点，$\mathcal M(g)$ 为原质量。由 [混合头尾的实际逆费用](R267-appendix-hybrid-head-tail-truncation-and-linear-log-inverse-cost.md)，
$$
\boxed{
\|g(F)Y\Omega\|
\ge4^{-H}e^{-8\mathcal M(g)}
\left[
e^{\omega T/8+70V-(3/2)L\log2}-e^{-1}
\right],\qquad H\le2q.
}
\tag{25}
$$
若 $q\to\infty$、$g(F)\Omega\to\Omega$，则原 Poisson 定理给
$d=o(\sqrt q)$、$\mathcal M(g)=o(\sqrt q)$。只要 (3) 的第二条件最终成立，第一条件也自动成立；(24)–(25) 便给
$$
\boxed{\|g(F)Y\Omega\|\longrightarrow\infty.}
\tag{26}
$$
不要求 $\delta$ 的任何速度关系。

还有一个简明的、对全部 $\delta\in(0,1/2]$ 一致的充分条件：
$$
\boxed{\frac{2^m}{2^m-v}\ge4\cdot8^q.}
\tag{27}
$$
确切地，$e=M-v$ 的原反转给
$$
w_m-(-\log\beta_v)
=-\log a_m-\log\beta_{e-1}\ge-\log a_m.
$$
(27) 保 $m\ge3q+2$，故对充分大 $q$，
$$
\omega
\ge\frac{80\,16^{m_0+m}-\log[16(q+2)]}{e}
\ge40\,16^{m_0}\frac{M^4}{e}
\ge1280\,16^{m_0}8^J.
$$
这严格支付 (3)，且整个推导只用了 $t\ge0$。

## 8. 与已刊范围的接缝及未付输入

本稿付清了最低叶比率足够大时的原单列来源。其改进由三个同源步骤构成：较大圆上的全部高叶控制、较小圆上的奇零数、以及 $2^J-1$ 的准确物理权；不存在自由参数系数到实际点的跳步。

与 [第一次缺位标量运输](R267-appendix-actual-scalar-high-leaf-transport-and-all-rate-complex-schur-root-columns.md) 和 [根级数第二阶精确系数](R267-appendix-exact-second-root-order-coefficient-and-unrestricted-head-schur-range.md) 合并后，任何尚未排除的有界列子序列必须同时避开三种真实费用。特别它只能靠近 $m/q=3$，且满足
$e<2^{d+4}$；若还满足 (27)，仍由本稿排掉。本文不把这些必要边界当成存在性证据，也不宣称它们已覆盖全部参数。

其他真实平方因子、非 Schur 阻尼、任意平坦分母下的平方分子及普通 ISP 仍未完成，继续工作的目标是这些原输入。
