# R267 附录：真实根级数阶的模次数隔离、单一精确系数与无头长上界的复阻尼范围

日期：2026-11-29（Asia/Taipei）。作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。AI-assisted，GPT-6 Astra Pro。

**状态：完整纯证明。** 对同一个原标量函数，以模 $2^m$ 的次数精确隔离平方根级数的第二阶；二进位叶数再迫使多项式只留下首一项。这给一项无误差的实际 Taylor 系数，不需要不同高叶参数或非统一渐近。配合同一解析圆周与完整原尾截断，得到与前一全拆分定理互补的范围：只要最低奇阶与 $2^m$ 的差至少为 $2^{d+4}$，就不再需要 $m$ 的线性上界。仍保留极贴近最低偶次数的来源和其他根族。

## 1. 同一个原来源

固定原 Haar 尾 $C=A^{(m_0)}$，使用 [R9](R9-radial-odometer-and-nilpotent-approximants.md)、[R13](R13-all-normalized-powers-and-binary-cluster-set.md) 的
$$
a_j=\alpha_{m_0+j},\qquad
\beta_k=\prod_{i=1}^k a_{v_2(i)},\qquad
N_j=C^{2^j}/\beta_{2^j}.
$$
令
$$
M=2^m,\quad m\ge1,\quad q\ge4,\quad J=m+q-1,\quad
\alpha=\frac2{q+2},
$$
$$
v=2r+1<M,\qquad e=M-v,\qquad
0<\delta\le1/2,\quad t=\log(1/\delta),\quad
b=1-\delta,\quad a=\delta/\beta_v.
$$
$e$ 是正奇整数。保留原行与根芽
$$
\mathfrak F(z)=\alpha\sum_{j=m}^Jz^{2^j}/\beta_{2^j},
\qquad F=\mathfrak F(C),\qquad
Y=C^{r+1}(aI+bC^{-v}F)^{1/2}.
$$
$C^{-v}F$ 是正指数多项式，正常数处的根芽在原 $C$ 上给实际全域有界算子。

设 $p$ 是首一复多项式，次数 $d$，全部零点模不超过 $1/2$。目标仍为
$$
f(z)=p(\mathfrak F(z))\,z^{r+1}
(a+bz^{-v}\mathfrak F(z))^{1/2},
\qquad f(C)\Omega=p(F)Y\Omega.
\tag{1}
$$
记
$$
n=d+2,\qquad
S=\{m+2,\ldots,m+n+1\},\qquad
b_S=4M(2^n-1).
$$
本稿的明确有限条件为
$$
\boxed{q\ge d+4,\qquad e\ge2^{d+4}.}
\tag{2}
$$
前者保证 $S$ 位于原行中，后者保证 $b_S<eM$。由于 $e<M$，(2) 也保 $M>2$。

## 2. 根级数阶精确隔离：不是近似主项

将同一个解析芽展开：
$$
f(z)=\sqrt a\,z^{r+1}
\sum_{\ell=0}^dp_\ell\mathfrak F(z)^\ell
\sum_{k\ge0}\binom{1/2}{k}(b/a)^k
z^{-vk}\mathfrak F(z)^k.
\tag{3}
$$
取真实标量次数
$$
K=b_S-2v+r+1,\qquad R=K-(r+1)=b_S-2v.
\tag{4}
$$
由于 $\mathfrak F$ 的全部次数都是 $M$ 的倍数，任何对 $f_K$ 有贡献的项必须满足
$$
-vk\equiv R\equiv-2v\pmod M.
$$
$v$ 奇而 $M$ 为二幂，所以
$$
k\equiv2\pmod M.
\tag{5}
$$
所有 根级数叶的次数至少为 $e$。如果 $k\ge M+2$，则其最小总次数
$ek\ge e(M+2)>b_S-2v=R$，与 (4) 矛盾。$M>2$ 又排掉 $2-M$。因此 (5) 精确迫使
$$
\boxed{k=2.}
\tag{6}
$$
没有剩余的高 根级数阶，也没有使用 $\delta$ 的下界或上界速率。

此时 $\mathfrak F^{\,\ell+2}$ 必须贡献整数次数 $b_S$，但它至多有
$\ell+2\le d+2=n$ 片二进位叶。整数 $b_S$ 恰有 $n$ 个非零二进位。任一二进位幂的和，叶数至少为结果的非零位数；若有重复叶，进行一次进位会严格减少叶数。因此只有 $\ell=d$、每片 $S$ 叶各一次能贡献 (4)。

首一性 $p_d=1$ 及原无进位 $\beta$ 身份于是给出精确式
$$
\boxed{
f_K=-\frac{b^2\alpha^n n!}
{8a^{3/2}\beta_{b_S}}.
}
\tag{7}
$$
(7) 对全部其余复系数完全独立，零点的位置、碰撞与贴零速度均不影响它。这是原单变量 $f$ 的一个实际系数，不是多变量 Taylor 系数。

## 3. 完整物理借位与正的指数增益

令
$$
u=2v-r-1=3r+1.
$$
有 $1\le u<4M=2^{m+2}$，而 $v_2(b_S)=m+2$。原最后 $u$ 个权的反转给
$$
\frac{\beta_K}{\beta_{b_S}}
=\frac1{a_{m+2}\beta_{u-1}}
\ge a_{m+2}^{-1}.
\tag{8}
$$
采用 [全拆分标量运输稿 §2](R267-appendix-actual-scalar-high-leaf-transport-and-all-rate-complex-schur-root-columns.md) 已逐项从原权支付的
$$
-\log\beta_{2^j}\le100\,16^{m_0+j},\qquad
-\log a_j\ge80\,16^{m_0+j}\quad(m_0+j\ge3).
$$
这里 $m+2\ge3$。置 $A=16^{m_0+m}$，并使用
$-\log\beta_v\le-\log\beta_M\le100A$、$b\ge1/2$、$n!\ge1$，得到
$$
\boxed{
\log(|f_K|\beta_K)
\ge20330A+\frac32t-n\log(1/\alpha)-\log32.
}
\tag{9}
$$
常数来自 $80\cdot16^2-\frac32\cdot100=20330$。$\delta$ 越小，(9) 的实际增益越大；没有从平方的有界性倒推根费用。

## 4. 原无穷尾的完整费用

使用与 (1) 相同的解析圆周：
$$
\tau=\max_{m\le j\le J}
\frac{t+\log8+\log(\beta_v/\beta_{2^j})}{2^j-v},
\qquad \sigma=e^{-\tau}.
$$
则 $\sigma^{-v}\mathfrak F(\sigma)\le a/4$，整个闭圆盘包含于同一根芽的定义域。并且
$$
M_\sigma:=\max_{|z|=\sigma}|f(z)|
\le2\max(1,a)^{d+1}
\le2\exp\bigl((d+1)w_v\bigr),
\qquad w_v=-\log\beta_v,
$$
$$
\tau\le t+\log8+100\,16^{m_0+J}.
\tag{10}
$$
这些界只要求 (1) 的低零点模不超过 $1/2$，不要求其系数为正。

写 $W_0=16^{m_0}$。由原幂的
$\beta_k\le e^{-W_0k^4/16}$，
$$
\sum_{k\ge0}\beta_k\sigma^{-k}
\le6\exp(2W_0^{-1/3}\tau^{4/3}).
$$
令 $L$ 为满足下列两式的最小整数：
$$
L\ge m+n+2,
$$
$$
W_0\,16^L\ge
\log72+(d+1)w_v+\tau+4W_0^{-1/3}\tau^{4/3}+1.
\tag{11}
$$
令 $D=2^L$。由 (4)，$K<D$。

[原物理柱恢复及完整算子截断 §5](R267-appendix-actual-dyadic-residue-tail-column-recovery-and-analytic-cutoff-cost.md) 给
$$
\|f(C)-f(C_L)\|
\le a_LM_\sigma\sigma^{-1}
\left(\sum_{k\ge0}\beta_k\sigma^{-k}\right)^2
\le e^{-1},
$$
且
$$
\|f(C_L)\Omega\|\ge D^{-3/2}|f_K|\beta_K.
$$
所以本稿的完整有限来源下界是
$$
\boxed{
\|p(F)Y\Omega\|
\ge
\exp\left(
20330A+\frac32t
-n\log(1/\alpha)-\log32-\frac32L\log2
\right)-e^{-1}.
}
\tag{12}
$$
原最后 carry 及其后所有尾项都已由 (11) 支付。

这里 $L$ 的费用只随 $t$ 对数增加。可直接取如下明确上界：
$$
\boxed{
L\le m+n+7+\frac43J
+\log_{16}(d+2)+\frac43\log_{16}(t+2).
}
\tag{13}
$$
确切地，由 (10) 得 $\tau/W_0\le104(t+2)16^J$。用
$w_v/W_0\le100\,16^m$，将 (11) 右端除以 $W_0$，可上界为
$$
16^4(d+2)(t+2)^{4/3}16^{4J/3}.
$$
取对数、上取整，再与 $m+n+2$ 的下限合并，即为 (13)。这没有把对 $\delta$ 的固定参数估计外推成统一费用。

## 5. 任意常数速率的互补移动范围

令 $g=pu$ 为与前文相同的 Schur 分解；$p$ 收集全部模不超过 $1/2$ 的零点，$\mathcal M(g)$ 是原零点和零自由质量。由 [混合头尾全空间逆费](R267-appendix-hybrid-head-tail-truncation-and-linear-log-inverse-cost.md)，
$$
\|g(F)Y\Omega\|\ge
4^{-H}e^{-8\mathcal M(g)}\|p(F)Y\Omega\|,
\qquad H\le2q.
\tag{14}
$$
所以 (12) 仍保完整同源 unit 费用。

现在固定 $m_0$，令 $q\to\infty$，并假设
$$
g(F)\Omega\to\Omega,\qquad e\ge2^{d+4},
\qquad
\frac{16^{m_0+m}}
{m+q+(d+2)\log(q+2)}\longrightarrow\infty.
\tag{15}
$$
不限制 $0<\delta\le1/2$ 的移动速率。原 Poisson 定理给
$d=o(\sqrt q)$、$\mathcal M(g)=o(\sqrt q)$，故 (2) 的 $q$ 条件最终自动满足。

由 (13)，(12) 的指数在付掉 (14) 后，仍至少为
$$
20330A+\frac32t-\frac12\log(t+2)
-O\bigl(m+q+(d+2)\log(q+2)\bigr).
$$
$t\ge0$ 时 $\log(t+2)\le t+1$，故其中的 $t$ 部分至少为 $t-1/2$。条件 (15) 因而给
$$
\boxed{\|g(F)Y\Omega\|\longrightarrow\infty.}
\tag{16}
$$
特别，$m\ge q$ 时 (15) 的最后一个条件自动成立；这包括任意快增长的头起点 $m$。

再与 [全拆分标量运输定理 §8](R267-appendix-actual-scalar-high-leaf-transport-and-all-rate-complex-schur-root-columns.md) 的 $m\le2q$ 范围合并，得到：

**推论。** 固定原尾，$q\to\infty$，允许任意 $m\ge1$、任意奇 $v<2^m$ 和任意 $\delta\in(0,1/2]$。若 $g(F)\Omega\to\Omega$，并且其低零点次数 $d$ 满足
$$
\boxed{2^m-v\ge2^{d+4},}
$$
则同一实际阻尼根列仍完整发散。这里没有 $m/q$ 的上界。

## 6. 准确余下的来源

新的步骤是 (7) 的单一精确系数；它靠实际次数模 $M$ 和二进位叶数产生，不靠相位同号或自由参数。它与前一高叶拆分定理配合后，未付范围可明确缩小为：头起点接近或超过 $3q$，同时最低奇阶与 $2^m$ 的差小于 $2^{d+4}$ 的极贴近来源，以及原本未属于这个平方因子与 Schur 阻尼类的其他输入。

本文不把这条参数边界当作任何存在性结论。原普通 ISP、任意平坦分母下的实际平方分子以及一般闭稳定根仍未完成。
