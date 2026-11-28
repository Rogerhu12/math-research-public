# R1228：原 Gaussian 完整 Fay 高边界与不可删除的 gauge 极

本篇按根 README8 独立登记新结论。所有 CD.1–CD.16、PA.1 等原标签均指 [R1179 §§14–15](R1179-original-Gaussian-CM-norm-and-middle-Tate-moments.md) 的原完整 Appell/CM/Tate 来源；下文 FB.1–FB.18 是本篇的新公式。原 $\sigma,\zeta,x,y,G_M$ 与有限形式坐标保持该文同一规范。

## 结论与范围

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；o2_high_coefficient。

**已证明。** 本节计算原 mixed Fay 源在总次数 $2p+1$ 的完整指定边界。先减去一个真实的 gauge $p$-极，余项才为整；其约化包含全部内部奇列、原 principal 列和一个由 $G_{2p-2}$ 给出的单位倍二次差。这里不给这些项另添消失条件，也不把此边界的精确式称为 actual-mask 共同纤维排除。

## 1. 同一完整核、低核与真实极

仍取 $p\equiv3\pmod4$、$p>37$，原 Gaussian 模型为
$$
E_a:y^2=x^3+ax,\qquad a\in\mathbb F_p^\times,
\qquad\beta=-\delta\in\mathbb F_p^\times.
$$
所有特征零系数均在原同一个整提升、同一个有限形式参数和同一个 sigma 规范中读取。记
$$
K(T,U)=\frac{\sigma(T+U)}{\sigma(T)\sigma(U)},\qquad
g(T,U)=\cosh(\eta TU)-\cosh(\eta'TU).
\tag{FB.1}
$$
这里 $\eta,\eta'$ 是原两点标签的整提升。令 $K_{\rm lo}$ 为仅保留
$\log(\sigma(T)/T)$ 中 $G_4,\ldots,G_{p-3}$ 后重新取**完整指数**所得的核。因而它保留所需次数内的全部低卷积，不是把 sigma 的对数截断直接当作核。另置
$$
g_{<p}(T,U)=
\sum_{\substack{2\le h\le p-1\\h\ {\rm even}}}
\frac{\eta^h-\eta'^h}{h!}(TU)^h,
\qquad
d_s=[T^{p-s}U^s](gK)_p.
\tag{FB.2}
$$
下标 $p$ 表示总次数 $p$。由原 centered 差和 Gaussian 对称性，
$$
d_s=d_{p-s},\qquad
d_0=d_1=d_{p-1}=d_p=0.
\tag{FB.3}
$$
它们就是 (CD.15)–(CD.16) 中的同一差分系数，没有增加观察量。

定义
$$
\begin{aligned}
B&=[T^{p+1}U^p]gK,\\
\ell&=\frac{\eta^{p+1}-\eta'^{p+1}}{(p+1)!},\\
\widehat B&=B-\ell,\\
B_{\rm lo}&=[T^{p+1}U^p]g_{<p}K_{\rm lo}.
\end{aligned}
\tag{FB.4}
$$
$B$ 一般带有真实的 $p$-极，不能先写 $B\bmod p$。本节的整量是 $\widehat B$；准确结论为
$$
\boxed{\quad
\widehat B\equiv B_{\rm lo}
+2\beta\sum_{\substack{3\le s\le p-2\\s\ {\rm odd}}}
 \frac{d_s}{s(s^2-1)}
-\frac{a(\eta^2-\eta'^2)}{12\beta^2}
\pmod p.
\quad}
\tag{FB.5}
$$
此和包括 $s=(p-1)/2$。其分母在显示范围内全为 $p$-单位。

## 2. 先支付完整截断与整性

原共同 $\tau$ 窗口以及 Laurent 系数比较给：在 $M\le2p-2$ 的所需 Gaussian 权上，$(M-1)G_M$ 为整。此范围内唯一可能非整的 $G_M$ 是 $G_{p+1}$，且
$$
pG_{p+1}\equiv\beta\pmod p.
\tag{FB.6}
$$
共同坐标的首非整失真从 $p^2-p-1$ 才开始，严格高于这里所需的次数。这里消费的是先在共同坐标内相消的完整 Appell/Laurent 恒等式，不把高极单项分别换元。

低 sigma 对数从次数 $4$ 开始。直到总次数 $2p+2$，指数展开所需的阶乘最大不超过 $((p+1)/2)!$；因此所需的 $K_{\rm lo}$ 系数全整。又因 $g$ 从总次数 $4$ 开始，两个高对数因子，或一个权为 $2p+2$ 的对数因子，都不能进入目标总次数 $2p+1$。在高对数部分，本节只需保留一次插入。

对 gauge 本身，唯一可能进入目标而含非单位阶乘的项是 $h=p+1$。它必须乘核的主部
$$
K_{-1}=T^{-1}+U^{-1}.
$$
其中 $U^{-1}$ 对 $[T^{p+1}U^p]$ 的贡献恰为 $\ell$；另一项落在转置的双次数。所有 $h>p+1$ 的 gauge 项均过界。所以必须先按 (FB.4) 减去 $\ell$，随后才能将 $g$ 换为 $g_{<p}$。

## 3. 唯一非整 sigma 输入的全部内部贡献

在特征零中保持完整式
$$
\frac{(T+U)^{p+1}-T^{p+1}-U^{p+1}}{p+1}
=T^pU+TU^p+p\widehat A(T,U).
\tag{FB.7}
$$
内部二项式系数给
$$
\widehat A\equiv
\sum_{j=2}^{p-1}
\frac{(-1)^j}{j(j-1)}T^jU^{p+1-j}
\pmod p.
\tag{FB.8}
$$
因 sigma 对数的符号为
$-G_{p+1}\{(T+U)^{p+1}-T^{p+1}-U^{p+1}\}/(p+1)$，端点 $T^pU$、$TU^p$ 乘 $g_{<p}K_{\rm lo}$ 后不能落入指定双次数：后者每个坐标的最低指数为 $1$，而出现坐标 $1$ 时另一坐标至少为 $2$；目标所要求的另一组合不存在。这里使用实际双次数支持，不只使用总次数。

内部的 $-pG_{p+1}\widehat A$ 则完整给
$$
\beta\sum_{s=2}^{p-2}
\frac{(-1)^sd_s}{s(s+1)}.
\tag{FB.9}
$$
在这一步余下的核总次数恰为 $p$，高对数不能再进入，故所读 $d_s$ 确是 (FB.2) 的原完整差，而不是新的低核差。按 $s\leftrightarrow p-s$ 配对，并使用 (FB.3)，(FB.9) 等于
$$
2\beta\sum_{\substack{3\le s\le p-2\\s\ {\rm odd}}}
\frac{d_s}{s(s^2-1)}.
\tag{FB.10}
$$
因此原 principal 内部列与其他奇列一起保留，没有被二项式的 $p$ 因子抹去。

## 4. 其余高输入的唯一 Lucas 例外

其他可能的高权写为 $M=p+q$，其中
$5\le q\le p-2$、$q\equiv1\pmod4$；这些 $G_M$ 都整。
Lucas 的两位公式给
$$
\binom{p+q}{j}\not\equiv0\pmod p
\quad\Longrightarrow\quad
j\le q\ \text{或}\ j\ge p.
\tag{FB.11}
$$
$g_{<p}$ 的两个指数都至少为 $2$。故 $j\le q$ 的所有项均被目标 $U$ 次数排除；$j\ge p$ 时，$K_{\rm lo}$ 的全部正规项和主部 $1/U$ 也被目标 $T$ 次数排除。唯一能达到双次数 $(p+1,p)$ 的组合为
$$
K_{\rm lo}\text{ 中的 }1/T,\qquad
j=p,\qquad h=2,\qquad q=p-2.
\tag{FB.12}
$$
这正是 $G_{2p-2}$ 的项。其符号和倍数为
$$
\frac{G_{2p-2}}4(\eta^2-\eta'^2).
\tag{FB.13}
$$

它的实际数值可直接由 (CD.9) 的 $j=3$ 原源读取。保完整 Appell 多项式
$$
C_3=\zeta^3-3x\zeta-2y,\qquad
C_3^{\rm F}(\Psi)=6\beta^2D^{p-4}x.
\tag{FB.14}
$$
在原 $v$ 坐标，$C_3$ 的 $v$ 系数为 $a$。共同 $\tau$ 展开使 (FB.14) 左边的 $v^p$ 系数恰为 $a$；其他 Appell 位移项不进入这一双重边界。右边原 $x$ 的 $v^{2p-4}$ 系数为 $(2p-3)G_{2p-2}$，而下降积
$(p-4)!\equiv1/6$，所以
$$
[v^p]D^{p-4}x=-\frac12G_{2p-2}.
$$
于是
$$
\boxed{\quad G_{2p-2}=-\frac{a}{3\beta^2}.\quad}
\tag{FB.15}
$$
此读取严格落在已付的共同敏感度界内；不需要越界相乘高极的 $\Psi$ 单项。将 (FB.15) 代入 (FB.13)，连同 (FB.10)，即得 (FB.5)；同时各项的整性证明 $\widehat B$ 确整。

## 5. 与原全对角常数的准确关系

令 $\mathfrak c_s$ 为 (CD.1)、(PA.1) 的原完整常数，另令
$$
\mathfrak c_s^{\rm lo}
=[T^{p-s}U^s](K_{\rm lo})_p.
$$
同一个 $G_{p+1}$ 插入乘 $K_{-1}$，完整二项式计算给
$$
\boxed{\quad
\mathfrak c_s-\mathfrak c_s^{\rm lo}
=-\frac{2\beta(-1)^s}{s(s^2-1)},
\qquad2\le s\le p-2.
\quad}
\tag{FB.16}
$$
特别两列边界的处理与 (CD.12) 相同；这里没有把低核常数认作原完整常数。由对称性，(FB.5) 等价于
$$
\boxed{\quad
\widehat B-B_{\rm lo}
=\frac12\sum_{s=2}^{p-2}
 (\mathfrak c_s-\mathfrak c_s^{\rm lo})d_s
-\frac{a(\eta^2-\eta'^2)}{12\beta^2}
\pmod p.
\quad}
\tag{FB.17}
$$
所有 $\mathfrak c_s$ 已由 R1179 §§14–15 支付；然而原 principal 差 $d_{(p-1)/2}$ 仍没有观测，(CD.16) 的低角色出现 mask 仍须保留。式 (FB.17) 没有给 $B_{\rm lo}$、$\widehat B$ 或整个求和额外赋零。

最后，若用总 Euler 算子
$E=T\partial_T+U\partial_U$ 抽取 full Fay 的总 $p$ 层，必须保留完整特征零等式
$$
[\deg2p]\bigl(\tbinom Ep K\bigr)
                 \bigl(\tbinom Ep\Delta\bigr)
=K_p\Delta_p-\binom{2p+1}{p}K_{-1}\Delta_{2p+1}.
\tag{FB.18}
$$
这里 $\Delta=gK$，首总次数为 $3$。唯一负层为 $K_{-1}$，且
$\binom{-1}{p}=-1$；须在相消后才约化整数
$\binom{2p+1}{p}$。本节支付的是这一指定高边界的原源、完整低卷积和真实 gauge 极的减法；其余 mixed Fay 跨次数项及 actual-mask 余核仍是后继问题。

本节全为纸面证明，没有数学程序执行。o1_theta 的独立窄核确认了 (FB.9)–(FB.10) 的正号、(FB.12) 的唯一 Lucas 例外、(FB.15) 的下降积与全部 principal/pole 保留；本节不把此核验扩大为共同纤维的非零结论。
