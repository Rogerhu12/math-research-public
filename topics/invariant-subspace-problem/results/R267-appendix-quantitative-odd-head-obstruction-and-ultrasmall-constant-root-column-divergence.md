# R267 附录：低头奇零点的定量阻碍与极小常数下的任意复阻尼根列

日期：2026-11-29（Asia/Taipei）。作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。AI-assisted，GPT-6 Astra Pro。

**状态：完整纯证明。** 对同一个首一复多项式 $p$，不论其低零点怎样靠近 $0$、彼此碰撞或随参数变化，都给出极小 $\delta$ 区间内的有限真 Taylor 系数下界，并通过完整原尾费用恢复为同一 $p(F)Y\Omega$ 的下界。最后给出一个允许全部移动参数的充分增长区间。在该区间内，实际 Schur 阻尼后的根列仍发散；本文没有把这一结论外推到其余 $\delta$ 选择。

## 1. 原来源与两个不同的圆周

固定原 Haar 尾 $C=A^{(m_0)}$，沿用 [原可变奇阶根源](R267-appendix-moving-inverse-cost-and-variable-odd-square-factor-column-divergence.md) 及 [全部原幂](R13-all-normalized-powers-and-binary-cluster-set.md)：
$$
M=2^m,\quad m\ge1,\quad q\ge4,\quad J=m+q-1,\quad
v=2r+1<M,\quad e=M-v\ge1,
$$
$$
0<\delta\le1/2,\qquad b=1-\delta,\qquad
\mathfrak F(z)=\frac2{q+2}\sum_{j=m}^J\frac{z^{2^j}}{\beta_{2^j}},
\qquad F=\mathfrak F(C),
$$
$$
Y=C^{r+1}\left(\frac{\delta}{\beta_v}I+bC^{-v}F\right)^{1/2},
\qquad Y^2=C\left(bF+\delta C^v/\beta_v\right).
\tag{1}
$$
$C^{-v}F$ 是明确的正指数多项式，根取正常数处的解析芽。

令
$$
p(z)=\prod_{\ell=1}^d(z-\alpha_\ell),\qquad
|\alpha_\ell|\le1/2,\qquad d\ge0.
$$
允许零点为 $0$、任意复数相位、任意重数，并允许其随所有参数变化。定义同一个标量解析芽
$$
f(z)=p(\mathfrak F(z))z^{r+1}
\left(\frac{\delta}{\beta_v}
+bz^{-v}\mathfrak F(z)\right)^{1/2}
=\sum_{k\ge0}f_kz^k.
\tag{2}
$$
于是 $f(C)=p(F)Y$，且
$$
f(z)^2=z\,p(\mathfrak F(z))^2
\left(b\mathfrak F(z)+\delta z^v/\beta_v\right).
\tag{3}
$$
下文先在一个辅助圆周比较两个有限多项式；不要求原 $f$ 能解析越过该圆周。随后另取真正的全纯半径 $\sigma$，支付从有限系数到原列的完整 tail 费用。这两个半径不会混用。

## 2. 全部明确的小常数阈值

令
$$
N=1+M(2d+1),
\qquad
\widehat F(z)=\frac2{q+2}
\sum_{\substack{m\le j\le J\\2^j\le N}}
\frac{z^{2^j}}{\beta_{2^j}},
\qquad
h=\frac2{(q+2)\beta_M}.
\tag{4}
$$
$N$ 为奇数，且 $\widehat F(z)=hz^M(1+G(z))$；$G$ 的系数非负，所有非零次数至少为 $M$。置
$$
H_0=\sum_{\substack{m<j\le J\\2^j\le N}}
\frac{\beta_M}{\beta_{2^j}},
\qquad S_0=\widehat F(1),
$$
$$
B_0=(S_0+1/2)^{2d}
\left(S_0+\frac1{2\beta_v}\right),
\qquad
A_0=\frac{h^{2d+1}}
{2^{2d+3}[8(d+1)]^{2d}},
\tag{5}
$$
$$
R_0=\min\left\{\frac14,\
\frac12[16(d+1)(1+H_0)]^{-1/M}\right\},
$$
$$
\boxed{
\delta_*=
\min\left\{
\frac12,\ \beta_v,\
\left(\frac{\beta_v h}{16}\right)^2,\
R_0^{2e},\
\left(\frac{A_0}{8B_0}\right)^{2e}
\right\}>0.}
\tag{6}
$$
空和为 $0$、空积为 $1$，所以 $d=0$ 和 $\widehat F$ 只有一项都包括。所有常数只用 (1)、(4) 的同一参数，不依赖零点的位置。

**有限系数定理。** 若 $0<\delta\le\delta_*$，则
$$
\boxed{
\max_{0\le k\le N}|f_k|
\ge
\sqrt{\frac{A_0}{8(N+1)}}\,
\delta^{-1/(4e)}.}
\tag{7}
$$
这给出了固定参数时的发散速度，也把联动参数必须支付的阈值完整列出。

## 3. 低头多项式的奇零点证明

令
$$
R=\delta^{1/(2e)},\qquad S=hR^M.
$$
由 (6)，$R\le R_0\le1/4$。在 $|z|\le2R$ 上，
$$
|G(z)|\le H_0(2R)^M\le\frac1{16(d+1)}.
\tag{8}
$$

在实区间 $[S,2S]$ 中，删去以每个 $|\alpha_\ell|$ 为中心、半径 $S/[4(d+1)]$ 的区间。总删去长度严格小于 $S/2$，故可取一个剩余值 $s$，并令
$$
h\rho^M=s,\qquad R\le\rho\le2^{1/M}R\le2R.
$$
对所有 $|z|=\rho$，由 (8)，
$$
|hz^M-\alpha_\ell|\ge\frac{S}{4(d+1)},\qquad
|\widehat F(z)-hz^M|\le\frac{S}{8(d+1)}.
$$
因此同时有
$$
|p(\widehat F(z))|
\ge\left(\frac{S}{8(d+1)}\right)^d,\qquad
|\widehat F(z)|\ge\frac{15S}{16}.
\tag{9}
$$

又因 $v<M$ 和 $\sqrt\delta\le\beta_v h/16$，
$$
\frac{\delta\rho^v}{\beta_v}
\le\frac{2\delta R^v}{\beta_v}
\le\frac{hR^M}{8}=\frac S8.
\tag{10}
$$
故 $b\widehat F+\delta z^v/\beta_v$ 在该圆周上由 $b\widehat F$ 严格支配扰动；(8) 保证 $\widehat F$ 在圈内恰有 $M$ 个零点，按重数计。于是
$$
\widehat Q_\delta(z)
=z\,p(\widehat F(z))^2
\left(b\widehat F(z)+\delta z^v/\beta_v\right)
\tag{11}
$$
在圈内的零点总数为
$$
1+2\,\#\{p(\widehat F)\text{ 的圈内零点}\}+M,
$$
必为奇数。这里不需要枚举 $p(\widehat F)$ 的原像；它的贡献总是偶数。选定圆周上没有这些因子的零点。

由 (9)–(10)、$b\ge1/2$ 及 $S\ge h\rho^M/2$，
$$
\min_{|z|=\rho}|\widehat Q_\delta(z)|
\ge \frac{\rho S^{2d+1}}{4[8(d+1)]^{2d}}
\ge A_0\rho^N.
\tag{12}
$$

令 $P_N(z)=\sum_{k=0}^N f_kz^k$，并记 $K=\max_{k\le N}|f_k|$。
由 (3)、(4)，$P_N^2-\widehat Q_\delta$ 的 $0,\ldots,N$ 次系数全为 $0$。这是有限系数身份：被删去的 $\mathfrak F-\widehat F$ 次数超过 $N$，不会进入这些系数。

在单位圆上 $|\widehat Q_\delta|\le B_0$。因为 $\rho\le1/2$，高于 $N$ 的系数尾满足
$$
\max_{|z|=\rho}|P_N(z)^2-\widehat Q_\delta(z)|
\le2\bigl((N+1)K^2+B_0\bigr)\rho^{N+1}.
\tag{13}
$$
其中 $P_N^2$ 的每个系数模至多为 $(N+1)K^2$；$\widehat Q_\delta$ 的系数模由单位圆 Cauchy 界控制。

若 (13) 严格小于 (12)，Rouché 定理会使平方多项式 $P_N^2$ 的圈内零点数为奇数，矛盾。因此
$$
(N+1)K^2+B_0\ge\frac{A_0}{2\rho}
\ge\frac{A_0}{4R}.
$$
再用 $R\le A_0/(8B_0)$，即得 (7)。

整个论证比较的是 $P_N^2$ 与 $\widehat Q_\delta$ 两个有限多项式。没有假定原根芽 $f$ 能跨越其分支点，也没有以固定参数的紧性替代移动参数的费用。

## 4. 真全纯圆周与完整原截断

现在转向实际 $f(C)\Omega$。置
$$
t=\log(1/\delta),\qquad K_0=2^J,
\qquad
\sigma=\left(\frac{\delta\beta_{K_0}}{8\beta_v}\right)^{1/e},
\qquad \tau=\log(1/\sigma)>0.
\tag{14}
$$
因为 $2^j-v\ge e$、$\sigma<1$，
$$
b\sigma^{-v}\mathfrak F(\sigma)
\le\frac{2\sigma^e}{\beta_{K_0}}
=\frac{\delta}{4\beta_v}.
\tag{15}
$$
所以原正常数根芽在整个闭圆盘 $|z|\le\sigma$ 全纯，且留有严格余量。由 $\delta\le\beta_v$，
$$
\mathfrak F(\sigma)\le\frac12,\qquad
\max_{|z|=\sigma}|f(z)|\le2.
\tag{16}
$$
后式用 $|\alpha_\ell|\le1/2$，故 $|p(\mathfrak F(z))|\le1$；不需任何系数同号。

给出所需原幂粗界。R9 原权 $\alpha_0=e^{-20}$ 和原比率界蕴含
$$
\alpha_j\le e^{-16^j},\qquad
a_L\le e^{-16^{m_0+L}}.
$$
每个 $\beta_k$ 至少含有 $a_{\lfloor\log_2k\rfloor}$，因而
$$
\beta_k\le e^{-k^4/16}\quad(k\ge1).
$$
Young 不等式给
$$
-\frac{k^4}{16}+\tau k
\le-\frac{k^4}{32}+\frac32\tau^{4/3}.
$$
又 $\sum_{k\ge0}e^{-k^4/32}<6$，故
$$
\boxed{
R(\sigma):=\sum_{k\ge0}\beta_k\sigma^{-k}
\le6e^{2\tau^{4/3}}.}
\tag{17}
$$
例如可用 $\sum_{k\ge0}e^{-k^4/32}\le1+\int_0^\infty e^{-x^4/32}dx<6$；
在 $x\ge4$ 上 $x^4/32\ge2x$，足以支付最后的常数。

选择满足以下两式的最小 dyadic $D=2^L$：
$$
D>N,\qquad
16^{m_0}D^4
\ge \log72+\tau+4\tau^{4/3}+\frac{t}{2e}.
\tag{18}
$$
由 [原同列恢复与完整解析截断费用](R267-appendix-actual-dyadic-residue-tail-column-recovery-and-analytic-cutoff-cost.md)，同一个 $f$ 满足
$$
\|f(C)\Omega\|
\ge D^{-3/2}
\left(\sum_{k<D}|f_k|^2\beta_k^2\right)^{1/2}
-a_LM_\sigma\sigma^{-1}R(\sigma)^2.
$$
(16)–(18) 把最后一项真正压到 $\delta^{1/(2e)}$。并且 $\beta_k\ge\beta_N$ 对 $k\le N$ 成立。因此得到完整的实际来源下界
$$
\boxed{
\|p(F)Y\Omega\|
\ge
D^{-3/2}\beta_N
\sqrt{\frac{A_0}{8(N+1)}}\,
\delta^{-1/(4e)}
-\delta^{1/(2e)}.}
\tag{19}
$$
所有 $\beta_N$、$D^{3/2}$、同圆周 $M_\sigma$ 和原 tail 误差均已保留。此处没有用纯块或无权系数范数替代物理列。

固定 $(m_0,m,q,d,v)$ 时，(18) 给 $D=O(t^{1/3})$，所以 (19) 对任意移动的全部低复零点都趋于无穷。这里 $p$ 可以随 $\delta$ 改变，阈值 (6) 与下界均对它统一。

## 5. 移动参数和实际 Schur 阻尼

对任意移动参数，先保留确切条件，不把上一段的固定参数结论直接迁移。记
$$
\mathcal B=
\frac{t}{4e}
+\log\beta_N
+\frac12\log\frac{A_0}{8(N+1)}
-\frac32\log D.
\tag{20}
$$
只要最终 $\delta\le\delta_*$ 且 $\mathcal B\to+\infty$，(19) 就给
$\|p(F)Y\Omega\|\to\infty$。

现在令 $g$ 为实际 Schur 函数，且 $g(F)\Omega\to\Omega$。取其全部 $|\alpha|\le1/2$ 的零点组成同一个首一 $p$，写 $g=pu$。由 [实际 Poisson 比较与完整零点费用](R267-appendix-actual-schur-poisson-kernel-comparison-and-zero-mass-budget.md)，
$$
d=o(\sqrt q),\qquad
\mathcal M(g)=o(\sqrt q).
$$
由 [全空间 unit 逆费用](R267-appendix-actual-truncation-and-schur-zero-free-full-space-inverse-cost.md)，
$$
\|u(F)^{-1}\|\le4^{2^q}e^{8\mathcal M(g)}.
$$
所以 (19) 进一步给
$$
\boxed{
\|g(F)Y\Omega\|
\ge
4^{-2^q}e^{-8\mathcal M(g)}
\left(e^{\mathcal B}-\delta^{1/(2e)}\right).}
\tag{21}
$$
特别，若
$$
\delta\le\delta_*,
\qquad
\mathcal B-(\log4)2^q-8\mathcal M(g)\longrightarrow+\infty,
\tag{22}
$$
则原阻尼根列发散。这里允许任意非零低根超快贴近 $0$；没有任何离零盘假设。

给出一个不需另算 (20) 的充分增长区间。沿移动族令
$$
\mathcal A=
2^q+16^{m_0}(d+1)N^4
+(d+1)\log(q+d+2)
+m_0+m+q+\log(t+2).
\tag{23}
$$
若
$$
\boxed{\frac{t}{e\,\mathcal A}\longrightarrow+\infty,}
\tag{24}
$$
则 (22) 自动成立，因而 $\|g(F)Y\Omega\|\to\infty$。

下面核实 (24) 的全部费用。采用原已付
$-\log\beta_k\le500\,16^{m_0}k^4$。由 (4)–(5)，
$$
h\ge\frac2{q+2},\quad
S_0\le\frac2{\beta_N},\quad
H_0\le\frac q{\beta_N},\quad
B_0\le\left(\frac{5}{2\beta_N}\right)^{2d+1}.
$$
这些给出某个绝对常数 $C$ 下的真实界
$$
\frac{\log(1/\delta_*)}{e}
\le C\left[
16^{m_0}(d+1)N^4
+(d+1)\log(q+d+2)+1
\right].
\tag{25}
$$
故 (24) 先确保最终 $\delta\le\delta_*$。

由 (14)，
$$
\tau\le\frac{t+\log8+500\,16^{m_0}2^{4J}}e.
$$
最小 dyadic 选择 (18) 因此给
$$
\log D\le C\left[
\log(N+1)+\log(t+2)+m_0+m+q+1
\right].
\tag{26}
$$
同时，$-\log\beta_N$ 由 $500\,16^{m_0}N^4$ 控制，而
$-\log A_0\le C(d+1)\log(q+d+2)$。把这些代入 (20) 后，(24) 支付
$\mathcal B$ 的全部负项，也支付 $(\log4)2^q$。最后
$\mathcal M(g)=o(\sqrt q)$ 被 $2^q$ 支付，证明 (22)。没有删去任何全空间 unit 逆费用。

## 6. 准确范围

本文给出了真正的新来源区间：当正常数 $\delta$ 按 (6)、(22)，特别按 (24) 足够快趋于零时，任意低次数复零点抵消都不能保持原根列有界。它不限制这些零点与原 branch 值的接近方式，也不限制其碰撞。

对于未满足此小常数费用区间、又含超快贴 $0$ 零点的一般原族，本文仍未给出根列上界或发散结论。已刊 Catalan 自由高叶系数不能替代这一未付部分；普通 ISP 仍未完成。
