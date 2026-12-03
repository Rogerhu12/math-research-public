# Matsusaka–Seki 的 index 判据与原 Gaussian difference

核对日期：2026-12-03。来源：T. Matsusaka、S.-I. Seki，*Some results on naive transcendence in the ring of integers modulo infinitely large primes*，[arXiv:2604.25566v1](https://arxiv.org/pdf/2604.25566v1)，§2 Lemma 2.7，及[出版社页面](https://doi.org/10.1017/S1446788726101700)确认的 Journal of the Australian Mathematical Society，2026-09-29 在线发表。下述编号与详细假设按实际读取的 arXiv v1；不是对未读取最终排版的逐字核对。

## 1. 准确的已证判据

令 $\mathcal A=(\prod_p\mathbf F_p)/(\bigoplus_p\mathbf F_p)$，
$\xi=(a_p)_p\in\mathcal A$。Lemma 2.7 要求：

- **固定有理整数** $q>1$，并定义
  $I_p(q)=(p-1)/\operatorname{ord}_p(q)$，这里的群是 $\mathbf F_p^\times$。
- 固定有限族整数序列 $b_{j,n}$，$1\le j\le d$，满足
  $|b_{j,n}|\to\infty$ 及 $\log|b_{j,n}|=O(n)$。
- 固定互素正整数 $N,c$。对每个充分大的 $p\equiv c\pmod N$，存在某个 $j$ 使
  $a_p=b_{j,I_p(q)}\bmod p$。

结论是 $\xi$ 不满足任何非零有理系数多项式，因此特别不可能在几乎所有 $p$ 处为零。原文以 Chebotarev、指数或阶的小值计数及 Ford 的除子区间估计证明，无需 GRH。

其中有限族及增长条件承担实际计数：选定多项式后，要用少量大小可控的非零整数容纳被迫出现的素因子。$|b_{j,n}|\to\infty$ 用来避开该多项式的有限整数根。不能丢掉这些条件，仅凭“某固定函数的系数”来应用。

## 2. 群、阶与指数三个接口均须保留

#14 R43/R47 的原差分函数具有实际分母
$$
g_\alpha(X)=\sum_m
\frac{\kappa_m}{\alpha^m-\bar\alpha^m}X^m,
$$
在固定坏素数之外考虑 $\gamma=\alpha/\bar\alpha$。对本题惰性素数，$\gamma\bmod p$ 属于 $\mathbf F_{p^2}^\times$ 中的 norm-one 群，阶记为
$$
r_p=\operatorname{ord}(\gamma\bmod p)\mid p+1,\qquad
J_p=(p+1)/r_p.
$$
当前共振条件选出的是 $m\in r_p\mathbf Z$，首共振用到 $\kappa_{r_p}$。这里有三项尚未付出的区别：

1. **群不相同。** 已读 Lemma 2.7 没有声明适用于任意代数数，或适用于阶为 $p+1$ 的 norm-one torus。将其移植须重新核对 Kummer–Chebotarev 的相容条件与相应除子计数；本笔记没有完成这项推广。
2. **输入是阶，不是指数。** 写成 $\kappa_{(p+1)/J_p}$ 并没有消去 $p$。这不是固定有限族 $b_{j,J_p}$ 的表达式。把 $r_p$ 改名为 index 也不会满足原文假设。原差分方程的共振谱及有限群投影仍在 $r_p$ 的倍数上。
3. **原系数的算术账单不同。** R53 已给同一 $\kappa_m$ 最终非零及阶乘分母界，但这既未构造上述整数序列，也未证明其线性对数增长。允许某个 $p$-dependent 归一化会再次改变必须由固定序列承担的假设。

这些区别不排除以后证明真实的 index 表示；它们说明目前不能用已刊判据直接宣布原量跨 $p$ 非零。

## 3. 对全局存在性研究的实际用法

这个判据提供一种无需逐素数显式找非零值的路径：先把**原低阶量**在一固定算术级数上的剩余类，识别为满足所列条件的固定 index 序列，然后直接排除 cofinite 消失。当前未有这个身份，尚不算缩短 G-word 或 G-length。

论文关于椭圆曲线 Frobenius trace 的整体 $\mathcal A$-超越结论也不能直接套在原 Robert 低字上；例如 Gaussian CM 曲线的 trace 在全部惰性素数上本就为零，整体序列非代数不等于指定素数分支非零。对固定有理数的 Fermat 商非零，论文仍保留 ABC 假设；它没有证明一般的强 sequential period 猜想。

应用时应给出原模 $p$ 序列、固定 $q$、固定 AP、固定有限序列族及相应增长证明。没有这些接口时，本来源是一个可继续研究的精确判据，不是本题所需的无限素数定理。
