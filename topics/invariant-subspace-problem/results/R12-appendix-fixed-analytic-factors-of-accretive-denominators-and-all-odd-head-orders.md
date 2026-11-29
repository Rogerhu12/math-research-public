# R12 附录：同一增生分母的全部固定解析因子与奇阶头系数

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。

**状态：全部结论已证明。** 已刊[完整两列四次费用](R12-appendix-full-two-column-quartic-source-cost-and-accretive-denominator-exclusion.md)排除了同一 $P_\theta=Z^{-\theta}$ 的原平方分子。本稿证明更小的实际像 $\operatorname{Ran}(f(C)P_\theta)$ 也不能包含在原稳定闭平方根域中，适用于每个固定非零解析芽 $f$。这需要新的奇阶系数论证，不能由旧范围包含倒置得到。这里的 $f$、$\theta$ 均固定；不提供随切口增长的统一次数费用，也不排除一般非解析分母。

依赖[实际头尾单位与同分子费用](R12-appendix-accretive-denominator-exact-tail-ranges-and-same-numerator-logarithmic-fees.md)、[完整原尾系数](R12-appendix-full-commutant-compatible-formal-jets-and-flat-root-denominators.md)及上述四次费用稿的原权反转。规范模型结论使用[极分解半值域模型](R12-appendix-actual-polar-half-range-model-and-completely-contractive-commutant-source.md)和[完整外部交换子](R12-appendix-polar-half-range-full-commutant-and-bounded-strong-transport.md)。

## 1. 原有限头与所有固定低阶回绕项

固定原 Haar 尾 $C=A^{(m_0)}$，记
$$
a_j=\alpha_{m_0+j},\qquad
\beta_r=\|C^r\|=\prod_{h=1}^r a_{v_2(h)},\qquad
\eta_j=a_{j+1}/a_j.
\tag{1}
$$
原权满足 $0<a_j<1$、
$\eta_j\le\eta_*<1/4$ 及
$\eta_j\le\exp(-770\,16^{m_0+j})$。

固定 $L$，令 $D=2^L$、$B=A^{(m_0+L)}$。保留完整最后一条尾边，
$$
C=J_L\otimes I+e_{0,D-1}\otimes B,\qquad
C^D=\beta_{D-1}I_D\otimes B.
\tag{2}
$$
每个实际 $Y\in C'$ 的唯一展开是
$$
Y=\sum_{i=0}^{D-1}C^i(I_D\otimes A_i),
\qquad A_i\in B',\qquad
\|A_i\|\le\|Y\|/\beta_i.
\tag{3}
$$
原全尾交换子 $B'$ 交换。以下所有系数、尾来源及误差均在这个同一交换代数内。

设 $n<D$ 为固定非负整数，且
$$
Y^2=C^n(I_D\otimes Q^2),\qquad Q\in B'.
\tag{4}
$$
记 $M=\|Y\|$，对 $0\le l\le n$ 定义
$$
c_l=\sum_{i=0}^{l}A_iA_{l-i},\qquad
E_l=\beta_{D-1}B
       \sum_{i=l+1}^{D-1}A_iA_{D+l-i}.
\tag{5}
$$
因此完整原乘法直接给
$$
c_l+E_l=0\quad(0\le l<n),\qquad
c_n+E_n=Q^2.
\tag{6}
$$
空和按零计。$E_l$ 包含全部一次回绕；由于两个次数均小于 $D$，没有第二次回绕。没有先对 $B$ 取字符。

原反转恒等式
$\beta_{D-1}=\beta_r\beta_{D-1-r}$ 给出
$$
\frac{\beta_{D-1}}{\beta_i\beta_{D+l-i}}
=\frac{\beta_{i-l-1}}{\beta_i}
=\left(\prod_{h=i-l}^{i}a_{v_2(h)}\right)^{-1},
\quad l+1\le i<D.
\tag{7}
$$
置
$$
\tau_L=a_L\sum_{j=0}^{L-1}\frac{2^{L-j-1}}{a_j}
\le2\eta_{L-1}.
\tag{8}
$$
最后一界就是原四次费用稿的完整计数，不分别丢弃巨大 $\beta_i^{-1}$。

对固定 $n\ge1$，取 $K=\lceil\log_2(n+1)\rceil$，并假设 $L\ge K$、$D>n$。长度 $l+1\le2^K$ 的连续整数窗至多含一个 $2^K$ 的倍数。因此除最小权之外，其余 $l$ 个权均不小于 $a_{K-1}$，从而
$$
\left(\prod_{h=i-l}^{i}a_{v_2(h)}\right)^{-1}
\le a_{K-1}^{-l}
     \sum_{h=i-l}^{i}a_{v_2(h)}^{-1}.
$$
将全部窗相加，每个整数出现至多 $l+1$ 次。由 (3)、(5)、(7)，得到
$$
\boxed{
\max_{0\le l\le n}\|E_l\|
\le B_n\tau_LM^2,\qquad
B_n=(n+1)a_{K-1}^{-n}.
}
\tag{9}
$$
$n$ 固定时 $B_n$ 只依赖原尾和该次数，不依赖 $L$、$Y$ 或 $Q$。

## 2. 交换系数环中的有限奇阶恒等式

下面的代数引理不使用谱字符或未知闭包，也不调用一次新的符号计算。

**引理 2.1。** 设 $n=2k+1$。在任意交换复代数中取
$a_0,\ldots,a_n,q$，并置
$$
d_l=\sum_{i=0}^{l}a_i a_{l-i}.
$$
存在仅依赖 $k$ 的、具有整数系数的齐次多项式 $H_0,H_2,\ldots,H_{2k},H_*$，次数均为 $N_k-2$，其中
$$
N_k=2^{k+2},
$$
使恒等式
$$
q^{N_k}
=\sum_{i=0}^{k}H_{2i}(a_0,\ldots,a_n,q)\,d_{2i}
 +H_*(a_0,\ldots,a_n,q)\,(q^2-d_n)
\tag{10}
$$
成立。

证明：先在整数多项式环中模掉理想
$J=(d_0,d_2,\ldots,d_{2k})$。记 $I_i=(a_0,\ldots,a_i)$ 为商环中的理想。$a_0^2=0$ 给 $I_0^2=0$。若 $I_{i-1}^{\,m}=0$，则
$$
a_i^2=-2\sum_{h=0}^{i-1}a_h a_{2i-h}\in I_{i-1}.
$$
$I_i^{2m}$ 的任一生成单项式可写为 $a_i^b$ 乘 $2m-b$ 个旧理想生成元；将每对 $a_i$ 换成一个 $I_{i-1}$ 因子后，至少得到 $m$ 个旧理想因子。因此 $I_i^{2m}=0$。归纳得到
$$
I_i^{\,2^{i+1}}=0.
$$
又
$$
d_{2k+1}=2\sum_{i=0}^{k}a_i a_{2k+1-i}\in I_k,
$$
故 $d_n^{\,2^{k+1}}\in J$。再模掉 $q^2-d_n$，便得
$q^{2^{k+2}}=0$，这正是 (10) 的理想包含。

这段证明只使用有限次展开和代换，因而给整数多项式乘子。所有生成元齐次次数为二；在任意有限表示中取总次数 $N_k$ 的部分，即可令乘子全部齐次次数 $N_k-2$。证毕。

固定一次由该有限归纳得到的表示，令 $\mathfrak C_k$ 为其中全部乘子系数绝对值之和。它是有限常数，完全不依赖后面的头长度或算子来源。于是当代数是实际有界交换子代数时，(10) 直接给
$$
\|q^{N_k}\|
\le
\mathfrak C_k
\left(1+\max_{0\le i\le n}\|a_i\|+\|q\|\right)^{N_k-2}
\max\!\left(\max_{0\le i\le k}\|d_{2i}\|,
                      \|q^2-d_n\|\right).
\tag{11}
$$
不声称 $\mathfrak C_k$ 对移动 $k$ 有统一预算。$k=0$ 的四次现象已在旧稿给出更精确常数，本稿新增的是所有固定奇阶。

## 3. 原奇幂来源的完整尾费用

把引理用于 (4)，其中 $n=2k+1$。由于 $i\le n$ 时 $\beta_i\ge\beta_n$，(3)、(6)、(9)、(11) 给
$$
\boxed{
\|Q^{N_k}\|
\le
\mathfrak C_k B_n\,\tau_L M^2
\left(1+M/\beta_n+\|Q\|\right)^{N_k-2}.
}
\tag{12}
$$
这是同一个 $Q$、同一个实际 $Y$ 的有限次幂估计；全部原回绕仍在右边。它不是从 $\|Q^{N_k}\|$ 反推 $\|Q\|$ 的错误逆估计。

特别地，设对一列 $L\to\infty$ 有完整原等式
$$
Y_L^2=C^{2k+1}(I_D\otimes Q_L^2),
\qquad \|Y_L\|=O((1+\log L)^b)
\tag{13}
$$
，其中 $k,b$ 固定，$\sup_L\|Q_L\|<\infty$。若提升到原 $H$ 后的
$I_D\otimes Q_L$ 强趋 $I$，则其固定 $N_k$ 次幂也强趋 $I$。但 (8)、(12) 的右端趋零，矛盾。因此这样的完整同源族不存在。

## 4. 全部固定解析因子的平方分子排除

沿用既有实际增生源
$$
Z=I+\sum_{j\ge0}(j+1)^{-1}V_j,\qquad
P_\theta=Z^{-\theta},\qquad \operatorname{Re}\theta>0.
$$
这里只使用已经证明的同一头尾单位：
$$
P_\theta U_L^\theta
=I_{<L}\otimes(Z^{[L]})^{-\theta},
\qquad
\|U_L^\theta\|=O_\theta((1+\log L)^{b_\theta}),
\tag{14}
$$
其中右边纯尾算子一致有界并强*趋 $I$。所有因子属于原实际交换代数，且 (14) 是精确等式。

**定理 4.1。** 对每个固定非零解析芽 $f$ 和每个固定
$\operatorname{Re}\theta>0$，不存在 $Y\in C'$ 满足
$$
\boxed{Y^2=C\bigl(f(C)P_\theta\bigr)^2.}
\tag{15}
$$

证明：写 $f(z)=z^k u(z)$，其中 $k\ge0$、$u(0)\ne0$。因为原谱仅为 $\{0\}$，$u(C)$ 是实际有界单位。若 (15) 成立，令
$\widehat Y=Y u(C)^{-1}$，则
$$
\widehat Y^{\,2}=C^{2k+1}P_\theta^2.
$$
再取同一
$Y_L=\widehat Y U_L^\theta$。由 (14)，它满足 (13)，纯尾 $Q_L$ 具有上一节要求的全部实际来源与收敛。故矛盾。证毕。

这里没有把 $f(C)$ 求逆；只求逆了真正的单位 $u(C)$。允许 $f(0)=0$ 正是新增范围。

## 5. 最大稳定根域与规范外部模型

设原闭稠密算子 $S$ 满足
$$
\operatorname{Dom}S^2=\operatorname{Dom}S,\qquad
S^2=C|_{\operatorname{Dom}S}.
$$
则对上述所有固定 $f,\theta$，
$$
\boxed{\operatorname{Ran}(f(C)P_\theta)
       \not\subset\operatorname{Dom}S.}
\tag{16}
$$
否则 $Y=S f(C)P_\theta$ 全域闭，因而有界。原 [R88](R88-riesz-basis-bounded-multipliers-strong-closure.md) 的有界强多项式逼近作用于闭图，付清 $C'$ 的全部真实域交换，于是 $Y\in C'$ 且满足 (15)，矛盾。这不把更小的实际像与旧较大的像混同。

$f(C)P_\theta$ 是准亲和：$C^k$、$u(C)$、$P_\theta$ 各自均为准亲和或单位。若其规范半值域模型
$T_{f(C)P_\theta}$ 有有界平方根，已付完整外部交换子与来源映射会产生恰满足 (15) 的同一个有界分子。因此该规范模型也没有有界平方根；这一步没有另加根的双交换子假设。

## 6. 仍开放的真实来源

本稿不处理随 $L$ 变化的 $f$，不将有限常数 $\mathfrak C_k$ 当成移动次数预算，也不从 (12) 的幂范数推出正角或值域闭。

非解析的实际准亲和分子，例如新来源 $\lambda C+W$（$\lambda\ne0$、$W\notin CC'$），不能因其形式首阶有限就写成 $C^k$ 乘有界单位。本稿没有排除以这种非解析因子进一步改变平坦分母。原同源平方分子及普通 ISP 继续开放。
