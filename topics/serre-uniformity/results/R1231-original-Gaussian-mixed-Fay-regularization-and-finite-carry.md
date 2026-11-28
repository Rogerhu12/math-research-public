# R1231：原 Gaussian mixed Fay 的整化与有限 carry

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；o2_high_coefficient / root。

**已证明。** 在 [R1228](R1228-original-Gaussian-complete-Fay-high-boundary.md) 的完整原 Fay 边界上，二项式 $\binom{2p+1}{p}$ 的一次 $p$ 修正乘真实 gauge 极，产生不能删除的有限项 $4(\eta^{p+1}-\eta'^{p+1})$。本篇给出指定 balanced 系数的准确整化公式，不把整化后的 mixed Fay 项、低核边界或 principal 差设为零。

## 1. 原源和指定系数

保持 $p\equiv3\pmod4$、$p>37$、原 Gaussian 模型 $y^2=x^3+ax$，以及原 $\beta=-\delta\in\mathbb F_p^\times$。所有特征零式使用 R1179/R1228 的同一个 sigma、原形式参数、整提升及实际标签。置
$$
K(T,U)=\frac{\sigma(T+U)}{\sigma(T)\sigma(U)},\qquad
g(T,U)=\cosh(\eta TU)-\cosh(\eta'TU),\qquad
\Delta=gK.
\tag{FC.1}
$$
令 $K_j,\Delta_j$ 表示总次数 $j$ 的齐次层。沿用 R1179 (CD.1)、(CD.15)–(CD.16) 及 R1228 (FB.2)–(FB.4) 的同一系数
$$
\mathfrak c_s=[T^{p-s}U^s]K_p,\qquad
d_s=[T^{p-s}U^s]\Delta_p,\qquad
I=\sum_{s=2}^{p-2}\mathfrak c_s d_s,
$$
$$
B=[T^{p+1}U^p]\Delta_{2p+1},\qquad
\ell=\frac{\eta^{p+1}-\eta'^{p+1}}{(p+1)!},\qquad
\widehat B=B-\ell.
\tag{FC.2}
$$
内部 $\mathfrak c_s,d_s$ 均整，$d_s=d_{p-s}$，并且
$d_0=d_1=d_{p-1}=d_p=0$。$B$ 本身一般有一个真实 $p$-极；R1228 证明 $\widehat B$ 整，并给出其包含全部低卷积和 principal 列的准确约化。

用总 Euler 算子定义
$$
E=T\partial_T+U\partial_U,\qquad
\binom Ep=\frac{E(E-1)\cdots(E-p+1)}{p!},
$$
$$
S=[T^pU^p]\left(\binom Ep K\right)
                     \left(\binom Ep\Delta\right),
\qquad b_p=\binom{2p+1}{p}.
\tag{FC.3}
$$
该算子先在特征零作用于完整 Laurent 源；它在次数 $j$ 的层上乘整数 $\binom jp$。这里不把 $1/p!$ 解释为有限域中的一个逆。

## 2. 完整 Euler 读取与唯一负层

$\Delta$ 从总次数 $3$ 开始，$K$ 的唯一负层为
$K_{-1}=T^{-1}+U^{-1}$。若两个所选层都非负且两个二项式都非零，则其次数各至少为 $p$；在总次数 $2p$ 只能为 $(p,p)$。唯一额外组合是 $(-1,2p+1)$，其中 $\binom{-1}{p}=-1$。因此 R1228 (FB.18) 的准确特征零式为
$$
[\deg2p]\left(\binom Ep K\right)
                     \left(\binom Ep\Delta\right)
=K_p\Delta_p-b_pK_{-1}\Delta_{2p+1}.
\tag{FC.4}
$$
取 balanced 系数时，第一项因对称性等于 $I$；缺席的四个端点确由 $d_s=0$ 排除，故没有乘到 $K_p$ 的非整端点。第二项由 $T\leftrightarrow U$ 对称性恰为 $2B$。得到
$$
\boxed{\quad S=I-2b_p B.\quad}
\tag{FC.5}
$$
这个式子尚不能逐项模 $p$ 读取：$S$ 和 $B$ 都可能有极。

## 3. 二项式的一次 p 修正

直接在 $\mathbb Z_{(p)}$ 中计算
$$
\binom{2p}{p}
=2\prod_{j=1}^{p-1}\left(1+\frac pj\right)
\equiv2+2p\sum_{j=1}^{p-1}\frac1j
\equiv2\pmod{p^2}.
$$
最后一步只用有限域中倒数重排使该和为零，不需要更高精度的二项式定理。故
$$
b_p=\frac{2p+1}{p+1}\binom{2p}{p}
\equiv2+2p\pmod{p^2}.
\tag{FC.6}
$$
另一方面 Wilson 公式给
$$
p\ell
=\frac{\eta^{p+1}-\eta'^{p+1}}{(p+1)(p-1)!}
\equiv-(\eta^{p+1}-\eta'^{p+1})\pmod p.
\tag{FC.7}
$$
这里 $\eta,\eta'$ 保持实际标签的原系数域。没有未经证明就将 $\eta^{p+1}$ 换成 $\eta^2$，也没有为两点分别更换 root 相位。

## 4. 实际整化与准确有限项

定义
$$
S_{\rm reg}=S+4\ell.
\tag{FC.8}
$$
将 $B=\widehat B+\ell$ 代入 (FC.5)，在特征零先得到
$$
S_{\rm reg}
=I-2b_p\widehat B+(4-2b_p)\ell.
\tag{FC.9}
$$
$I,\widehat B$ 整，$4-2b_p\in p\mathbb Z_{(p)}$，而 $p\ell$ 整，因此 $S_{\rm reg}$ 确整。此后才可使用 (FC.6)–(FC.7)，得
$$
\boxed{\quad
S_{\rm reg}
\equiv I-4\widehat B
       +4(\eta^{p+1}-\eta'^{p+1})\pmod p.
\quad}
\tag{FC.10}
$$
若在 (FC.5) 中先把 $b_p$ 约成 $2$，会遗漏最后一项：其来源准确是
$(4-2b_p)\ell\equiv-4p\ell$，而非一个可由极阶界删除的余项。

本节的整化选的是显示的 $S+4\ell$。若改为 $S+2b_p\ell$，当然得到另一个整量 $I-2b_p\widehat B$；两者模 $p$ 恰差 (FC.10) 的有限项。后继必须保留实际选择，不能在两个整化之间默换。

## 5. 对原 mask 的准确范围

在 (FC.10) 中代入 R1228 (FB.5) 或 (FB.17) 时，必须保留其完整 $B_{\rm lo}$、内部奇列和原 principal 差。R1179 (CD.15)–(CD.16) 仍是全部实际观察条件；它们不允许把 $I$ 整体设零。§15 支付 principal 的理论常数，也没有支付 principal 的差分观测。

因此 (FC.10) 尚不宣称 $S_{\rm reg}=0$，不将显示的 $4(\eta^{p+1}-\eta'^{p+1})$ 单独称为整个表达式的单位。下一步仍须在同一个 mixed Fay 源中读取 $S_{\rm reg}$，并把原低行出现 mask、principal 差及跨次数项一起处理。

来源为 [R1179](R1179-original-Gaussian-CM-norm-and-middle-Tate-moments.md) §§14–15 的完整原常数与实际 mask，以及 [R1228](R1228-original-Gaussian-complete-Fay-high-boundary.md) (FB.1)–(FB.18) 的完整高边界与真实 gauge 极。全文为纸面证明，没有数学程序执行。root 独立核对了 (FC.5)–(FC.10) 的整化次序、二项式精度和 $+4$ 的符号；本篇不增加新的观测或最终排除声明。
